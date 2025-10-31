# Kasa Remote

## Overview

### Introduction

Kasa Remote is a Python-based application designed to control and manage TP-Link Kasa smart devices, such as smart plugs, through a user-friendly graphical interface. The project leverages the PyQt5 library for the GUI and the `kasa` library for device discovery and control. It is optimized for use on Raspberry Pi devices with a 1024x600 screen resolution.

### Results

The application successfully discovers and controls TP-Link Kasa smart plugs on the local network. Users can toggle the state of smart plugs (on/off) and view their current status. The GUI is responsive and visually appealing, with features like scrollable areas and dynamic button creation for each discovered device.

## Usage

### Setup

1. **Environment**: The code was developed and tested on Python 3.9.
2. **Dependencies**: Install the required libraries using the following command:
   ```bash
   pip install -r requirements.txt
   ```
   Required libraries include:
   - `PyQt5`
   - `kasa`

### Running

Follow these steps to run the application:

1. **Clone the Repository**: Clone this repository to your local machine.
2. **Create Configuration File**: The application will automatically create a `config.json` file if it does not exist. This file stores user preferences, such as time format.
3. **Run the Application**: Execute the `Main.py` file to start the application:
   ```bash
   python Main.py
   ```

The application will launch a GUI where you can interact with your smart devices.

## Authors

You can view the list of authors in the [AUTHORS](/AUTHORS) file.

## License

This project is licensed under the [MIT License](LICENSE). Please see the [LICENSE](/LICENSE) file for details.
