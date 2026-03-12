import pandas as pd
from Bio import Entrez
import time

Entrez.email = "your_email@example.com"

# Load Excel and force column names
df = pd.read_excel("virus list.xlsx", header=None)  # don't assume headers
df.columns = ["sr no", "Natural RNA Oncolytic Viruses", "strain", "tax id"]

print("Columns found:", df.columns.tolist())

results = []

for idx, row in df.iterrows():
    virus = str(row["Natural RNA Oncolytic Viruses"]).strip()
    strain = str(row["strain"]).strip()
    taxid = str(row["tax id"]).strip()

    # Skip empty rows
    if not virus or virus.lower() == "nan":
        continue

    query = f"{virus} {strain} {taxid}"
    print(f"Searching PubMed for: {query}")

    try:
        handle = Entrez.esearch(db="pubmed", term=query, retmax=5)
        record = Entrez.read(handle)
        handle.close()

        pmids = record.get("IdList", [])

        for pmid in pmids:
            pubmed_link = f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
            pdf_link = f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/?format=pubmed"

            results.append({
                "Virus": virus,
                "Strain": strain,
                "TaxID": taxid,
                "PMID": pmid,
                "DOID": "placeholder",  # can be mapped later
                "PubMed_Link": pubmed_link,
                "PDF_Link": pdf_link
            })

        time.sleep(0.5)

    except Exception as e:
        print(f"Error for {query}: {e}")

output_df = pd.DataFrame(results)
output_df.to_excel("virus_pubmed_master.xlsx", index=False)

print("Master file created: virus_pubmed_master.xlsx")