# Architettura della piattaforma Sound Car Analyzer

Questa piattaforma si compone di tre macro-layer: raccolta dati, elaborazione server-side e applicazioni client.

## 1. Raccolta dati
- **App mobile** (Flutter o React Native) guidata che fornisce istruzioni vocali e visive per registrare correttamente l'audio del motore.
- **Moduli edge** opzionali basati su microcontrollori con microfoni MEMS per flotte o officine.
- **Data lake** (S3/MinIO) dove vengono archiviati file WAV compressi senza perdita e metadati JSON.

## 2. Elaborazione server-side
- **Ingestion service**: normalizza i file, valida il formato e li salva nel data lake.
- **Feature Store**: calcola feature spettrali, temporali e cicliche (MFCC, spettri armonici, roll-off, zero-crossing, envelope) e le indicizza in un database analitico (ad es. PostgreSQL + TimescaleDB).
- **Model Service**: servizio gRPC/REST che ospita modelli di classificazione (es. CNN 1D, Transformers audio) e modelli di anomaly detection (es. autoencoder VAE, Isolation Forest).
- **Monitoring & MLOps**: pipeline Kubeflow/MLFlow per il tracciamento degli esperimenti, il versioning dei modelli e il deployment continuo.

## 3. Applicazioni client
- **Backend API** (FastAPI) che offre endpoint per caricamento audio, consultazione profili motore e suggerimenti di manutenzione.
- **Dashboard web** (Next.js) per flotte/officine con analytics in tempo reale, storico delle analisi e gestione utenti.
- **SDK terze parti** per integrare la diagnostica in soluzioni esistenti.

## Flusso di analisi
1. L'utente registra 20-30 secondi di audio in condizioni controllate.
2. L'audio viene caricato all'API, validato (controllo durata, SNR minimo) e convertito in formato standard (mono, 44.1 kHz).
3. La pipeline di feature extraction genera vettori di rappresentazione multirisoluzione.
4. Il classificatore multi-classe identifica il motore più probabile o la famiglia con probabilità associate.
5. Il modulo di anomaly detection segnala eventuali scostamenti rispetto ai profili nominali e produce descrizioni leggibili.
6. I risultati vengono resi disponibili all'app e salvati per audit/riaddestramento.

## Sicurezza e privacy
- Cifratura in transito (HTTPS/TLS) e a riposo (SSE-S3 o equivalente).
- Pseudonimizzazione degli utenti e gestione del consenso per l'uso dei dati.
- Audit trail e logging centralizzato per tracciare accessi e analisi.

## Scalabilità
- Deployment containerizzato (Docker + Kubernetes) con autoscaling basato su CPU/GPU per l'inferenza.
- Coda di messaggi (Kafka) per gestire carichi di picco e orchestrare la pipeline asincrona.
- CDN per distribuire aggiornamenti del modello e dell'app mobile.
