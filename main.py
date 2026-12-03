

from video_analysis import start_video_monitoring
from telemetry import get_drone_telemetry

def main():
    print("====================================")
    print("     DRONE SECURITY ANALYST AGENT")
    print("====================================")

    telemetry = get_drone_telemetry()

    print("System Status: Starting")
    print("Drone Status:", telemetry["status"])
    print("Video Monitoring: Starting")
    print("Telemetry Monitoring: Active")

    print("------------------------------------")
    print("Drone Location:", telemetry["location"])
    print("Drone Altitude:", telemetry["altitude"], "meters")
    print("------------------------------------")

    print("Starting Video Monitoring...")

    start_video_monitoring()


if __name__ == "__main__":
    main()
