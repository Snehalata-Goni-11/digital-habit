import sys

def screen_time_status(screen_time):
    if screen_time <= 6:
        return "Healthy"
    elif screen_time <= 9:
        return "Warning"
    else:
        return "Harmful"

def sleep_status(sleep_hours):
    if sleep_hours >= 7:
        return "Healthy"
    elif sleep_hours >= 5:
        return "Warning"
    else:
        return "Harmful"

def breaks_status(breaks):
    if breaks >= 5:
        return "Healthy"
    elif breaks >= 2:
        return "Warning"
    else:
        return "Harmful"

def classify_habit(screen_time, sleep_hours, breaks):
    results = [
        screen_time_status(screen_time),
        sleep_status(sleep_hours),
        breaks_status(breaks)
    ]

    if results.count("Harmful") >= 2:
        return "Harmful"
    elif results.count("Warning") >= 2:
        return "Warning"
    else:
        return "Healthy"

if __name__ == "__main__":
    if len(sys.argv) == 4:
        screen_time = float(sys.argv[1])
        sleep_hours = float(sys.argv[2])
        breaks = int(sys.argv[3])
    else:
        screen_time = float(input("Enter screen time: "))
        sleep_hours = float(input("Enter sleep hours: "))
        breaks = int(input("Enter breaks: "))

    print("Digital Habit Classification:",
          classify_habit(screen_time, sleep_hours, breaks))
