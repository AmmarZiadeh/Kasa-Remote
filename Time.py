from PyQt5.QtCore import QDateTime

from Config import readConfig


def updateTime(label):
    time = QDateTime.currentDateTime()
    data = readConfig()
    timeDisplay = time.toString(data["timeFormat"])
    label.setText(timeDisplay)
