import cv2
import mediapipe as mp
import numpy as np

handsModule = mp.solutions.hands
drawingModule = mp.solutions.drawing_utils

hands = handsModule.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.5)
drawingSpecs = drawingModule.DrawingSpec(thickness=2, circle_radius=2)

canvas = None

def createCanvas(frameShape):
    global canvas
    canvas = np.zeros(frameShape, dtype=np.uint8)

def drawLine(startPoint, endPoint, color=(0, 0, 255), thickness=5):
    global canvas
    cv2.line(canvas, startPoint, endPoint, color, thickness)

def clearCanvas():
    global canvas
    canvas.fill(0)

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

lastPoint = None

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("Ignoring empty camera frame.")
        continue

    frame = cv2.flip(frame, 1)

    if canvas is None:
        createCanvas(frame.shape)

    frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(frameRGB)

    if results.multi_hand_landmarks:
        for hand in results.multi_hand_landmarks:
            drawingModule.draw_landmarks(frame, hand, handsModule.HAND_CONNECTIONS)

            thumb = hand.landmark[handsModule.HandLandmark.THUMB_TIP]
            index = hand.landmark[handsModule.HandLandmark.INDEX_FINGER_TIP]

            height, width, _ = frame.shape
            thumbX, thumbY = int(thumb.x * width), int(thumb.y * height)
            indexX, indexY = int(index.x * width), int(index.y * height)

            distance = np.sqrt((thumbX - indexX) ** 2 + (thumbY - indexY) ** 2)
            if distance < 30:
                if lastPoint:
                    drawLine(lastPoint, (thumbX, thumbY))
                lastPoint = (thumbX, thumbY)
            else:
                lastPoint = None

            fingers = [hand.landmark[i] for i in range(5, 21)]
            fistClosed = all(landmark.y > hand.landmark[0].y for landmark in fingers)
            if fistClosed:
                clearCanvas()

    finalFrame = cv2.addWeighted(frame, 1.0, canvas, 1.0, 0)

    cv2.imshow('Air Gesture Writing', finalFrame)

    if cv2.waitKey(1) & 0xFF == ord('e'):
        break

cap.release()
cv2.destroyAllWindows()
