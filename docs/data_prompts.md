# Product Csv File Prompt:

Generate 50 fictional products for an online store as CSV with columns:
product_id, name, category, price, stock_qty, color, tags, description.
Use product_ids P101-P150 and 6 categories (Footwear, Electronics, Home,
Beauty, Clothing, Accessories). Prices in BDT between 300 and 60000.
Make about 8 products out of stock (stock_qty = 0) and 8 with low stock (1-5).
Write a realistic one-sentence description for each. Include colour and price
variants of similar items and varied tags. Put double quotes around any field
containing commas. Output only the CSV, no commentary.

# Sales Csv File Prompt:

Generate fictional daily sales as CSV with columns: date, product_id, units_sold.
Cover every day from 2026-11-30 to 2026-12-29 
Give one row per product per day (600 rows). units_sold is a whole number
from 0 to 5; some products sell fast and others rarely. Output only the CSV and match the products.csv file 