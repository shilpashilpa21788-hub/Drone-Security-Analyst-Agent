
import cv2
import os
from ultralytics import YOLO
from datetime import datetime
from alerts import generate_alert
from database import initialize_database, save_detection, save_frame
from telemetry import get_drone_telemetry
from vlm_caption import generate_caption

model = YOLO("yolo11n.pt")


def start_video_monitoring():
    initialize_database()

    os.makedirs("frames", exist_ok=True)

    camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if not camera.isOpened():
        camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        print("ERROR: Camera not detected!")
        return

    print("Camera started successfully!")
    print("YOLO detection is active!")
    print("BLIP image captioning is active!")
    print("Frame indexing is active!")
    print("Press Q to stop monitoring.")

    last_saved = {}
    cooldown = 5

    last_caption_time = 0
    caption_interval = 5
    current_caption = "Waiting for image caption..."

    frame_number = 0

    while True:
        success, frame = camera.read()

        if not success:
            print("Cannot read camera frame")
            break

        results = model(frame, verbose=False)
        current_time = datetime.now().timestamp()

        telemetry = get_drone_telemetry()
        detected_objects = []

        for result in results:
            for box in result.boxes:
                class_id = int(box.cls[0])
                object_name = model.names[class_id]
                confidence = float(box.conf[0])

                detected_objects.append(object_name)

                previous_time = last_saved.get(object_name, 0)

                if current_time - previous_time >= cooldown:
                    save_detection(
                        object_name,
                        confidence,
                        telemetry["location"],
                        telemetry["altitude"]
                    )

                    last_saved[object_name] = current_time

                    if object_name == "person":
                        generate_alert("Person")

        # Generate and save a frame description every 5 seconds
        if current_time - last_caption_time >= caption_interval:
            print("\nGenerating BLIP frame description...")

            try:
                current_caption = generate_caption(frame)
                print("FRAME DESCRIPTION:", current_caption)

                frame_number += 1
                image_path = os.path.join(
                    "frames", f"frame_{frame_number:06d}.jpg"
                )

                image_saved = cv2.imwrite(image_path, frame)

                if image_saved:
                    save_frame(
                        frame_number,
                        current_caption,
                        detected_objects,
                        telemetry["location"],
                        telemetry["altitude"],
                        image_path
                    )
                else:
                    print("ERROR: Could not save frame image!")

            except Exception as error:
                print("BLIP or frame indexing error:", error)

            last_caption_time = current_time

        annotated_frame = results[0].plot()

        cv2.putText(
            annotated_frame,
            telemetry["status"],
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

        cv2.putText(
            annotated_frame,
            "BLIP: " + current_caption[:65],
            (20, 75),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (255, 255, 0),
            2
        )

        cv2.imshow("Drone Security Monitoring", annotated_frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    camera.release()
    cv2.destroyAllWindows()

    print("Monitoring stopped")
    print("Total indexed frames:", frame_number)


if __name__ == "__main__":
    start_video_monitoring()
