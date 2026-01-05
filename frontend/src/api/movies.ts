import { api } from "./client";
import type { Movie, MovieDetail } from "../types/api";

export interface MovieSearchPayload {
  genre?: string;
  actor?: string;
  director?: string;
  year?: number;
}

export const fetchMovies = (payload: MovieSearchPayload) => {
  return api.post<Movie[]>("/movies/search", payload);
};

export const fetchMovieById = (id: string) => {
  return api.get<MovieDetail>(`/movies/${id}`);
};
