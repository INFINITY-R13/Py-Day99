# Py-Day99: Space Missions Analysis
Analyse and Visualise the Space Race (1957 onwards)

## Overview
This project analyzes and visualizes space mission data from 1957 to present day, exploring trends in the space race including mission frequency, success rates, costs, and country/organization participation.

## Features
- **Missions Over Time**: Track the number of space missions per year
- **Organization Analysis**: Compare missions by country/organization
- **Success Rate Analysis**: Visualize mission status distribution
- **Decade Trends**: Group and analyze missions by decade
- **Cost Analysis**: Examine mission costs over time (if data available)

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Get the data:
   - Download space mission data (CSV format) and save as `space_missions.csv`
   - Or run `python download_data.py` to create sample data
   - Recommended sources:
     - Kaggle Space Missions Dataset
     - NASA Open Data Portal
     - Space Launch Report

3. Run the analysis:
```bash
python space_missions_analysis.py
```

## Expected Data Format
The CSV file should contain columns like:
- `Date`: Mission launch date
- `Company Name` or `Organisation`: Organization/country
- `Status Mission` or `Mission Status`: Success/Failure status
- `Rocket`: Rocket name (optional)
- `Price` or `Cost`: Mission cost in millions (optional)

## Output
The script generates several visualizations:
- `missions_over_time.png`: Line chart of missions per year
- `missions_by_organization.png`: Bar chart of top organizations
- `mission_status.png`: Pie chart of success/failure rates
- `missions_by_decade.png`: Bar chart by decade
- `mission_costs.png`: Scatter plot of costs over time

## Requirements
- Python 3.8+
- pandas
- matplotlib
- seaborn
- numpy
