import type { Movie } from "../../types/api";
import { Link } from "react-router-dom";

const base_url =
  import.meta.env.IMAGE_BASE_URL || "https://image.tmdb.org/t/p/w300/";

export default function MovieCard({ movie }: { movie: Movie }) {
  return (
    <article
      aria-labelledby={`movie-${movie.id}`}
      className="
        group
        overflow-hidden
        rounded-xl
        bg-white
        dark:bg-slate-900
        border
        border-gray-200
        dark:border-slate-800
        shadow-sm
        hover:shadow-lg
        transition
        focus-within:ring-2
        focus-within:ring-blue-500
      "
    >
      {/* Poster */}
      {movie.poster_url ? (
        <img
          src={base_url + movie.poster_url}
          alt={`${movie.title} poster`}
          loading="lazy"
          className="
            h-72
            w-full
            object-cover
            transition-transform
            duration-300
            group-hover:scale-[1.02]
          "
        />
      ) : (
        <div className="h-72 w-full bg-gray-200 dark:bg-slate-800 flex items-center justify-center text-gray-500">
          No Image
        </div>
      )}

      {/* Content */}
      <div className="p-4 space-y-2">
        {/* Title */}
        <h2
          id={`movie-${movie.id}`}
          className="text-lg font-semibold leading-snug"
        >
          <Link
            to={`/movies/${movie.id}`}
            className="
              text-gray-900
              dark:text-slate-100
              hover:underline
              focus-visible:outline-none
            "
          >
            {movie.title}
          </Link>
        </h2>

        {/* Meta */}
        <p className="text-sm text-gray-600 dark:text-slate-400">
          {movie.release_year}
          {movie.language && ` • ${movie.language}`}
        </p>

        {/* Director */}
        {movie.director && (
          <p className="text-sm">
            <span className="text-gray-600 dark:text-slate-400">Director:</span>{" "}
            <span className="font-medium text-gray-900 dark:text-slate-200">
              {movie.director.name}
            </span>
          </p>
        )}

        {/* Rating */}
        {movie.rating_summary && (
          <p
            className="text-sm text-gray-700 dark:text-slate-300"
            aria-label={`Average rating ${movie.rating_summary.avg_rating} out of 10`}
          >
            ⭐{" "}
            <span className="font-medium">
              {movie.rating_summary.avg_rating}
            </span>
            <span className="text-gray-500 dark:text-slate-400"> / 10</span>
          </p>
        )}
      </div>
    </article>
  );
}
