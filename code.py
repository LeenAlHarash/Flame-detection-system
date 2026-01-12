import RPi.GPIO as GPIO
import i2c_lcd_driver
import time
import datetime
import smtplib
from email.message import EmailMessage

# --- GPIO setup ---
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)
mylcd = i2c_lcd_driver.lcd()
LED_RED = 17
LED_GREEN = 18
FLAME_SENSOR = 27
BUZZER = 22

GPIO.setup(LED_RED, GPIO.OUT)
GPIO.setup(LED_GREEN, GPIO.OUT)
GPIO.setup(FLAME_SENSOR, GPIO.IN)
GPIO.setup(BUZZER, GPIO.OUT)
GPIO.output(BUZZER, GPIO.HIGH) 

# --- Email configuration ---
FROM_EMAIL = "zimbabweobjets2@gmail.com"
FROM_PASSWORD = "-"
TO_EMAIL = "zimbabweobjets2@gmail.com"

def send_email(subject, body):
    msg = EmailMessage()
    msg.set_content(body)
    msg['From'] = FROM_EMAIL
    msg['To'] = TO_EMAIL
    msg['Subject'] = subject

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(FROM_EMAIL, FROM_PASSWORD)
        server.send_message(msg)
        server.quit()
        print("Email envoyé !")
    except Exception as e:
        print("Erreur envoi e-mail :", e)

# --- Log ---
LOG_FILE = "flame.txt"

# Focntion pour créer et remplir le fichier qui va contenir les informations
def write_log(message):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(f"{timestamp} - {message}\n")
    print(message)

# Fonction pour permettre le buzzer de beep 3 fois
def beep_buzzer(times=3, duration=0.2, pause=0.2):
    for _ in range(times):
        GPIO.output(BUZZER, GPIO.HIGH)
        time.sleep(duration)
        GPIO.output(BUZZER, GPIO.LOW)
        time.sleep(pause)
        
        
# --- Loop ---
try:
    flame_alert_sent = False

    mylcd.lcd_clear()
    mylcd.lcd_display_string("Aucune flamme", 1)
    mylcd.lcd_display_string("detectee.", 2)
            
    while True:
        flame_detected = GPIO.input(FLAME_SENSOR) == GPIO.LOW  # LOW = flamme détectée

        if flame_detected:
            GPIO.output(LED_RED, GPIO.HIGH)
            GPIO.output(LED_GREEN, GPIO.LOW)
            GPIO.output(BUZZER, GPIO.HIGH) 

            mylcd.lcd_clear()
            mylcd.lcd_display_string("Flamme detectee !", 1)
            write_log("Flamme détectée !")

            if not flame_alert_sent:
                beep_buzzer(3)
                send_email(
                    "Alerte Flamme !",
                    f"Une flamme a été détectée le {datetime.datetime.now()}"
                )
                flame_alert_sent = True
        else:
            GPIO.output(LED_GREEN, GPIO.HIGH)
            GPIO.output(LED_RED, GPIO.LOW)
            GPIO.output(BUZZER, GPIO.HIGH) 
            mylcd.lcd_display_string("Aucune flamme", 1)
            mylcd.lcd_display_string("detectee.", 2)
            write_log("Aucune flamme détectée.")
            flame_alert_sent = False

        time.sleep(1)

except KeyboardInterrupt:
    print("Arrêt du programme.")

finally:
    mylcd.lcd_clear()
    GPIO.output(LED_RED, GPIO.LOW)
    GPIO.output(LED_GREEN, GPIO.LOW)
    GPIO.output(BUZZER, GPIO.HIGH) 
    GPIO.cleanup()