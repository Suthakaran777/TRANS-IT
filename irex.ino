#include <WiFi.h>
#include <Firebase_ESP_Client.h>

#define WIFI_SSID "YOUR_WIFI_SSID"
#define WIFI_PASSWORD "YOUR_WIFI_PASSWORD"

#define API_KEY "YOUR_FIREBASE_API_KEY"
#define DATABASE_URL "YOUR_FIREBASE_DATABASE_URL"

#define USER_EMAIL "YOUR_FIREBASE_EMAIL"
#define USER_PASSWORD "YOUR_FIREBASE_PASSWORD"

// BUS
#define BUS_ID "23"

// IR Sensors
#define IR_ENTRY 21
#define IR_EXIT 26

FirebaseData fbdo;
FirebaseAuth auth;
FirebaseConfig config;

int occupancy = 0;

int state = 0;
// 0 = waiting
// 1 = entry first
// 2 = exit first

unsigned long stateTime = 0;
const unsigned long timeout = 2000;

void setup() {

  Serial.begin(115200);

  pinMode(IR_ENTRY, INPUT);
  pinMode(IR_EXIT, INPUT);

  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);

  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  Serial.println("\nWiFi Connected");

  config.api_key = API_KEY;
  config.database_url = DATABASE_URL;

  auth.user.email = USER_EMAIL;
  auth.user.password = USER_PASSWORD;

  Firebase.begin(&config, &auth);
  Firebase.reconnectWiFi(true);

  Serial.println("Firebase Connected");
}

void loop() {

  int entry = digitalRead(IR_ENTRY);
  int exitSensor = digitalRead(IR_EXIT);

  // ENTRY detected first
  if (state == 0 && entry == LOW) {
    state = 1;
    stateTime = millis();
    Serial.println("ENTRY First");
  }

  // EXIT detected first
  else if (state == 0 && exitSensor == LOW) {
    state = 2;
    stateTime = millis();
    Serial.println("EXIT First");
  }

  // ENTRY -> EXIT = Person Entered
  if (state == 1 && exitSensor == LOW) {

    occupancy++;

    Serial.println("Person Entered");

    while (digitalRead(IR_ENTRY) == LOW || digitalRead(IR_EXIT) == LOW);

    state = 0;
  }

  // EXIT -> ENTRY = Person Exited
  if (state == 2 && entry == LOW) {

    if (occupancy > 0) {
      occupancy--;
    }

    Serial.println("Person Exited");

    while (digitalRead(IR_ENTRY) == LOW || digitalRead(IR_EXIT) == LOW);

    state = 0;
  }

  // Reset if second sensor not triggered within 2 sec
  if (state != 0 && millis() - stateTime > timeout) {
    state = 0;
    Serial.println("Reset");
  }

  // Firebase Update
  String path = "/buses/" + String(BUS_ID) + "/occupancy";

  Firebase.RTDB.setInt(
    &fbdo,
    path,
    occupancy
  );

  Serial.print("Bus ");
  Serial.print(BUS_ID);
  Serial.print(" Occupancy: ");
  Serial.println(occupancy);

  delay(100);
}
