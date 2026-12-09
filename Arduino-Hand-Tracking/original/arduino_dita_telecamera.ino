 int ledPins[] = {2, 3, 4, 5, 6}; // Pin a cui sono collegati i LED

void setup() {
   Serial.begin(9600);
  for (int i = 0; i < 5; i++) {
    pinMode(ledPins[i], OUTPUT);
    digitalWrite(ledPins[i], LOW); // Assicurati che i LED siano spenti all'avvio
  }
}

void loop() {
  if (Serial.available() > 0) {
    char command = Serial.read();
    if (command >= '1' && command <= '5') {
      int ledIndex = command - '1'; // Converti carattere in indice LED
      digitalWrite(ledPins[ledIndex], HIGH); // Accendi il LED corrispondente
    } else if (command == '0') {
      for (int i = 0; i < 5; i++) {
        digitalWrite(ledPins[i], LOW); // Spegni tutti i LED
      }
    }
  }
}
