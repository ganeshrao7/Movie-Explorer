export interface Genre {
  id: string;
  name: string;
}

export interface Director {
  id: string;
  name: string;
}

export interface Actor {
  id: string;
  name: string;
}

export interface RatingSummary {
  avg_rating: number;
  total_reviews: number;
}

export interface Movie {
  id: string;
  title: string;
  release_year: number;
  language?: string;
  director: Director;
  genres: Genre[];
  synopsis?: string;
  rating_summary?: RatingSummary;
  poster_url?: string;
  backdrop_url?: string;
  description?: string;
}

export interface CastMember {
  actor_id: string;
  actor_name: string;
  role_name: string;
  billing_order: number;
}

export interface MovieDetail extends Movie {
  cast: CastMember[];
}

export interface ActorDetail extends Actor {
  movies: Pick<Movie, "id" | "title" | "release_year">[];
}

export interface DirectorDetail extends Director {
  movies: Pick<Movie, "id" | "title" | "release_year">[];
}
