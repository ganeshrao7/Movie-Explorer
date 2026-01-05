import { createBrowserRouter } from "react-router-dom";
import MoviesPage from "./pages/MoviesPage";
import MovieDetailPage from "./pages/MovieDetailPage";
import ActorPage from "./pages/ActorPage";
import DirectorPage from "./pages/DirectorPage";
import FavoritesPage from "./pages/FavoritesPage";

export const router = createBrowserRouter([
  { path: "/", element: <MoviesPage /> },
  { path: "/movies/:id", element: <MovieDetailPage /> },
  { path: "/actors/:id", element: <ActorPage /> },
  { path: "/directors/:id", element: <DirectorPage /> },
  {
  path: "/favorites",
  element: <FavoritesPage />,
}
]);
