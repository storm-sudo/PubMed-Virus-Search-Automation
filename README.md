PubMed Virus Search Automation

📌 Overview
This script automates the process of searching PubMed for scientific articles related to a list of Natural RNA Oncolytic Viruses. It reads virus data from an Excel file, queries PubMed using the NCBI Entrez API, and saves the results (including PubMed IDs and links) into a master Excel file.

⚙️ Features
- Reads virus information (name, strain, tax ID) from an Excel file.
- Uses NCBI Entrez to search PubMed for relevant articles.
- Retrieves up to 5 PubMed IDs per virus entry.
- Generates direct PubMed links and formatted links for each result.
- Exports all results into a structured Excel file (virus_pubmed_master.xlsx).

📂 Input
- Excel file: virus list.xlsx
- Expected columns (no headers in the file, script enforces them):
- sr no
- Natural RNA Oncolytic Viruses
- strain
- tax id

📤 Output
- Excel file: virus_pubmed_master.xlsx
- Columns in the output:
- Virus – Virus name
- Strain – Strain information
- TaxID – Taxonomy ID
- PMID – PubMed ID
- DOID – Placeholder (can be mapped later)
- PubMed_Link – Direct PubMed article link
- PDF_Link – PubMed formatted view link

🚀 Usage
- Install dependencies:
pip install pandas biopython openpyxl
- Set your email for Entrez:
Entrez.email = "your_email@example.com"
- (NCBI requires a valid email for API usage.)
- Place your virus list.xlsx file in the same directory as the script.
- Run the script:
python pubmed_virus_search.py
- The output file virus_pubmed_master.xlsx will be created in the same directory.

📝 Notes
- The script skips empty rows automatically.
- A short delay (time.sleep(0.5)) is added between queries to respect NCBI rate limits.
- The DOID field is currently a placeholder and can be mapped later to disease ontology IDs if needed.
- If an error occurs during a query, it is logged in the console but does not stop execution.

🔧 Example Console Output
Columns found: ['sr no', 'Natural RNA Oncolytic Viruses', 'strain', 'tax id']
Searching PubMed for: Vesicular stomatitis virus Indiana 12345
Searching PubMed for: Poliovirus Sabin 54321
Master file created: virus_pubmed_master.xlsx
