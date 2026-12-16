# CineCheck

A minimalist movie website built with HTML, CSS and Python (PyScript).

| Page | File | Activity |
|---|---|---|
| Home - Movie Checker | `index.html` + `main.py` | Seatwork 1 |
| Movie List Checker | `element-checker.html` + `ec.py` | Skills Test |
| Movie Library | `movie-library.html` + `sc.py` | Drill 2 |
| Meet the Creator | `meet-the-creator.html` | Project |

All pages share `style.css`.

## Adding your posters
Posters live in `images/` and are named after the movie, in lowercase with dashes, ending in the year
(portrait, about 2:3). The file name is made from the title, e.g. "Iron Man 2 (2010)" -> `iron-man-2-2010.png`.

Library: avengers-2012, avengers-age-of-ultron-2015, avengers-infinity-war-2018, avengers-endgame-2019,
doctor-strange-2016, doctor-strange-multiverse-of-madness-2022, iron-man-2008, iron-man-2-2010, iron-man-3-2013,
spiderman-2000, spiderman-2-2004, spiderman-3-2007, spider-man-homecoming-2017, spiderman-far-from-home-2018,
spiderman-no-way-home-2019, wandavision-2021 (all `.png`)

Upcoming (home page only): avengers-doomsday-2026, avengers-secret-wars-2027

`images/placeholder.png` is shown on the library page for any movie without a poster.

## Publish on GitHub Pages
1. Upload all files (keep `index.html` at the top level) to a repository.
2. Settings > Pages > Deploy from a branch > `main` / root > Save.
3. To test on your computer, run `python -m http.server` here and open http://localhost:8000
