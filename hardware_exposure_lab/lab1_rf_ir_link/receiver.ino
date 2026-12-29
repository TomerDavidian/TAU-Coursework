const int sensorPin = A0; 
int THRESHOLD = 1010; 
const unsigned long BIT_TIME = 100; 

String messageBuffer = ""; // המחסן למשפט השלם

void setup() {
  Serial.begin(115200);
  Serial.println("Receiver: Waiting for full sentence...");
}

void loop() {
  if (analogRead(sensorPin) > THRESHOLD) {
    
    byte receivedChar = 0; 
    delay(150); // סנכרון ל-1.5 זמני ביט
    
    for (int i = 0; i < 8; i++) {
      if (analogRead(sensorPin) > THRESHOLD) {
        receivedChar |= (1 << i);
      }
      delay(BIT_TIME);
    }

    char c = (char)receivedChar;

    // בדיקה: האם הגענו לסוף המשפט?
    if (c == '\n' || c == '\r') {
      if (messageBuffer.length() > 0) {
        Serial.print("Full Message Received: ");
        Serial.println(messageBuffer);
        messageBuffer = ""; // איפוס המחסן למשפט הבא
      }
    } else if (receivedChar >= 32 && receivedChar <= 126) {
      // הוספת האות למחסן רק אם היא תו קריא (רווח, אותיות, מספרים)
      messageBuffer += c;
    }
    
    // סנכרון סוף תו
    while(analogRead(sensorPin) > THRESHOLD); 
  }
}