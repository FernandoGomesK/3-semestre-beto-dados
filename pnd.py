import pandas as pd
import requests 
import time
import matplotlib.pyplot as plt

start_time = time.time()

api_url = "https://pokeapi.co/api/v2/pokemon?limit=10"

pokemon_data = []

try:
    print("Fetching data from the API...")
    response = requests.get(api_url)
    response.raise_for_status()
    
    pokemon_list = response.json()['results']
    print(f"Total Pokémon fetched: {len(pokemon_list)}")
    
    for pokemon in pokemon_list:
        details_url = pokemon['url']
        details_response = requests.get(details_url)
        details_response.raise_for_status()
        
        details_data = details_response.json()
        pokemon_entry = {
            'name': details_data['name'],
            'type 1': details_data['types'][0]['type']['name'],
            'hp': details_data['stats'][0]['base_stat'],
            'attack': details_data['stats'][1]['base_stat'],
            'defense': details_data['stats'][2]['base_stat'],
            'speed': details_data['stats'][5]['base_stat'],
        }
        if len(details_data['types']) > 1:
            pokemon_entry['type 2'] = details_data['types'][1]['type']['name']
        else:
            pokemon_entry['type 2'] = None
            
        pokemon_data.append(pokemon_entry)
        
except requests.exceptions.RequestException as e:
    print(f"An error occurred while fetching data: {e}")
    exit()
    
df = pd.DataFrame(pokemon_data)

print("\nDataFrame Info:")
stats = df[['hp', 'attack', 'defense', 'speed']].describe()
print(stats)

all_types = pd.concat([df['type 1'], df['type 2']]).dropna()
type_counts = all_types.value_counts()

plt.figure(figsize=(12, 6))
type_counts.plot(kind='bar', color='red')
plt.title('Count of Each Pokémon Type')
plt.xlabel('Type')
plt.ylabel('number of pokemon')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('pokemon_type_count.png')
print("Bar chart saved as 'pokemon_type_count.png'")

df.to_csv('pokemon_api_data.csv', index=False)
print("\n--- Dados da API salvos em 'pokemon_api_data.csv' ---")

end_time = time.time()
execution_time = end_time - start_time
print(f"\n--- Tempo de execução total: {execution_time:.2f} segundos ---")