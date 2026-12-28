# PCA Customer Map

Project selected numeric customer features onto two principal components for exploration.

## Live Streamlit app

[Open PCA Customer Map](https://pca-customer-map-2xsacwnrqfuvowt9tz8bep.streamlit.app/)

## Overview

PCA compresses scaled numeric features into axes that retain as much variance as possible, making a two-dimensional exploratory view possible.

## Features

- Upload a CSV or use the bundled sample.
- Choose at least two numeric features.
- Median-impute and standardize selected values.
- Explore a two-component scatter plot and explained variance.

## Method

Median imputation, standard scaling, and scikit-learn PCA with two components.

## Flow diagram

```mermaid
flowchart TD
  A[Load retail CSV] --> B[Choose at least two numeric features]
  B --> C[Fill missing values]
  C --> D[Scale values to comparable ranges]
  D --> E[Reduce features to two components]
  E --> F[Plot points and explained variance]
```

**In simple English:** Follow the arrows from the CSV input through the analysis to the report or visualization.

## Concepts and tools in simple English

- **Scaling:** put numeric columns on comparable ranges before combining them.
- **PCA:** combine related columns into a smaller number of summary axes.
- **Explained variance:** how much of the original data's variation each axis keeps.

- **Python:** the programming language used for the app and analysis.
- **Streamlit:** turns Python code into an interactive web page.
- **Pandas:** reads CSV files and works with rows and columns.
- **NumPy:** supports numeric calculations.
- **Matplotlib and Seaborn:** create charts where the project needs them.
- **scikit-learn:** provides the imputation, preprocessing, dimensionality-reduction, or modeling tools used here.

## Dataset and input requirements

`retail_customer_orders.csv` contains 1,200 **synthetic** retail-order records created for learning; it is not real customer data. The app loads the copy in this project folder when no upload is provided.

At least two rows and two numeric columns are required.

Sample columns: `CustomerAge`, `AnnualIncome`, `ItemsCount`, `DiscountRate`, `DeliveryDays`, `City`, `OrderChannel`, `ProductCategory`, `Membership`, and `OrderValue`.

## Technology

Python, Streamlit, Pandas, NumPy, Matplotlib, Seaborn, and scikit-learn

## Run locally

Python 3.10 or later is recommended.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

On macOS or Linux, activate the environment with `source .venv/bin/activate` instead of the PowerShell activation command. Streamlit prints the local URL when the app starts.

Open `app.ipynb` in VS Code or Jupyter for the project guide, sample data, data preview, and code arranged in setup, input, and analysis cells. Use `app.py` as the runnable Streamlit entry point.

## Repository contents

```text
.
|-- app.py
|-- app.ipynb
|-- retail_customer_orders.csv
|-- requirements.txt
|-- README.md
`-- .gitignore
```

## Interpretation and limitations

Principal components are combinations of original features and can be hard to interpret. The map is exploratory and does not establish clusters or causation.

This is an educational example. Review data quality and domain context before using results to make decisions.
