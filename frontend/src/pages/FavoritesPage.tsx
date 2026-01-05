import PageContainer from "../components/layout/PageContainer";
import { useFavorites } from "../hooks/useFavorites";

export default function FavoritesPage() {
  const { favorites } = useFavorites();

  return (
    <PageContainer>
      <h1 className="text-2xl font-bold">Favorites</h1>
      {favorites.length === 0 && (
        <p className="text-gray-500 mt-4">No favorites yet.</p>
      )}
      <ul className="mt-4 list-disc ml-6">
        {favorites.map(id => (
          <li key={id}>{id}</li>
        ))}
      </ul>
    </PageContainer>
  );
}
