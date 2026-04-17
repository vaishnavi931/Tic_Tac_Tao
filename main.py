def convertFromFormat1(jsonObject):
    return {
        "deviceID": jsonObject["deviceID"],
        "temperature": jsonObject["temp"],
        "status": jsonObject["operationStatus"],
        "timestamp": jsonObject["timestamp"]
    }

