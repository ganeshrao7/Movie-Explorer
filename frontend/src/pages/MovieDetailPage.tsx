import { useParams, Link } from "react-router-dom";
import { useEffect, useState } from "react";
import { fetchMovieById } from "../api/movies";
import PageContainer from "../components/layout/PageContainer";
import type { MovieDetail } from "../types/api";

export default function MovieDetailPage() {
  const { id } = useParams<{ id: string }>();
  const [movie, setMovie] = useState<MovieDetail | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const base_url =
    import.meta.env.IMAGE_BASE_URL || "https://image.tmdb.org/t/p/w300/";

  useEffect(() => {
    let isActive = true;

    setLoading(true);
    setError(null);

    fetchMovieById(id!)
      .then((res) => {
        if (isActive) {
          setMovie(res.data);
        }
      })
      .catch((err) => {
        if (isActive) {
          console.error("Failed to fetch movie:", err);
          setError("Failed to load movie details");
        }
      })
      .finally(() => {
        if (isActive) {
          setLoading(false);
        }
      });

    return () => {
      isActive = false;
    };
  }, [id]);

  if (loading) {
    return (
      <PageContainer>
        <p className="p-6" role="status" aria-live="polite">
          Loading movie details…
        </p>
      </PageContainer>
    );
  }

  if (error) {
    return (
      <PageContainer>
        <p className="p-6 text-red-600">{error}</p>
      </PageContainer>
    );
  }

  if (!movie) return null;

  return (
    <PageContainer>
      {/* Backdrop */}
      {movie.backdrop_url && (
        <div
          className="h-64 md:h-96 rounded-xl mb-6 bg-cover bg-center"
          style={{ backgroundImage: `url(${movie.backdrop_url})` }}
          role="img"
          aria-label={`${movie.title} backdrop`}
        />
      )}

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {/* Poster */}
        {movie.poster_url && (
          <img
            src={base_url + movie.poster_url}
            alt={`${movie.title} poster`}
            className="rounded-xl shadow-md w-full"
          />
        )}

        {/* Main Content */}
        <div className="md:col-span-2 space-y-4">
          <header>
            <h1 className="text-3xl font-bold">{movie.title}</h1>
            <p className="text-gray-500">
              {movie.release_year}
              {movie.language && ` • ${movie.language}`}
            </p>
          </header>

          {/* Director */}
          <p>
            <span className="text-gray-600">Director:</span>{" "}
            <Link
              className="text-blue-600 underline"
              to={`/directors/${movie.director.id}`}
            >
              {movie.director.name}
            </Link>
          </p>

          {/* Synopsis */}
          {movie.synopsis && (
            <section aria-labelledby="synopsis-heading" className="mt-4">
              <h2 id="synopsis-heading" className="font-semibold text-xl">
                Synopsis
              </h2>

              <p className="leading-relaxed text-gray-700">{movie.synopsis}</p>
            </section>
          )}

          {/* Genres */}
          {movie.genres.length > 0 && (
            <section aria-labelledby="genres-heading">
              <h2 id="genres-heading" className="font-semibold">
                Genres
              </h2>
              <ul className="flex flex-wrap gap-2 mt-1">
                {movie.genres.map((g) => (
                  <li
                    key={g.id}
                    className="bg-gray-200 px-2 py-1 rounded text-sm"
                  >
                    {g.name}
                  </li>
                ))}
              </ul>
            </section>
          )}

          {/* Rating */}
          {movie.rating_summary && (
            <p
              className="text-lg"
              aria-label={`Average rating ${movie.rating_summary.avg_rating} out of 10`}
            >
              ⭐{" "}
              <span className="font-semibold">
                {movie.rating_summary.avg_rating}
              </span>{" "}
              <span className="text-gray-500">
                ({movie.rating_summary.total_reviews} reviews)
              </span>
            </p>
          )}

          {/* Description */}
          {movie.description && (
            <section aria-labelledby="description-heading">
              <h2 id="description-heading" className="font-semibold text-xl">
                Overview
              </h2>
              <p className="leading-relaxed text-gray-800">
                {movie.description}
              </p>
            </section>
          )}

          {/* Cast */}
          {movie.cast.length > 0 && (
            <section aria-labelledby="cast-heading">
              <h2 id="cast-heading" className="font-semibold text-xl">
                Cast
              </h2>
              <ul className="space-y-1">
                {movie.cast.map((c) => (
                  <li key={c.actor_id}>
                    <Link
                      className="text-blue-600 underline"
                      to={`/actors/${c.actor_id}`}
                    >
                      {c.actor_name}
                    </Link>{" "}
                    — {c.role_name}
                  </li>
                ))}
              </ul>
            </section>
          )}
        </div>
      </div>
    </PageContainer>
  );
}
