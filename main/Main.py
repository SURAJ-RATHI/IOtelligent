import time
import numpy as np
import cv2
from cvzone.HandTrackingModule import HandDetector
from cvzone.SerialModule import SerialObject

arduino = SerialObject("COM5")

cap = cv2.VideoCapture(0)
detector = HandDetector(detectionCon=0.8, maxHands=1)

while True:

    success, img = cap.read()
    hands, img = detector.findHands(img, draw=True, flipType=True)

    if hands:
        hand1 = hands[0]
        lmlist1 = hand1["lmList"]
        fingers1 = detector.fingersUp(hand1)

        lmlist3 = [lmlist1[8][0],lmlist1[8][1]]
        lmlist4 = [lmlist1[4][0], lmlist1[4][1]]
        length, info, img = detector.findDistance(lmlist3, lmlist4, img) 
        
        # arduino.sendData(fingers1)
        # print(fingers1)

        reslut = fingers1
        reslut.append(int(length/28))
        print(reslut)

        arduino.sendData(reslut)

    cv2.imshow("Image", img)
    if cv2.waitKey(2) == ord('q'):
        cv2.destroyAllWindows()
        break
