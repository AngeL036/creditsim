from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    db_user: str = Field(..., env="DB_USER")
    db_password:str = Field(...,env="DB_PASSWORD")
    db_host: str = Field("localhost", env="DB_HOST")
    db_port: int = Field(3306,env="DB_PORT")
    db_name: str = Field(...,env="DB_NAME")

    @property
    def database_url(self) -> str:
        return(
            f"mysql+pymysql://{self.db_user}:"
            f"{self.db_password}@"
            f"{self.db_host}:"
            f"{self.db_port}/"
            f"{self.db_name}"
        )
    class Config:
        env_file = ".env"
        
settings = Settings()