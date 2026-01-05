from sqlalchemy import text
from sqlalchemy.orm import Session


def update_movie_rating_summary(db: Session, movie_id: str):
    stats = db.execute(
        text("""
            SELECT COUNT(*) AS total, AVG(rating)::numeric(3,2) AS avg
            FROM movie_reviews
            WHERE movie_id = :movie_id
        """),
        {"movie_id": movie_id}
    ).fetchone()

    db.execute(
        text("""
            INSERT INTO movie_ratings_summary (movie_id, avg_rating, total_reviews)
            VALUES (:movie_id, :avg, :total)
            ON CONFLICT (movie_id)
            DO UPDATE SET
                avg_rating = EXCLUDED.avg_rating,
                total_reviews = EXCLUDED.total_reviews
        """),
        {
            "movie_id": movie_id,
            "avg": stats.avg or 0,
            "total": stats.total,
        }
    )
