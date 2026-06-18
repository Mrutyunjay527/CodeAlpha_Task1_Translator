import cv2
from ultralytics import YOLO


model = YOLO("yolov8n.pt")

# Video Path
VIDEO_PATH = "sample_video.mp4"  

#  Open the Video File 
cap = cv2.VideoCapture(VIDEO_PATH)

if not cap.isOpened():
    print("Error: Could not open video file. Check the path!")
    exit()

print("Video opened successfully! Press 'q' to quit.")

#  Process Video Frame by Frame
while True:
    success, frame = cap.read()

  
    if not success:
        print("Video ended.")
        break
    
    results = model.track(frame, persist=True)

    #  Draw the Results on the Frame 
    annotated_frame = results[0].plot()

    #  Display the Frame 
    cv2.imshow("Object Detection & Tracking", annotated_frame)

    #  Quit 
    if cv2.waitKey(1) & 0xFF == ord("q"):
        print("Quitting...")
        break

#  Cleanup 
cap.release()              
cv2.destroyAllWindows()    