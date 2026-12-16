import html
import re
from pyscript import document


movie_library = [
    "Avengers (2012)",
    "Avengers Age of Ultron (2015)",
    "Avengers Infinity War (2018)",
    "Avengers Endgame (2019)",
    "Doctor Strange (2016)",
    "Spider-Man Homecoming (2017)",
    "WandaVision (2021)",
    "Doctor Strange Multiverse of Madness (2022)",
    "Iron Man (2008)",
    "Iron Man 2 (2010)",
    "Iron Man 3 (2013)",
    "Spiderman (2000)",
    "Spiderman 2 (2004)",
    "Spiderman 3 (2007)",
    "Spiderman Far From Home (2018)",
    "Spiderman No Way Home (2019)",
]


def simple(text):
    # lowercase letters and numbers only, so "spider-man" matches "Spiderman"
    return re.sub(r"[^a-z0-9]", "", text.lower())


def check_movie(event):
    movie_name = document.getElementById("title").value.strip()
    result = document.getElementById("result")
    key = simple(movie_name)

    if not key:
        result.innerHTML = "Please enter a movie title."
        return

    match = ""
    for movie in movie_library:
        name_only = movie.rsplit(" (", 1)[0]
        if key in (simple(movie), simple(name_only)):
            match = movie
            break

    if match:
        picture = re.sub(r"[^a-z0-9]+", "-", match.lower()).strip("-")
        result.innerHTML = (
            f'<div class="hit"><img class="thumb" src="images/{picture}.png" alt=""'
            f' onerror="this.style.display=\'none\'">'
            f"<div><strong>{html.escape(match)}</strong><br>This movie is in the library.</div></div>"
        )
    else:
        result.innerHTML = f"Sorry, {html.escape(movie_name)} is not in the library."
