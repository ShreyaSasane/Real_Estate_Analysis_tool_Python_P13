# Real Estate Price Analysis Tool | P13 – G18
**MIT Arts, Commerce and Science** | F.Y. MSc CS

## Problem statement
Home buyers and analysts need to understand how location, size and amenities relate to property prices.

## Dataset
`listings.csv` contains 19 synthetic Pune-area listings (16 after cleaning). Columns: locality, area_sqft, bedrooms, age_years, price_lakh, parking. Not real market data.

## Modules
- `cleaning.py`: Pandas preprocessing, missing values and duplicates.
- `analysis.py`: feature engineering, price brackets, NumPy statistics and correlation.
- `visualization.py`: three reusable Matplotlib charts.
- `regex_extraction.py`: extracts BHK, area, locality and price; converts crore to lakh.
- `main.py`: runs the complete pipeline and saves results in `outputs/`.
- `app.py`: interactive Streamlit GUI with filters, CSV upload and downloads.

## How to run
```bash
python -m pip install -r requirements.txt
python main.py
python -m streamlit run app.py
```
Open localhost:8501 for the GUI. Run the last command separately after the terminal analysis finishes.

## Charts
### Price distribution
![Histogram](outputs/histogram.png)
### Locality comparison
![Locality chart](outputs/locality.png)
### Correlation
![Heatmap](outputs/correlation.png)

## Execution screenshots
Pending genuine screenshots from the student's laptop. Save the two files below, then remove the HTML comment markers to display them.
<!--
![Terminal execution](screenshots/terminal_execution.png)
![GUI execution](screenshots/gui_execution.png)
-->
[Actual backend execution log](outputs/execution_log.txt)

## Group members
| Name | Roll number | Class |
|---|---|---|
| Shreya Siddharth Sasane | FM1210 | F.Y. MSc CS |

Only the supplied member is listed; add others if applicable.

## Resume bullet
Developed a real-estate price analysis tool that cleans and engineers features from listing data with Pandas/NumPy and visualizes pricing trends and correlations using Matplotlib.

## Limitations
Small synthetic dataset; regex supports specific listing formats. Correlation is not causation. No price prediction.
