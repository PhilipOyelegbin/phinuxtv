from pydantic_settings import BaseSettings, SettingsConfigDict
from redis import Redis

class Settings(BaseSettings):
    app_name: str = "PhinuxTV API"
    tmdb_api_key: str
    vidsrc_embed_base_url: str
    redis_url: str
    items_per_user: int = 50
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    def redis_connect(self):
        try:
            conn = Redis.from_url(self.redis_url, decode_responses=True)
            conn.ping()
            return conn
        except Exception as e:
            raise ConnectionError(f"Failed to connect to Redis: {e}")