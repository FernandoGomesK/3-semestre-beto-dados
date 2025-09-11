import pandas as pd
import matplotlib.pyplot as plt

def type_count(df):
    all_types = pd.concat([df['type 1'], df['type 2']]).dropna()
    type_counts = all_types.value_counts()
    
    type_colors = {
        'normal': 'lightgray', 'fire': 'orangered', 'water': 'cornflowerblue',
        'grass': 'mediumseagreen', 'electric': 'gold', 'ice': 'lightcyan',
        'fighting': 'sienna', 'poison': 'darkviolet', 'ground': 'sandybrown',
        'flying': 'lightskyblue', 'psychic': 'hotpink', 'bug': 'yellowgreen',
        'rock': 'peru', 'ghost': 'indigo', 'dragon': 'darkblue',
        'steel': 'darkgray', 'dark': 'dimgray', 'fairy': 'lightpink'
    }
    
    type_names = type_counts.index
    colors_list = [type_colors.get(type_name, 'gray') for type_name in type_names]
    
    plt.figure(figsize=(12, 6))
    type_counts.plot(kind='bar', color=colors_list)
    plt.title('Count of Each Pokémon Type')
    plt.xlabel('Type')
    plt.ylabel('Number of Pokémon')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('pokemon_type_count.png')
    print("Bar chart saved as 'pokemon_type_count.png'")
    
def height_check(df):
    height_categories = df['height'].apply(lambda x: 'Big' if x >= 10 else 'Small')
    height_counts = height_categories.value_counts()

    plt.figure(figsize=(8, 6))
    height_counts.plot(kind='bar', color=['darkgreen', 'orange'])
    plt.title('Pokémon Height Distribution (Big vs. Small)')
    plt.xlabel('Size Category')
    plt.ylabel('Number of Pokémon')
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig('pokemon_height_distribution.png')
    print("Bar chart saved as 'pokemon_height_distribution.png'")