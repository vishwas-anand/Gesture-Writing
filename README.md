# 🎨 AI Virtual Painter (Gesture Writing)

A Computer Vision based application that allows users to write or draw in the air using hand gestures.
The system tracks hand landmarks in real-time and converts finger movements into drawing strokes.

Built using Python, OpenCV, MediaPipe, and NumPy.

## 🚀 Features
- Air Writing using hand gestures
- Pinch (Thumb + Index) to draw
- Release fingers to stop drawing
- Make a fist to clear the canvas
- Real-time hand tracking with MediaPipe
- Webcam based interaction

## 🛠️ Tech Stack
- Python 3.x
- OpenCV
- MediaPipe
- NumPy

## ⚙️ Installation

git clone https://github.com/vishwas-anand/Gesture-Writing.git  
cd Gesture-Writing

pip install -r requirements.txt

## ▶️ How to Run

python Gesture_writing.py

## 🕹️ Controls

Thumb + Index close → Draw  
Fingers apart → Stop drawing  
Fist → Clear canvas  
Press E → Exit

## 📁 Project Structure

Gesture-Writing  
├── Gesture_writing.py  
├── requirements.txt  
├── README.md  

## 🧠 Working

1. Webcam captures live video  
2. MediaPipe detects hand landmarks  
3. Distance between thumb and index finger is calculated  
4. When distance is small → drawing starts  
5. Fist gesture clears canvas  

## 🎯 Future Scope
- Multiple colors  
- Brush size control  
- Save drawing as image  
- Eraser mode  

## 👨‍💻 Author
