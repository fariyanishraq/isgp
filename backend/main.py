from fastapi import FastAPI
from config.settings import get_settings

settings = get_settings()

app = FastAPI(
    title= settings.project_name,
    version= settings.version
)


@app.get("/")
def read_root():
    return {"Hello": "World"}
