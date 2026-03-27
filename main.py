from datetime import datetime

def convert_iso_to_millis(iso_string):
    dt = datetime.fromisoformat(iso_string.replace("Z", "+00:00"))
    return int(dt.timestamp() * 1000)


def convertFromFormat1(jsonObject):
    return {
        "deviceId": jsonObject["deviceId"],
        "timestamp": convert_iso_to_millis(jsonObject["timestamp"]),
        "temperature": jsonObject["temperature"],
        "humidity": jsonObject["humidity"]
    }


def convertFromFormat2(jsonObject):
    return {
        "deviceId": jsonObject["id"],
        "timestamp": jsonObject["time"],  # already in milliseconds
        "temperature": jsonObject["metrics"]["temp"],
        "humidity": jsonObject["metrics"]["humidity"]
    }
