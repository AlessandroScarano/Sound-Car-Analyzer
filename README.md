# Sound Car Analyzer

Sound Car Analyzer è una piattaforma pensata per identificare modello, caratteristiche e possibili anomalie di un motore a combustione tramite l'analisi audio. L'applicazione prende ispirazione da servizi come Shazam ma è ottimizzata per segnali provenienti da propulsori automobilistici.

## Obiettivi
- **Classificazione del motore**: riconoscimento del modello o della famiglia di motori basandosi sul profilo acustico.
- **Estrazione delle caratteristiche**: ottenimento di informazioni su regime, stato di salute e stile di guida a partire da indici audio-spettrali.
- **Rilevazione di anomalie**: individuazione di comportamenti fuori norma (colpi in testa, irregolarità di accensione, usura cuscinetti, ecc.).

## Componenti principali
1. **Raccolta dati**: acquisizione delle registrazioni in condizioni controllate, annotazione con metadati (modello, chilometraggio, manutenzioni) e sanificazione del rumore di fondo.
2. **Pipeline di analisi**: pre-elaborazione del segnale, estrazione di feature (MFCC, spettri armonici, ciclicità), classificazione e rilevamento anomalie tramite modelli ibridi (reti neurali + modelli probabilistici).
3. **API backend**: servizio FastAPI che espone endpoint per il caricamento dell'audio e restituisce profili motore e diagnosi.
4. **App mobile/web**: interfaccia utente per la registrazione audio guidata, la consultazione dei risultati e l'integrazione con il registro manutenzioni.

## Stato del repository
Questo repository contiene al momento:
- un prototipo di backend FastAPI con pipeline di analisi stub (`backend/`).
- documentazione architetturale (`docs/`).
- file `requirements.txt` con le dipendenze principali per sviluppo e prototipazione.

## Avvio rapido
1. Creare ed attivare un virtual environment Python 3.10+.
2. Installare le dipendenze: `pip install -r requirements.txt`.
3. (Opzionale ma consigliato) Eseguire uno **smoke test locale**:
   ```bash
   bash scripts/quicktest.sh
   ```
   Il comando crea un file `sample_engine.wav` temporaneo (se non esiste) e lo
   analizza tramite la pipeline Python restituendo il payload JSON con profilo e
   diagnosi simulata.
4. Avviare l'API: `uvicorn backend.main:app --reload`.
5. Effettuare una richiesta `POST /analyze` con un file WAV (`multipart/form-data`).

Per istruzioni dettagliate, varianti e troubleshooting consulta
[docs/testing.md](docs/testing.md).

## Roadmap
- [ ] Raccolta dataset iniziale e definizione linee guida di registrazione.
- [ ] Implementazione reale della pipeline di feature extraction e modelli di machine learning.
- [ ] Addestramento di modelli di classificazione e anomaly detection.
- [ ] Integrazione con app mobile per acquisizione audio guidata.
- [ ] Valutazioni offline e A/B test su flotta pilota.

## Licenza
Da definire in base ai requisiti di progetto.
