import cv2
import time
from ultralytics import YOLO
import firebase_admin
from firebase_admin import credentials, db


# Firebase

cred = credentials.Certificate("firebase.json")

firebase_admin.initialize_app(
    cred,
    {
        "databaseURL":
        "YOUR-DATABASE-URL"
    }
)


STOP = "TownHall"

ref = db.reference(
    f"busStops/{STOP}"
)


# YOLO model

model = YOLO("yolov8n.pt")


cap = cv2.VideoCapture(0)


WINDOW_TIME = 10   # calculate max for every 10 seconds
FRAME_INTERVAL = 2 # run YOLO once every 2 seconds inside window

window_start = time.time()
last_yolo_time = 0

window_max_people = 0
latest_count = 0


while True:

    ret, frame = cap.read()

    if not ret:
        break

    current_time = time.time()


    # Run YOLO only every 2 seconds

    if current_time - last_yolo_time >= FRAME_INTERVAL:

        last_yolo_time = current_time

        results = model(frame)

        person_count = 0

        for r in results:
            for box in r.boxes:
                if int(box.cls[0]) == 0:
                    person_count += 1

        latest_count = person_count

        if person_count > window_max_people:
            window_max_people = person_count

        print(
            "Current:",
            person_count,
            "Window Max:",
            window_max_people
        )


    # Every 10 seconds update Firebase and reset max

    if current_time - window_start >= WINDOW_TIME:

        if window_max_people < 5:
            level = "LOW"

        elif window_max_people < 15:
            level = "MEDIUM"

        else:
            level = "HIGH"

        ref.update({
            "waitingCrowd": window_max_people,
            "crowdLevel": level
        })

        print(
            "Firebase Updated:",
            window_max_people,
            level
        )

        # reset for next 10-second window

        window_max_people = 0
        window_start = current_time


    cv2.putText(
        frame,
        f"{STOP} Current: {latest_count}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.putText(
        frame,
        f"10s Max: {window_max_people}",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 255),
        2
    )


    cv2.imshow("Crowd Detection", frame)


    if cv2.waitKey(1) == ord("q"):
        break


cap.release()
cv2.destroyAllWindows()