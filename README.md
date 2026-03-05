# 🚪 FaceID Gate Control System (Python + STM32)
A project for an automatic barrier control system based on facial recognition. The system uses computer vision in Python for identity verification and an STM32 microcontroller for physical control of the servo drive.

## 🛠 Technology stack
Computer vision (PC):

Python 3.14+

OpenCV: capturing video stream from webcam.

face_recognition (dlib): search and comparison of biometric face descriptors.

PySerial: transmission of control commands via the UART protocol.

Embedded system (Hardware):

STM32 Nucleo-F334R8: central controller.

STM32CubeMX / CubeIDE: firmware development in C (HAL).

PWM (Pulse Width Modulation): servo rotation angle control.

Translated with DeepL.com (free version)

## 📂 Project structure
Plaintext
FaceID-Gate-System/
├── python_app/              # Software part for PC
│   ├── main.py              # Main recognition script
│   ├── owner.jpg            # Reference photo of the owner
│   └── requirements.txt     # List of Python dependencies
├── stm32_firmware/          # STM32CubeIDE project
│   ├── Core/                # Source code in C
│   └── FaceID_Gate.ioc      # CubeMX peripheral configuration
└── README.md                # Project description

Translated with DeepL.com (free version)

## ⚙️ Configuration and installation

### 1. Preparing the STM32
Open the project in STM32CubeIDE.

Configure PA0 as TIM2_CH1 (PWM Generation).

Prescaler: 71 (for a frequency of 72 MHz).

Counter Period (ARR): 19999 (frequency 50 Hz).

Configure USART2 to a speed of 115200 baud.

Compile and flash the board.

### 2. Python Preparation
Install the necessary system components: CMake and Visual Studio Build Tools (C++).

Install the libraries:

Bash
pip install -r python_app/requirements.txt
Place your photo in the python_app folder under the name owner.jpg.

## 🔌 Connection diagram Component 
Servo pin STM32 Nucleo pin Signal (PWM) Orange/Yellow PA0 
Power supply (+5V) Red 5V 
Ground (GND) Brown/Black GND

## 🚀 System startup
Connect the STM32 to your computer via USB.

Identify the COM port number in Device Manager (e.g., COM3).

Specify your port in the main.py file:

Python
ser = serial.Serial(‘COM3’, 115200)
Run the script:

Bash
python python_app/main.py

## 📝 How it works
Python captures a frame from the camera and searches for faces.

If the face found matches owner.jpg, the symbol ‘1’ is sent to the COM port.

STM32 catches the symbol via UART and changes the PWM duty cycle on pin PA0.

The servo motor rotates 90°, waits 3 seconds, and returns to its original state.

The project was developed for educational purposes to demonstrate the interaction between high-level software and microcontrollers.



![Schema](FaceID-Gate-System.png)