import { useState } from "react";
import { useMovies } from "../hooks/useMovies";
import MovieCard from "../components/movies/MovieCard";
import MovieFilters from "../components/movies/MovieFilters";
import PageContainer from "../components/layout/PageContainer";
import EmptyState from "../components/ui/EmptyState";
import type { MovieSearchPayload } from "../api/movies";

export default function MoviesPage() {
  const [filters, setFilters] = useState<MovieSearchPayload>({});

  const { movies, loading, error } = useMovies(filters);

  return (
    <PageContainer>
      {/* ================= HERO ================= */}
      <section
        className="relative mb-10 rounded-2xl overflow-hidden bg-gradient-to-r from-gray-900 to-gray-700 text-white"
        aria-labelledby="movies-hero-heading"
      >
        <div
          className="absolute inset-0 opacity-30 bg-cover bg-center"
          style={{
            backgroundImage:
              "url(https://images.unsplash.com/photo-1524985069026-dd778a71c7b4)",
          }}
        />

        <div className="relative p-8 md:p-12 max-w-3xl">
          <h1
            id="movies-hero-heading"
            className="text-3xl md:text-4xl font-bold mb-4"
          >
            Discover Movies Worth Watching
          </h1>

          <p className="text-gray-200 text-lg">
            Explore iconic films, legendary directors, and unforgettable
            performances.
          </p>
        </div>
      </section>

      {/* ================= FILTERS ================= */}
      <section
        className="bg-white dark:bg-gray-900 rounded-xl shadow p-4 mb-8"
        aria-label="Movie filters"
      >
        <MovieFilters onChange={setFilters} />
      </section>

      {/* ================= STATES ================= */}
      {loading && (
        <section
          role="status"
          aria-live="polite"
          aria-label="Loading movies"
          className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 gap-6"
        >
          {Array.from({ length: 10 }).map((_, i) => (
            <div
              key={i}
              className="h-72 rounded-xl bg-gray-200 dark:bg-gray-800 animate-pulse"
            />
          ))}
        </section>
      )}

      {error && (
        <p className="text-red-600 mt-6" role="alert">
          {error}
        </p>
      )}

      {!loading && !error && movies.length === 0 && (
        <EmptyState message="No movies match your filters." />
      )}

      {/* ================= MOVIE GRID ================= */}
      {!loading && !error && movies.length > 0 && (
        <section
          aria-label="Movie list"
          className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 gap-6 mt-6"
        >
          {movies.map((movie) => (
            <MovieCard key={movie.id} movie={movie} />
          ))}
        </section>
      )}
    </PageContainer>
  );
}
