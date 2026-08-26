import cv2
import os


folders = [
    "dataset/original",
    "dataset/vertical_flip",
    "dataset/horizontal_flip",
    "dataset/rotate_180"
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)

existing_files = os.listdir("dataset/original")

count = len(existing_files)


cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot open camera")
    exit()


print("Camera started!")
print("Press S = Save images")
print("Press Q = Quit")


while True:

    ret, frame = cap.read()

    if not ret:
        print("Cannot read camera")
        break



    cv2.imshow("Dataset Collector", frame)

    key = cv2.waitKey(1) & 0xFF


    if key == ord("s"):

        count += 1

    
        original = frame.copy()

        
        vertical = cv2.flip(
            frame,
            0
        )

        horizontal = cv2.flip(
            frame,
            1
        )


        rotate_180 = cv2.rotate(
            frame,
            cv2.ROTATE_180
        )

        cv2.imwrite(
            f"dataset/original/image_{count}.jpg",
            original
        )

        cv2.imwrite(
            f"dataset/vertical_flip/image_{count}.jpg",
            vertical
        )

        cv2.imwrite(
            f"dataset/horizontal_flip/image_{count}.jpg",
            horizontal
        )

        cv2.imwrite(
            f"dataset/rotate_180/image_{count}.jpg",
            rotate_180
        )

        print(
            f"Saved image set {count}"
        )

    elif key == ord("q"):
        break


cap.release()

cv2.destroyAllWindows()

print("Dataset collection completed!")