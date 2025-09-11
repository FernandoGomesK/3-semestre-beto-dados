import pandas as pd
import requests
import concurrent.futures

api_url = "https://pokeapi.co/api/v2/pokemon?limit=2"

# the error on the url is on porpose to test the error handling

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
                    'type 1 ': details_data['types'][0]['type']['name'],
                    
                }
                if len(details_data['types']) > 1:
                    pokemon_entry['type 2'] = details_data['types'][1]['type']['name']
                else:
                    pokemon_entry['type 2'] = None
                    
                pokemon_entry['hp'] = details_data['stats'][0]['base_stat'],
                pokemon_entry['height'] = details_data['height'],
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
    

df = pd.DataFrame(pokemon_data) 

print("\nDataFrame Info:")
stats = df[['hp', 'height', 'weight']].describe()
print(stats)

all_types = pd.concat([df['type 1'], df['type 2']]).dropna()
type_counts = all_types.value_counts()

