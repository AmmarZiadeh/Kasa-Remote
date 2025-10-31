import json
import os


def createConfig():
    try:
        path = os.path.dirname(os.path.abspath(__file__))
        f = open(os.path.join(path, "config.json"), "x")
    except FileExistsError:
        print("Config File Already Exists")
    else:
        f.close()
        writeConfig({"timeFormat": "h:mm:ss ap"})


def readConfig():
    path = os.path.dirname(os.path.abspath(__file__))
    f = open(os.path.join(path, "config.json"), "r")
    data = json.load(f)
    f.close()
    return data


def writeConfig(data):
    path = os.path.dirname(os.path.abspath(__file__))
    f = open(os.path.join(path, "config.json"), "w")
    json.dump(data, f, ensure_ascii=False, indent=4)
    f.close()


def updateConfig(key, value):
    data = readConfig()
    data[key] = value
    writeConfig(data)


def updateTimeFormat():
    data = readConfig()
    if data["timeFormat"] == "h:mm:ss ap":
        data["timeFormat"] = "hh:mm:ss"
    else:
        data["timeFormat"] = "h:mm:ss ap"
    writeConfig(data)
