# Project 02 — Data Visualization with Matplotlib & Seaborn

A beginner-friendly, complete Python project based on the supplied InternCircle Project 02 guide. It analyses the Seaborn **Tips** dataset and creates:
- Histogram of restaurant bills
- Box plot of tips by day
- Scatter plot of total bill vs tip, coloured by meal time
- Annotated numerical correlation heatmap
- Combined 2×2 dashboard image (150 DPI)
- Written one-line chart takeaways

## 1. Requirements
- Python 3.10 or newer
- Internet connection for the first run only (to download Seaborn's example `tips` dataset)
- Windows, macOS or Linux

## 2. Setup (Windows)
Open Command Prompt or the VS Code terminal in this project folder:

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If you use PowerShell and activation is blocked, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

## 3. Run the project
```bash
python main.py
```
The first run downloads the Seaborn Tips dataset and saves a local copy at `data/tips.csv`. Later runs use that local CSV and do not need the internet.

To display the dashboard after saving:
```bash
python main.py --show
```

## 4. Output files
After running, open the `outputs` folder:
- `01_bill_histogram.png`
- `02_tips_by_day_boxplot.png`
- `03_bill_vs_tip_scatter.png`
- `04_correlation_heatmap.png`
- `tips_dashboard.png`
- `takeaways.txt`

## 5. Run in Jupyter Notebook
Start Jupyter from the project folder:
```bash
jupyter notebook
```
Create a notebook and run:
```python
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

tips = pd.read_csv("data/tips.csv") if __import__("pathlib").Path("data/tips.csv").exists() else sns.load_dataset("tips")
tips.head()
```
You can then use the plotting functions and code in `main.py`.

## 6. Four questions answered
1. How are restaurant bills distributed? — Histogram.
2. Do tip amounts differ by day? — Box plot.
3. Does a bigger bill tend to come with a bigger tip? — Scatter plot.
4. Which numerical variables move together? — Correlation heatmap.

## 7. Important interpretation
Correlation is not causation. Titles and takeaways describe what this dataset shows; they do not claim that one variable causes another.

## Troubleshooting
- `ModuleNotFoundError`: activate the virtual environment and run `pip install -r requirements.txt`.
- Dataset download error: check your internet connection for the first run. Alternatively, download the official `tips.csv` from the Seaborn data repository and place it in the `data` folder.
- Charts not visible: check the `outputs` folder; images are saved there even when no display window opens.

## Dataset credit
Seaborn example dataset: `tips`, maintained in the `mwaskom/seaborn-data` repository. The dataset contains total bill, tip, sex, smoker, day, time and party size fields.
