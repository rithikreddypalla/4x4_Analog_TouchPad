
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