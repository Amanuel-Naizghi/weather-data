# Weather Data Average Temperature Script

This script reads weather data from a CSV file and calculates the average maximum temperature.

## Overview
The program loads data from `./data/weatherData.csv`, processes each row, extracts the maximum temperature from column index 9, and computes the average value.

## Functions

### `readFile()`
- Checks whether `weatherData.csv` exists.
- Reads the file line by line.
- Splits each line by commas and stores the result in a list.
- Returns the full dataset as a list of rows.

### `averageTemp(data)`
- Accepts the dataset returned by `readFile()`.
- Skips the header row.
- Converts temperature values to floats.
- Calculates and returns the average maximum temperature.
