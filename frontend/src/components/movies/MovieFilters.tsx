import { useState, useEffect } from "react";
import type { MovieSearchPayload } from "../../api/movies";
import { useDebounce } from "../../hooks/useDebounce";

export default function MovieFilters({
  onChange,
}: {
  onChange: (filters: MovieSearchPayload) => void;
}) {
  const [genre, setGenre] = useState("");
  const [actor, setActor] = useState("");
  const [director, setDirector] = useState("");
  const [year, setYear] = useState("");

  // Debounced values
  const dGenre = useDebounce(genre);
  const dActor = useDebounce(actor);
  const dDirector = useDebounce(director);
  const dYear = useDebounce(year);

  useEffect(() => {
    onChange({
      genre: dGenre || undefined,
      actor: dActor || undefined,
      director: dDirector || undefined,
      year: dYear ? Number(dYear) : undefined,
    });
  }, [dGenre, dActor, dDirector, dYear, onChange]);

  return (
    <form
      className="grid grid-cols-1 md:grid-cols-4 gap-4"
      aria-label="Movie filters"
    >
      <label className="flex flex-col text-sm">
        Genre
        <input
          type="text"
          className="border rounded p-2"
          value={genre}
          onChange={(e) => setGenre(e.target.value)}
          placeholder="Sci-Fi"
        />
      </label>

      <label className="flex flex-col text-sm">
        Actor
        <input
          type="text"
          className="border rounded p-2"
          value={actor}
          onChange={(e) => setActor(e.target.value)}
          placeholder="Leonardo DiCaprio"
        />
      </label>

      <label className="flex flex-col text-sm">
        Director
        <input
          type="text"
          className="border rounded p-2"
          value={director}
          onChange={(e) => setDirector(e.target.value)}
          placeholder="Christopher Nolan"
        />
      </label>

      <label className="flex flex-col text-sm">
        Release Year
        <input
          type="number"
          className="border rounded p-2"
          value={year}
          onChange={(e) => setYear(e.target.value)}
          placeholder="2010"
        />
      </label>
    </form>
  );
}
