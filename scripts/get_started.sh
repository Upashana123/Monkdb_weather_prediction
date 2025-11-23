#!/bin/bash

echo "Running MonkDB Weather Setup..."

# Step 1: Load CSV
python3 -m documentation.load_csv_to_timeseries

# Step 2: Generate Summary
python3 -m documentation.weather_daily_summary

# Step 3: Predict
python3 -m documentation.weather_prediction

echo "All tasks completed!"
