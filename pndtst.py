import pandas as pd
import requests
import concurrent.futures
import os
import graph_functions as gfunc

api_url = "https://pokeapi.co/api/v2/pokemon?limit=20"


def fetch_pokemon_details(url):
    try:
        response = requests.get(url, timeout = 10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetchingf data from {url}: error as {e}")
        return None
try:
    print("Fetching the data from the Api")
    response = requests.get(api_url)
    response.raise_for_status()
    pokemon_list = response.json()['results']
    print(f"Total Pokemon fetched: {len(pokemon_list)}")
    
    pokemon_urls = [p['url'] for p in pokemon_list]
    
    pokemon_data = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
        results = executor.map(fetch_pokemon_details, pokemon_urls)
        
        for details_data in results:
            if details_data:
                pokemon_entry = {
                    'name': details_data['name'],
                    'type 1': details_data['types'][0]['type']['name'],
                    
                }
                if len(details_data['types']) > 1:
                    pokemon_entry['type 2'] = details_data['types'][1]['type']['name']
                else:
                    pokemon_entry['type 2'] = None
                    
                pokemon_entry['hp'] = details_data['stats'][0]['base_stat']
                pokemon_entry['height'] = details_data['height']
                pokemon_entry['weight'] = details_data['weight']
                    
                pokemon_data.append(pokemon_entry)
                
except requests.exceptions.RequestException as e:
    print(50 * "-")
    print("An error occurred while fetching data:")
    print("possible causes: ")
    print("1. Network issues")
    print("2. Invalid API URL")
    print("3. API server issues")
    print(f"Error Message: {e}")
    print("Exiting the program.")
    print(50 * "-")
    exit()
    
df_new = pd.DataFrame(pokemon_data)

if os.path.exists('pokemon_data.csv'):
    df_existing = pd.read_csv('pokemon_data.csv')
    
    df = pd.concat([df_existing, df_new]).drop_duplicates(subset=['name']).reset_index(drop=True)
    
    print("Loaded data from existing CSV file.")
else:
    print("CSV file not found. Creating new DataFrame from API data.")
    df = pd.DataFrame(pokemon_data) 

print("\nDataFrame Info:")
stats = df[['hp', 'height', 'weight']].describe()
print(stats)

gfunc.type_count(df)
gfunc.height_check(df)


df.to_csv('pokemon_data.csv', index=False)

