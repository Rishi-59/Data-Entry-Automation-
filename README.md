# Zillow Data Entry Automation

A Python automation project that scrapes Zillow rental listings and automatically submits the extracted property information to a Google Form using Selenium.

## Features

- Scrapes rental listings from Zillow
- Extracts:
  - Property address
  - Rental price
  - Listing URL
- Cleans and formats scraped data
- Automatically fills and submits a Google Form
- Repeats the process for every property listing

## Tech Stack

- Python 3
- Requests
- BeautifulSoup4
- Selenium WebDriver
- ChromeDriver
- python-dotenv

## Project Structure

```
.
├── main.py
├── .env
├── requirements.txt
└── README.md
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/zillow-data-entry-automation.git
cd zillow-data-entry-automation
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create a `.env` file

```env
ZILLOW_URL=YOUR_ZILLOW_SEARCH_URL
GOOGLE_FORM_URL=YOUR_GOOGLE_FORM_URL
```

### 4. Run the project

```bash
python main.py
```

## How It Works

1. Downloads the Zillow search results page.
2. Parses the HTML using BeautifulSoup.
3. Extracts each property's:
   - Address
   - Price
   - Listing link
4. Opens the Google Form in Chrome.
5. Enters the extracted information into the form.
6. Submits the response.
7. Clicks **Submit another response**.
8. Repeats until all listings have been submitted.

## Example Data

| Address | Price | Listing |
|---------|------:|---------|
| 123 Main St | $2,100/mo | https://... |
| 456 Oak Ave | $1,850/mo | https://... |
| 789 Pine Dr | $2,350/mo | https://... |

## Learning Outcomes

- Web scraping with Requests and BeautifulSoup
- HTML parsing and data extraction
- Browser automation using Selenium
- Explicit waits and dynamic element handling
- Environment variable management with `python-dotenv`

## Disclaimer

This project is intended for educational purposes as part of the **100 Days of Code** challenge. Ensure you comply with the terms of service of any website you scrape or automate.

## License

This project is licensed under the MIT License.