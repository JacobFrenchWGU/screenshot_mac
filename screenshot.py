from pynput import keyboard
from pynput.keyboard import Key, Controller, KeyCode
import time
import threading

keyboard_controller = Controller()
trigger_pressed = False
cooldown = False

def reset_cooldown():
    global cooldown
    cooldown = False

def take_screenshot():
    global cooldown
    if cooldown:
        print("Cooldown active, ignoring screenshot request.")
        return
    cooldown = True
    threading.Timer(1.0, reset_cooldown).start()

    # Press Cmd + Shift + 5 to open screenshot toolbar
    keyboard_controller.press(Key.cmd)
    keyboard_controller.press(Key.shift)
    keyboard_controller.press('5')
    time.sleep(0.1)
    keyboard_controller.release('5')
    keyboard_controller.release(Key.shift)
    keyboard_controller.release(Key.cmd)

    time.sleep(0.4)  # Reduced delay for toolbar to open

    # Press Enter to take screenshot
    keyboard_controller.press(Key.enter)
    keyboard_controller.release(Key.enter)

    print("📸 Screenshot triggered (Cmd+Shift+5 + Enter)")

def go_back_tab():
    keyboard_controller.press(Key.cmd)
    keyboard_controller.press('[')
    time.sleep(0.1)
    keyboard_controller.release('[')
    keyboard_controller.release(Key.cmd)
    print("⬅️ Went back a page")

def close_tab():
    keyboard_controller.press(Key.cmd)
    keyboard_controller.press('w')
    time.sleep(0.1)
    keyboard_controller.release('w')
    keyboard_controller.release(Key.cmd)
    print("❌ Closed tab (Cmd+W)")

def on_press(key):
    global trigger_pressed
    try:
        if key == KeyCode(char='`'):
            if not trigger_pressed:
                trigger_pressed = True
                print("` pressed - triggering screenshot")
                take_screenshot()
            else:
                print("` pressed - ignored (already pressed)")
        elif key == Key.tab:
            go_back_tab()
        elif key == KeyCode(char='/'):
            close_tab()
    except Exception as e:
        print(f"Error: {e}")

def on_release(key):
    global trigger_pressed
    if key == KeyCode(char='`'):
        trigger_pressed = False
        print("` released - ready for next press")

print("🎯 Hotkeys active:")
print("   `  → Screenshot (Cmd+Shift+5 + Enter)")
print("   Tab → Back a page (Cmd+[)")
print("   /  → Close tab (Cmd+W)")

with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
