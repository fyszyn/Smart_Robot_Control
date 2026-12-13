import contextlib
import io
from pathlib import Path
import threading
import tkinter as tk
from tkinter import ttk

import cv2
import motor_control
import robot_status


def capture_robot_status(motor):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        robot_status.display_robot_status(motor)
    return buf.getvalue().strip() or "No status output"


def run_motor_action(action):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        action()
    return buf.getvalue().strip()


def init_camera():
    base_dir = Path(__file__).resolve().parent
    model_path = base_dir / "models" / "haarcascade_frontalface_alt.xml"

    face_cascade = cv2.CascadeClassifier(str(model_path))
    if face_cascade.empty():
        return None, None, "Face detection model could not be loaded."

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        cap.release()
        return None, None, "Unable to open camera."

    return cap, face_cascade, None


def detect_faces(frame, face_cascade):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    return face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30),
    )


def run_face_detection(stop_event, shared_state, state_lock):
    cap, face_cascade, err = init_camera()
    if err:
        with state_lock:
            shared_state["status"] = err
            shared_state["running"] = False
        return

    latest_count = 0
    try:
        while not stop_event.is_set():
            ret, frame = cap.read()
            if not ret:
                with state_lock:
                    shared_state["status"] = "Unable to capture frame."
                break

            faces = detect_faces(frame, face_cascade)
            latest_count = len(faces)

            with state_lock:
                shared_state["faces"] = latest_count
                shared_state["status"] = f"Camera running — Faces: {latest_count}"

            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

            cv2.putText(
                frame,
                f"Faces Detected: {latest_count}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 180, 150),
                2,
            )

            cv2.imshow("Robot Camera - Face Detection", frame)
            key = cv2.waitKey(1) & 0xFF
            if key == ord("s"):
                robot_status.update_face_status(latest_count)
                with state_lock:
                    shared_state["status"] = f"Logged {latest_count} face(s)."
            elif key == ord("q"):
                break
    finally:
        robot_status.update_face_status(latest_count)
        cap.release()
        cv2.destroyAllWindows()
        with state_lock:
            shared_state["running"] = False
            shared_state["status"] = f"Camera closed (saved {latest_count})."


def main():
    motor = motor_control.Motor("motor1")

    root = tk.Tk()
    root.title("Smart Robot Control")
    root.geometry("420x400")

    robot_status_var = tk.StringVar(value="Loading...")
    status_var = tk.StringVar(value="Ready")
    faces_var = tk.StringVar(value="Faces: 0")

    stop_event = threading.Event()
    state_lock = threading.Lock()
    shared_state = {"running": False, "faces": 0, "status": "Ready"}
    camera_thread = None
    motor_win = None

    def open_motor_control():
        nonlocal motor_win
        if motor_win is not None and motor_win.winfo_exists():
            motor_win.lift()
            motor_win.focus_force()
            return

        motor_win = tk.Toplevel(root)
        motor_win.title(f"Motor Control — {motor.name}")
        motor_win.geometry("380x390")

        action_var = tk.StringVar(value="Select a motor action")

        motor_status_box = ttk.LabelFrame(motor_win, text="Robot Status", padding=8)
        motor_status_box.pack(fill="x", padx=16, pady=(12, 8))
        ttk.Label(
            motor_status_box,
            textvariable=robot_status_var,
            justify="left",
            font=("TkFixedFont", 9),
        ).pack(anchor="w")

        ttk.Label(motor_win, textvariable=action_var).pack(pady=(0, 8))

        def trigger(fn):
            msg = run_motor_action(fn)
            if msg:
                action_var.set(msg)
                with state_lock:
                    shared_state["status"] = msg
                status_var.set(msg)
            robot_status_var.set(capture_robot_status(motor))

        actions = [
            ("Start Motor", motor.start),
            ("Stop Motor", motor.stop),
            ("Increase Speed (+10%)", motor.increase_speed),
            ("Decrease Speed (-10%)", motor.decrease_speed),
            ("Change Direction", motor.reverse),
            ("Reset Speed (50%)", motor.reset_speed),
        ]
        for label, fn in actions:
            ttk.Button(
                motor_win,
                text=label,
                command=lambda f=fn: trigger(f),
            ).pack(fill="x", padx=32, pady=3)

    def start_face_detection():
        nonlocal camera_thread
        with state_lock:
            if shared_state["running"]:
                return
            shared_state["running"] = True
            shared_state["status"] = "Starting camera..."

        stop_event.clear()
        camera_thread = threading.Thread(
            target=run_face_detection,
            args=(stop_event, shared_state, state_lock),
            daemon=True,
        )
        camera_thread.start()

    def stop_face_detection():
        stop_event.set()

    def poll_state():
        with state_lock:
            status_var.set(shared_state["status"])
            faces_var.set(f"Faces: {shared_state['faces']}")
        robot_status_var.set(capture_robot_status(motor))
        root.after(250, poll_state)

    def on_exit():
        stop_event.set()
        if camera_thread and camera_thread.is_alive():
            camera_thread.join(timeout=1.5)
        root.destroy()

    ttk.Label(root, text="SMART ROBOT CONTROL", font=("TkDefaultFont", 12, "bold")).pack(pady=(14, 6))

    status_box = ttk.LabelFrame(root, text="Robot Status", padding=8)
    status_box.pack(fill="x", padx=20, pady=(0, 10))
    ttk.Label(
        status_box,
        textvariable=robot_status_var,
        justify="left",
        font=("TkFixedFont", 9),
    ).pack(anchor="w")

    ttk.Label(root, textvariable=status_var).pack()
    ttk.Label(root, textvariable=faces_var).pack(pady=(0, 12))

    ttk.Button(root, text="1. Motor Control", command=open_motor_control).pack(fill="x", padx=40, pady=3)
    ttk.Button(root, text="2. Start Camera & Face Detection", command=start_face_detection).pack(fill="x", padx=40, pady=3)
    ttk.Button(root, text="Stop Camera", command=stop_face_detection).pack(fill="x", padx=40, pady=3)
    ttk.Button(root, text="3. Exit", command=on_exit).pack(fill="x", padx=40, pady=3)

    root.protocol("WM_DELETE_WINDOW", on_exit)
    poll_state()
    root.mainloop()


if __name__ == "__main__":
    main()
