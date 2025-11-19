from machine import Pin, PWM, ADC
from traducteur_servo import traduit
import time

# Lecture des capteurs analogiques
capteur_epaule = ADC(Pin(26))
capteur_coude = ADC(Pin(27))

# Servos à contrôler
servo_epaule = PWM(Pin(0))
servo_coude = PWM(Pin(1))
servo_poignet = PWM(Pin(2))

# Configuration PWM
for s in [servo_epaule, servo_coude, servo_poignet]:
    s.freq(50)

position_epaule = 0
position_coude = 0

def adc_to_angle(adc_value):
        return int((adc_value / 65535) * 180)


while True :

    position_epaule = capteur_epaule.read_u16()
    position_coude = capteur_coude.read_u16()

    # Conversion brute en angle (approximatif, à calibrer selon ton montage)
    

    angle_epaule = adc_to_angle(position_epaule)
    angle_coude = adc_to_angle(position_coude)

    print(f"Position initiale épaule : {angle_epaule}°")
    print(f"Position initiale coude : {angle_coude}°")
    time.sleep(2)