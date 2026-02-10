from machine import Pin
import time

in1=Pin(4,Pin.OUT)
in2=Pin(23,Pin.OUT)
in3=Pin(18,Pin.OUT)
in4=Pin(19,Pin.OUT)

n=2
while(1):
    in1.on() #1
    in2.off() #0
    in3.off() #0
    in4.off() #0
    time.sleep_ms(n)
    #one step complete

    in1.off() 
    in2.on() 
    in3.off() 
    in4.off()
    time.sleep_ms(n)
    #step two complete

    in1.off() 
    in2.off() 
    in3.on() 
    in4.off()
    time.sleep_ms(n)

    in1.off() 
    in2.off() 
    in3.off() 
    in4.on()
    time.sleep_ms(n)
