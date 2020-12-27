from pynput.keyboard import Key, Controller
import time
import random

keyboard = Controller()

import string




def type_string_with_delay(string):
    for character in string:  # Loop over each character in the string
        keyboard.type(character)  # Type the character
        time.sleep(0.01)  # Sleep for the amount of seconds generated

def rand_letter(string):
    for character in string:  # Loop over each character in the string
        keyboard.type(character)  # Type the character
        time.sleep(0.01)  # Sleep for the amount of seconds generated



        
time.sleep(10)
type_string_with_delay("Starting")
keyboard.press(Key.enter)
keyboard.release(Key.enter)
time.sleep(3)

for x in range(100000000000000000000000):


    type_string_with_delay("Pls Beg")
    keyboard.press(Key.enter)
    keyboard.release(Key.enter)

    time.sleep(1)
    type_string_with_delay("Pls deposit max")
    keyboard.press(Key.enter)
    keyboard.release(Key.enter)

    time.sleep(1)
    type_string_with_delay("Pls hunt")
    keyboard.press(Key.enter)
    keyboard.release(Key.enter)

    time.sleep(1)
    type_string_with_delay("Pls deposit max")
    keyboard.press(Key.enter)
    keyboard.release(Key.enter)
    

    time.sleep(1)
    type_string_with_delay("Pls fish")
    keyboard.press(Key.enter)
    keyboard.release(Key.enter)

    time.sleep(1)
    type_string_with_delay("Pls deposit max")
    keyboard.press(Key.enter)
    keyboard.release(Key.enter)

    time.sleep(1)

    
    type_string_with_delay("Pls pm")
    keyboard.press(Key.enter)
    keyboard.release(Key.enter)


    time.sleep(1)

    keyboard.press(Key.enter)
    keyboard.release(Key.enter)
    
    poop = random.choice(['f', 'r', 'i', 'c', 'k' ])
    rand_letter(poop)
    keyboard.press(Key.enter)
    keyboard.release(Key.enter)

    time.sleep(1)
    type_string_with_delay("Pls deposit max")
    keyboard.press(Key.enter)
    keyboard.release(Key.enter)


    time.sleep(57)


    

