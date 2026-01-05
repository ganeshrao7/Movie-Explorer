import { api } from "./client";

export const fetchGenres = () =>
  api.get("/genres");
