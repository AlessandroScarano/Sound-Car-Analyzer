# Sound Car Analyzer

Sound Car Analyzer è un progetto pensato per raccogliere, analizzare e visualizzare i dati acustici generati da veicoli in differenti condizioni di esercizio. L'obiettivo è fornire strumenti utili per tecnici e appassionati che vogliono comprendere meglio il comportamento sonoro di motori, scarichi e componenti meccaniche, individuando eventuali anomalie e monitorando l'efficacia di interventi di manutenzione o elaborazione.

## Caratteristiche principali
- **Acquisizione dati flessibile**: supporto a diverse sorgenti audio (registrazioni in pista, microfoni da officina, file WAV/FLAC).
- **Analisi del segnale**: calcolo di spettri di frequenza, identificazione di picchi caratteristici e confronto tra sessioni.
- **Dashboard interattiva**: visualizzazione di grafici temporali e spettrali, con possibilità di filtrare e annotare eventi rilevanti.
- **Report esportabili**: generazione di report PDF/HTML con riepiloghi e visualizzazioni per condividere i risultati dell'analisi.

## Architettura del progetto
Il progetto è organizzato per consentire l'integrazione di moduli indipendenti:
- `data_ingestion/`: gestione delle fonti audio e normalizzazione dei segnali.
- `signal_processing/`: pipeline di analisi basate su algoritmi DSP e modelli di machine learning leggeri.
- `ui/`: interfaccia per la consultazione dei dati (web o desktop, a seconda della configurazione scelta).
- `reports/`: template e script per l'esportazione dei risultati.

> **Nota:** Alcune directory potrebbero non essere ancora presenti nel repository; verranno popolate progressivamente durante lo sviluppo.

## Requisiti
- Python 3.11+
- librerie principali: `numpy`, `scipy`, `librosa`, `pandas`, `plotly`
- opzionale: `tensorflow` o `pytorch` per modelli predittivi avanzati

Per installare le dipendenze principali è possibile utilizzare:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Esecuzione
1. Posizionare i file audio da analizzare nella cartella `data/inputs`.
2. Eseguire lo script di ingestione per generare il dataset normalizzato:
   ```bash
   python -m data_ingestion.ingest --input data/inputs --output data/processed
   ```
3. Avviare la pipeline di analisi:
   ```bash
   python -m signal_processing.pipeline --config configs/default.yaml
   ```
4. Lanciare l'interfaccia grafica/web per visualizzare i risultati:
   ```bash
   streamlit run ui/dashboard.py
   ```

## Roadmap
- [ ] Implementazione delle routine di preprocessing audio.
- [ ] Creazione di un motore di rilevamento anomalie basato su machine learning.
- [ ] Integrazione con API REST per l'invio dei risultati a servizi esterni.
- [ ] Documentazione completa delle API e dei formati dati.

## Contributi
I contributi sono benvenuti! Apri una issue per proporre nuove funzionalità o segnalare bug. Per contribuire:
1. Effettua un fork del repository.
2. Crea un branch descrittivo (`feature/nuova-funzionalita`).
3. Invia una pull request con una descrizione chiara delle modifiche.

## Licenza
Questo progetto è distribuito sotto licenza MIT. Consulta il file `LICENSE` (in fase di aggiunta) per i dettagli.
