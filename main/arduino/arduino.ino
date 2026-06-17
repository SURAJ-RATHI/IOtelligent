#include<cvzone.h>

SerialData serialData(6,1);

int valRec[6];
int ms;

void setup() {
  // put your setup code here, to run once:
  serialData.begin(9600);
  pinMode(8,OUTPUT);
  pinMode(9,OUTPUT);
  pinMode(10,OUTPUT);
  pinMode(11,OUTPUT);
  pinMode(12,OUTPUT);
  pinMode(13,OUTPUT);
}

void loop() {
  // put your main code here, to run repeatedly:
  serialData.Get(valRec);
  digitalWrite(8,valRec[0]);
  digitalWrite(10,valRec[1]);
  digitalWrite(11,valRec[2]);
  digitalWrite(12,valRec[3]);
  digitalWrite(13,valRec[4]);
  ms = map(valRec[5],0,1023,0,255);
  ms = valRec[5]*28;
  analogWrite(9,ms);
  
  Serial.println(ms);
}
