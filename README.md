# GitHub Profile Analyzer & Comparator
A Python CLI application that analyzes and compares public GitHub profiles using the GitHub REST API.

## Features
- Analyze a single GitHub profile
  - Total stars and forks
  - Programming language distribution
- Compare two GitHub profiles
  - Side-by-side comparison of stars and forks
- Visualize insights using bar charts

## Tech Stack
- Python
- GitHub REST API
- requests
- pandas
- matplotlib

## How It Works
1. Fetches repository data using GitHub REST API
2. Aggregates repository metrics (stars, forks, languages)
3. Converts raw JSON data into a pandas DataFrame
4. Visualizes insights using matplotlib

## How to Run
```bash
pip install -r requirements.txt
python analyser.py
