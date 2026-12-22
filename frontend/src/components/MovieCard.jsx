import { Link } from "react-router-dom";

export function MovieCard({ movie, actions }) {
  const detailPath =
    typeof movie.streamUrl === "string" &&
    movie.streamUrl.includes("vidsrc-embed.ru/embed/tv/")
      ? `/tv-series/${movie.id}`
      : `/movie/${movie.id}`;

  return (
    <article className="card group">
      <Link to={detailPath} className="block">
        <img
          src={
            movie.poster_path != "" ? movie.poster_path : movie.backdrop_path
          }
          alt={movie.title}
          className="w-full aspect-square object-cover transition duration-500 group-hover:scale-105"
        />
      </Link>
      <div className="space-y-4 p-5">
        <div>
          <h3 className="text-lg font-semibold text-white">{movie.title}</h3>
          <p className="mt-2 line-clamp-2 text-sm leading-6 text-white/60">
            {movie.overview}
          </p>
        </div>
        <div className="flex flex-wrap justify-between gap-2 text-xs text-white/55">
          <span className="rounded-full bg-white/8 px-3 py-1">
            {Number(movie.vote_average || 0).toFixed(1)} rating
          </span>
          <span className="rounded-full bg-white/8 text-[#ff6b00] px-3 py-1">
            {movie.release_date}
          </span>
        </div>
        {actions}
      </div>
    </article>
  );
}
