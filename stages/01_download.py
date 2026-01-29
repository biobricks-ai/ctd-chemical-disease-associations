import requests
import os

url = "http://ctdbase.org/reports/CTD_chemicals_diseases.csv.gz"
output_path = "download/CTD_chemicals_diseases.csv.gz"

response = requests.get(url, stream=True)
response.raise_for_status()

with open(output_path, 'wb') as f:
    for chunk in response.iter_content(chunk_size=8192):
        f.write(chunk)
