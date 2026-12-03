

import sqlite3
from datetime import datetime

DB_NAME = "drone_events.db"


def initialize_database():
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS detections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            object_name TEXT,
            confidence REAL,
            location TEXT,
            altitude REAL,
            description TEXT
        )
    """)

    cursor.execute("PRAGMA table_info(detections)")
    columns = [column[1] for column in cursor.fetchall()]

    if "description" not in columns:
        cursor.execute(
            "ALTER TABLE detections ADD COLUMN description TEXT"
        )

    # Store indexed video frames
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS video_frames (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            frame_number INTEGER,
            timestamp TEXT,
            caption TEXT,
            detected_objects TEXT,
            location TEXT,
            altitude REAL,
            image_path TEXT
        )
    """)

    connection.commit()
    connection.close()

    print("Database initialized successfully!")


def save_detection(object_name, confidence=0.0,
                   location="Unknown", altitude=0.0):

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    description = (
        f"{object_name} detected at {location} "
        f"with {confidence:.2%} confidence. "
        f"Drone altitude: {altitude} meters."
    )

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO detections
        (timestamp, object_name, confidence, location,
         altitude, description)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        timestamp, object_name, confidence,
        location, altitude, description
    ))

    connection.commit()
    connection.close()

    print("Detection saved successfully!")
    print("Event Description:", description)


def save_frame(frame_number, caption, detected_objects,
               location, altitude, image_path):

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO video_frames
        (frame_number, timestamp, caption, detected_objects,
         location, altitude, image_path)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        frame_number,
        timestamp,
        caption,
        ", ".join(sorted(set(detected_objects))),
        location,
        altitude,
        image_path
    ))

    connection.commit()
    connection.close()

    print(f"Frame {frame_number} indexed successfully!")


def search_events(keyword):
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    search_term = f"%{keyword}%"

    cursor.execute("""
        SELECT id, timestamp, object_name, confidence,
               location, altitude, description
        FROM detections
        WHERE object_name LIKE ?
           OR location LIKE ?
           OR description LIKE ?
        ORDER BY id DESC
    """, (search_term, search_term, search_term))

    results = cursor.fetchall()
    connection.close()

    return results


if __name__ == "__main__":
    initialize_database()
