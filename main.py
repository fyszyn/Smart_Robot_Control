import motor_control
import cv2
from pathlib import Path
import robot_status

#face_detection():
def init_camera():
    #Load the classifier

    BASE_DIR = Path(__file__).resolve().parent
    MODEL_PATH = BASE_DIR / "models" / "haarcascade_frontalface_alt.xml"

    face_cascade = cv2.CascadeClassifier(str(MODEL_PATH))

    if face_cascade.empty():
        print("Error: Face detection model could not be loaded.")


    # Open the webcam

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Unable to open camera.")

    return cap ,face_cascade

    

def detect_faces(frame, face_cascade):
            
     # Convert the frame to grayscale
    # flipped = cv2.flip(frame, 1)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)  
    faces = face_cascade.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(30, 30)
        )
    return faces

def run_face_detection():
    cap, face_cascade = init_camera()
    if cap is None:
        return

    print("Camera started. Press 's' to log current face count, or 'q' to quit.")
    latest_count = 0  

    # Read frames continuously
    while True:
        ret, frame = cap.read()

        if not ret:
            print("Unable to capture frame.")
            break

       
        # flipped = cv2.flip(frame, 1)
        faces = detect_faces(frame, face_cascade)
        latest_count = len(faces)
        for (x, y, w, h) in faces:
            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )
        # Display the face count and camera window
        cv2.putText(
            frame,
            f"Faces Detected: {len(faces)}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 180, 150),
            2
        )

        



        cv2.imshow("Robot Camera - Face Detection", frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord('s'):
            robot_status.update_face_status(latest_count)
            print(f"Logged {latest_count} face(s) to face_logs.txt!")
        elif key == ord('q'):
            # Automatically save the final count upon closing the camera
            robot_status.update_face_status(latest_count)
            break

    cap.release()
    cv2.destroyAllWindows()
    print("Camera closed. Saved final count ({latest_count}) to face_logs.txt.")




def main():
    motor = motor_control.Motor("motor1")
    while True:
        print("================================")
        print("       SMART ROBOT CONTROL")
        print("================================")
        print("1. Motor Control")

        print("2. Camera and Face Detection")
        print("3. Exit")
        # motor.show_status()
        robot_status.display_robot_status(motor)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            motor_control.motor_menu(motor)

        elif choice == "2":
            run_face_detection()

        elif choice == "3":
            print("Exiting application.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()