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

- Python 3.14
- uv — Python environment and dependency management
- Playwright — browser automation
- BeautifulSoup — HTML parsing
- Pydantic — data modeling and validation

## Installation

### 1. Install uv

Make sure that uv is installed on your system.

Official installation guide: https://docs.astral.sh/uv/getting-started/installation/

Verify the installation:

```bash
uv --version
```

### 2. Synchronize project dependencies

Run the following command from the project root directory:

```bash
uv sync --locked
```

The virtual environment and project dependencies are managed automatically by uv using `pyproject.toml` and `uv.lock`.

### 3. Install the Playwright browser

```bash
uv run playwright install chromium
```

## Usage

Run the application from the project root directory:

```bash
uv run python -m src.main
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

Manual activation of the virtual environment is not required.

## Dependency Management

Project dependencies are managed using uv.

To add a new dependency:

```bash
uv add <package>
```

To remove a dependency:

```bash
uv remove <package>
```

To synchronize the local environment:

```bash
uv sync
```

Both `pyproject.toml` and `uv.lock` are tracked in the Git repository. The local virtual environment (`.venv/`) is excluded from version control.

## Extracted Data

The application extracts the following product information:

- Product ID and GTIN
- Product name
- Brand and category
- Price and currency
- Online and physical store availability
- Product condition
- Product URL
- Product description
- Technical specifications

## Output

- `data/products.json` — extracted and validated product information.
- `data/raw/` — raw HTML pages of successfully processed smartphones.

Previous generated results are replaced during subsequent successful searches.

Generated data files are excluded from version control.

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
├── pyproject.toml
├── uv.lock
├── .gitignore
└── README.md
```

The `data/` directory and its output files are generated during execution.

## Current Limitations

- Only NAY.sk is currently supported.
- Product discovery is limited to the initial search results.
- Product discovery relies on website-specific selectors.
- Structured extraction depends on the availability and quality of JSON-LD data.
- JSON-LD recovery handles only known syntax errors.
- Technical specifications are not yet normalized.

## Future Development

- Smartphone specification normalization.
- Data provenance tracking.
- Semantic extraction using Crawl4AI and LLM.
- Hybrid structural and semantic extraction.
- Support for additional e-commerce stores.
- Agent orchestration using LangGraph.
- User requirement analysis.
- Product filtering, ranking and recommendation.
- Experimental evaluation of extraction methods.

## Project Status

Initial functional prototype — under active development.

Developed as part of a bachelor's thesis at Pavol Jozef Šafárik University in Košice.