
import sqlite3

DB_NAME = "drone_events.db"


def get_recent_context(limit=10):
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT frame_number, timestamp, caption,
               detected_objects, location, altitude
        FROM video_frames
        ORDER BY frame_number DESC
        LIMIT ?
    """, (limit,))

    frames = cursor.fetchall()
    connection.close()

    if not frames:
        return "No video observations available yet."

    frames.reverse()

    captions = []
    all_objects = set()

    for frame in frames:
        frame_number, timestamp, caption, objects, location, altitude = frame

        captions.append(
            f"Frame {frame_number}: {caption}"
        )

        if objects:
            for obj in objects.split(","):
                all_objects.add(obj.strip())

    summary = "RECENT VIDEO CONTEXT\n"
    summary += "--------------------\n"

    summary += "\n".join(captions)

    summary += "\n\nObjects observed: "
    summary += ", ".join(sorted(all_objects))

    summary += f"\nFrames analyzed: {len(frames)}"

    summary += f"\nLocation: {frames[-1][4]}"
    summary += f"\nDrone altitude: {frames[-1][5]} meters"

    return summary


if __name__ == "__main__":
    print(get_recent_context())
