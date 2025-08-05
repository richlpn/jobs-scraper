# LinkedIn Job Scraper

An automated data extraction tool designed to programmatically collect and structure publicly available job posting data from the LinkedIn platform.

## Project Structure

```
linkedin-job-scraper/
├── src/                    # Source code
│   ├── scraper/           # Scraping modules
│   ├── utils/             # Utility functions
│   └── config/            # Configuration files
├── tests/                 # Test files
├── data/                  # Data storage
│   ├── raw/              # Raw scraped data
│   └── processed/        # Processed data
├── .env                  # Environment variables (create from template)
├── .gitignore           # Git ignore file
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Setup Instructions

### 1. Clone and Setup Environment

```bash
# Clone the repository
git clone <repository-url>
cd linkedin-job-scraper

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Create a `.env` file in the root directory:

```bash
cp .env.template .env
```

Edit `.env` file with your LinkedIn credentials:

```
LINKEDIN_USERNAME=your_email@example.com
LINKEDIN_PASSWORD=your_password_here
SCRAPE_DELAY=2
MAX_PAGES=5
HEADLESS_MODE=false
```

### 3. Run Tests

```bash
# Run all tests
pytest tests/

# Run specific test file
pytest tests/test_auth.py -v