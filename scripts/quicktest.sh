#!/usr/bin/env bash
set -euo pipefail

AUDIO_FILE=${1:-sample_engine.wav}

if [ ! -f "$AUDIO_FILE" ]; then
  python - "$AUDIO_FILE" <<'PY'
import numpy as np
import soundfile as sf
import pathlib
import sys

sr = 44_100
seconds = 2
frequency = 120

t = np.linspace(0, seconds, int(sr * seconds), endpoint=False)
waveform = 0.3 * np.sin(2 * np.pi * frequency * t)

output = pathlib.Path(sys.argv[1]).resolve()
sf.write(output, waveform, sr)
print(f"File di test generato: {output}")
PY
else
  echo "Uso file esistente: ${AUDIO_FILE}"
fi

python -m backend.engine_analyzer.pipeline "$AUDIO_FILE"
