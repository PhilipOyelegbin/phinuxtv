import { create } from "zustand";
import { api } from "../api/client";

export const useMovieStore = create((set, get) => ({
  catalog: [],
  movie: null,
  recommendations: [],
  isLoading: false,
  error: null,
  searchTerm: "",
  page: 1,
  totalPages: 1,
  totalResults: 0,
  loadCatalog: async (search = "", page = 1) => {
    const nextPage = Number(page) > 0 ? Number(page) : 1;
    set({
      isLoading: true,
      error: null,
      searchTerm: search,
      page: nextPage,
    });

    try {
      const movies = await api.movies(search, nextPage);
      set({
        catalog: movies.data,
        isLoading: false,
        page: movies.page,
        totalPages: movies.total_pages,
        totalResults: movies.total_results,
      });
    } catch (error) {
      set({ isLoading: false, error: error.message });
    }
  },
  goToPage: async (page) => {
    const { searchTerm, loadCatalog } = get();
    return loadCatalog(searchTerm, page);
  },
  loadMovie: async (id) => {
    set({ isLoading: true, error: null });

    try {
      const [movie, movies] = await Promise.all([
        api.movie(id),
        api.recommendations(id),
      ]);

      set({ movie, recommendations: movies.data, isLoading: false });
    } catch (error) {
      set({ isLoading: false, error: error.message });
    }
  },
  watchMovie: async (id, payload = {}) => {
    await api.watch(id, payload);
    await get().loadHistory();
  },
}));
