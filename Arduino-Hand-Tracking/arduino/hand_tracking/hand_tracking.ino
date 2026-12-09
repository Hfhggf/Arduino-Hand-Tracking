const byte ledPins[] = {2, 3, 4, 5, 6};
char packet[5];
byte length = 0;
bool invalid = false;
unsigned long lastValid = 0;

void allOff() {
  for (byte i = 0; i < 5; i++) digitalWrite(ledPins[i], LOW);
}

void setup() {
  Serial.begin(9600);
  for (byte i = 0; i < 5; i++) pinMode(ledPins[i], OUTPUT);
  allOff();
}

void loop() {
  while (Serial.available() > 0) {
    char c = Serial.read();
    if (c == '\n') {
      if (!invalid && length == 5) {
        for (byte i = 0; i < 5; i++)
          digitalWrite(ledPins[i], packet[i] == '1' ? HIGH : LOW);
        lastValid = millis();
      }
      length = 0;
      invalid = false;
    } else if ((c == '0' || c == '1') && length < 5 && !invalid) {
      packet[length++] = c;
    } else {
      invalid = true;
    }
  }
  // Fail-safe if the serial connection stops sending valid packets.
  if (millis() - lastValid > 1500UL) allOff();
}
