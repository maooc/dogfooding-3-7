class Settings:
    SECRET_KEY = "your-secret-key-change-in-production-please-keep-it-safe"
    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7


settings = Settings()
