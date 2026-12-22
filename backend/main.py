import os
from functools import lru_cache
from fastapi import FastAPI, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from config import Settings
from modules.movie import get_movie_recommendations, get_popular_movies, get_now_playing_movies, get_upcoming_movies, get_top_rated_movies, get_movie_by_id, get_movie_recommendations, search_movies, get_popular_series, get_series_by_id, search_series, get_series_recommendations

app = FastAPI(
    title="PhinuxTV API",
    description="Movie and TV series streaming API for browsing and recommendations.",
    docs_url="/server-docs",
    redoc_url="/server-redoc",
    contact= {
        "name": "Philip Oyelegbin",
        "email": "philip@oyelegbin.name.ng",
        "url": "https://philip.oyelegbin.name.ng",
    },
    servers= [
        {
            "url": "http://localhost:8000",
            "description": "Local development server"
        },
        {
            "url": "https://api-phinuxtv.vercel.app",
            "description": "Production server"
        }
    ]
)
origins = [
    "http://localhost:5173",
    "https://phinuxtv.netlify.app",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
router = APIRouter(prefix="/api/v1")

@lru_cache
def get_settings():
    return Settings()

@router.get("/health", tags=["Health"])
async def health():
    return {"status": "Ok", "message": "Server is healthy", "uptime": os.times().elapsed}

@router.get("/movies", tags=["Movies"])
async def view_movies(title: str = "", page: str = "1"):
    return await search_movies(title, page, settings=get_settings())

@router.get("/movies/popular", tags=["Movies"])
async def view_popular_movies(page: str = "1"):
    return await get_popular_movies(page, settings=get_settings())

@router.get("/movies/now-playing", tags=["Movies"])
async def view_now_playing_movies(page: str = "1"):
    return await get_now_playing_movies(page, settings=get_settings())


@router.get("/movies/upcoming", tags=["Movies"])
async def view_upcoming_movies(page: str = "1"):
    return await get_upcoming_movies(page, settings=get_settings())

@router.get("/movies/top-rated", tags=["Movies"])
async def view_top_rated_movies(page: str = "1"):
    return await get_top_rated_movies(page, settings=get_settings())

@router.get("/movies/{id}", tags=["Movies"])
async def view_movie_by_id(id: str):
    return await get_movie_by_id(id, settings=get_settings())

@router.get("/movies/{id}/recommendations", tags=["Movies"])
async def view_movie_recommendations(id: str):
    return await get_movie_recommendations(id, settings=get_settings())

@router.get("/tv", tags=["TV"])
async def view_series(title: str = "", page: str = "1"):
    return await search_series(title, page, settings=get_settings())

@router.get("/tv/popular", tags=["TV"])
async def view_popular_series(page: str = "1"):
    return await get_popular_series(page, settings=get_settings())

@router.get("/tv/{id}", tags=["TV"])
async def view_series_by_id(id: str):
    return await get_series_by_id(id, settings=get_settings())

@router.get("/tv/{id}/recommendations", tags=["TV"])
async def view_series_recommendations(id: str):
    return await get_series_recommendations(id, settings=get_settings())

app.include_router(router)
