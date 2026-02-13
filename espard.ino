#define BUZZER_PIN 13  // Buzzer'ın bağlı olduğu pin

void setup() {
  Serial.begin(115200);       
  pinMode(BUZZER_PIN, OUTPUT);
  digitalWrite(BUZZER_PIN, LOW); 
}

void loop() {
  if (Serial.available() > 0) {
    char gelen = Serial.read();
    
    // Gelen komuta göre işlem yap
    if (gelen == '1') {
      digitalWrite(BUZZER_PIN, HIGH); // Alarm Çal
    } 
    else if (gelen == '0') {
      digitalWrite(BUZZER_PIN, LOW);  // Sus
    }
    
    // ÖNEMLİ: Hafızada bekleyen gereksiz komutları temizle (Anti-Lag)
    while(Serial.available() > 0) {
       Serial.read(); 
    }