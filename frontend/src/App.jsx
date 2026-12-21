import { Navigate, Route, Routes } from "react-router-dom";
import { BrowsePage } from "./pages/BrowsePage";
import { MoviesPage } from "./pages/MoviesPage";
import { TVSeriesPage } from "./pages/TVSeriesPage";
import { TVSeriesDetailPage } from "./pages/TVSeriesDetailPage";
import { MoviePage } from "./pages/MoviePage";
import { AppShell } from "./components/AppShell";

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<AppShell />}>
        <Route index element={<BrowsePage />} />
        <Route path="movies" element={<MoviesPage />} />
        <Route path="tv-series" element={<TVSeriesPage />} />
        {/* <Route path="sports" element={<TVSeriesPage />} /> */}
        <Route path="tv-series/:id" element={<TVSeriesDetailPage />} />
        <Route path="movie/:id" element={<MoviePage />} />
      </Route>
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}
