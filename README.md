#  Flame detection system
The Flame Detection System is a Raspberry Pi project that monitors the presence of fire in real time using a flame sensor. When a flame is detected, the system:
1. Activates visual indicators (LEDs)
2. An audible buzzer
3. Displays a warning on an LCD screen
4. Sends an email alert
5. Logs the event with a timestamp

The project is built using Python and external hardware components.
The source code is written in French.


## GPIO Pin Configuration
- Red LED:  GPIO 17
- Green LED:  GPIO 18
- Flame Sensor:	GPIO 27
- Buzzer:  GPIO 22


## Demo
### No flame detected
<img src="image.png" width="300"/>

### Flame detected
<img src="image-1.png" width="300"/>