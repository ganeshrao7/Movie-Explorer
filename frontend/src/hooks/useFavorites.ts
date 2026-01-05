import { useState } from "react";

const KEY = "favorites";

export function useFavorites() {
  const [favorites, setFavorites] = useState<string[]>(
    JSON.parse(localStorage.getItem(KEY) || "[]")
  );

  const toggleFavorite = (id: string) => {
    const updated = favorites.includes(id)
      ? favorites.filter(f => f !== id)
      : [...favorites, id];

    setFavorites(updated);
    localStorage.setItem(KEY, JSON.stringify(updated));
  };

  return { favorites, toggleFavorite };
}
