from django.urls import path
from . import views

urlpatterns = [
    path("", views.pokemons, name="pokemons"),

    path("create/", views.pokemon_create, name="pokemon_create"),
    path("load/", views.load_pokemons_view, name="pokemon_load"),
    path("<int:pokemon_id>/", views.pokemon_details, name="pokemon_details"),
    path("<int:pokemon_id>/update/", views.pokemon_update, name="pokemon_update"),
    path("<int:pokemon_id>/delete/", views.pokemon_delete, name="pokemon_delete"),
]