# InsightIQ: Business Intelligence & Sales Analytics Platform

A sales dashboard that shows what drives revenue in e-commerce orders.

**Live app:** https://insightiq-vanshika.streamlit.app

## Dataset
[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) (2016-2018, amounts in BRL)

## Key findings
- R$ 13.49M revenue from 98,199 orders
- Only 3% of customers ordered more than once
- The Southeast region gives about 65% of revenue
- Health & beauty is the top category

## Tech stack
Python, Pandas, Plotly, Streamlit, Jupyter, Power BI

## Folder structure
- `data/`: cleaned data (raw files are not uploaded)
- `notebooks/`: first data check
- `reports/`: project plan, data dictionary, insights, Power BI layout
- `prepare.py`: joins and cleans the data
- `app.py`: dashboard

## Run
1. `pip install -r requirements.txt jupyter`
2. Download the dataset into `data/raw/`
3. `python prepare.py`
4. `streamlit run app.py`

## Power BI layout
![Power BI layout](reports/powerbi_layout.png)