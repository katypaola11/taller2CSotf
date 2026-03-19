from django.shortcuts import render, redirect, get_object_or_404
from .models import Pokemon
from .forms import PokemonForm
from .services.pokemon_services import load_pokemons

def pokemons(request):
    pokemons = Pokemon.objects.all()
    return render(request, "pokemons/pokemons.html", {"pokemons": pokemons})

def pokemon_details(request, pokemon_id):
    pokemon = get_object_or_404(Pokemon, id=pokemon_id)
    return render(request, "pokemons/pokemon_details.html", {"pokemon": pokemon})

def pokemon_create(request):
    if request.method == "POST":
        form = PokemonForm(request.POST, request.FILES)
        if form.is_valid():
            pokemon = form.save()
            return redirect("pokemon_details", pokemon_id=pokemon.id)
    else:
        form = PokemonForm()

    return render(request, "pokemons/pokemon_form.html", {"form": form})

def pokemon_update(request, pokemon_id):
    pokemon = get_object_or_404(Pokemon, id=pokemon_id)
    if request.method == "POST":
        form = PokemonForm(request.POST, request.FILES, instance=pokemon)
        if form.is_valid():
            form.save()
            return redirect("pokemon_details", pokemon_id=pokemon.id)
    else:
        form = PokemonForm(instance=pokemon)

    return render(request, "pokemons/pokemon_form.html", {"form": form, "pokemon": pokemon})

def pokemon_delete(request, pokemon_id):
    pokemon = get_object_or_404(Pokemon, id=pokemon_id)
    pokemon.delete()
    return redirect("pokemons")

def load_pokemons_view(request):
    message = load_pokemons()
    pokemons = Pokemon.objects.all()
    return render(request, "pokemons/pokemons.html", {"pokemons": pokemons, "message": message})
