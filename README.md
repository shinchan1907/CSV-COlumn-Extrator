# Enterprise Bulk CSV Column Extractor 📊

A blazing fast, production-grade local web application designed to extract and consolidate specific columns from extremely large CSV datasets seamlessly. Built capable of handling 30-40+ sheets concurrently with datasets combining completely over 3 Million (30 Lakhs) rows.

## Features ✨

* **Batch processing**: Upload up to 30-40+ sheets simultaneously.
* **Extreme Memory Optimization**: Automatically skips unused columns directly from file memory addresses, saving tremendous RAM allocations for tier-1 stability processing.
* **Auto-Purge Invalid Rows**: Clean out lines seamlessly where your Primary selection (e.g. Order ID) is entirely blank or just whitespaces.
* **Duplicate Detection**: Safely merges everything together and guarantees completely unique results.
* **Local Security**: Runs 100% strictly onto your local machine workspace. Nothing is ever uploaded to external internet servers keeping customer phones secure.

## Getting Started 🚀

### Prerequisites
Make sure you have [Python](https://www.python.org/downloads/) installed on your computer. Make sure to check "Add Python to PATH" during installation.

### Quick Start (Windows)
1. Navigate to this folder.
2. Simply double-click on `run_app.bat` 
3. The script will automatically verify dependencies (pandas, streamlit) and launch the system interface in your default Web Browser immediately.

### Manual Start (Alternative)
If you prefer running this application through a terminal, open Command Prompt or PowerShell within this folder and simply type:
```bash
pip install streamlit pandas
streamlit run app.py
```

## How to use 📝

1. **Upload Files**: Browse or Drag & Drop as many CSVs as needed into the uploader area.
2. **Configure Columns**:
   - *Primary Column*: Essential tracking number (e.g., `Order ID`). Rows missing this entry can skip via the toggles.
   - *Secondary Column*: The auxiliary data (e.g., `Phone Number`).
3. **Set Filters**: Check out the toggle checkboxes to enable or disable skipping blank orders or duplicate cleaning in your final export.
4. **Extract & Download**: Click **Run Batch Extraction**. Everything merges safely avoiding the classic Excel freeze-up problem. Hit **Download Batched CSV** when finished!
