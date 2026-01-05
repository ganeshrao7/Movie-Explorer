import { api } from "./client";

export const fetchActor = (id: string) =>
  api.get(`/actors/${id}`);
