
import sqlite3
from datetime import datetime
from langchain_ollama import ChatOllama

DB_NAME = "drone_events.db"
MODEL_NAME = "llama3.2:1b"


def get_database_context():
    """Retrieve recent detections and indexed video frames."""

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT timestamp, object_name, confidence,
               location, altitude, description
        FROM detections
        ORDER BY id DESC
        LIMIT 10
    """)
    detections = cursor.fetchall()

    try:
        cursor.execute("""
            SELECT timestamp, caption, detected_objects,
                   location, altitude
            FROM video_frames
            ORDER BY id DESC
            LIMIT 10
        """)
        frames = cursor.fetchall()
    except sqlite3.OperationalError:
        frames = []

    connection.close()
    return detections, frames


def check_security_rules(detections):
    """Apply the predefined midnight detection rule."""

    midnight_detections = []

    for detection in detections:
        timestamp, object_name = detection[0], detection[1]

        if object_name.lower() == "person":
            try:
                detection_time = datetime.strptime(
                    timestamp, "%Y-%m-%d %H:%M:%S"
                )

                if detection_time.hour < 5:
                    midnight_detections.append(detection)

            except (ValueError, TypeError):
                print("Warning: Could not interpret timestamp:", timestamp)

    print("\n===== RULE-BASED SECURITY CHECK =====")

    if midnight_detections:
        print("HIGH PRIORITY: Person detected during midnight hours.")
        for item in midnight_detections:
            print("Time:", item[0])
            print("Location:", item[3])
            print("Confidence:", f"{item[2]:.2%}")
            print("Action: Review the corresponding recorded frame.")
    else:
        print("No midnight person detections found in recent records.")

    return midnight_detections


def run_ai_analysis(detections, frames, midnight_detections):
    """Use local LangChain-Ollama model for security analysis."""

    print("\n===== LOCAL AI SECURITY ANALYSIS =====")
    print("Connecting to Ollama model:", MODEL_NAME)

    detection_text = "\n".join(
        str(item) for item in detections
    ) or "No detection records available."

    frame_text = "\n".join(
        str(item) for item in frames
    ) or "No indexed video frames available."

    rule_result = (
        "Midnight person detections were found."
        if midnight_detections
        else "No midnight person detections were found."
    )

    prompt = f"""
You are a cautious drone security analyst.

Analyze these simulated monitoring records.

OBJECT DETECTIONS:
{detection_text}

VIDEO FRAME DESCRIPTIONS:
{frame_text}

PYTHON RULE RESULT:
{rule_result}

Provide a concise report with these four sections:
1. Detected objects
2. Recorded location
3. Security rule result
4. Recommended operator action

Use simple sentences. Do not invent information or assume criminal intent.
Treat image captions as potentially inaccurate AI-generated descriptions.
Keep the entire response under 100 words.
"""

    try:
        llm = ChatOllama(
            model=MODEL_NAME,
            temperature=0,
            num_predict=350
        )

        response = llm.invoke(prompt)
        print("\nAI ANALYSIS:")
        print(response.content)

    except Exception as error:
        print("\nAI model could not respond.")
        print("Error:", error)
        print("Rule-based security results are still available.")


def main():
    print("\n======================================")
    print("      DRONE SECURITY ANALYST AGENT")
    print("======================================")

    try:
        detections, frames = get_database_context()

        print("\nRecent detections:", len(detections))
        print("Indexed video frames:", len(frames))

        midnight_detections = check_security_rules(detections)

        run_ai_analysis(
            detections,
            frames,
            midnight_detections
        )

    except sqlite3.Error as error:
        print("Database error:", error)

    print("\n===== ANALYSIS COMPLETED =====")


if __name__ == "__main__":
    main()


