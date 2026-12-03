
import sqlite3

DB_NAME = "drone_events.db"


def search_frames(keyword):
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    search_term = f"%{keyword}%"

    cursor.execute("""
        SELECT frame_number, timestamp, caption,
               detected_objects, location, altitude, image_path
        FROM video_frames
        WHERE caption LIKE ?
           OR detected_objects LIKE ?
           OR location LIKE ?
           OR timestamp LIKE ?
        ORDER BY frame_number DESC
    """, (
        search_term,
        search_term,
        search_term,
        search_term
    ))

    results = cursor.fetchall()
    connection.close()

    return results


if __name__ == "__main__":
    keyword = input("Enter object, caption word, or location to search: ")

    results = search_frames(keyword)

    if results:
        print("\nMATCHING VIDEO FRAMES:")

        for frame in results:
            print("\nFrame Number:", frame[0])
            print("Timestamp:", frame[1])
            print("Caption:", frame[2])
            print("Detected Objects:", frame[3])
            print("Location:", frame[4])
            print("Altitude:", frame[5], "meters")
            print("Image Path:", frame[6])
    else:
        print("No matching frames found.")
