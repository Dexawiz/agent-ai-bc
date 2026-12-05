# AI Agent for Automated Product Discovery

## Description

This project is being developed as part of a bachelor's thesis focused on automated product discovery and recommendation in an e-commerce environment.

The selected product domain is **mobile phones (smartphones)**.

The current prototype automatically searches for products on NAY.sk, visits individual product pages, extracts product information and technical specifications, and stores the results in a structured JSON format.

Each search is stored in a separate experiment directory, allowing previous results to be preserved and analyzed.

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
- Automatic creation of a unique directory for each search.
- Preservation of previous experiment results.
- Collection of experiment metadata and extraction statistics.
- Measurement of search execution time.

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
Experiment directory: data/2026-12-05_22-10-00_motorola

Found 22 products

...

Extraction summary:
Discovered products: 22
Extracted smartphones: 13
Skipped non-smartphones: 9
Failed extractions: 0
Results saved to: data/2026-12-05_22-10-00_motorola/products.json
```

Each execution creates a new experiment directory, even when the same search query is entered multiple times.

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

## Experiment Storage

Each search is stored in a separate directory inside `data/`.

The directory name is generated using the execution timestamp and a sanitized version of the search query.

Directory naming format:

```text
YYYY-MM-DD_HH-MM-SS_search-query
```

Example:

```text
data/
├── 2026-12-05_22-10-00_motorola/
│   ├── raw/
│   │   ├── product_1.html
│   │   ├── product_2.html
│   │   └── ...
│   ├── products.json
│   └── metadata.json
├── 2026-12-05_22-15-00_iphone-15/
│   ├── raw/
│   ├── products.json
│   └── metadata.json
└── 2026-12-05_22-20-00_samsung-galaxy/
    ├── raw/
    ├── products.json
    └── metadata.json
```

Previous experiment results are preserved and are not overwritten by subsequent searches.

## Experiment Metadata

Each completed experiment contains a `metadata.json` file with the following information:

- Search query
- E-commerce store
- Experiment start time
- Experiment finish time
- Execution duration in seconds
- Number of discovered products
- Number of successfully extracted smartphones
- Number of skipped non-smartphone products
- Number of failed extractions

Example metadata:

```json
{
    "query": "Motorola",
    "store": "NAY.sk",
    "started_at": "2026-12-05T22:14:32.836888+01:00",
    "finished_at": "2026-12-05T22:15:23.920856+01:00",
    "duration_seconds": 51.08,
    "discovered_products": 22,
    "extracted_smartphones": 12,
    "skipped_non_smartphones": 10,
    "failed_extractions": 0
}
```

Experiment metadata allows extraction results and execution statistics to be compared across different search queries.

## Output

Each completed experiment contains:

- `products.json` — extracted and validated product information.
- `metadata.json` — experiment information and extraction statistics.
- `raw/` — raw HTML pages of successfully processed smartphones.

All extracted JSON results and experiment metadata are tracked in the Git repository.

To reduce repository size, only the first five raw HTML pages of each experiment are included in version control. The remaining HTML pages are stored locally.

This approach preserves structured experiment results and provides representative HTML samples for manual verification and further analysis.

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
│   ├── validation/
│   │   └── domain_filter.py
│   └── storage/
│       ├── __init__.py
│       └── experiment.py
├── data/
│   └── <experiment-directory>/
│       ├── raw/
│       │   └── product_*.html
│       ├── products.json
│       └── metadata.json
├── docs/
├── pyproject.toml
├── uv.lock
├── .gitignore
├── README.md
└── PROTOTYPE.md
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `main.py` | Application entry point and extraction workflow |
| `navigation/` | Browser navigation and store-specific adapters |
| `extraction/` | Structured data extraction and JSON-LD processing |
| `models/` | Product data models and validation |
| `validation/` | Product domain filtering |
| `storage/` | Experiment directory creation and JSON storage |
| `data/` | Stored experiment results and raw HTML samples |

## Current Limitations

- Only NAY.sk is currently supported.
- Product discovery is limited to the initial search results.
- Product discovery relies on website-specific selectors.
- Structured extraction depends on the availability and quality of JSON-LD data.
- JSON-LD recovery handles only known syntax errors.
- Technical specifications are not yet normalized.
- Interrupted searches may leave incomplete experiment directories.
- Product ranking and recommendation are not yet implemented.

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

Functional prototype with persistent experiment storage — under active development.

Developed as part of a bachelor's thesis at Pavol Jozef Šafárik University in Košice.