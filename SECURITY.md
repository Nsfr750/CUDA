# Politica di Sicurezza

## Versioni supportate

Solo l'ultima release riceve correzioni di sicurezza.

| Versione | Supportata          |
| -------- | ------------------- |
| 1.5.x    | :white_check_mark:  |
| < 1.5    | :x:                 |

## Segnalare una vulnerabilità

Per segnalare una vulnerabilità di sicurezza in CUDA Core Monitor:

- **Email**: [info@tuxxle.org](mailto:info@tuxxle.org)
- **GitHub**: apri una
  [segnalazione privata](https://github.com/Nsfr750/CUDA/security/advisories/new)
  (GitHub Security Advisories)

**Non aprire una issue pubblica** per vulnerabilità non ancora divulgate.

Nella segnalazione includi, se possibile:

- versione dell'applicazione e sistema operativo
- passi per riprodurre il problema
- impatto potenziale e, se disponibile, un proof-of-concept

## Cosa aspettarsi

- Conferma di ricezione entro pochi giorni lavorativi
- Valutazione della segnalazione e, se confermata, una fix nella
  release successiva
- Credit al segnalatore nel changelog, salvo richiesta di anonimato

## Ambito

L'applicazione:

- legge le metriche GPU via NVML/registro Windows (sola lettura)
- contatta `api.github.com` solo su richiesta esplicita
  (controllo aggiornamenti, HTTPS)
- non raccoglie né trasmette dati dell'utente

---

© Copyright 2024-2026 Nsfr750 - All rights reserved.
