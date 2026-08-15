import { http } from "./http";
    
export type Paginated<T> = {
  count: number;
  next: string | null;
  previous: string | null;
  results: T[];
};

export type Flight = {
  id: number;
  flight_number: number;
  destination: string;
  status: string;
  departure_time: string;
  create_at: string;
};

export async function listFlightPublicApi() {
  const { data } = await http.get<Paginated<Flight>>("/api/Flight/");
  return data; // { ... , results: [] }
}

export async function listFlightAdminApi() {
  const { data } = await http.get<Paginated<Flight>>("/api/Flight/");
  return data;
}

export async function createFlightApi(payload: Omit<Flight, "id">) {
  const { data } = await http.post<Flight>("/api/Flight/", payload);
  return data;
}

export async function updateFlightApi(id: number, payload: Partial<Flight>) {
  const { data } = await http.put<Flight>(`/api/Flight/${id}/`, payload);
  return data;
}

export async function deleteFlightApi(id: number) {
  await http.delete(`/api/Flight/${id}/`);
}