#define Trig_pin 3
#define Echo_pin 2
#define ledPin 4
#define buzzerPin 11

unsigned long previousMillis = 0;   
const long interval = 1000; 

void setup() {
  pinMode(Trig_pin, OUTPUT);
  pinMode(Echo_pin, INPUT);
  pinMode(ledPin, OUTPUT);
  pinMode(buzzerPin, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  unsigned long currentMillis = millis();

  // ONLY run the measurement if 500ms has passed
  if (currentMillis - previousMillis >= interval) {
    previousMillis = currentMillis;

    // Trigger the sensor
    digitalWrite(Trig_pin, LOW);
    delayMicroseconds(2);
    digitalWrite(Trig_pin, HIGH);
    delayMicroseconds(10);
    digitalWrite(Trig_pin, LOW);

    // Measure duration (pulseIn is standard and cleaner for this)
    long duration = pulseIn(Echo_pin, HIGH);
    float distance = (duration * 0.0343) / 2;

    // LED Logic
    if (distance <= 10 && distance > 0) {
      digitalWrite(ledPin, HIGH);
    } else {
      digitalWrite(ledPin, LOW);
    }

    // Buzzer Logic
    if (distance >= 2 && distance <= 50) { // Changed 200 to 50 to match your map range
      int frequency = map(distance, 2, 50, 2500, 200);
      tone(buzzerPin, frequency); 
    } else {
      noTone(buzzerPin);
    }

    // Print Results
    Serial.print("Distance: ");
    Serial.print(distance);
    Serial.println(" cm");
  }

  // You can put OTHER code here (like a blinking LED) 
  // and it will run perfectly without waiting for the 500ms!
}
