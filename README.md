# MedStudy-Core

Tool open source progettato per organizzare, strutturare e sintetizzare appunti universitari, sbobinature e schemi di studio per Medicina e Chirurgia.

## Obiettivo del progetto
Gli studenti di medicina gestiscono enormi moli di materiale frammentato tra PDF, sbobinature e linee guida cliniche. **MedStudy-Core** nasce per standardizzare la preparazione agli esami, permettendo di indicizzare gli argomenti per frequenza d'esame, collegare concetti fisiopatologici e generare schemi di ripasso rapido.

## Funzionalità principali
- **Indicizzazione per frequenza:** Organizza i file di studio dando priorità agli argomenti più richiesti in sede d'esame.
- **Strutturazione clinica:** Suddivide gli appunti in sezioni standard (Eziologia, Fisiopatologia, Clinica, Diagnosi, Terapia).
- **Esportazione leggera:** Converte appunti disordinati in file Markdown puliti e facilmente consultabili.

## Utilizzo
Esegui lo script principale nella cartella contenente i tuoi appunti in formato `.txt` o `.md` per generare automaticamente un indice strutturato:

```bash
python study_organizer.py ./appunti_patologia
