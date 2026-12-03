
# Drone Security Analyst Agent

## 1. Project Overview

The Drone Security Analyst Agent is a prototype that combines simulated drone telemetry, webcam video monitoring, object detection, AI-based image captioning, and security analysis.

It detects objects from camera frames, stores detection events in an SQLite database, indexes video frame descriptions, and generates security summaries using a locally running language model.

## 2. Technologies Used

- Python 3.12
- YOLO11n - Object detection
- BLIP - Image caption generation
- OpenCV - Camera and video processing
- SQLite - Event and frame storage
- LangChain - AI application integration
- Ollama (Llama 3.2 1B) - Local language model
- PowerShell and VS Code

## 3. Main Features

1. **Object Detection:** Detects objects such as people, laptops, TVs, bottles, and birds using YOLO.
2. **Video Monitoring:** Captures webcam frames using OpenCV.
3. **Audio Alerts:** Generates a beep alert when a person is detected.
4. **Simulated Telemetry:** Associates detections with simulated location and altitude.
5. **Image Captioning:** Uses BLIP to generate descriptions of captured frames.
6. **Database Storage:** Stores object detections and video frame information in SQLite.
7. **Frame Search:** Searches indexed frames using captions and detected objects.
8. **Cross-Domain Search:** Searches both detection events and indexed video frames.
9. **Security Rules:** Checks for person detections during midnight hours (00:00-04:59).
10. **AI Security Analysis:** Uses LangChain and Ollama to generate a security summary.
11. **Agent Follow-up Q&A:** Answers questions using available detection and frame context.

## 4. System Architecture

Camera -> OpenCV -> YOLO Object Detection -> SQLite Database

Camera Frames -> BLIP Captioning -> Frame Indexing -> SQLite Database

Simulated Telemetry -> Detection Context

SQLite Records -> Search and Context Management -> Security Rules and LangChain Agent -> Ollama -> Security Analysis

SQLite Records and Frame Context -> Agent Follow-up Q&A -> Ollama -> Answers

See ARCHITECTURE.md for the detailed architecture diagram.

## 5. Project Files

- `main.py` - Main application entry point.
- `check_database.py` - Database verification script.
- `yolo11n.pt` - YOLO model weights used for object detection.
- `telemetry.py` - Simulated drone telemetry.
- `video_analysis.py` - Webcam monitoring and object detection.
- `alerts.py` - Audio alert generation.
- `database.py` - Database initialization and storage.
- `vlm_caption.py` - BLIP image captioning.
- `search_events.py` - Detection event search.
- `search_frames.py` - Indexed frame search.
- `cross_domain_search.py` - Search across detection and video-frame records.
- `context_manager.py` - Recent frame context retrieval.
- `security_rules.py` - Security rule checks.
- `security_agent.py` - LangChain and Ollama security analysis.
- `agent_qa.py` - Agent follow-up question answering.
- `requirements.txt` - Python dependencies.
- `ARCHITECTURE.md` - System architecture documentation.
- `TESTING.md` - Testing documentation.
- `test_opencv.py` - Tests OpenCV camera access.
- `test_vlm_camera.py` - Tests vision-language model camera functionality.
- `Drone_Security_Analyst_Agent_Report.pdf` - Project report.


## 6. How to Run

### Install dependencies

Create and activate a Python virtual environment, then run:

`pip install -r requirements.txt`

Install Ollama separately and make sure the `llama3.2:1b` model is available locally.

### Start the application

`python main.py`

### Start video monitoring separately

`python video_analysis.py`

### Run security analysis

`python security_agent.py`

### Run security rules

`python security_rules.py`

### Search indexed video frames

`python search_frames.py`

### Run cross-domain search

`python cross_domain_search.py`

### Start agent follow-up Q&A

`python agent_qa.py`


## 7. Testing and Results

The prototype was tested using a local webcam and simulated telemetry.

- YOLO successfully detected objects.
- Audio alerts were triggered for person detections.
- Detection events were stored in SQLite.
- BLIP generated image descriptions.
- Video frames were indexed and retrieved through search.
- Cross-domain search retrieved detection and video-frame records.
- The midnight detection rule passed a simulated test using a 00:30 timestamp.
- LangChain connected to the local Ollama model.
- The AI agent generated a security summary.
- Agent follow-up Q&A answered questions using available database context.

See `TESTING.md` for test cases and results.

## 8. Assumptions and Limitations

- Drone telemetry is simulated and does not represent a physical drone connection.
- A local webcam is used as the video source.
- Object detection accuracy depends on lighting, camera quality, and model confidence.
- BLIP captions and language-model answers may contain errors.
- Midnight detections are flagged for human review and do not establish suspicious intent.
- The language model runs locally through Ollama.
- This is a prototype and requires further testing before real-world deployment.

## 9. Future Improvements

- Integrate live drone telemetry.
- Improve detection accuracy and event filtering.
- Add configurable safety and security rules.
- Develop a searchable monitoring dashboard.
- Improve operator feedback and context management.
- Test with larger datasets and recorded drone footage.

## 10. Conclusion

The project demonstrates an integrated prototype for drone video monitoring, object detection, event storage, frame indexing, rule-based security checks, cross-domain search, and local AI-assisted analysis.
