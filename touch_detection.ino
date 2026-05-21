
unsigned long lastTouchTime = 0;
const unsigned long touchDelay = 500; //for controls
// const unsigned long touchDelay = 200; //for songs

void setup() {
  Serial.begin(9600);
  pinMode(A2,INPUT);
  pinMode(A3,INPUT);
  pinMode(A4,INPUT);
  pinMode(A5,INPUT);
}

void loop() {
  unsigned long currentTime = millis();

  if (currentTime - lastTouchTime > touchDelay) {

      Serial.print("A2: ");
      Serial.println(analogRead(A2));

      Serial.print("A3: ");
      Serial.println(analogRead(A3));

      Serial.print("A4: ");
      Serial.println(analogRead(A4));

      Serial.print("A5: ");
      Serial.println(analogRead(A5));


    lastTouchTime = currentTime;
  }
}