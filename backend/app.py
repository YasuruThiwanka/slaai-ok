from fastapi import FastAPI, UploadFile, File
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from services.resume_parser import parse_resume
from services.matcher import get_career_paths, match_internships

app = FastAPI()

# Allow all origins for development purposes
origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/upload-cv/")
async def upload_cv(cv: UploadFile = File(...)):
    text = await cv.read()
    try:
        decoded_text = text.decode("utf-8")
    except UnicodeDecodeError:
        decoded_text = text.decode("latin-1", errors="ignore")

    parsed = parse_resume(decoded_text)
    career_paths = get_career_paths(parsed)
    matches = match_internships(parsed)
    return {"parsed": parsed, "career_paths": career_paths, "matches": matches}

# Mount the frontend directory as static files
# This should be mounted after all the API routes
app.mount("/", StaticFiles(directory="frontend", html=True), name="static")


if __name__ == "__main__":
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
