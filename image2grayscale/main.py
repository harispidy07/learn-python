
import cv2
import os

# webcam
camera = cv2.VideoCapture(0)

# Create folder
os.makedirs("fra", exist_ok=True)
os.makedirs("fra1", exist_ok=True)


frame_count = 0

while frame_count < 30:
    ret, frame = camera.read()

    if not ret:
        print("Could not access camera")
        break

    
    
    # Save 
    filename = f"fra/frame_{frame_count + 1:02d}.jpg"
    cv2.imwrite(filename, frame)    
    cv2.imshow(" Frame", frame)

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
        # Save 
    filename = f"fra1/frame_{frame_count + 1:02d}.jpg"
    cv2.imwrite(filename, gray)
    
        # Display 
    cv2.imshow("Grayscale Frame", gray)
    
    frame_count += 1

    # Press 
    if cv2.waitKey(100) & 0xFF == ord("v"):
      break

camera.release()
cv2.destroyAllWindows()

print(f" {frame_count} grayscale frames captured.")
