
import RPi.GPIO as GPIO
import time

# Constants won't change:
LED_PIN = 21     # the number of the LED pin
BUTTON_PIN = 16  # the number of the button pin

BLINK_INTERVAL = 1  # interval at which to blink LED (seconds)

# Variables will change:
led_state = False   # led_state used to set the LED

prev_button_state = False # will store last time button was updated

GPIO.setmode(GPIO.BCM)
GPIO.setup(LED_PIN, GPIO.OUT)
GPIO.setup(BUTTON_PIN, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

try:
    while True:
        # if the LED is off turn it on and vice-versa:
        led_state = not led_state

        # set the LED with the led_state of the variable:
        GPIO.output(LED_PIN, led_state)

        time.sleep(BLINK_INTERVAL)  # If button is pressed during this time, Raspberry Pi CANNOT detect

        button_state = GPIO.input(BUTTON_PIN)

        if button_state != prev_button_state:
            # print out the state of the button:
            print(button_state)

            # save the last state of the button
            prev_button_state = button_state

        # DO OTHER WORKS HERE

except KeyboardInterrupt:
    GPIO.cleanup()
