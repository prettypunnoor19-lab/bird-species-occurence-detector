import requests
import csv

# Define the API endpoint
api_url = "https://api.gbif.org/v1/occurrence/search?year=2023"

# Parameters for your query (e.g., state, taxon, etc.)
params = {
    "taxonKey": 212,  # Change this to the taxon key for birds (e.g., Aves)
    "limit": 10000  # Set your desired limit here (e.g., 100 records)
}

# Make the API request
response = requests.get(api_url, params=params)

if response.status_code == 200:
    data = response.json()

    # Check if there are results
    if 'results' in data:
        results = data['results']

        # Define the CSV file path
        csv_file_path = 'gbif_bird_occurrences_new1.csv'

        # Write the data to a CSV file using UTF-8 encoding
        with open(csv_file_path, 'w', newline='', encoding='utf-8') as csv_file:
            csv_writer = csv.writer(csv_file)

            # Write the header row
            csv_writer.writerow(results[0].keys())

            # Write the data rows
            for result in results:
                csv_writer.writerow(result.values())

        print(f"Data saved to {csv_file_path}")
    else:
        print("No results found.")
else:
    print("Error: Unable to retrieve data. Status code:", response.status_code)
