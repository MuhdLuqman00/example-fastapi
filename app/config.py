from pydantic_settings import BaseSettings


class Settings(BaseSettings): # settings for environment variables (validation) 
    database_hostname: str
    database_port: str
    database_password: str
    database_name: str
    database_username: str
    secret_key: str
    algorithm: str
    access_token_expire_minutes: int

    class Config:
        env_file = ".env"  # specify the .env file location
        case_sensitive = False
