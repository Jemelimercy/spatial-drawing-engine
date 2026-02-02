<div align="center">

🖌️ AirCanvas Pro
Real-time Computer Vision Hand-Tracking & Spatial Drawing
AirCanvas Pro leverages MediaPipe's BlazePalm model and OpenCV to create a low-latency augmented reality drawing experience. By calculating Euclidean distances between skeletal landmarks in real-time, the system differentiates between navigational "hover" states and active "draw" states.

✨ Key Features

High-Contrast Tracking: Custom skeletal rendering with white landmarks and red connections for maximum visibility.

Persistent Canvas Layer: Utilizes a dedicated NumPy array to maintain drawing state independent of the video buffer.

Gesture-Specific Modes: Seamless transitions between selection, drawing, and system reset based on finger orientation.

Dual-Hand Logic: Integrated global system commands (e.g., Clear Canvas) triggered by multi-hand detection.

⚙️ System Architecture
The application operates on a triple-buffer logic to ensure smooth performance:

Source Buffer: Raw BGR feed from the webcam.

Logic Layer: MediaPipe processing and coordinate normalization.

Canvas Layer: A persistent black-mask NumPy array where all cv2.line operations occur, later merged with the source via bitwise_or.

🛠️ Technical Stack

[![Python 3.11](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)

[![OpenCV](https://img.shields.io/badge/OpenCV-4.10.0-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org/)

[![NumPy](https://img.shields.io/badge/NumPy-1.26.4-013243?style=for-the-badge&logo=numpy&logoColor=white)](https://numpy.org/)

[![MediaPipe](https://img.shields.io/badge/MediaPipe-0.10.14-0078D4?style=for-the-badge&logo=google&logoColor=white)](https://developers.google.com/mediapipe)



🎮 Usage & GesturesGestureModeDescriptionIndex Finger UpDRAWDraws on the persistent canvas using the selected color.Index + Middle UpSELECTDisables drawing; allows color selection from the top HUD.Dual Palms OpenRESETWipes the NumPy canvas layer completely.



🚀 Installation & Setup
1. Environment Preparation
Ensure you are using the specific Python 3.11 environment to avoid dependency conflicts.
   python --version
# Expected: Python 3.11.x

2. Clone & Install

git clone https://github.com/Jemelimercy/spatial-drawing-engine.git
cd AirCanvas-Pro
pip install -r requirements.txt

 3. Execution
    python main.py

    <div align="center">

Developed by Jemeli Contributions and Pull Requests are welcome.

</div>