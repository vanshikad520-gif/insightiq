# InsightIQ: Business Intelligence & Sales Analytics Platform
Week 1, ReadyNest Winter Internship 2026-27 (Data Analytics).

Folders: `data/`, `notebooks/`, `reports/`.

## Run
1. `pip install -r requirements.txt jupyter`
2. Download "Brazilian E-Commerce Public Dataset by Olist" (Kaggle) into `data/raw/`
3. `python prepare.py`
4. Run `notebooks/01_data_check.ipynb`
5. `streamlit run app.py`

## Deploy
Run `prepare.py` first, push the repo (including `data/sales_clean.csv`) to a public GitHub repository, then select `app.py` on Streamlit Community Cloud.
