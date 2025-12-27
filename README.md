# Python Web Scraping Project - DeXandra Product Scraper

A Python web scraping project that extracts product information from DeXandra's website, saves the data to a CSV file, and generates visualizations.

## Overview

This project scrapes product data (name, price, and size) from [DeXandra's "The Scents" page](https://dexandra.com/pages/the-scents) and provides:
- Product information extraction
- CSV export functionality
- Data visualization (bar charts and price distribution)

## Features

- **Web Scraping**: Extracts product names, prices, and sizes from DeXandra's website
- **Data Export**: Saves scraped data to a CSV file (`DeXandra_products.csv`)
- **Visualizations**: 
  - Horizontal bar chart showing product prices
  - Price distribution chart showing the number of products in different price ranges

## Requirements

### Python Version
- Python 3.6 or higher

### Dependencies
Install the required packages using pip:

```bash
pip install requests beautifulsoup4 pandas matplotlib
```

Or create a `requirements.txt` file with:
```
requests
beautifulsoup4
pandas
matplotlib
```

Then install with:
```bash
pip install -r requirements.txt
```

## Installation

1. Clone or download this repository
2. Install the required dependencies (see above)
3. Run the script

## Usage

Simply run the Python script:

```bash
python DeXandra.py
```

The script will:
1. Fetch the webpage from DeXandra's website
2. Extract product information (name, price, size)
3. Display the scraped data in the console
4. Save the data to `DeXandra_products.csv`
5. Generate two visualization files:
   - `DeXandra_product_prices.png` - Bar chart of product prices
   - `DeXandra_price_distribution.png` - Price distribution chart

## Output Files

After running the script, you'll find:

- **DeXandra_products.csv**: CSV file containing all scraped product data with columns:
  - Product Name
  - Price (RM)
  - Size (ml)

- **DeXandra_product_prices.png**: Horizontal bar chart visualizing product prices

- **DeXandra_price_distribution.png**: Bar chart showing the distribution of products across different price ranges

## Project Structure

```
Python Web Scraping Project/
│
├── DeXandra.py          # Main scraping script
└── README.md            # This file
```

## Notes

- The script makes a GET request to the DeXandra website. Ensure you have an active internet connection.
- Website structure changes may require updates to the CSS selectors in the code.
- The script extracts prices in Malaysian Ringgit (RM).
- Product sizes are displayed in milliliters (ml).

## Disclaimer

This project is for educational purposes. Please respect the website's terms of service and robots.txt when scraping. Consider adding delays between requests if scraping multiple pages to avoid overloading the server.

## License

This project is open source and available for educational purposes.

