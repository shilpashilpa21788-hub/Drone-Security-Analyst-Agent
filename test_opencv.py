
import cv2

print("OpenCV is working")

camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

print("Camera status:", camera.isOpened())

if camera.isOpened():
    while True:
        ret, frame = camera.read()

        if not ret:
            print("Frame not received")
            break

        cv2.imshow("Webcam Test", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
else:
    print("Webcam is not detected")

camera.release()
cv2.destroyAllWindows()
