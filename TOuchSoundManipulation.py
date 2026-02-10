from machine import TouchPad, Pin
import time

t=TouchPad(Pin(27))
t2=TouchPad(Pin(33))
led=Pin(4, Pin.OUT)

baseDuration=1172
change=0
print ("Koi change nahi")

while(1):
    
    change=0
    touchValue=t.read() #when in t1 touch value is<200 give a result of change1, otherwise no change
    if(touchValue<200):
        print ("Pehla change")
        change=-500
      
      
    touchValue2=t2.read()  
    if(touchValue2<200):#when in t2 touch value is<200 give a result of change2, otherwise no change
        print ("Dusra change") 
        change=500
    
    
    duration=baseDuration+change
    led.on()
    time.sleep_us(duration)
    led.off()
    time.sleep_us(duration)
        