import serial
import time

# Replace 'COM4' with your Arduino's port
arduino = serial.Serial(port='/dev/ttyUSB0', baudrate=9600, timeout=1)
time.sleep(2)  # Wait for Arduino to reset

def send_command(cmd):
    arduino.write(cmd.encode('utf-8'))  # Send bytes
    time.sleep(0.1)
   # response = arduino.readline().decode('utf-8').strip()  # Read until '\n'
    response = arduino.readline().decode('utf-8')  #.strip() 
    #print(f"Arduino says: {response}")
    print({response})

send_command('a')  # Turn LED on
time.sleep(2)
send_command('a')  # Turn LED off

arduino.close()

