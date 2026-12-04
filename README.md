# Object Detection and Tracking

A real-time object detection and tracking application using **YOLO**, **Ultralytics**, **OpenCV**, and the **ByteTrack** tracker. It processes webcam or video frames, draws bounding boxes and class labels, and keeps tracking IDs across consecutive frames.

## Features
- Detect common objects using a pretrained YOLO model.
- Track objects across frames with ByteTrack.
- Display bounding boxes, class labels, and tracking IDs.
- Use a webcam or a local video file.
- Configure the model weights and confidence threshold from command-line arguments.

## Tech Stack
- Python
- Ultralytics YOLO
- ByteTrack
- OpenCV

## Requirements
- Python 3.10 or 3.11 recommended.
- Webcam or local video file.
- A desktop environment that supports OpenCV display windows.
- Internet access on first run if model weights need to be downloaded.

## Getting Started

1. Clone this repository:
   ```bash
   git clone https://github.com/SulaimanShah123/CodeAlpha_Object_Detection_Tracking.git
   cd CodeAlpha_Object_Detection_Tracking
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows PowerShell
   .venv\Scripts\Activate.ps1
   # macOS/Linux
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start webcam detection:
   ```bash
   python app.py --source 0
   ```

## Use a Video File
```bash
python app.py --source path/to/video.mp4
```

## Optional Arguments
- `--model`: YOLO model weights (default: `yolo11n.pt`).
- `--confidence`: detection confidence threshold (default: `0.35`).

Example:
```bash
python app.py --source 0 --model yolo11n.pt --confidence 0.4
```

Press **Q** in the video window to stop the application. The first run may download model weights. This app opens a local OpenCV window and is not intended to run in a headless terminal.

## Internship Project
CodeAlpha — Artificial Intelligence Virtual Internship, November 2026.
