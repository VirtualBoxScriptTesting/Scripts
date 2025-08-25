import pyautogui
import keyboard
import random
import string
import time

# Settings
movement_keys = ["w", "a", "s", "d"]
chat_probability = 0.2  # 20% chance to type in chat
hold_time_range = (0.3, 1.5)  # seconds to hold down a movement key
pause_between_actions = (0.5, 2.0)  # delay between actions

def random_word(length=6):
    """Generate random gibberish words"""
    return ''.join(random.choices(string.ascii_lowercase, k=length))

print("Starting random AI keyboard control in 5 seconds...")
time.sleep(5)

try:
    while True:
        if random.random() < chat_probability:
            # Open chat
            keyboard.press_and_release("/")
            time.sleep(0.2)

            # Type a random message
            msg = random_word(random.randint(3, 10))
            pyautogui.typewrite(msg, interval=0.05)

            # Press Enter
            keyboard.press_and_release("enter")
            print(f"Sent chat: {msg}")
        else:
            # Pick a random movement key
            key = random.choice(movement_keys)
            keyboard.press(key)
            hold_time = random.uniform(*hold_time_range)
            time.sleep(hold_time)
            keyboard.release(key)
            print(f"Pressed {key.upper()} for {hold_time:.2f}s")

        # Random pause
        time.sleep(random.uniform(*pause_between_actions))

except KeyboardInterrupt:
    print("Stopped.")
