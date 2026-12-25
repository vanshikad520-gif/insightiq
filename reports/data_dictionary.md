# Data dictionary
Source: Brazilian E-Commerce Public Dataset by Olist (Kaggle). Currency: BRL.
Link: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

Data period: 2016 to 2018. It is historical data, used to demonstrate the analysis method.
This project uses 5 of the 9 files. Geolocation, payments, reviews and sellers are not used. Date columns are stored as text in the CSVs; the types below show what they represent.

## olist_orders_dataset.csv
| Column | Type | Meaning |
|---|---|---|
| order_id | text | Order identifier |
| customer_id | text | Customer key for this order |
| order_status | category | delivered, shipped, canceled etc. |
| order_purchase_timestamp | datetime | Purchase time |
| order_approved_at | datetime | Payment approval time |
| order_delivered_carrier_date | datetime | Handed to carrier |
| order_delivered_customer_date | datetime | Delivered to customer |
| order_estimated_delivery_date | datetime | Promised delivery date |

## olist_order_items_dataset.csv
| Column | Type | Meaning |
|---|---|---|
| order_id | text | Order identifier |
| order_item_id | int | Item number within the order |
| product_id | text | Product identifier |
| seller_id | text | Seller identifier |
| shipping_limit_date | datetime | Seller's shipping deadline |
| price | float | Item price |
| freight_value | float | Shipping charge for the item |

## olist_customers_dataset.csv
| Column | Type | Meaning |
|---|---|---|
| customer_id | text | Key that joins to orders |
| customer_unique_id | text | Identifies the actual customer |
| customer_zip_code_prefix | int | Start of the postal code |
| customer_city | text | City |
| customer_state | category | State code |

## olist_products_dataset.csv
| Column | Type | Meaning |
|---|---|---|
| product_id | text | Product identifier |
| product_category_name | category | Category in Portuguese |
| product_name_lenght | float | Characters in name (spelling is from source) |
| product_description_lenght | float | Characters in description |
| product_photos_qty | float | Number of photos |
| product_weight_g | float | Weight in grams |
| product_length_cm | float | Length in cm |
| product_height_cm | float | Height in cm |
| product_width_cm | float | Width in cm |

## product_category_name_translation.csv
| Column | Type | Meaning |
|---|---|---|
| product_category_name | text | Portuguese name |
| product_category_name_english | text | English name |
