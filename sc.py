import html
import re
from pyscript import document


avengers = {
    "Avengers (2012)",
    "Avengers Age of Ultron (2015)",
    "Avengers Infinity War (2018)",
    "Avengers Endgame (2019)",
}

magic = {
    "Doctor Strange (2016)",
    "Doctor Strange Multiverse of Madness (2022)",
}

iron = {
    "Iron Man (2008)",
    "Iron Man 2 (2010)",
    "Iron Man 3 (2013)",
}

spider = {
    "Spiderman (2000)",
    "Spiderman 2 (2004)",
    "Spiderman 3 (2007)",
    "Spider-Man Homecoming (2017)",
    "Spiderman Far From Home (2018)",
    "Spiderman No Way Home (2019)",
}

series = {"WandaVision (2021)"}

added = set()


def year_of(movie):
    return movie[-5:-1] if movie.endswith(")") else "9999"


def all_movies():
    return avengers | magic | iron | spider | series | added


def card(movie):
    if " (" in movie:
        name, _, year = movie.rpartition(" (")
    else:
        name, year = movie, ""
    picture = re.sub(r"[^a-z0-9]+", "-", movie.lower()).strip("-")

    # posters already have the title printed on them; only movies you add
    # yourself (placeholder picture) need a text caption
    caption = ""
    if movie in added:
        caption = f"<strong>{html.escape(name)}</strong><span>{html.escape(year.rstrip(')'))}</span>"

    return f"""
        <div class="poster" title="{html.escape(movie)}">
            <img src="images/{picture}.png" alt="{html.escape(movie)}" loading="lazy"
                 onerror="this.onerror=null;this.src='images/placeholder.png'">
            {caption}
        </div>
    """


def show_members():
    movies = sorted(all_movies(), key=lambda m: (year_of(m), m))
    cards = "".join(map(card, movies))

    document.getElementById("members").innerHTML = f"""
        <h3>All movies:</h3>
        <div class="posters">{cards}</div>
        <h3>Total movies: {len(movies)}</h3>
    """


def show_message(text):
    document.getElementById("message").innerHTML = text


def add_member(event):
    title = document.getElementById("title").value.strip()
    year = document.getElementById("year").value.strip()

    if not title:
        show_message("Please enter a movie title.")
        return

    if year and not (year.isdigit() and len(year) == 4):
        show_message("Year must be 4 digits, e.g. 2019.")
        return

    full_name = f"{title} ({year})" if year else title

    existing = {simple_key(m) for m in all_movies()}
    if simple_key(full_name) in existing:
        show_message(f"{html.escape(full_name)} is already in the library.")
        return

    added.add(full_name)
    show_message("")
    show_members()

    document.getElementById("title").value = ""
    document.getElementById("year").value = ""


def simple_key(text):
    return re.sub(r"[^a-z0-9]", "", text.lower())


show_members()
