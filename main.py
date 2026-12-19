from fastapi import FastAPI
from fastapi.responses import FileResponse, PlainTextResponse
from fastapi.staticfiles import StaticFiles


app = FastAPI()

app.mount("/static", StaticFiles(directory="public"), name="static")


@app.get("/")
async def serve_home():
    return FileResponse("index.html")


@app.api_route("/ads.txt", methods=["GET", "HEAD"])
async def ads_txt():
    return PlainTextResponse(
        "google.com, pub-1947287610112705, DIRECT, f08c47fec0942fa0"
    )
