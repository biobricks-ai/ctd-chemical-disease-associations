import json
import os
import glob
import pandas as pd
import sys

def check_file(path):
    if not os.path.exists(path):
        print(f"MISSING: {path}")
        return False
    return True

def validate_json(path):
    if not check_file(path):
        return False
    try:
        with open(path, 'r') as f:
            json.load(f)
    except json.JSONDecodeError as e:
        print(f"INVALID JSON: {path} - {e}")
        return False
    return True

def validate_parquet(path):
    if not check_file(path):
        return False
    try:
        df = pd.read_parquet(path)
        if df.empty:
            print(f"EMPTY PARQUET: {path}")
            return False
        print(f"Parquet {path} has {len(df)} rows.")
    except Exception as e:
        print(f"INVALID PARQUET: {path} - {e}")
        return False
    return True

def main():
    errors = False
    
    # Check metadata
    if not validate_json(".bb/brick.jsonld"): errors = True
    if not validate_json(".bb/provenance.jsonld"): errors = True
    if not validate_json(".bb/datapackage.json"): errors = True
    
    # Check data
    parquet_files = glob.glob("brick/*.parquet")
    if not parquet_files:
        print("NO PARQUET FILES FOUND in brick/")
        errors = True
    else:
        for pf in parquet_files:
            if not validate_parquet(pf): errors = True

    if errors:
        sys.exit(1)
    
    print("Validation passed!")
    sys.exit(0)

if __name__ == "__main__":
    main()
