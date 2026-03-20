import requests

from ..models import Pokemon

API_URL = "https://pokeapi.co/api/v2/pokemon?limit=100"


def get_pokemons() -> list:
    response = requests.get(API_URL)
    if response.status_code != 200:
        print(f"Error en la matriz, y al obtener los pokemons: {response.status_code}")
        return []
    return response.json().get("results", [])


def load_pokemons():
    if Pokemon.objects.count():
        return "Pokemons Cargados"
    pokemons = get_pokemons()
    count = 0
    for pokemon in pokemons:
        detail_response = requests.get(pokemon["url"])
        if detail_response.status_code != 200:
            continue
        data = detail_response.json()

        abilities = ", ".join([a["ability"]["name"] for a in data["abilities"]])
        moves = ", ".join([m["move"]["name"] for m in data["moves"][:10]])

        stats = {s["stat"]["name"]: s["base_stat"] for s in data["stats"]}

        Pokemon.objects.create(
            name=data["name"],
            height=data["height"],
            weight=data["weight"],
            image=data["sprites"]["front_default"],
            abilities=abilities,
            moves=moves,
            hp=stats.get("hp", 0),
            attack=stats.get("attack", 0),
            defense=stats.get("defense", 0),
        )
        count += 1
    return f"{count} pokemons cargados"
