import pandas as pd
import requests
import json

# 1. Ingest CSV data
def ingest_csv(file_path):
    print("Ingesting CSV data...")
    # Read CSV file into a Data Frame
    df = pd.read_csv(file_path)
    return df

# 2. Ingest local JSON data
def ingest_json(file_path):
    print("Ingesting JSON data...")
    # Load JSON data from file and convert it to a DataFrame
    with open(file_path, 'r') as file:
        data = json.load(file)
    df = pd.DataFrame(data)
    return df

# 3. Ingest weather data from REST API
def ingest_api(api_url):
    print("Ingest API data...")
    # Send GET request to the APU and parse the JSON response
    response = requests.get(api_url)
    data = response.json()
    # Extract 'hourly' key and convert to Data Frame
    hourly_data = pd.DataFrame(data['hourly'])
    return hourly_data

# 4. Main pipeline function to coordinate ingestion and merging
def run_pipline():
    # Define file paths adn API endpoint
    csv_path = ".\Module_Clip5\ENB2012_data.csv"
    json_path = ".\Module_Clip5\One _Piece.json"
    latitude = 25.7617
    longitude = -80.1918
    api_url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&hourly=temperature_2m"
    print(api_url)

    # 4.1 LOAD CSV DATA
    csv_df = ingest_csv(csv_path)
    print(f"CSV Data Shape: {csv_df.shape}")
    print(csv_df.head())
    
    # 4.2 LOAD JSON DATA
    json_df = ingest_json(json_path)
    print(f"JSON Data Shape: {json_df.shape}")

    # 4.3 LOAD API DATA
    api_df = ingest_api(api_url)
    print(f"API Data Shape: {api_df.shape}")
    print(api_df.head())

    # 4.4 Combine all datasets horizonally using index aligment
    combined = csv_df #pd.concat(csv_df)
    print("Combined Data")
    print(combined.head())

    # 4.5 Save to CSV file
    combined.to_csv(".\Module_Clip5\Combined_data.csv", index=False)
    print("Merged dataset saved to csv file")


# Run the full pipline
if __name__ == "__main__":
    run_pipline()