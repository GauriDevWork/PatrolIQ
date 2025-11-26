# PatrolIQ - Smart Safety Analytics Platform

This repository is a ready-to-upload project scaffold based on the PatrolIQ project specification.
The original project brief (project spec) used to create this scaffold is included as an attached document in the training session.
Reference: PatrolIQ project specification. 

**Important:** The dataset (Chicago Crimes) is NOT included due to size. Place your CSV sample into `data/raw/chicago_crimes.csv` before running preprocessing notebooks or the Streamlit app.

## What's included
- `data/` folders for raw and processed data
- `notebooks/` starter notebooks for EDA, preprocessing, clustering, and dimensionality reduction
- `src/` modular Python code for preprocessing, feature engineering, clustering, dimensionality reduction, visualization, and MLflow utils
- `streamlit_app/` multi-page Streamlit app skeleton (pages under streamlit_app/pages/)
- `requirements.txt` with a minimal set of dependencies
- `app.py` (entry point for Streamlit)
- `mlruns/` placeholder for MLflow local runs (empty folder)

## How to use
1. Add your dataset as `data/raw/chicago_crimes.csv`.
2. Create a virtualenv and install dependencies: `pip install -r requirements.txt`
3. Run notebooks or `streamlit run app.py` to launch the app locally.
4. To deploy on Streamlit Cloud, push this repository to GitHub and connect to Streamlit.

