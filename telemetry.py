
from datetime import datetime

def get_drone_telemetry():
    drone_data = {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "location": "Main Gate",
        "altitude": 25,
        "status": "Flying"
    }

    return drone_data


if __name__ == "__main__":
    data = get_drone_telemetry()

    print("DRONE TELEMETRY INFORMATION")
    print("---------------------------")
    print("Time:", data["time"])
    print("Location:", data["location"])
    print("Altitude:", data["altitude"], "meters")
    print("Status:", data["status"])

