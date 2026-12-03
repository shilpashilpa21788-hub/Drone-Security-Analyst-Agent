
import sqlite3
from datetime import datetime

DB_NAME = "drone_events.db"


def is_midnight_detection(timestamp):
    detection_time = datetime.strptime(
        timestamp, "%Y-%m-%d %H:%M:%S"
    )

    return detection_time.hour < 5


def check_security_rules():
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT timestamp, object_name, confidence, location
        FROM detections
        WHERE object_name = 'person'
        ORDER BY id DESC
        LIMIT 20
    """)

    detections = cursor.fetchall()
    connection.close()

    print("\n===== SECURITY RULE CHECK =====")

    if not detections:
        print("No person detections found.")
    else:
        for timestamp, object_name, confidence, location in detections:

            if is_midnight_detection(timestamp):
                print("\nHIGH PRIORITY REVIEW")
                print("Person detected during midnight hours.")
                print("Time:", timestamp)
                print("Location:", location)
                print("Confidence:", f"{confidence:.2%}")
                print("Action: Review the recorded frame.")

            else:
                print(
                    f"Normal-hour detection: {timestamp} at {location}"
                )

    print("\n===== MIDNIGHT RULE TEST =====")

    test_timestamp = "2026-12-02 00:30:00"

    if is_midnight_detection(test_timestamp):
        print("Test timestamp:", test_timestamp)
        print("PASS: Midnight alert rule triggered!")
    else:
        print("FAIL: Midnight alert rule did not trigger.")


if __name__ == "__main__":
    check_security_rules()
                