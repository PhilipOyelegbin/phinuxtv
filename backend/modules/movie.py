from fastapi import Depends, HTTPException
import requests
from typing import Annotated
from config import Settings

TMDB_BASE_URL = "https://api.themoviedb.org/3"
IMAGE_BASE_URL = "https://image.tmdb.org/t/p/w780"

def extract_cast_and_director(id: str, api_key: str, type: str = "movie"):
    try:
        casts = []
        resp = requests.get(TMDB_BASE_URL + f"/{type}/{id}/credits", params={"api_key": api_key})
        data = resp.json()
        if data.get("status_code") == 34:
            raise HTTPException(status_code=404, detail=f"{type} not found")

        for cast in data.get("cast", []):
            if cast.get("profile_path"):
                casts.append({
                    "name": cast.get("name"),
                    "profile_path": IMAGE_BASE_URL + cast.get("profile_path"),
                })  

        return {"casts": casts, "director": data.get("crew", [])}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch {type} credits from TMDB API: {e}")

async def search_movies(title: str, page: str, settings: Annotated[Settings, Depends()]):
    try:
        movies = []
        query = {"query": title, "api_key": settings.tmdb_api_key, "page": page}
        if not title:
            return await get_popular_movies(page, settings)

        resp = requests.get(TMDB_BASE_URL + "/search/movie", params=query)
        data = resp.json()
        if data.get("status_code") == 34:
            raise HTTPException(status_code=404, detail="Movie not found")

        for movie in data.get("results", []):
            movies.append({
                "id": movie.get("id"),
                "title": movie.get("title"),
                "overview": movie.get("overview"),
                "release_date": movie.get("release_date"),
                "poster_path": IMAGE_BASE_URL + movie.get("poster_path") if movie.get("poster_path") else None,
                "backdrop_path": IMAGE_BASE_URL + movie.get("backdrop_path") if movie.get("backdrop_path") else None,
                "vote_average": movie.get("vote_average"),
                "vote_count": movie.get("vote_count"),
                "popularity": movie.get("popularity"),
            })

        result = {"data": movies, "page": data.get("page"), "limit": len(movies), "total_pages": data.get("total_pages"), "total_results": data.get("total_results")}
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch popular movies from TMDB API: {e}")
    
async def get_popular_movies(page: str, settings: Annotated[Settings, Depends()]):
    try:
        redis = settings.redis_connect().get(f"popular_movies_page_{page}")
        if redis:
            return eval(redis)
        
        movies = []
        query = {"api_key": settings.tmdb_api_key, "page": page}
        resp = requests.get(TMDB_BASE_URL + "/movie/popular", params=query)
        data = resp.json()
        for movie in data.get("results", []):
            movies.append({
                "id": movie.get("id"),
                "title": movie.get("title"),
                "overview": movie.get("overview"),
                "release_date": movie.get("release_date"),
                "poster_path": IMAGE_BASE_URL + movie.get("poster_path") if movie.get("poster_path") else None,
                "backdrop_path": IMAGE_BASE_URL + movie.get("backdrop_path") if movie.get("backdrop_path") else None,
                "vote_average": movie.get("vote_average"),
                "vote_count": movie.get("vote_count"),
                "popularity": movie.get("popularity"),
            })

        result = {"data": movies, "page": data.get("page"), "limit": len(movies), "total_pages": data.get("total_pages"), "total_results": data.get("total_results")}
        settings.redis_connect().set(f"popular_movies_page_{page}", str(result), ex=14400)
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch popular movies from TMDB API: {e}")

async def get_now_playing_movies(page: str, settings: Annotated[Settings, Depends()]):
    try:
        redis = settings.redis_connect().get(f"now_playing_movies_page_{page}")
        if redis:
            return eval(redis)
        
        movies = []
        resp = requests.get(TMDB_BASE_URL + "/movie/now_playing?api_key=" + settings.tmdb_api_key + "&page=" + page)
        data = resp.json()
        for movie in data.get("results", []):
            movies.append({
                "id": movie.get("id"),
                "title": movie.get("title"),
                "overview": movie.get("overview"),
                "release_date": movie.get("release_date"),
                "poster_path": IMAGE_BASE_URL + movie.get("poster_path") if movie.get("poster_path") else None,
                "backdrop_path": IMAGE_BASE_URL + movie.get("backdrop_path") if movie.get("backdrop_path") else None,
                "vote_average": movie.get("vote_average"),
                "vote_count": movie.get("vote_count"),
                "popularity": movie.get("popularity"),
            })

        result = {"data": movies, "page": data.get("page"), "limit": len(movies), "total_pages": data.get("total_pages"), "total_results": data.get("total_results")}
        settings.redis_connect().set(f"now_playing_movies_page_{page}", str(result), ex=14400)
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch popular movies from TMDB API: {e}")

async def get_upcoming_movies(page: str, settings: Annotated[Settings, Depends()]):
    try:
        redis = settings.redis_connect().get(f"upcoming_movies_page_{page}")
        if redis:
            return eval(redis)
        
        movies = []
        resp = requests.get(TMDB_BASE_URL + "/movie/upcoming?api_key=" + settings.tmdb_api_key + "&page=" + page)
        data = resp.json()
        for movie in data.get("results", []):
            movies.append({
                "id": movie.get("id"),
                "title": movie.get("title"),
                "overview": movie.get("overview"),
                "release_date": movie.get("release_date"),
                "poster_path": IMAGE_BASE_URL + movie.get("poster_path") if movie.get("poster_path") else None,
                "backdrop_path": IMAGE_BASE_URL + movie.get("backdrop_path") if movie.get("backdrop_path") else None,
                "vote_average": movie.get("vote_average"),
                "vote_count": movie.get("vote_count"),
                "popularity": movie.get("popularity"),
            })
        
        result = {"data": movies, "page": data.get("page"), "limit": len(movies), "total_pages": data.get("total_pages"), "total_results": data.get("total_results")}
        settings.redis_connect().set(f"upcoming_movies_page_{page}", str(result), ex=14400)
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch popular movies from TMDB API: {e}")

async def get_top_rated_movies(page: str, settings: Annotated[Settings, Depends()]):
    try:
        redis = settings.redis_connect().get(f"top_rated_movies_page_{page}")
        if redis:
            return eval(redis)
        
        movies = []
        resp = requests.get(TMDB_BASE_URL + "/movie/top_rated?api_key=" + settings.tmdb_api_key + "&page=" + page)
        data = resp.json()
        for movie in data.get("results", []):
            movies.append({
                "id": movie.get("id"),
                "title": movie.get("title"),
                "overview": movie.get("overview"),
                "release_date": movie.get("release_date"),
                "poster_path": IMAGE_BASE_URL + movie.get("poster_path") if movie.get("poster_path") else None,
                "backdrop_path": IMAGE_BASE_URL + movie.get("backdrop_path") if movie.get("backdrop_path") else None,
                "vote_average": movie.get("vote_average"),
                "vote_count": movie.get("vote_count"),
                "popularity": movie.get("popularity"),
            })

        result = {"data": movies, "page": data.get("page"), "limit": len(movies), "total_pages": data.get("total_pages"), "total_results": data.get("total_results")}
        settings.redis_connect().set(f"top_rated_movies_page_{page}", str(result), ex=14400)
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch popular movies from TMDB API: {e}")

async def get_movie_by_id(id: str, settings: Annotated[Settings, Depends()]):    
    try:
        redis = settings.redis_connect().get(f"movie_details_{id}")
        if redis:
            return eval(redis)

        movie_resp = requests.get(TMDB_BASE_URL + "/movie/" + id, params={"api_key": settings.tmdb_api_key, "append_to_response": "videos"})
        data = movie_resp.json()
        if data.get("status_code") == 34:
            raise HTTPException(status_code=404, detail="Movie not found")
        
        credit_resp = extract_cast_and_director(id, settings.tmdb_api_key)

        result = {
            "id": data.get("id"),
            "imdb_id": data.get("imdb_id"),
            "title": data.get("title"),
            "overview": data.get("overview"),
            "release_date": data.get("release_date"),
            "poster_path": IMAGE_BASE_URL + data.get("poster_path") if data.get("poster_path") else None,
            "backdrop_path": IMAGE_BASE_URL + data.get("backdrop_path") if data.get("backdrop_path") else None,
            "vote_average": data.get("vote_average"),
            "vote_count": data.get("vote_count"),
            "stream_url": f"{settings.vidsrc_embed_base_url}/movie/{data.get("imdb_id")}?autoplay=true&colour=00ff9d&pausescreen=true" if "imdb_id" in data else None,
            "spoken_languages": [lang.get("name") for lang in data.get("spoken_languages", [])],
            "genres": [genre.get("name") for genre in data.get("genres", [])],
            "popularity": data.get("popularity"),
            "casts": credit_resp.get("casts", []),
            "director": [crew.get("name") for crew in credit_resp.get("director", []) if crew.get("job") == "Director"]
        }
        settings.redis_connect().set(f"movie_details_{id}", str(result), ex=14400)
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch movie details from TMDB API: {e}")

async def get_movie_recommendations(id: str, settings: Annotated[Settings, Depends()]):    
    try:
        recommendations = [] 
        resp = requests.get(TMDB_BASE_URL + "/movie/" + id + "/recommendations?api_key=" + settings.tmdb_api_key)
        data = resp.json()
        if data.get("status_code") == 34:
            raise HTTPException(status_code=404, detail="Recommendations not found")
        
        for movie in data.get("results", []):
            recommendations.append({
                "id": movie.get("id"),
                "title": movie.get("title"),
                "overview": movie.get("overview"),
                "release_date": movie.get("release_date"),
                "poster_path": IMAGE_BASE_URL + movie.get("poster_path") if movie.get("poster_path") else None,
                "backdrop_path": IMAGE_BASE_URL + movie.get("backdrop_path") if movie.get("backdrop_path") else None,
                "vote_average": movie.get("vote_average"),
                "vote_count": movie.get("vote_count"),
                "popularity": movie.get("popularity"),
            })
        
        return {"data": recommendations, "page": data.get("page"), "limit": len(recommendations), "total_pages": data.get("total_pages"), "total_results": data.get("total_results")}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch popular movies from TMDB API: {e}")

async def search_series(title: str, page: str, settings: Annotated[Settings, Depends()]):
    try:
        series = []
        query = {"query": title, "api_key": settings.tmdb_api_key, "page": page}
        if not title:
            return await get_popular_series(page, settings)

        resp = requests.get(TMDB_BASE_URL + "/search/tv", params=query)
        data = resp.json()
        if data.get("status_code") == 34:
            raise HTTPException(status_code=404, detail="Series not found")

        for movie in data.get("results", []):
            series.append({
                "id": movie.get("id"),
                "title": movie.get("name"),
                "overview": movie.get("overview"),
                "release_date": movie.get("first_air_date"),
                "poster_path": IMAGE_BASE_URL + movie.get("poster_path") if movie.get("poster_path") else None,
                "backdrop_path": IMAGE_BASE_URL + movie.get("backdrop_path") if movie.get("backdrop_path") else None,
                "vote_average": movie.get("vote_average"),
                "vote_count": movie.get("vote_count"),
                "popularity": movie.get("popularity"),
            })

        result = {"data": series, "page": data.get("page"), "limit": len(series), "total_pages": data.get("total_pages"), "total_results": data.get("total_results")}
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch series from TMDB API: {e}")

async def get_popular_series(page: str, settings: Annotated[Settings, Depends()]):
    try:
        redis = settings.redis_connect().get(f"popular_series_page_{page}")
        if redis:
            return eval(redis)
        
        series = []
        query = {"api_key": settings.tmdb_api_key, "page": page}
        resp = requests.get(TMDB_BASE_URL + "/tv/popular", params=query)
        data = resp.json()
        for movie in data.get("results", []):
            series.append({
                "id": movie.get("id"),
                "title": movie.get("name"),
                "overview": movie.get("overview"),
                "release_date": movie.get("first_air_date"),
                "poster_path": IMAGE_BASE_URL + movie.get("poster_path") if movie.get("poster_path") else None,
                "backdrop_path": IMAGE_BASE_URL + movie.get("backdrop_path") if movie.get("backdrop_path") else None,
                "vote_average": movie.get("vote_average"),
                "vote_count": movie.get("vote_count"),
                "popularity": movie.get("popularity"),
            })

        result = {"data": series, "page": data.get("page"), "limit": len(series), "total_pages": data.get("total_pages"), "total_results": data.get("total_results")}
        settings.redis_connect().set(f"popular_series_page_{page}", str(result), ex=14400)
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch popular series from TMDB API: {e}")

async def get_series_by_id(id: str, settings: Annotated[Settings, Depends()]):    
    try:
        redis = settings.redis_connect().get(f"series_details_{id}")
        if redis:
            return eval(redis)

        series_resp = requests.get(TMDB_BASE_URL + "/tv/" + id, params={"api_key": settings.tmdb_api_key})
        data = series_resp.json()
        if data.get("status_code") == 34:
            raise HTTPException(status_code=404, detail="Series not found")
        
        credit_resp = extract_cast_and_director(id, settings.tmdb_api_key, "tv")

        result = {
            "id": data.get("id"),
            "imdb_id": data.get("imdb_id"),
            "title": data.get("name"),
            "overview": data.get("overview"),
            "release_date": data.get("first_air_date"),
            "poster_path": IMAGE_BASE_URL + data.get("poster_path") if data.get("poster_path") else None,
            "backdrop_path": IMAGE_BASE_URL + data.get("backdrop_path") if data.get("backdrop_path") else None,
            "vote_average": data.get("vote_average"),
            "vote_count": data.get("vote_count"),
            "stream_url": f"{settings.vidsrc_embed_base_url}/tv/{data.get("id")}/1/1?autoplay=true&colour=00ff9d&pausescreen=true&autonextepisode=true" if "id" in data else None,
            "seasons": [season.get("season_number") for season in data.get("seasons", []) if season.get("season_number") > 0],
            "spoken_languages": [lang.get("name") for lang in data.get("spoken_languages", [])],
            "genres": [genre.get("name") for genre in data.get("genres", [])],
            "popularity": data.get("popularity"),
            "casts": credit_resp.get("casts", []),
            "director": [crew.get("name") for crew in credit_resp.get("director", []) if crew.get("job") == "Director"]
        }
        settings.redis_connect().set(f"series_details_{id}", str(result), ex=14400)
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch series details from TMDB API: {e}")

async def get_series_recommendations(id: str, settings: Annotated[Settings, Depends()]):    
    try:
        recommendations = [] 
        resp = requests.get(TMDB_BASE_URL + "/tv/" + id + "/recommendations?api_key=" + settings.tmdb_api_key)
        data = resp.json()
        if data.get("status_code") == 34:
            raise HTTPException(status_code=404, detail="Recommendations not found")
        
        for movie in data.get("results", []):
            recommendations.append({
                "id": movie.get("id"),
                "title": movie.get("name"),
                "overview": movie.get("overview"),
                "release_date": movie.get("first_air_date"),
                "poster_path": IMAGE_BASE_URL + movie.get("poster_path") if movie.get("poster_path") else None,
                "backdrop_path": IMAGE_BASE_URL + movie.get("backdrop_path") if movie.get("backdrop_path") else None,
                "vote_average": movie.get("vote_average"),
                "vote_count": movie.get("vote_count"),
                "popularity": movie.get("popularity"),
            })
        
        return {"data": recommendations, "page": data.get("page"), "limit": len(recommendations), "total_pages": data.get("total_pages"), "total_results": data.get("total_results")}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch series recommendations from TMDB API: {e}")
