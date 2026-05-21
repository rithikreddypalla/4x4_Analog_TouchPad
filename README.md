
# 4x4 Analog Capacitive TouchPad

A hardware-software project for a 16-key (4×4) capacitive touch array, featuring multi-touch detection, minimal hardware, and Python/Arduino integration for musical and keyboard control applications.

## Project Overview

This project implements a 4×4 capacitive touchpad using only ambient 50Hz mains noise as the excitation source—no oscillator or external signal generator required. The touchpad can detect multiple simultaneous human touches, and is interfaced with a laptop for applications like a virtual piano or custom keyboard controls.

### Key Features

- **Passive, power-efficient design**: Uses ambient 50Hz noise, no oscillator needed.
- **Minimal hardware**: Only 4 row and 4 column detectors for 16 keys.
- **Multi-touch capability**: Detects multiple simultaneous touches.
- **Human-only detection**: Only responds to human touch (not stylus/pen).
- **Versatile output**: Can be used as a musical keyboard or for laptop control.
- **Python and Arduino integration**: Serial communication for real-time control.

## Circuit and Working

- The touchpad grid is excited by the 50Hz mains signal.
- Human touch changes the pad’s capacitance, detected by the circuit.
- The comparator and envelope detector stages process the signal.
- Output is mapped to LEDs and sent to Arduino for further processing.

### Output Waveforms

- Delay between envelope detector and comparator is 27μs at high frequency, vanishes at low frequency.
- Final hardware output shows clear distinction between touched and untouched states.
- Multiple touch detection is supported and visualized via LEDs.

## Design Advantages

1. **Passive Input, Active Efficiency**: No TX oscillator needed.
2. **Minimal Hardware, Maximum Coverage**: 8 detectors for 16 keys.
3. **Multi-Touch**: Row-column detection enables multiple touches.
4. **Human-Only Sensing**: Ignores non-human touches.

## Novelties

- **Analog**: No oscillator or external signal source required.
- **Digital/Hardware**: Can be used as a 16-key piano or custom keyboard.

## Example Applications

### 16-Key Capacitive Piano

Each pad is mapped to a musical note, enabling a simple piano.

### Laptop Keyboard Control

Assigns each cell a key; e.g., control YouTube playback (play/pause, forward, back, fullscreen).

#### Example Arduino Code

```cpp
unsigned long lastTouchTime = 0;
const unsigned long touchDelay = 500; // for controls
void setup() {
  Serial.begin(9600);
  pinMode(A2, INPUT);
  pinMode(A3, INPUT);
  pinMode(A4, INPUT);
  pinMode(A5, INPUT);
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
```

#### Example Python Code

```python
import serial
import pygame
import pyautogui
import os
import sys

default_port = '/dev/ttyACM0' if sys.platform.startswith('linux') else 'COM3'
serial_port = os.environ.get('SERIAL_PORT', default_port)
ser = serial.Serial(serial_port, 9600)
pygame.mixer.init()
index = 0
while True:
	if ser.in_waiting:
		data = ser.readline().decode(errors='ignore').strip()
		try:
			value = int(data[4:7])
		except (ValueError, IndexError):
			continue
		if value > 50 and value < 200:
			key = None
			if data[1] == '2':
				key = 'space'
			elif data[1] == '3':
				key = 'j'
			elif data[1] == '4':
				key = 'l'
			elif data[1] == '5':
				key = 'f'
			if key:
				print(f"Touch detected! Pressing key: {key}")
				try:
					pyautogui.press(key)
				except Exception as e:
					print(f"Error pressing key: {e}")
```

## Usage

1. Upload `touch_detection.ino` to your Arduino.
2. Connect Arduino to your laptop.
3. Run `laptop_controller.py` or `piano_player.py` (Python 3, install requirements).

## Requirements

- Python 3.x
- pyserial
- pygame
- pyautogui

## Files

- `laptop_controller.py`: Controls laptop via touchpad
- `piano_player.py`: Plays piano notes
- `touch_detection.ino`: Arduino code
- `video_to_wav.py`: Converts video to audio
