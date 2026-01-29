import pandas as pd
import gzip
import shutil
import os

input_path = "download/CTD_chemicals_diseases.csv.gz"
output_path = "brick/ctd_chemical_disease.parquet"

try:
    # Scan for header
    header_row = 0
    with gzip.open(input_path, 'rt') as f:
        for i, line in enumerate(f):
            if line.startswith('# Fields:'):
                continue
            if line.startswith('# ChemicalName') or line.startswith('ChemicalName'):
                header_row = i
                break
    
    # Read CSV
    # Specifying dtype=str for ID columns to avoid mixed type issues
    # But usually it's safer to read all as object and clean up, or rely on pandas engine='c' low_memory=False
    df = pd.read_csv(input_path, compression='gzip', skiprows=header_row, low_memory=False)
    
    # Clean up column names
    df.rename(columns={df.columns[0]: df.columns[0].replace('# ', '').replace('#', '')}, inplace=True)

    # Ensure ID columns are strings. 
    # OmimIDs and PubMedIDs are typically pipe-separated lists or single IDs.
    cols_to_string = ['OmimIDs', 'PubMedIDs', 'CasRN', 'ChemicalID', 'DiseaseID']
    for col in cols_to_string:
        if col in df.columns:
            # Convert to string, replacing NaN with empty string or keep as None? 
            # Parquet handles nulls, but mixed types are bad.
            # Convert to string type, keeping NaNs as None (or empty string if preferred)
            df[col] = df[col].astype(str).replace('nan', None)

    # Save to parquet
    df.to_parquet(output_path)
    
except Exception as e:
    print(f"Error processing file: {e}")
    exit(1)
