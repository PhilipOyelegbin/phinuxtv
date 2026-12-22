import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { MovieCard } from "../components/MovieCard";
import { api } from "../api/client";

export function TVSeriesDetailPage() {
  const { id } = useParams();
  const [series, setSeries] = useState(null);
  const [recommendations, setRecommendations] = useState([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadSeries() {
      setIsLoading(true);
      setError("");

      try {
        const [series, recommendation] = await Promise.all([
          api.tvSeriesItem(id),
          api.tvRecommendations(id),
        ]);

        setSeries(series);
        setRecommendations(recommendation.data || []);
      } catch (fetchError) {
        setError(fetchError.message);
      } finally {
        setIsLoading(false);
      }
    }

    loadSeries();

    return undefined;
  }, [id]);

  const isEmbedUrl =
    typeof series?.stream_url === "string" &&
    series.stream_url.includes("vidsrc");

  if (isLoading) {
    return (
      <div className="mx-auto max-w-7xl px-4 py-16 text-white/60 sm:px-6 lg:px-8">
        Loading TV series...
      </div>
    );
  }

  if (error || !series) {
    return (
      <div className="mx-auto max-w-7xl px-4 py-16 text-white/60 sm:px-6 lg:px-8">
        {error || "TV series not found."}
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
                src={series.stream_url}
                title={`${series.title} player`}
                loading="lazy"
                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
                allowFullScreen
              />
            ) : (
              <video
                className="aspect-video w-full bg-black"
                controls
                poster={
                  series.poster_path != ""
                    ? series.poster_path
                    : series.backdrop_path
                }
                src={series.stream_url}
              />
            )}
            <div className="space-y-4 p-6 sm:p-8">
              <div className="flex flex-wrap justify-between items-center gap-3 text-xs uppercase tracking-[0.3em] text-white/45">
                <span>{series.genres?.join(", ")}</span>
                <span>{series.release_date}</span>
              </div>
              <div className="flex flex-wrap items-start justify-between gap-4">
                <div>
                  <h1 className="text-3xl font-semibold text-white sm:text-5xl">
                    {series.title}
                  </h1>
                  <p className="mt-3 max-w-3xl text-sm leading-7 text-white/65 sm:text-base">
                    {series.overview}
                  </p>
                </div>
                <div className="rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-right">
                  <div className="text-xs uppercase tracking-[0.3em] text-white/45">
                    Rating
                  </div>
                  <div className="text-2xl font-bold text-mint-300">
                    {series.vote_average}
                  </div>
                </div>
                <div className="rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-right">
                  <div className="text-xs uppercase tracking-[0.3em] text-white/45">
                    Language(s)
                  </div>
                  <div className="text-2xl font-bold text-mint-300">
                    {series.spoken_languages?.join(", ") || "N/A"}
                  </div>
                </div>
                <div className="rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-right">
                  <div className="text-xs uppercase tracking-[0.3em] text-white/45">
                    Seasons
                  </div>
                  <div className="text-2xl font-bold text-mint-300">
                    {series.seasons?.join(", ") || "N/A"}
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
                <span className="text-white">Director:</span>{" "}
                {series.director.length > 0 ? series.director : "N/A"}
              </div>
              <div>
                <span className="text-white">Cast:</span>{" "}
                {series.casts?.map((cast) => cast.name)?.join(", ")}
              </div>
              <div>
                <span className="text-white">Tags:</span>{" "}
                {series.genres?.join(", ")}
              </div>
            </div>
          </div>
          <div className="glass rounded-[32px] border-white/10 p-6 sm:p-8">
            <div className="text-xs uppercase tracking-[0.3em] text-white/45">
              Similar Titles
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
