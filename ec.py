import html
import re
from pyscript import document


movie_list = [
    "Spiderman (2000)",
    "Spiderman 2 (2004)",
    "Spiderman 3 (2007)",
    "Iron Man (2008)",
    "Iron Man 2 (2010)",
    "Avengers (2012)",
    "Iron Man 3 (2013)",
    "Avengers Age of Ultron (2015)",
    "Doctor Strange (2016)",
    "Spider-Man Homecoming (2017)",
    "Avengers Infinity War (2018)",
    "Spiderman Far From Home (2018)",
    "Avengers Endgame (2019)",
    "Spiderman No Way Home (2019)",
    "WandaVision (2021)",
    "Doctor Strange Multiverse of Madness (2022)",
]


def simple(text):
    
    return re.sub(r"[^a-z0-9]", "", text.lower())


def find_movie(event):
    typed = document.getElementById("title").value.strip()
    key = simple(typed)
    result = document.getElementById("result")

    if not key:
        result.innerHTML = "Please enter a movie title."
        return

    found = next((movie for movie in movie_list if key in simple(movie)), None)

    if found:
        result.innerHTML = f"<strong>{html.escape(found)}</strong><br>This movie is in the CineCheck list."
    else:
        result.innerHTML = f"{html.escape(typed)} is not in the CineCheck list."
