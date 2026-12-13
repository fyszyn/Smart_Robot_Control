# Smart Robot Control

A small Python project that demonstrates control of a simulated robot motor while
detecting faces through a webcam. It ships with both a terminal menu and a
Tkinter desktop GUI that share the same motor and status modules.

## Features

- **Motor control** — start and stop the motor, increase or decrease speed in
  10% steps (limited to 0–100%), change direction, and reset speed to 50%.
- **Face detection** — real-time detection through the webcam using a bundled
  Haar cascade classifier, with the live face count drawn on the video feed.
- **Two interfaces** — a simple text menu (`main.py`) and a desktop GUI
  (`robot_control_gui.py`).
- **Threaded camera** — the GUI runs capture in a background thread so the
  window stays responsive, with Start and Stop controls.
- **Status logging** — face counts are saved with timestamps to
  `face_logs.txt`, and the current robot telemetry is shown in both interfaces.

## Project structure

```
Smart_Robot_Control/
├── main.py                 # Terminal menu (motor control + face detection)
├── robot_control_gui.py    # Tkinter desktop GUI
├── motor_control.py        # Motor class and motor menu
├── robot_status.py         # Telemetry and face-log helpers
├── models/
│   ├── haarcascade_frontalface_alt.xml   # Face classifier (used)
│   └── haarcascade_eye.xml               # Eye classifier (bundled)
├── requirements.txt
├── face_logs.txt           # Generated face-detection log
└── README.md
```

## Prerequisites

- Python 3.10 or newer
- A webcam
- Tkinter (standard library, but a separate system package on some Linux
  distributions):

  ```bash
  # Debian / Ubuntu
  sudo apt install python3-tk
  ```

The face-detection models are included in the `models/` folder, so no extra
downloads are needed.

## Setup

1. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

2. Activate it:

   ```bash
   # Linux / macOS
   source .venv/bin/activate

   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Running

Launch the desktop GUI:

```bash
python robot_control_gui.py
```

Or use the terminal menu:

```bash
python main.py
```

### Using the GUI

- **Motor Control** opens a window with buttons for start, stop, speed changes,
  direction, and reset. The current robot status is displayed there as well.
- **Start Camera & Face Detection** begins the webcam feed with live face
  detection.
- **Stop Camera** stops the feed and saves the final face count.
- **Exit** closes the camera cleanly and shuts down the app.

### Using the terminal menu

- Choose **1** for the motor control submenu.
- Choose **2** for camera and face detection.
- Choose **3** to exit.

While the camera window is open:

- Press **s** to log the current face count to `face_logs.txt`.
- Press **q** to quit (the final count is logged automatically).

## Notes

- `face_logs.txt` is appended to every time a scan is logged, so it will grow
  over time.
- The project uses `opencv-python` for webcam access and Haar cascade face
  detection.
