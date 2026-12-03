import sqlite3

connection = sqlite3.connect("drone_events.db")
cursor = connection.cursor()

cursor.execute("SELECT * FROM detections")
records = cursor.fetchall()

print("\n===== SAVED DRONE DETECTIONS =====")

if records:
    for record in records:
        print(record)
else:
    print("No detections found in database.")

connection.close()
