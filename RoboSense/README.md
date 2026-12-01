# RoboSense – Smart Sensor Monitoring Dashboard

RoboSense is a beginner-friendly Python project that simulates sensor readings and displays them in a live web dashboard. It is designed as a portfolio project for Robotics & Automation, embedded systems and IoT learning.

## Features

- Simulated temperature, humidity and ultrasonic distance readings
- Automatic dashboard refresh every 5 seconds
- Manual extra sensor-reading button
- Normal, warning and obstacle status messages
- Live Plotly graphs for all three sensors
- Recent sensor history (last 50 readings in the dashboard)
- CSV logging that keeps readings between app restarts
- Download button for the CSV log

## Project structure

```text
RoboSense/
├── main.py
├── sensor.py
├── requirements.txt
├── README.md
├── .gitignore
└── sensor_data.csv       # Created automatically when the app runs
```

## Requirements

- Python 3.10 or newer
- Internet connection for the initial package installation

## Run locally (Windows)

1. Extract the ZIP file.
2. Open the extracted `RoboSense` folder in VS Code.
3. Open the VS Code terminal.
4. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

5. Activate it:

   ```bash
   venv\Scripts\activate
   ```

6. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

7. Start the dashboard:

   ```bash
   streamlit run main.py
   ```

Streamlit will print a local URL, usually `http://localhost:8501`. Open it in your browser.

## Sensor simulation

At present, readings are generated randomly in `sensor.py`. This lets you test the dashboard without physical hardware. The project is structured so the sensor-reading functions can later be replaced with actual hardware or Arduino serial readings.

## CSV data

The app creates `sensor_data.csv` in the project folder. Each refresh appends one row containing the timestamp, temperature, humidity and distance. Use the dashboard's download button to download the log.

## Alert thresholds

The demo currently uses these simple thresholds:

- Temperature warning: 35 °C or above
- Humidity warning: 80% or above
- Nearby obstacle: distance 20 cm or below

These are demonstration thresholds, not certified safety limits.

## GitHub publishing

1. Create a new GitHub repository named `RoboSense`.
2. Extract this ZIP file.
3. Upload the files inside the `RoboSense` folder (not the ZIP itself).
4. Add a short repository description, for example:

   `Python-based smart sensor monitoring dashboard with live graphs, alerts and CSV data logging.`

5. Keep `venv/` and generated CSV logs out of GitHub. The `.gitignore` file is configured for this.

## Future improvements

- Connect Arduino Uno or ESP32 sensors through serial communication
- Add selectable refresh intervals
- Add persistent database storage
- Add calibration and configurable alert thresholds
- Deploy the dashboard online

## Technologies

Python · Streamlit · Plotly · CSV
