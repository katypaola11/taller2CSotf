from django.urls import path
from .views import pokemons, pokemon_details, pokemon_create, pokemon_update, pokemon_delete, load_pokemons_view

urlpatterns = [
    path("", pokemons, name="pokemons"),
    path("pokemons/create/", pokemon_create, name="pokemon_create"),
    path("pokemons/load/", load_pokemons_view, name="pokemon_load"),
    path("pokemons/<int:pokemon_id>/", pokemon_details, name="pokemon_details"),
    path("pokemons/<int:pokemon_id>/update/", pokemon_update, name="pokemon_update"),
    path("pokemons/<int:pokemon_id>/delete/", pokemon_delete, name="pokemon_delete"),
]
