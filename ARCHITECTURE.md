
# Drone Security Analyst Agent - Architecture

## System Architecture

```mermaid
flowchart TD
    A[Simulated Drone Telemetry] --> C[Monitoring System]
    B[Webcam Video Feed] --> D[OpenCV Video Capture]

    D --> E[YOLO Object Detection]
    D --> F[BLIP Image Captioning]

    E --> G[Security Alert Rules]
    G --> H[Sound Alert]

    E --> I[SQLite Database]
    A --> I
    F --> J[Video Frame Indexing]
    J --> I

    I --> K[Cross-Domain Search]
    I --> L[Context Manager]
    I --> M[Security Rules]

    L --> N[LangChain AI Agent]
    M --> N
    N --> O[Ollama LLM]

    I --> P[Agent Follow-up Q&A]
    P --> O

    O --> Q[Security Analysis and Answers]
```

## Component Description

1. **Telemetry:** Generates simulated drone location, altitude and status.
2. **OpenCV:** Captures video from the webcam.
3. **YOLO:** Detects objects in video frames.
4. **BLIP:** Generates natural-language descriptions of video frames.
5. **Alert System:** Generates sound alerts for configured detections.
6. **SQLite:** Stores detection and video-frame information.
7. **Cross-Domain Search:** Searches detection records and indexed video frames.
8. **Context Manager:** Retrieves recent database information.
9. **Security Rules:** Checks predefined security conditions, including midnight person detections.
10. **LangChain and Ollama:** Generate AI-assisted security analysis and answer follow-up questions.

## Data Flow

The system captures webcam video and processes it using YOLO and BLIP. Detection details, simulated telemetry and frame descriptions are stored in SQLite. Search and context-management components retrieve the stored information. Security rules and the local language model provide security analysis and answers to operator questions.

## Design Assumption

This is a prototype using simulated drone telemetry and a local webcam. It does not connect to or control a physical drone.
