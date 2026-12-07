# CodeAlpha Data Analytics Internship

This repository contains my projects completed as part of the CodeAlpha Data Analytics Internship.

## Project 1: Book Market Data Scraper

### Overview
A Python web scraping project that collects book information from [Books to Scrape](https://books.toscrape.com/).

The scraper extracts book details from all 50 catalogue pages and stores the collected information in CSV and Excel files.

### Features
- Scrapes all catalogue pages automatically.
- Extracts book titles and prices.
- Converts star ratings into numeric values.
- Collects availability information.
- Extracts product and image URLs.
- Removes duplicate records.
- Checks missing values and data quality.
- Exports data into CSV and Excel formats.

### Dataset Information

Total records: 1,000 books

Columns:
1. Book_Title
2. Price_GBP
3. Rating
4. Availability
5. Product_URL
6. Image_URL

### Technologies Used
- Python
- Requests
- BeautifulSoup
- Pandas
- OpenPyXL

### Project Structure

```text
CodeAlpha_Data_Analytics/
│
├── Task_1_Web_Scraping/
│   ├── scraper.py
│   ├── data/
│   │   ├── books_data.csv
│   │   └── books_data.xlsx
│   └── screenshots/
│
├── Task_2_EDA/
├── Task_3_Data_Visualization/
├── README.md
└── requirements.txt
```

### Installation

Clone the repository:

```bash
git clone https://github.com/Shubham9628-sk/CodeAlpha_Data_Analytics.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### Run the Project

```bash
cd Task_1_Web_Scraping
python scraper.py
```

### Results

- Total books scraped: 1,000
- Average book price: £35.07
- Highest book price: £59.99
- Lowest book price: £10.00
- Missing values: 0
- Duplicate records: 0

### Internship Tasks

- [x] Task 1 – Web Scraping
- [ ] Task 2 – Exploratory Data Analysis
- [ ] Task 3 – Data Visualization

More projects and updates will be added as the internship progresses.

---

**Created by:** Shubham Kumar Srivastav

**Internship:** CodeAlpha Data Analytics Internship
