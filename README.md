# 🏎️ GTA V Vehicle Meta Analyzer

A data analysis tool that determines the "best value" vehicles in Grand Theft Auto V by analyzing the relationship between Price, Top Speed, and Vehicle Class.

![Project Status](https://img.shields.io/badge/status-active-green)
![Python](https://img.shields.io/badge/Python-3.12-blue)

## 📊 Project Overview
This project uses Python and Pandas to analyze raw game data. Instead of just looking at the fastest car, it calculates a **"Speed per Million Dollars"** metric to identify hidden gems and avoid overpriced vehicles.

**Key Concepts Applied:**
* **Data Cleaning:** using Regex to strip currency symbols (`$`, `,`) and metadata tags from raw text.
* **Feature Engineering:** Creating new metrics (`Speed_Per_Million`) to derive insights not found in the raw data.
* **Visualization:** Using Seaborn & Matplotlib to generate scatter plots identifying market trends.

## 🛠️ Tech Stack
* **Language:** Python 3
* **Libraries:**
    * `pandas` (Data Manipulation)
    * `matplotlib` / `seaborn` (Data Visualization)
    * `re` (Regular Expressions)

## 🚀 Setup & Installation

**1. Clone the repository**
```bash
git clone [https://github.com/ofcitsjoe/gta-analyzer.git](https://github.com/ofcitsjoe/gta-analyzer.git)
cd gta-analyzer
```

**2. Set up the Environment (It is recommended to run this project in an isolated virtual environment to avoid conflicts)**
```bash
# Create the environment
python3 -m venv .venv

# Activate it (Linux/WSL)
source .venv/bin/activate

# Verify activation (should point to .venv/bin/python)
which python
```

**3. Install Dependencies**
```bash
pip install pandas matplotlib seaborn
```

## 💻 Usage
* Ensure your data file (e.g., gta_data.csv) is in the project root. (Note: The current version uses an internal sample dataset for demonstration).
* **Run the analysis script:**
  ```bash
  python3 main.py
  ```
* **View the Results:**
    * The script will print the "Top 5 Best Value Cars" to the terminal.
    * It will generate a visualization file named `gta_analysis.png` in the project folder.

## 📈 Sample Output
The tool generates a scatter plot comparing Price vs. Performance.
* Top Left Quadrant: High Speed, Low Price (Best Value / Meta)
* Bottom Right Quadrant: Low Speed, High Price (Bad Value)
