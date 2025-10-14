# Guida al testing del prototipo

Questa guida spiega come verificare rapidamente che il prototipo del backend funzioni
utilizzando sia gli endpoint HTTP sia la pipeline locale.

## 1. Preparazione dell'ambiente

1. Creare ed attivare un virtual environment Python 3.10+.
2. Installare le dipendenze di progetto:
   ```bash
   pip install -r requirements.txt
   ```

## 2. Generare un file audio di esempio

Se non si dispone di una registrazione reale, è possibile generare un tono sinusoidale
(dura ~2s) con il seguente comando:

```bash
python - <<'PY'
import numpy as np
import soundfile as sf
import pathlib

sr = 44_100
seconds = 2
frequency = 120  # Hz, simula il minimo di un motore

t = np.linspace(0, seconds, int(sr * seconds), endpoint=False)
waveform = 0.3 * np.sin(2 * np.pi * frequency * t)

output = pathlib.Path("sample_engine.wav")
sf.write(output, waveform, sr)
print(f"File di test generato: {output.resolve()}")
PY
```

## 3. Testare l'API FastAPI

1. Avviare il server di sviluppo:
   ```bash
   uvicorn backend.main:app --reload
   ```
2. Inviare il file di esempio tramite `curl` in un nuovo terminale:
   ```bash
   curl -X POST "http://127.0.0.1:8000/analyze" \
        -H "accept: application/json" \
        -F "file=@sample_engine.wav;type=audio/wav"
   ```
3. Dovrebbe essere restituito un JSON con profilo, confidenza, feature e anomalie.

## 4. Testare la pipeline da linea di comando

È anche possibile evitare l'API e richiamare direttamente la pipeline:

```bash
python -m backend.engine_analyzer.pipeline sample_engine.wav
```

L'output mostrerà lo stesso payload JSON prodotto dall'endpoint `/analyze`.

### Alternativa rapida

Per ottenere lo stesso risultato con un solo comando si può usare lo script di
supporto incluso nel repository:

```bash
bash scripts/quicktest.sh            # crea sample_engine.wav (se manca) e lancia la pipeline
bash scripts/quicktest.sh miofile.wav  # analizza un file personalizzato già presente
```

## 5. Pulizia

Quando il test è terminato è possibile eliminare il file temporaneo:

```bash
rm sample_engine.wav
```

In caso di problemi assicurarsi che `librosa` e `soundfile` siano stati installati
correttamente e che il file WAV sia in formato PCM lineare.
