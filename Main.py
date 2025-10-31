import asyncio
import os
import platform
import sys

from PyQt5.QtCore import QCoreApplication, Qt, QTimer
from PyQt5.QtWidgets import (
    QApplication, QMainWindow,
    QVBoxLayout, QHBoxLayout,
    QGridLayout, QWidget,
    QScrollArea, QScroller,
    QPushButton, QLabel, QScrollerProperties
)

import Config

from SmartDevices import deviceController
from Time import updateTime


def initializeWindow(win, timer):
    win.setWindowTitle("Kasa Remote")

    screen = QApplication.primaryScreen()
    rect = screen.availableGeometry()
    # win.setGeometry(rect.x(), rect.y(), rect.width()//2, rect.height()//2)
    win.setGeometry(rect.x(), rect.y(), 1024, 600)  # Size of raspberry pi screen

    mainWidget = QWidget()
    mainWidget.setLayout(QVBoxLayout())

    topWidget = QWidget()
    topWidget.setLayout(QHBoxLayout())
    topWidget.setObjectName("topWidget")

    btmWidget = QWidget()
    btmWidget.setLayout(QHBoxLayout())
    btmWidget.setObjectName("btmWidget")

    leftWidget = QWidget()
    leftWidget.setLayout(QVBoxLayout())
    leftWidget.setObjectName("leftWidget")

    rightWidget = QWidget()
    # rightWidget.setLayout(QGridLayout())
    rightWidget.setLayout(QVBoxLayout())
    rightWidget.setObjectName("rightWidget")

    scrollArea = QScrollArea()
    scrollArea.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
    scrollArea.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
    scrollArea.setWidgetResizable(True)
    scrollArea.setObjectName("rightScrollArea")
    scrollArea.setWidget(rightWidget)

    scroll = QScroller.scroller(scrollArea)
    scroll.grabGesture(scrollArea, QScroller.LeftMouseButtonGesture)

    scrollProp = scroll.scrollerProperties()
    scrollProp.setScrollMetric(QScrollerProperties.VerticalOvershootPolicy,
                               QScrollerProperties.OvershootAlwaysOff)

    scroll.setScrollerProperties(scrollProp)

    label = QLabel()
    updateTime(label)
    label.setStyleSheet("color: rgb(0,0,0); font-size: 32px; font-weight: 500;"
                        "font-family: Arial, Helvetica, sans-serif;")
    topWidget.layout().addWidget(label)

    timer.timeout.connect(lambda: updateTime(label))

    obutton = QPushButton()
    obutton.setText("O")
    obutton.setStyleSheet("max-width: 40px; max-height: 40px; background-color: rgb(255,255,255); color: rgb(255,0,0);"
                          "font-weight: 800;")
    obutton.clicked.connect(Config.updateTimeFormat)
    topWidget.layout().addWidget(obutton)

    xbutton = QPushButton()
    xbutton.setText("X")
    xbutton.setStyleSheet("max-width: 40px; max-height: 40px; background-color: rgb(255,255,255); color: rgb(255,0,0);"
                          "font-weight: 800;")
    xbutton.clicked.connect(QCoreApplication.instance().quit)
    topWidget.layout().addWidget(xbutton)

    scrollArea2 = QScrollArea()
    scrollArea2.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
    scrollArea2.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
    scrollArea2.setWidgetResizable(True)
    scrollArea2.setObjectName("leftScrollArea")
    scrollArea2.setWidget(leftWidget)

    scroll2 = QScroller.scroller(scrollArea2)
    scroll2.grabGesture(scrollArea2, QScroller.LeftMouseButtonGesture)

    scrollProp2 = scroll2.scrollerProperties()
    scrollProp2.setScrollMetric(QScrollerProperties.VerticalOvershootPolicy,
                                QScrollerProperties.OvershootAlwaysOff)
    scrollProp2.setScrollMetric(QScrollerProperties.HorizontalOvershootPolicy,
                                QScrollerProperties.OvershootAlwaysOff)

    scroll2.setScrollerProperties(scrollProp2)

    for i in range(3):
        buttonIcon = QPushButton()
        buttonIcon.setLayout(QVBoxLayout())
        la = QLabel()
        path = os.path.dirname(os.path.abspath(__file__))
        pic = os.path.join(path, "assets", "smart-home.png")
        if i == 0:
            la.setStyleSheet("border-image: url(./assets/smart-home.png) 0 0 0 0 stretch stretch;")
        elif i == 1:
            la.setStyleSheet("border-image: url(./assets/cctv-camera.png) 0 0 0 0 stretch stretch;")
        elif i == 2:
            la.setStyleSheet("border-image: url(./assets/robotic.png) 0 0 0 0 stretch stretch;")
        buttonIcon.setStyleSheet("QPushButton { background-color: rgb(211,211,211); border-radius: 20px; }"
                                 "QPushButton:hover { background-color: rgb(0,0,0); }")
        buttonIcon.layout().setContentsMargins(5, 5, 5, 5)
        buttonIcon.setSizePolicy(buttonIcon.sizePolicy().horizontalPolicy(), buttonIcon.sizePolicy().verticalPolicy() | 1)
        buttonIcon.clicked.connect(lambda: print("Button Clicked!"))
        buttonIcon.layout().addWidget(la)
        leftWidget.layout().addWidget(buttonIcon, 1)

    btmWidget.layout().addWidget(scrollArea2, 1)
    btmWidget.layout().addWidget(scrollArea, 5)

    mainWidget.layout().addWidget(topWidget)
    mainWidget.layout().addWidget(btmWidget)

    win.setCentralWidget(mainWidget)

    topWidget.setStyleSheet("#topWidget { background-color: rgb(64,224,208); }")
    btmWidget.setStyleSheet("#btmWidget { background-color: rgb(255,255,255); }")
    leftWidget.setStyleSheet("#leftWidget { background-color: rgb(50,205,50); border-radius: 20px; }")
    rightWidget.setStyleSheet("#rightWidget { background-color: rgb(144,238,144); border-radius: 30px; }")
    scrollArea.setStyleSheet("border: none;")
    scrollArea2.setStyleSheet("border: none;")
    rightWidget.layout().setContentsMargins(30, 30, 30, 30)
    rightWidget.layout().setSpacing(30)
    leftWidget.layout().setSpacing(70)
    btmWidget.layout().setSpacing(30)
    mainWidget.layout().setContentsMargins(0, 0, 0, 0)
    mainWidget.layout().setSpacing(0)


def main():
    app = QApplication(sys.argv)
    win = QMainWindow()

    Config.createConfig()

    timer = QTimer()
    timer.setInterval(100)

    initializeWindow(win, timer)

    timer.start()

    if platform.system() == 'Windows':
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    asyncio.run(deviceController(win))

    win.show()
    # win.showFullScreen()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
