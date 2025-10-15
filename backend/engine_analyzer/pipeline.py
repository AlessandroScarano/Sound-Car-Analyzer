"""Pipeline di analisi del suono motore.

Le implementazioni sono stub pensate per essere sostituite da modelli
addestrati su dataset reali.
"""

from __future__ import annotations

from dataclasses import dataclass, field
import io
import importlib
import importlib.util
from typing import Dict, List, Optional

import numpy as np


@dataclass
class EngineProfile:
    """Profilo di un motore noto all'interno del catalogo."""

    label: str
    manufacturer: Optional[str] = None
    displacement_cc: Optional[int] = None
    cylinders: Optional[int] = None


@dataclass
class EngineAnalysisResult:
    """Risultato dell'analisi audio di un motore."""

    profile: Optional[EngineProfile]
    confidence: float
    anomalies: List[str] = field(default_factory=list)
    features: Dict[str, float] = field(default_factory=dict)


class EngineSoundAnalyzer:
    """Classe responsabile dell'elaborazione dei file audio del motore."""

    def __init__(self, sample_rate: int = 44_100) -> None:
        self.sample_rate = sample_rate
        self.catalog = self._load_catalog()

    def analyze(self, audio_bytes: bytes) -> EngineAnalysisResult:
        """Esegue l'intera pipeline di analisi."""

        waveform = self._decode_audio(audio_bytes)
        features = self._extract_features(waveform)
        profile, confidence = self._match_engine(features)
        anomalies = self._detect_anomalies(features)

        return EngineAnalysisResult(
            profile=profile,
            confidence=confidence,
            anomalies=anomalies,
            features=features,
        )

    def _decode_audio(self, audio_bytes: bytes) -> np.ndarray:
        """Converte i byte in array numpy normalizzato."""

        if importlib.util.find_spec("librosa") is None:
            raise RuntimeError(
                "librosa non è installato: impossibile decodificare l'audio. "
                "Installa le dipendenze con `pip install -r requirements.txt`."
            )

        librosa = importlib.import_module("librosa")

        buffer = io.BytesIO(audio_bytes)
        buffer.seek(0)
        try:
            waveform, _ = librosa.load(buffer, sr=self.sample_rate, mono=True)
        except (ValueError, RuntimeError) as exc:
            raise RuntimeError(
                "Impossibile decodificare il file audio. Assicurarsi che sia un WAV PCM."
            ) from exc
        return waveform

    def analyze_file(self, path: str) -> EngineAnalysisResult:
        """Analizza direttamente un file sul filesystem."""

        with open(path, "rb") as handle:
            return self.analyze(handle.read())

    def _extract_features(self, waveform: np.ndarray) -> Dict[str, float]:
        """Estrae feature di base dal segnale audio."""

        if waveform.size == 0:
            raise ValueError("Il segnale audio è vuoto.")

        spectral_centroid = float(np.mean(np.abs(np.fft.rfft(waveform))))
        rms = float(np.sqrt(np.mean(np.square(waveform))))
        zero_cross = float(np.mean(np.abs(np.diff(np.sign(waveform)))))

        return {
            "spectral_centroid": spectral_centroid,
            "rms": rms,
            "zero_crossing_rate": zero_cross,
        }

    def _match_engine(self, features: Dict[str, float]) -> tuple[Optional[EngineProfile], float]:
        """Trova il motore più vicino nel catalogo."""

        if not self.catalog:
            return None, 0.0

        # Stub: assegna un profilo casuale basandosi sull'intensità RMS.
        reference = next(iter(self.catalog.values()))
        confidence = max(0.0, min(1.0, features["rms"] * 10))
        return reference, confidence

    def _detect_anomalies(self, features: Dict[str, float]) -> List[str]:
        """Regole euristiche base per identificare anomalie."""

        anomalies: List[str] = []

        if features["spectral_centroid"] > 1_000_000:
            anomalies.append("Possibile rumore di distribuzione o valvole.")
        if features["rms"] < 0.01:
            anomalies.append("Segnale debole: controllare la qualità della registrazione.")
        if features["zero_crossing_rate"] > 1.0:
            anomalies.append("Irregolarità di accensione rilevata.")

        return anomalies

    def _load_catalog(self) -> Dict[str, EngineProfile]:
        """Carica un catalogo statico di motori conosciuti."""

        return {
            "1.6_TSI": EngineProfile(
                label="1.6 TSI",
                manufacturer="Volkswagen",
                displacement_cc=1_598,
                cylinders=4,
            ),
            "2.0_MJT": EngineProfile(
                label="2.0 Multijet",
                manufacturer="Stellantis",
                displacement_cc=1_956,
                cylinders=4,
            ),
        }


def _format_result(result: EngineAnalysisResult) -> Dict[str, object]:
    """Utility per serializzare il risultato su CLI."""

    return {
        "profile": result.profile.__dict__ if result.profile else None,
        "confidence": result.confidence,
        "anomalies": result.anomalies,
        "features": result.features,
    }


def main() -> None:
    """Entry-point CLI per analizzare un file WAV locale."""

    import argparse
    import json
    import pathlib

    parser = argparse.ArgumentParser(description="Analizza un file audio di motore")
    parser.add_argument("file", type=pathlib.Path, help="Percorso al file WAV da analizzare")
    parser.add_argument(
        "--sample-rate",
        type=int,
        default=44_100,
        help="Frequenza di campionamento target (default: 44100 Hz)",
    )

    args = parser.parse_args()

    if not args.file.exists():
        parser.error(f"Il file {args.file} non esiste.")

    analyzer = EngineSoundAnalyzer(sample_rate=args.sample_rate)
    result = analyzer.analyze_file(str(args.file))

    print(json.dumps(_format_result(result), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
