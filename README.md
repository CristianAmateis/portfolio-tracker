# ETF Portfolio Tracker
A personal project built just for fun to track the exact underlying exposure (geographical and stock-level) of a custom investment portfolio. The main goal is to help design and balance an equally weighted portfolio using a small selection of specific ETFs.

It takes raw CSV exports from different asset managers, normalizes the data, and provides a local Streamlit dashboard to tweak ETF weights and visualize the real asset allocation.

## Supported ETFs
The `csv_cleaner.py` script is hardcoded to parse the specific CSV structures of these exact ETFs.

Why no API? Wrestling with fragmented and unreliable financial APIs for this kind of data is a nightmare. Downloading the official CSVs directly from the issuers' websites is free, perfectly precise, and much less prone to breaking.

Yes, this means you have to manually download and replace the files every couple of months. I know that clicking a download button five times is a monumental task for your TikTok-fried attention spans, but I promise it takes less than two minutes

Luckily for you, I've already included the files updated as of March 2026 in the repo, so you're good to go for a while before you actually have to do any work.

Vanguard: VWCE, VGEK, VJPA, VNRA

Amundi: MEUD

iShares: EIMI

## How to use

1. Install dependencies:
   ```
   pip install pandas streamlit plotly
   ```
2. Download the latest holdings and country breakdown CSV files from the respective providers.
3. Place them inside a `data/` folder. Filenames must be strictly lowercase:
    - Vanguard & Amundi need separate files for countries and holdings: `vwce_c.csv`, `vwce_h.csv`, `meud_c.csv`, `meud_h.csv`, `vgek_c.csv`, `vgek_h.csv`, `vjpa_c.csv`, `vjpa_h.csv`, `vnra_c.csv`, `vnra_h.csv`.
    - iShares bundles everything together: `eimi.csv`.

4. Run the data cleaner to parse and normalize the CSVs (outputs to `clean_data/`):
   
   ```
   python csv_cleaner.py
   ```
 5. Launch the Streamlit dashboard:
       
     ```
     streamlit run webapp.py
     ```
