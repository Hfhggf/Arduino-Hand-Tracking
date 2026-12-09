# Arduino Hand Tracking

Progetto scolastico di computer vision: controllo indipendente di cinque LED attraverso i movimenti delle dita rilevati dalla webcam. I sorgenti originali sono conservati in `original/`; la revisione del 2026 è stata realizzata con assistenza AI per correggere il protocollo e migliorare la robustezza.

![Schema elettrico digitale](docs/wiring.svg)

## Tecnologie

Python, OpenCV, MediaPipe Hands, PySerial, Arduino C++.

## Architettura

Webcam → MediaPipe (21 landmark) → classificazione geometrica delle dita → seriale USB 9600 baud → Arduino → cinque LED.

## Installazione

Usare Python 3.11 in un ambiente virtuale. Installare le dipendenze con `python -m pip install -r requirements.txt`. Caricare `arduino/hand_tracking/hand_tracking.ino` tramite Arduino IDE, selezionando scheda e porta corrette. Chiudere il monitor seriale prima di eseguire Python.

- Windows: `python hand_tracking.py --port COM3` (modificare la porta se necessario).
- Demo senza scheda: `python hand_tracking.py --demo` (webcam necessaria; cinque indicatori virtuali).
- Premere Q per terminare.

## Collegamenti

Ogni pin D2–D6 va a una resistenza da 330 Ω e poi all'anodo del LED; tutti i catodi vanno a GND. Schema riferito a un Arduino Uno compatibile, ipotizzato per la revisione. Verificare la scheda effettiva.

| Dito | Pin |
|---|---|
| Pollice | D2 |
| Indice | D3 |
| Medio | D4 |
| Anulare | D5 |
| Mignolo | D6 |

## Revisione del protocollo

Il codice originale trasmetteva `1`–`5` per accendere i LED e `0` per spegnerli tutti. La revisione trasmette cinque bit ASCII seguiti da newline: `10100` accende pollice e medio, spegnendo gli altri. Arduino scarta pacchetti malformati e spegne i LED se non riceve pacchetti validi per 1,5 secondi. Python aggiorna allo stato stabile e invia un heartbeat ogni 0,5 secondi. Il riconoscimento usa angoli articolari euristici, non un modello addestrato appositamente; può richiedere calibrazione.

## Test e limiti

`python -m unittest discover -s tests -v` verifica la codifica delle 32 combinazioni e alcuni angoli. La revisione non è stata collaudata su webcam o Arduino fisico; lo schema è una rappresentazione digitale, non una foto del prototipo. Le versioni originali e aggiornate usano protocolli incompatibili: usare sempre i due programmi della stessa versione.

Autore del progetto originale: Lorenzo Bernardi.
