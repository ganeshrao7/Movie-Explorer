"""seed initial movie explorer data

Revision ID: 725eb8c4200f
Revises: cb507d8ea9e7
Create Date: 2026-01-03 09:49:06.906923

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
import uuid
from datetime import date


# revision identifiers, used by Alembic.
revision: str = '725eb8c4200f'
down_revision: Union[str, Sequence[str], None] = 'cb507d8ea9e7'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade():
    conn = op.get_bind()

    # ------------------
    # GENRES
    # ------------------
    genres = [
        "Action", "Drama", "Sci-Fi", "Thriller", "Crime",
        "Adventure", "Fantasy", "Romance", "Mystery", "Comedy"
    ]

    genre_ids = {}
    for g in genres:
        gid = uuid.uuid4()
        genre_ids[g] = gid
        conn.execute(sa.text("""
            INSERT INTO genres (id, name, description)
            VALUES (:id, :name, :desc)
        """), {"id": gid, "name": g, "desc": f"{g} genre"})


    # ------------------
    # DIRECTORS (REAL)
    # ------------------
    directors = [
        ("Christopher Nolan", "UK", date(1970, 7, 30)),
        ("Steven Spielberg", "USA", date(1946, 12, 18)),
        ("Martin Scorsese", "USA", date(1942, 11, 17)),
        ("Quentin Tarantino", "USA", date(1963, 3, 27)),
        ("James Cameron", "Canada", date(1954, 8, 16)),
        ("Ridley Scott", "UK", date(1937, 11, 30)),
        ("David Fincher", "USA", date(1962, 8, 28)),
        ("Denis Villeneuve", "Canada", date(1967, 10, 3)),
        ("Peter Jackson", "New Zealand", date(1961, 10, 31)),
        ("Francis Ford Coppola", "USA", date(1939, 4, 7)),
    ]

    director_ids = {}
    for name, nation, dob in directors:
        did = uuid.uuid4()
        director_ids[name] = did
        conn.execute(sa.text("""
            INSERT INTO directors (id, name, nationality, birth_date)
            VALUES (:id, :name, :nation, :dob)
        """), {"id": did, "name": name, "nation": nation, "dob": dob})


    # ------------------
    # ACTORS (REAL)
    # ------------------
    actors = [
        "Leonardo DiCaprio", "Brad Pitt", "Morgan Freeman",
        "Christian Bale", "Robert De Niro", "Al Pacino",
        "Tom Hanks", "Matt Damon", "Scarlett Johansson",
        "Natalie Portman", "Keanu Reeves", "Johnny Depp",
        "Christian Bale", "Hugh Jackman", "Ryan Gosling",
        "Emma Stone", "Anne Hathaway", "Kate Winslet",
        "Samuel L. Jackson", "Denzel Washington",
        "Joaquin Phoenix", "Charlize Theron",
        "Mark Ruffalo", "Chris Evans", "Chris Hemsworth",
        "Benedict Cumberbatch", "Robert Downey Jr.",
        "Margot Robbie", "Amy Adams", "Jake Gyllenhaal",
        "Russell Crowe", "Matt McConaughey",
        "Cillian Murphy", "Michael Caine",
        "Gary Oldman", "Tom Hardy", "Paul Rudd",
        "Jeremy Renner", "Zoe Saldana"
    ]

    actor_ids = {}
    for name in actors:
        aid = uuid.uuid4()
        actor_ids[name] = aid
        conn.execute(sa.text("""
            INSERT INTO actors (id, name, nationality)
            VALUES (:id, :name, 'USA')
        """), {"id": aid, "name": name})


    # ------------------
    # MOVIES (REAL)
    # ------------------
    movies = [
        ("Inception", 2010, "Christopher Nolan", ["Sci-Fi", "Thriller"]),
        ("Interstellar", 2014, "Christopher Nolan", ["Sci-Fi", "Drama"]),
        ("The Dark Knight", 2008, "Christopher Nolan", ["Action", "Crime"]),
        ("Pulp Fiction", 1994, "Quentin Tarantino", ["Crime", "Drama"]),
        ("Fight Club", 1999, "David Fincher", ["Drama", "Thriller"]),
        ("Se7en", 1995, "David Fincher", ["Crime", "Mystery"]),
        ("Titanic", 1997, "James Cameron", ["Romance", "Drama"]),
        ("Avatar", 2009, "James Cameron", ["Sci-Fi", "Adventure"]),
        ("Gladiator", 2000, "Ridley Scott", ["Action", "Drama"]),
        ("The Martian", 2015, "Ridley Scott", ["Sci-Fi", "Adventure"]),
        ("The Godfather", 1972, "Francis Ford Coppola", ["Crime", "Drama"]),
        ("The Godfather Part II", 1974, "Francis Ford Coppola", ["Crime", "Drama"]),
        ("Dune", 2021, "Denis Villeneuve", ["Sci-Fi", "Adventure"]),
        ("Arrival", 2016, "Denis Villeneuve", ["Sci-Fi", "Drama"]),
        ("The Lord of the Rings: The Fellowship of the Ring", 2001, "Peter Jackson", ["Fantasy", "Adventure"]),
        ("The Lord of the Rings: The Two Towers", 2002, "Peter Jackson", ["Fantasy", "Adventure"]),
        ("The Lord of the Rings: The Return of the King", 2003, "Peter Jackson", ["Fantasy", "Adventure"]),
    ]

    movie_ids = {}

    for title, year, director, genres_list in movies:
        mid = uuid.uuid4()
        movie_ids[title] = mid

        conn.execute(sa.text("""
            INSERT INTO movies (
                id, title, release_year, duration_minutes,
                language, director_id
            )
            VALUES (:id, :title, :year, 150, 'English', :director)
        """), {
            "id": mid,
            "title": title,
            "year": year,
            "director": director_ids[director],
        })

        for g in genres_list:
            conn.execute(sa.text("""
                INSERT INTO movie_genres (movie_id, genre_id)
                VALUES (:mid, :gid)
            """), {"mid": mid, "gid": genre_ids[g]})

        # Cast (5 actors per movie)
        cast_names = list(actor_ids.keys())[:5]
        for idx, actor_name in enumerate(cast_names, start=1):
            conn.execute(sa.text("""
                INSERT INTO movie_cast (
                    movie_id, actor_id, role_name, billing_order
                )
                VALUES (:mid, :aid, :role, :order)
            """), {
                "mid": mid,
                "aid": actor_ids[actor_name],
                "role": f"Role {idx}",
                "order": idx,
            })

        # Reviews (5 per movie)
        ratings = [8, 9, 9, 10, 8]
        for i, r in enumerate(ratings):
            conn.execute(sa.text("""
                INSERT INTO movie_reviews (
                    id, movie_id, reviewer_name, rating, review
                )
                VALUES (:id, :mid, :name, :rating, :review)
            """), {
                "id": uuid.uuid4(),
                "mid": mid,
                "name": f"Critic {i+1}",
                "rating": r,
                "review": "Critically acclaimed film.",
            })

        conn.execute(sa.text("""
            INSERT INTO movie_ratings_summary (
                movie_id, avg_rating, total_reviews
            )
            VALUES (:mid, :avg, 5)
        """), {
            "mid": mid,
            "avg": sum(ratings) / len(ratings),
        })


def downgrade():
    conn = op.get_bind()
    conn.execute(sa.text("DELETE FROM movie_ratings_summary"))
    conn.execute(sa.text("DELETE FROM movie_reviews"))
    conn.execute(sa.text("DELETE FROM movie_cast"))
    conn.execute(sa.text("DELETE FROM movie_genres"))
    conn.execute(sa.text("DELETE FROM movies"))
    conn.execute(sa.text("DELETE FROM actors"))
    conn.execute(sa.text("DELETE FROM directors"))
    conn.execute(sa.text("DELETE FROM genres"))