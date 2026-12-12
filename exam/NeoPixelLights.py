"""
Strip of neopixel lights to simulate a cars head lights. (8 in series)

Lights 0-1 and 6-7 are turn signals (yellow)
4 modes: off, turn left, turn right, hazard
    Lights toggle every 500 ms for all modes except off. (using timer interrupts)
    (r g b): 250 250 0

Lights 2-5 are headlights (white)
3 modes: off, low beam, high beam
    Low beam(r g b): 25 25 25
    High beam(r g b): 250 250 250 

Controlled by a wifi connection in WLAN mode. (HTML page served by the Pi Pico W)

LCD display shows state of the lights and the IP address of the Pi Pico W.
Remote device shows the same information and allows control of the lights.
"""

import LCD, netman, socket
from machine import Pin
from neopixel import NeoPixel
from time import sleep_ms

# Commands
Left = 0
Right = 0
Hazard = 0
BlkOff = 0
Low = 0
High = 0
HeadOff = 0

# LCD colors
grey = LCD.RGB(64, 64, 64)
lighter_grey = LCD.RGB(100, 100, 100)
white = LCD.RGB(255, 255, 255)
black = LCD.RGB(0, 0, 0)
red = LCD.RGB(255, 0, 0)
blue = LCD.RGB(0, 0, 255)

# Connect to WiFi
ssid = 'xxxx'
password = 'xxxx'
country = 'US'
wifi_connection = netman.connectWiFi(ssid,password,country)

def web_page(Left, Right, Hazard, BlkOff, Low, High, HeadOff):
    f = open("Headlight.html","rt")
    x = f.read()
    x = x.replace('\r\n',' ')
    x = x.replace('aaaaa', str(Left))
    x = x.replace('bbbbb', str(Right))
    x = x.replace('ccccc', str(Hazard))
    x = x.replace('ddddd', str(BlkOff))
    x = x.replace('eeeee', str(Low))
    x = x.replace('fffff', str(High))
    x = x.replace('ggggg', str(HeadOff))
    return(x)

# Initialize/Draw the LCD display



# Functions for the neopixel lights
np = NeoPixel(Pin(21), 8, bpp = 3, timing = True)

def setHeadLights():
    global Low, High, HeadOff

def setBlinkers():
    global Left, Right, Hazard, BlkOff


# Open socket
addr = socket.getaddrinfo('0.0.0.0', 80)[0][-1]
wlan = socket.socket()
wlan.bind(addr)
wlan.listen(1)

print('listening on', addr)

N = 0
while(1):
    cl, addr = wlan.accept()
    print('client connected from', addr)
    request = cl.recv(1024)

    N += 1   
    

    response = web_page(Left, Right, Hazard, BlkOff, Low, High, HeadOff)

    cl.send(response)
    cl.close()