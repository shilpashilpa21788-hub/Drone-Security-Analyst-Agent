from datetime import datetime
import platform

if platform.system() == "Windows":
    import winsound


def generate_alert(object_name):

    print("===== DRONE SECURITY ALERT =====")
    print("Object Detected:", object_name)
    print("Time:", datetime.now().strftime("%H:%M:%S"))
    print("Status: DETECTED")

    # Play warning sound
    if platform.system() == "Windows":
        winsound.Beep(1000, 700)

    return True


if __name__ == "__main__":
    generate_alert("Person")
