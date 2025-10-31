import asyncio

import kasa
from kasa import Discover, SmartPlug, SmartDeviceException

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QPushButton, QScrollArea, QWidget
)


async def findDevices():
    return await Discover.discover()


def filterSmartPlugs(devices):
    for ip, device in devices.copy().items():
        if device.device_type != kasa.DeviceType.Plug:
            devices.pop(ip)


async def makeSmartPlug(ip):
    plug = SmartPlug(ip)

    try:
        await plug.update()
    except SmartDeviceException as e:
        print(e)
        return await makeSmartPlug(ip)
    else:
        return plug


async def changeState(ip):
    plug = await makeSmartPlug(ip)

    if plug.is_off:
        await plug.turn_on()
    else:
        await plug.turn_off()

    await plug.update()
    print(plug)


async def deviceController(win):
    devices = await findDevices()

    # Filter for Smart Plugs
    filterSmartPlugs(devices)

    x, y = 0, 0
    for ip, device in devices.items():
        print(device)
        button = QPushButton()
        button.setText(device.alias + '\n' + device.model)
        button.setStyleSheet("padding: 0 30px; background-color: rgb(211,211,211); border-radius: 30px;"
                             "text-align: center; font-weight: 500; font-family: Arial, Helvetica, sans-serif;")
        button.clicked.connect(lambda state, arg=ip: asyncio.run(changeState(arg)))
        button.setSizePolicy(button.sizePolicy().horizontalPolicy(), button.sizePolicy().verticalPolicy() | 1)
        win.centralWidget().findChild(QWidget, "btmWidget").findChild(QScrollArea, "rightScrollArea") \
            .widget().layout().addWidget(button, 1)
        # .widget().layout().addWidget(button, y, x, 1, Qt.AlignTop)
        x += 1
        if x >= 1:
            x = 0
            y += 1

    # widg = win.centralWidget().findChild(QWidget, "btmWidget").findChild(QScrollArea, "rightScrollArea") \
    #     .widget()

    # widg.setMaximumHeight(widg.sizeHint().height())
