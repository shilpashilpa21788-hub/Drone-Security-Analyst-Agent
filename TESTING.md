
# Testing Documentation - Drone Security Analyst Agent

## 1. Testing Environment

- Operating System: Windows
- Programming Language: Python 3.12
- Object Detection: YOLO11n
- Image Captioning: BLIP
- Database: SQLite
- AI Integration: LangChain with Ollama Llama 3.2 1B
- Video Source: Local webcam
- Telemetry: Simulated
- Hardware: CPU-based processing

## 2. Test Cases

| Test ID | Test Description | Expected Result | Observed Result |
|---|---|---|---|
| TC01 | Start webcam monitoring | Camera opens successfully | Passed |
| TC02 | Detect objects using YOLO | Objects are identified | Passed |
| TC03 | Detect a person | Person detection is recorded | Passed |
| TC04 | Generate audio alert | Beep sound is generated for person detection | Passed |
| TC05 | Store detection events | Events are saved in SQLite | Passed |
| TC06 | Generate image captions | BLIP produces frame descriptions | Passed |
| TC07 | Index video frames | Frames and descriptions are stored | Passed |
| TC08 | Search indexed frames | Matching frame records are retrieved | Passed |
| TC09 | Test midnight rule | Simulated 00:30 timestamp triggers the rule | Passed |
| TC10 | Run LangChain agent | Local Ollama model generates an analysis | Passed |
| TC11 | Perform cross-domain search | Matching detection and video-frame records are retrieved | Passed |
| TC12 | Test agent follow-up Q&A | Agent answers questions using available database context | Passed |

## 3. Observed Test Results

The prototype successfully detected objects through the webcam and stored detection records in the SQLite database.

BLIP generated descriptions for captured frames, and the frame search functionality retrieved indexed records.

The midnight security rule was tested using a simulated timestamp of 00:30 and successfully triggered the high-priority review condition.

The LangChain integration connected to the local Ollama model and generated a security analysis using recent database records.

Cross-domain search successfully retrieved matching records from both detection events and indexed video frames.

The agent follow-up Q&A functionality successfully answered questions using the available detection and frame context.

## 4. Limitations

- Testing used a local webcam rather than a physical drone camera.
- Drone telemetry values were simulated.
- AI-generated image captions and answers may not always be accurate.
- The midnight test used a simulated timestamp rather than an actual midnight recording.
- Results depend on camera conditions and model performance.
- The prototype does not establish whether a detected person has suspicious intent.

## 5. Conclusion

The tests demonstrate that the main prototype components work together: video monitoring, object detection, audio alerts, database storage, frame indexing, search, security rule checking, local AI-assisted analysis, and agent follow-up Q&A.
