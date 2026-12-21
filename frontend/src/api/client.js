const API_URL = import.meta.env.VITE_API_URL;

async function request(path, options = {}) {
  const headers = {
    "Content-Type": "application/json",
  };

  const response = await fetch(`${API_URL}${path}`, {
    ...options,
    headers,
  });

  const data = await response.json().catch(() => ({}));

  if (!response.ok) {
    throw new Error(data.message || "Request failed");
  }

  return data;
}

export const api = {
  movies: (search = "", page = 1) => {
    const params = new URLSearchParams();
    if (search) {
      params.set("title", search);
    }
    params.set("page", String(page));
    const query = params.toString();

    return request(`/movies${query ? `?${query}` : ""}`);
  },
  tvSeries: (search = "", page = 1) => {
    const params = new URLSearchParams();
    if (search) {
      params.set("title", search);
    }
    params.set("page", String(page));
    const query = params.toString();

    return request(`/tv${query ? `?${query}` : ""}`);
  },
  tvSeriesItem: (id) => request(`/tv/${id}`),
  nowPlayingMovies: (page = 1) => request(`/movies/now-playing?page=${page}`),
  upcomingMovies: (page = 1) => request(`/movies/upcoming?page=${page}`),
  popularMovies: (page = 1) => request(`/movies/popular?page=${page}`),
  topRatedMovies: (page = 1) => request(`/movies/top-rated?page=${page}`),
  movie: (id) => request(`/movies/${id}`),
  recommendations: (id) => request(`/movies/${id}/recommendations`),
  tvRecommendations: (id) => request(`/tv/${id}/recommendations`),
  watch: (id, payload = {}) =>
    request(`/movies/${id}/watch`, {
      method: "POST",
      body: JSON.stringify(payload),
    }),
};
