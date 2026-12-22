import { useEffect } from "react";
import { useParams } from "react-router-dom";
import { MovieCard } from "../components/MovieCard";
import { useMovieStore } from "../store/useMovieStore";

export function MoviePage() {
  const { id } = useParams();
  const movie = useMovieStore((state) => state.movie);
  const recommendations = useMovieStore((state) => state.recommendations);
  const isLoading = useMovieStore((state) => state.isLoading);
  const loadMovie = useMovieStore((state) => state.loadMovie);

  useEffect(() => {
    loadMovie(id);
  }, [id, loadMovie]);

  const isEmbedUrl =
    typeof movie?.stream_url === "string" &&
    movie.stream_url.includes("vidsrc");

  if (isLoading || !movie) {
    return (
      <div className="mx-auto max-w-7xl px-4 py-16 text-white/60 sm:px-6 lg:px-8">
        Loading movie...
      </div>
    );
  }

  return (
    <div className="mx-auto max-w-7xl px-4 py-10 sm:px-6 lg:px-8">
      <div className="grid gap-8 lg:grid-cols-[1.1fr_0.9fr]">
        <section className="space-y-5">
          <div className="glass overflow-hidden rounded-[32px] border-white/10">
            {isEmbedUrl ? (
              <iframe
                className="aspect-video w-full bg-black"
                src={movie.stream_url}
                title={`${movie.title} player`}
                loading="lazy"
                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
                allowFullScreen
              />
            ) : (
              <video
                className="aspect-video w-full bg-black"
                controls
                poster={
                  movie.poster_path != ""
                    ? movie.poster_path
                    : movie.backdrop_path
                }
                src={movie.stream_url}
              />
            )}
            <div className="space-y-4 p-6 sm:p-8">
              <div className="flex flex-wrap justify-between items-center gap-3 text-xs uppercase tracking-[0.3em] text-white/45">
                <span>{movie.genres?.join(", ")}</span>
                <span>{movie.release_date}</span>
              </div>
              <div className="flex flex-wrap items-start justify-between gap-4">
                <div>
                  <h1 className="text-3xl font-semibold text-white sm:text-5xl">
                    {movie.title}
                  </h1>
                  <p className="mt-3 max-w-3xl text-sm leading-7 text-white/65 sm:text-base">
                    {movie.overview}
                  </p>
                </div>
                <div className="rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-right">
                  <div className="text-xs uppercase tracking-[0.3em] text-white/45">
                    Rating
                  </div>
                  <div className="text-2xl font-bold text-mint-300">
                    {movie.vote_average}
                  </div>
                </div>
                <div className="rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-right">
                  <div className="text-xs uppercase tracking-[0.3em] text-white/45">
                    Language(s)
                  </div>
                  <div className="text-2xl font-bold text-mint-300">
                    {movie.spoken_languages?.join(", ") || "N/A"}
                  </div>
                </div>
              </div>
            </div>
          </div>
        </section>

        <aside className="space-y-5">
          <div className="glass rounded-[32px] border-white/10 p-6 sm:p-8">
            <div className="text-xs uppercase tracking-[0.3em] text-white/45">
              Cast & Crew
            </div>
            <div className="mt-4 space-y-4 text-sm text-white/70">
              <div>
                <span className="text-white">Director:</span> {movie.director}
              </div>
              <div>
                <span className="text-white">Cast:</span>{" "}
                {movie.casts?.map((cast) => cast.name)?.join(", ")}
              </div>
              <div>
                <span className="text-white">Tags:</span>{" "}
                {movie.genres?.join(", ")}
              </div>
            </div>
          </div>
          <div className="glass rounded-[32px] border-white/10 p-6 sm:p-8">
            <div className="text-xs uppercase tracking-[0.3em] text-white/45">
              Similar Movies
            </div>
            <div className="mt-4 space-y-4">
              {recommendations.map((item) => (
                <MovieCard key={item.id} movie={item} actions={null} />
              ))}
            </div>
          </div>
        </aside>
      </div>
    </div>
  );
}
