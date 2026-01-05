import { useParams, Link } from "react-router-dom";
import { useEffect, useState } from "react";
import { fetchActor } from "../api/actors";
import PageContainer from "../components/layout/PageContainer";
import type { ActorDetail } from "../types/api";

export default function ActorPage() {
  const { id } = useParams<{ id: string }>();
  const [actor, setActor] = useState<ActorDetail | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let isActive = true;

    setLoading(true);
    setError(null);

    fetchActor(id!)
      .then((res) => {
        if (isActive) {
          setActor(res.data);
        }
      })
      .catch((err) => {
        if (isActive) {
          console.error("Failed to fetch actor:", err);
          setError("Failed to load actor details");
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
          Loading actor details…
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

  if (!actor) return null;

  return (
    <PageContainer>
      {/* Actor Header */}
      <header className="flex items-center gap-6 mb-8">
        {/* Avatar (dynamic but deterministic) */}
        <img
          src={`https://i.pravatar.cc/160?u=${actor.id}`}
          alt={`${actor.name} profile`}
          className="rounded-full w-32 h-32 shadow"
        />

        <div>
          <h1 className="text-3xl font-bold">{actor.name}</h1>
          <p className="text-gray-500 mt-1">
            Actor • {actor.movies.length} movies
          </p>
        </div>
      </header>

      {/* Movies Section */}
      <section aria-labelledby="actor-movies-heading">
        <h2
          id="actor-movies-heading"
          className="text-xl font-semibold mb-3"
        >
          Filmography
        </h2>

        {actor.movies.length === 0 ? (
          <p className="text-gray-500">
            No movies available for this actor.
          </p>
        ) : (
          <ul className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-4">
            {actor.movies.map((movie) => (
              <li
                key={movie.id}
                className="bg-white dark:bg-slate-900 border border-gray-200 dark:border-slate-800 rounded-lg p-4 shadow-sm hover:shadow transition"
              >
                <Link
                  to={`/movies/${movie.id}`}
                  className="font-medium text-blue-600 hover:underline focus-visible:outline-none"
                >
                  {movie.title}
                </Link>
                <p className="text-sm text-gray-500 mt-1">
                  {movie.release_year}
                </p>
              </li>
            ))}
          </ul>
        )}
      </section>
    </PageContainer>
  );
}
