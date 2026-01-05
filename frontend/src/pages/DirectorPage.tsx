import { useParams, Link } from "react-router-dom";
import { useEffect, useState, useRef } from "react";
import PageContainer from "../components/layout/PageContainer";
import { api } from "../api/client";

export default function DirectorPage() {
  const { id } = useParams();
  const [director, setDirector] = useState<any>(null);
  const hasFetchedRef = useRef(false);

  useEffect(() => {
    if (hasFetchedRef.current) return;

    hasFetchedRef.current = true;

    api.get(`/directors/${id}`).then((res) => setDirector(res.data));
  }, [id]);

  if (!director) return <p className="p-6">Loading...</p>;

  return (
    <PageContainer>
      <h1 className="text-3xl font-bold">{director.name}</h1>

      <h2 className="mt-4 font-semibold">Movies Directed</h2>
      <ul className="list-disc ml-6">
        {director.movies?.map((m: any) => (
          <li key={m.id}>
            <Link to={`/movies/${m.id}`} className="text-blue-600 underline">
              {m.title}
            </Link>
          </li>
        ))}
      </ul>
    </PageContainer>
  );
}
