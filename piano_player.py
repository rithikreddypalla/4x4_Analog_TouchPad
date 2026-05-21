import os
import sys

import serial
import pygame

default_port = '/dev/ttyACM0' if sys.platform.startswith('linux') else 'COM3'
serial_port = os.environ.get('SERIAL_PORT', default_port)

ser = serial.Serial(serial_port, 9600)

pygame.mixer.init()

# Number of notes
notes = 268
index = 0

while True:
    if ser.in_waiting:
        data = ser.readline().decode().strip()

        # Safely parse data[4:6] as integer, skip if invalid
        try:
            value = int(data[4:7])
        except (ValueError, IndexError):
            continue  # skip this loop iteration if not a valid int

        # print(f"Received data: {value}")
        if value > 50 and value < 200:
            print("Touch detected! Playing note n"+str(index+1)+".wav")
            try:
                pygame.mixer.Sound("notes"+str(data[1])+"/n"+str(index+1)+".wav").play()
            except Exception as e:
                print(f"Error playing sound: {e}")

            index += 1
            if index >= notes:
                index = 0  # loop song