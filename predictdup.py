import firebase_admin
from firebase_admin import credentials, db
import joblib
import time
from datetime import datetime

cred = credentials.Certificate("firebase.json")

firebase_admin.initialize_app(
    cred,
    {
        "databaseURL":
        "YOUR_DATABASE_URL"
    }
)

boarding_model = joblib.load("boarding_model.pkl")
alighting_model = joblib.load("alighting_model.pkl")

bus_ids = {
    "S7": 0,
    "23": 1
}

stop_ids = {
    "TownHall": 0,
    "RailwayStation": 1
}

route_order = [
    "Ukkadam",
    "TownHall",
    "RailwayStation",
    "RTO",
    "Gandhipuram"
]

camera_stops = [
    "TownHall",
    "RailwayStation"
]

while True:
    try:
        source = db.reference("userRequest/source").get()

        if source not in stop_ids:
            source = "RailwayStation"

        source_index = route_order.index(source)

        now = datetime.now()
        hour = now.hour
        day = now.weekday()

        peak_hour = 1 if ((8 <= hour <= 10) or (17 <= hour <= 20)) else 0

        print("\n==============================")
        print("User Source:", source)

        for bus in bus_ids:
            bus_id = bus_ids[bus]

            occupancy = db.reference(f"buses/{bus}/occupancy").get() or 0
            occupancy = int(occupancy)

            current_occupancy = occupancy

            total_boarding = 0
            total_alighting = 0

            print("\nBus:", bus)
            print("Initial Occupancy:", current_occupancy)

            for stop in camera_stops:
                stop_index = route_order.index(stop)

                if stop_index > source_index:
                    continue

                waiting_crowd = db.reference(
                    f"busStops/{stop}/waitingCrowd"
                ).get() or 0

                waiting_crowd = int(waiting_crowd)

                sample = [[
                    bus_id,
                    stop_ids[stop],
                    current_occupancy,
                    waiting_crowd,
                    hour,
                    day,
                    peak_hour
                ]]

                expected_boarding = int(boarding_model.predict(sample)[0])
                expected_alighting = int(alighting_model.predict(sample)[0])

                current_occupancy = (
                    current_occupancy
                    + expected_boarding
                    - expected_alighting
                )

                if current_occupancy < 0:
                    current_occupancy = 0

                total_boarding += expected_boarding
                total_alighting += expected_alighting

                print("Stop:", stop)
                print("Waiting Crowd:", waiting_crowd)
                print("Expected Boarding:", expected_boarding)
                print("Expected Alighting:", expected_alighting)
                print("Occupancy After Stop:", current_occupancy)

            expected_occupancy = int(current_occupancy)

            if expected_occupancy < 30:
                probability = "HIGH"
            elif expected_occupancy < 60:
                probability = "MEDIUM"
            else:
                probability = "LOW"

            db.reference(f"prediction/{bus}").set({
                "expectedOccupancy": expected_occupancy,
                "boardingProbability": probability
            })

            print("Final Expected Occupancy:", expected_occupancy)
            print("Total Expected Boarding:", total_boarding)
            print("Total Expected Alighting:", total_alighting)
            print("Boarding Probability:", probability)

        print("\nFirebase Updated")
        time.sleep(5)

    except Exception as e:
        print("ERROR:", e)
        time.sleep(5)