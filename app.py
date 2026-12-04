import argparse

import cv2
from ultralytics import YOLO


def parse_source(value):
    return int(value) if value.isdigit() else value


def main():
    parser = argparse.ArgumentParser(
        description="Real-time object detection and tracking using YOLO."
    )
    parser.add_argument(
        "--source", default="0", help="Webcam index (0) or video file path."
    )
    parser.add_argument(
        "--model", default="yolo11n.pt", help="Ultralytics YOLO model weights."
    )
    parser.add_argument(
        "--confidence", type=float, default=0.35,
        help="Detection confidence threshold."
    )
    args = parser.parse_args()

    model = YOLO(args.model)
    source = parse_source(args.source)
    cap = cv2.VideoCapture(source)

    if not cap.isOpened():
        raise SystemExit(f"Could not open video source: {args.source}")

    print("Press Q in the video window to quit.")

    while True:
        ok, frame = cap.read()
        if not ok:
            break

        # persist=True keeps tracker identities across consecutive frames.
        results = model.track(
            frame,
            persist=True,
            conf=args.confidence,
            tracker="bytetrack.yaml",
            verbose=False,
        )
        annotated = results[0].plot()
        cv2.imshow("CodeAlpha - Object Detection and Tracking", annotated)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
