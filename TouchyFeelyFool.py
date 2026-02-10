#touch sensitive pins
#GPIO 4, 0, 2, 15, 13, 12, 14, 27, 33, and 32

from machine import TouchPad, Pin
import time
t= TouchPad(Pin(4))

while(1):
    touchValue=t.read()
    if(touchValue>400):
        print("Tumse Na Ho payega")
    if(touchValue<200):
        print("Touch Kaise Kar rahe ho, permison lena chahiye na?")
    time.sleep(0.1)
    
    
    
    
    
     #when code not working put a print statement. 