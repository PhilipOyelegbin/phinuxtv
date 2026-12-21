import { Link } from "react-router-dom";

export function MovieCard({ movie, actions }) {
  const detailPath =
    typeof movie.streamUrl === "string" &&
    movie.streamUrl.includes("vidsrc-embed.ru/embed/tv/")
      ? `/tv-series/${movie.id}`
      : `/movie/${movie.id}`;

  return (
    <article className="group overflow-hidden rounded-[28px] border border-white/10 bg-white/5 shadow-2xl shadow-black/20 transition hover:-translate-y-1 hover:border-mint-300/30">
      <Link to={detailPath} className="block">
        <img
          src={movie.poster_path}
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
        <div className="flex flex-wrap gap-2 text-xs text-white/55">
          <span className="rounded-full bg-white/8 text-mint-300 px-3 py-1">
            {movie.release_date}
          </span>
          <span className="rounded-full bg-white/8 px-3 py-1">
            {movie.vote_average} rating
          </span>
        </div>
        {actions}
      </div>
    </article>
  );
}
