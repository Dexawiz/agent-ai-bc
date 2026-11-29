# AI Agent for Automated Product Discovery 

## Description

This project is being developed as part of a bachelor's thesis focused on automated product discovery and recommendation in an e-commerce environment.

The selected product domain is **mobile phones (smartphones)**.

The current prototype automatically searches for products on NAY.sk, visits individual product pages, extracts product information and technical specifications, and stores the results in a structured JSON format.

## Features

- Automated browser navigation and product search.
- Product discovery and detailed page acquisition.
- Structured data extraction using JSON-LD.
- Recovery from known JSON-LD syntax errors.
- Filtering of non-smartphone products.
- Product data validation using Pydantic.
- Storage of extracted data in JSON format.
- Storage of raw HTML pages for further analysis.
- Handling of empty search queries and missing search results.

## Technologies

- Python
- Playwright
- BeautifulSoup
- Pydantic

## Installation

### 1. Create a virtual environment

```bash
python -m venv .venv
```

### 2. Activate the virtual environment

Windows (CMD):

```bash
.venv\Scripts\activate.bat
```

Linux / macOS:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install the Playwright browser

```bash
python -m playwright install chromium
```

## Usage

Run the application from the project root directory:

```bash
python -m src.main
```

Enter a search query when prompted:

```text
Enter product search query: Motorola
```

Example output:

```text
Extraction summary:
Discovered products: 22
Extracted smartphones: 13
Skipped non-smartphones: 9
Failed extractions: 0
Results saved to: data\products.json
```

## Extracted Data

The application extracts the following product information:

- Product ID and GTIN
- Product name
- Brand and category
- Price and currency
- Product availability
- Product condition
- Product URL
- Product description
- Technical specifications

## Output

- `data/products.json` — extracted and validated product information.
- `data/raw/` — raw HTML pages of successfully processed smartphones.

Previous generated results are replaced during a new completed search.

## Project Structure

```text
.
├── src/
│   ├── main.py
│   ├── navigation/
│   │   └── adapters/
│   │       └── nay.py
│   ├── extraction/
│   │   └── structured.py
│   ├── models/
│   │   └── product.py
│   └── validation/
│       └── domain_filter.py
├── data/
│   ├── raw/
│   └── products.json
├── requirements.txt
├── .gitignore
└── README.md
```

## Current Limitations

- Only NAY.sk is currently supported.
- Product discovery is limited to the initial search results.
- Structured extraction depends on the availability and quality of JSON-LD data.

## Future Development

- Smartphone specification normalization.
- Semantic extraction using Crawl4AI and LLM.
- Hybrid structural and semantic extraction.
- Support for additional e-commerce stores.
- Agent orchestration using LangGraph.
- User requirement analysis.
- Product filtering, ranking and recommendation.

## Project Status

Initial functional prototype — under active development.

Developed as part of a bachelor's thesis at Pavol Jozef Šafárik University in Košice.
