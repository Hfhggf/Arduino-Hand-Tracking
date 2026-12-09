# Arduino Hand Tracking

Progetto scolastico di computer vision (2024), rivisitato nel 2026 con assistenza AI. Una webcam rileva le dita della mano e il programma controlla cinque LED indipendenti tramite Arduino.

**Python · OpenCV · MediaPipe · PySerial · Arduino C++**

![Schema digitale dei collegamenti](Arduino-Hand-Tracking/docs/wiring.svg)

## Esplora il progetto

- [Documentazione completa e installazione](Arduino-Hand-Tracking/README.md)
- [Sorgenti originali](Arduino-Hand-Tracking/original/)
- [Applicazione Python aggiornata](Arduino-Hand-Tracking/hand_tracking.py)
- [Logica geometrica delle dita](Arduino-Hand-Tracking/gestures.py)
- [Firmware Arduino aggiornato](Arduino-Hand-Tracking/arduino/hand_tracking/hand_tracking.ino)
- [Test automatici](Arduino-Hand-Tracking/tests/)

## Avvio rapido

Con Python 3.11:

```bash
cd Arduino-Hand-Tracking
python -m pip install -r requirements.txt
python hand_tracking.py --demo
```

La modalità demo richiede una webcam ma non Arduino. Per utilizzare i LED fisici, caricare il firmware aggiornato e avviare `python hand_tracking.py --port COM3`, adattando la porta.

La revisione include un protocollo seriale a cinque bit, stabilizzazione dello stato e spegnimento automatico in caso di perdita della comunicazione. Il collaudo fisico della revisione rimane da effettuare.

Autore del progetto originale: Lorenzo Bernardi.
