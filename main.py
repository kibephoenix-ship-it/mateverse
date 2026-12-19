from fastapi import FastAPI
from fastapi.responses import FileResponse


app = FastAPI()


@app.get("/ads.txt")
async def ads_txt():
    return FileResponse("ads.txt", media_type="text/plain")
