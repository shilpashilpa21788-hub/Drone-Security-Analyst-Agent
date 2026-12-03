
import sqlite3

DB_NAME = "drone_events.db"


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
        LIMIT 20
    """, (search_term, search_term, search_term))

    results = cursor.fetchall()
    connection.close()

    return results


if __name__ == "__main__":
    keyword = input("Enter object or location to search: ")

    results = search_events(keyword)

    if results:
        print("\nMATCHING DRONE EVENTS:")
        for event in results:
            print("\n", event)
    else:
        print("No matching events found.")
