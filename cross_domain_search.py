import sqlite3

DB_NAME = "drone_events.db"


def search_all_records(keyword):
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    search_term = f"%{keyword}%"

    print("\n========== DETECTION RECORDS ==========")

    cursor.execute("""
        SELECT id, timestamp, object_name, confidence,
               location, altitude, description
        FROM detections
        WHERE object_name LIKE ?
           OR location LIKE ?
           OR description LIKE ?
        ORDER BY id DESC
        LIMIT 20
    """, (search_term, search_term, search_term))

    detections = cursor.fetchall()

    if detections:
        for record in detections:
            print("\nDetection ID:", record[0])
            print("Time:", record[1])
            print("Object:", record[2])
            print("Confidence:", record[3])
            print("Location:", record[4])
            print("Altitude:", record[5])
            print("Description:", record[6])
    else:
        print("No matching detection records found.")

    print("\n========== VIDEO FRAME RECORDS ==========")

    cursor.execute("""
        SELECT id, frame_number, timestamp, caption,
               detected_objects, location, altitude, image_path
        FROM video_frames
        WHERE caption LIKE ?
           OR detected_objects LIKE ?
           OR location LIKE ?
        ORDER BY id DESC
        LIMIT 20
    """, (search_term, search_term, search_term))

    frames = cursor.fetchall()

    if frames:
        for record in frames:
            print("\nFrame ID:", record[0])
            print("Frame Number:", record[1])
            print("Time:", record[2])
            print("Caption:", record[3])
            print("Detected Objects:", record[4])
            print("Location:", record[5])
            print("Altitude:", record[6])
            print("Image Path:", record[7])
    else:
        print("No matching video frames found.")

    connection.close()


    print("\n========== SEARCH COMPLETED ==========")


if __name__ == "__main__":
    keyword = input("Enter a search keyword (e.g. person, laptop, Main Gate): ").strip()

    if keyword:
        search_all_records(keyword)
    else:
        print("Please enter a keyword.")
