"""FastAPI app for resume screening."""

import uvicorn
from fastapi import FastAPI, File, Form, UploadFile

from resumescreener.parser import extract_text
from resumescreener.screener import rank_batch

app = FastAPI(title="resume-screener", version="0.1.0")


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/screen")
async def screen_one(
    file: UploadFile = File(...),
    criteria: str = Form(...),
):
    data = await file.read()
    text = extract_text(file.filename or "cv.txt", data)
    results = rank_batch([(file.filename or "cv.txt", text)], criteria)
    r = results[0]
    return {
        "filename": r.filename,
        "score": r.score,
        "matched": r.matched,
        "summary": r.summary,
    }


@app.post("/screen/bulk")
async def screen_bulk(
    files: list[UploadFile] = File(...),
    criteria: str = Form(...),
):
    items = []
    for f in files:
        data = await f.read()
        name = f.filename or "cv.txt"
        items.append((name, extract_text(name, data)))

    results = rank_batch(items, criteria)
    return {
        "count": len(results),
        "rankings": [
            {
                "filename": r.filename,
                "score": r.score,
                "matched": r.matched,
                "summary": r.summary,
            }
            for r in results
        ],
    }


def run():
    uvicorn.run("resumescreener.main:app", host="0.0.0.0", port=8000, reload=False)


if __name__ == "__main__":
    run()
