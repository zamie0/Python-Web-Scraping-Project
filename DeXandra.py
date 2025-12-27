import requests
import re
import os
import pandas as pd
import matplotlib.pyplot as plt
from bs4 import BeautifulSoup

# Get the HTML of the website
response = requests.get("https://dexandra.com/pages/the-scents")
soup = BeautifulSoup(response.content, "html.parser")
print(response)

# Check if the request was successful
if response.status_code != 200:
    print("Failed to retrieve the webpage")
    exit()

# Find all product blocks
product_blocks = soup.find_all("div", class_="product-block")

products = []
scents_price_list = []
scents_size_list = []

# Loop through each product block to extract information
for product in product_blocks:
    product_name = product.find("div", class_="product-block__title").text.strip()
    product_price = product.find("span", class_="product-price__item product-price__amount theme-money").text.strip()
    product_size = product.find("span", class_="product-info__size").text.strip() if product.find("span", class_="product-info__size") else "N/A"
    
    products.append(product_name)
    scents_price_list.append(float(re.findall(r'\d+\.?\d*', product_price)[0]))
    scents_size_list.append(re.findall(r'\d+\.?\d*', product_size)[0] if product_size != "N/A" else "N/A")

    
    '''product_name = product.find("div", class_="product-block__title").text.strip()
    product_price = product.find("span", class_="product-price__item product-price__amount theme-money").text.strip()
    product_size = product.find("span", class_="product-info__size").text.strip() 
    
    products.append(product_name)
    scents_price_list.append(product_price)
    scents_size_list.append(product_size)'''

print("List of Products:")
for index, (product_name, product_price, product_size) in enumerate(zip(products, scents_price_list, scents_size_list), start=1):
    print(f"\n{index}. Product Name = {product_name}")
    print(f"   Price = RM {product_price}")
    print(f"   Size = {product_size} ml")

print(f"\nTotal number of product titles scraped: {len(products)}")
print(f"Total number of prices scraped: {len(scents_price_list)}")
print(f"Total number of sizes scraped: {len(scents_size_list)}")
print(f"Total rows of data scraped: {len(products) + len(scents_price_list) + len(scents_size_list)}")

# Create a DataFrame and save to CSV file
data = {
    'Product Name': products,
    'Price (RM)': scents_price_list,
    'Size (ml)': scents_size_list
}
df = pd.DataFrame(data)
csv_file_path = 'DeXandra_products.csv'
df.to_csv(csv_file_path)

# Generate a bar graph for product prices
plt.figure(figsize=(10, 6))
plt.barh(products, scents_price_list, color='skyblue')
plt.xlabel('Price (RM)')
plt.ylabel('Product Name')
plt.title('DeXandra Product Prices')
plt.tight_layout()

# Save the graph as an image file
graph_file_path = 'DeXandra_product_prices.png'
plt.savefig(graph_file_path)

# Generate the price distribution graph
price_bins = [0, 11, 21, 31, 41, 51, 61, 71, 81, 91, 101]
price_labels = ['0-10', '11-20', '21-30', '31-40', '41-50', '51-60', '61-70', '71-80', '81-90', '91-100']
price_distribution = pd.cut(scents_price_list, bins=price_bins, labels=price_labels, right=False)
price_distribution_counts = price_distribution.value_counts().sort_index()

plt.figure(figsize=(10, 6))
price_distribution_counts.plot(kind='bar', color='coral')
plt.xlabel('Price Range (RM)')
plt.ylabel('Number of Products')
plt.title('Price Distribution of DeXandra Products')
plt.xticks(rotation=45)
plt.tight_layout()

# Save the distribution graph as an image file
distribution_graph_file_path = 'DeXandra_price_distribution.png'
plt.savefig(distribution_graph_file_path)

print(f"\nCSV file saved as {csv_file_path}")
print(f"Graphs saved as {graph_file_path} and {distribution_graph_file_path}")
