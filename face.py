import cv2
import csv
from datetime import datetime

def recognize_face(face_roi):
    return "John_Doe"
def mark_attendance(name):
    """Marks attendance in a CSV file."""
    now = datetime.now()
    date_string = now.strftime("%Y-%m-%d")
    timestamp_string = now.strftime("%H:%M:%S")
    
    filename = f"attendance_{date_string}.csv"
    
    with open(filename, 'a', newline='') as csvfile:
        fieldnames = ['Name', 'Date', 'Time']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        # Check if file is empty to write header
        is_empty = csvfile.tell() == 0
        if is_empty:
            writer.writeheader()
            
        # Write attendance data
        writer.writerow({'Name': name, 'Date': date_string, 'Time': timestamp_string})
        print(f"Attendance marked for {name}.")

# Load face cascade and video capture
face_cap = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
video_cap = cv2.VideoCapture(0)

# To prevent marking attendance multiple times in a short period
marked_today = set()

while True:
    ret, video_data = video_cap.read()
    if not ret:
        break
        
    col = cv2.cvtColor(video_data, cv2.COLOR_BGR2GRAY) 
    
    faces = face_cap.detectMultiScale(col, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

    for (x, y, w, h) in faces:
        cv2.rectangle(video_data, (x, y), (x + w, y + h), (0, 255, 0), 2)
        
        # In a real project, you would crop the face and run recognition
        face_roi = video_data[y:y+h, x:x+w]
        
        recognized_name = recognize_face(face_roi)  # Placeholder
        
        # Mark attendance only if the person hasn't been marked yet today
        if recognized_name not in marked_today:
            mark_attendance(recognized_name)
            marked_today.add(recognized_name)
            
    cv2.imshow("Video live", video_data)
    
    if cv2.waitKey(10) == ord('a'):
        break

video_cap.release()
cv2.destroyAllWindows()

