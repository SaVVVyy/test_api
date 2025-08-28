from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field,PostgresDsn,field_validator,RedisDsn
from typing import Optional
import secrets
class Setting(BaseSettings):
    
    model_config = SettingsConfigDict(
        env_file='env/inner',
        env_file_encoding='utf-8',
        extra='ignore',
        case_sensitive=True
    )
    
    DATABASE_URL : PostgresDsn = Field(
        ...,
        description="URL для подключения к PostgreSQL в формате: postgresql+asyncpg://user:password@host:port/dbname",
        examples=["postgresql+asyncpg://user:pass@localhost:5432/mydb"])
    
    SECRET_KEY: str = Field(
        default_factory=lambda: secrets.token_urlsafe(32),
        description="Секретный ключ для подписи JWT токенов. Минимум 32 символа.",
        min_length=32
    )
    
    ALGORITHM: str = Field(
        default='HS256',
        description="Алгоритм подписи JWT токенов"
    )
    
    REDIS_URL: Optional[RedisDsn] = Field(
        default=None,
        description="URL для подключения к Redis в формате: redis://host:port"
    )
    
    PROJECT_NAME: str = Field(
        default='APi',
        description="Название проекта для документации"
        )
    
    DEBUG: bool = Field(
        default='False',
        description="Режим отладки. Не использовать в production!"
    )
    
    @field_validator("DARABASE_URL",check_fields=False)
    @classmethod
    def validate_database_url(cls,v:PostgresDsn) -> PostgresDsn:
        if "+asyncpg" not in str(v):
            raise ValueError("DATABASE_URL должен использовать asyncpg драйвер: postgresql+asyncpg://...")
        return v
    
    @field_validator("SECRET_KEY",check_fields=False)
    @classmethod
    def validate_secret_key(cls, v: str) -> str:
        """Проверяем, что секретный ключ достаточно длинный"""
        if len(v) < 32:
            raise ValueError("SECRET_KEY должен быть не менее 32 символов для безопасности")
        return v
    
settings = Setting()
    