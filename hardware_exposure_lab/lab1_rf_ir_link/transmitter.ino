const int irLedPin = 12;
const unsigned long BIT_TIME = 100; // 0.1 שניה לביט


void setup() {
  Serial.begin(115200);
  pinMode(irLedPin, OUTPUT);
  digitalWrite(irLedPin, LOW);
  Serial.println("Emitter: Type a sentence and press Enter...");
}


void loop() {
  if (Serial.available() > 0) {
    // קריאת כל המשפט עד ללחיצה על Enter
    String sentence = Serial.readStringUntil('\n');
   
    Serial.print("Sending sentence: ");
    Serial.println(sentence);


    // לולאה שעוברת על כל אות במשפט ושולחת אותה
    for (int i = 0; i < sentence.length(); i++) {
      sendByte(sentence[i]);
    }


    // שליחת תו "סוף משפט" (Newline)
    sendByte('\n');
   
    Serial.println("Finished sending.");
  }
}


void sendByte(char c) {
  // Start Bit
  digitalWrite(irLedPin, HIGH);
  delay(BIT_TIME);


  // 8 Data Bits
  for (int i = 0; i < 8; i++) {
    digitalWrite(irLedPin, (c >> i) & 0x01 ? HIGH : LOW);
    delay(BIT_TIME);
  }


  // Stop Bit & Small Gap
  digitalWrite(irLedPin, LOW);
  delay(150); // מרווח קטן כדי להפריד בין תווים
}
