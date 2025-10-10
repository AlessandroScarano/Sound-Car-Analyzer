"""Applicazione FastAPI per Sound Car Analyzer."""

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import JSONResponse

from .engine_analyzer import EngineSoundAnalyzer

app = FastAPI(title="Sound Car Analyzer", version="0.1.0")
analyzer = EngineSoundAnalyzer()


@app.get("/")
def root() -> dict[str, str]:
    """Endpoint di health-check."""

    return {"status": "ok", "message": "Sound Car Analyzer API"}


@app.post("/analyze")
async def analyze_audio(file: UploadFile = File(...)) -> JSONResponse:
    """Accetta un file audio e restituisce il profilo motore stimato."""

    if file.content_type not in {"audio/wav", "audio/x-wav", "audio/wave"}:
        raise HTTPException(status_code=400, detail="Formato audio non supportato. Caricare un file WAV.")

    audio_bytes = await file.read()

    if not audio_bytes:
        raise HTTPException(status_code=400, detail="File audio vuoto.")

    try:
        result = analyzer.analyze(audio_bytes)
    except RuntimeError as exc:  # librerie mancanti o errori di decodifica
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    payload = {
        "profile": result.profile.__dict__ if result.profile else None,
        "confidence": result.confidence,
        "anomalies": result.anomalies,
        "features": result.features,
    }

    return JSONResponse(content=payload)
