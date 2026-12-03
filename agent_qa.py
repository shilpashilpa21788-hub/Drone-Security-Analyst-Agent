
import sqlite3
from langchain_ollama import ChatOllama

DB_NAME = "drone_events.db"
MODEL_NAME = "llama3.2:1b"


def get_database_context():
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT timestamp, object_name, confidence, location, altitude
        FROM detections
        ORDER BY id DESC
        LIMIT 20
    """)
    detections = cursor.fetchall()

    cursor.execute("""
        SELECT timestamp, caption, detected_objects, location
        FROM video_frames
        ORDER BY id DESC
        LIMIT 10
    """)
    frames = cursor.fetchall()

    connection.close()

    return detections, frames


def answer_question(question):
    detections, frames = get_database_context()

    context = f"""
    DETECTION RECORDS:
    {detections}

    VIDEO FRAME RECORDS:
    {frames}
    """

    prompt = f"""
    You are a drone security analyst assistant.

    Answer the user's question using ONLY the database information below.

    Rules:
    - Do not invent detections, times, or locations.
    - If information is unavailable, say so.
    - A detected person does not automatically mean suspicious activity.
    - Keep the answer short and clear.

    DATABASE INFORMATION:
    {context}

    USER QUESTION:
    {question}

    ANSWER:
    """

    model = ChatOllama(
        model=MODEL_NAME,
        temperature=0,
        num_predict=200
    )

    response = model.invoke(prompt)
    return response.content


def main():
    print("\n======================================")
    print("       DRONE SECURITY AI Q&A")
    print("======================================")
    print("Ask questions about recorded drone data.")
    print("Type 'exit' to stop.\n")

    while True:
        question = input("Your question: ").strip()

        if question.lower() == "exit":
            print("AI Q&A session ended.")
            break

        if not question:
            print("Please enter a question.")
            continue

        try:
            answer = answer_question(question)
            print("\nAI ANSWER:")
            print(answer)
            print("\n--------------------------------------")
        except Exception as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
