from datetime import datetime

# Module-level state for system telemetry
last_face_count = 0
last_scan_time = "Never"


def update_face_status(count, log_file="face_logs.txt"):
    global last_face_count, last_scan_time
    last_face_count = count
    last_scan_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Append timestamp and face count to a text file
    with open(log_file, "a") as file:
        file.write(f"[{last_scan_time}] Faces detected: {last_face_count}\n")


def display_robot_status(motor):
    print("================ ROBOT TELEMETRY ================")
    print(" Motor status : ") 
    motor.show_status()
    # print(f"  {left_motor.get_status_text()}")
    # print(f"  {right_motor.get_status_text()}")
    print(f"  [Vision] Last Detection: {last_face_count} face(s) at {last_scan_time}")