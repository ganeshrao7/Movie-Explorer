import { useEffect, useState } from "react";
import { fetchMovies,type MovieSearchPayload } from "../api/movies";
import type { Movie } from "../types/api";

export function useMovies(filters: MovieSearchPayload) {
  const [movies, setMovies] = useState<Movie[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let isMounted = true;

    setLoading(true);
    setError(null);

    fetchMovies(filters)
      .then((res) => {
        if (isMounted) {
          setMovies(res.data);
        }
      })
      .catch(() => {
        if (isMounted) {
          setError("Failed to load movies");
        }
      })
      .finally(() => {
        if (isMounted) {
          setLoading(false);
        }
      });

    return () => {
      isMounted = false;
    };
  }, [
    filters.genre,
    filters.actor,
    filters.director,
    filters.year,
  ]);

  return { movies, loading, error };
}
