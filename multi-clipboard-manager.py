import keyboard
import pyperclip
import time
from collections import deque
import threading

QUEUE_SIZE = 10 
clipboard_manager = deque(maxlen=QUEUE_SIZE)
last_clipboard_content = ""

clipboard_lock = threading.Lock()

def log_action(message):
    print(f"[{time.strftime('%H:%M:%S')}] {message}")

def get_clipboard_content():
    try:
        return pyperclip.paste()
    except pyperclip.PyperclipException:
        return None

def set_clipboard_content(text):
    try:
        pyperclip.copy(text)
    except pyperclip.PyperclipException:
        log_action("Error: Could not modify the clipboard.")

def handle_ctrl_c():
    global last_clipboard_content
    with clipboard_lock:
        time.sleep(0.1) 
        new_content = get_clipboard_content()
        if new_content and new_content != last_clipboard_content:
            log_action(f"Copy detected: '{new_content}'")
            clipboard_manager.append(new_content)
            last_clipboard_content = new_content
            log_action(f"Content added to queue. Current queue: {len(clipboard_manager)} items.")

def handle_ctrl_v():
    with clipboard_lock:
        if not clipboard_manager:
            log_action("Nothing to paste. The queue is empty.")
            keyboard.press_and_release('ctrl+v') 
            return
        
        text_to_paste = clipboard_manager.popleft() 
        log_action(f"Pasting item: '{text_to_paste}'")

        set_clipboard_content(text_to_paste)
        time.sleep(0.1)

        keyboard.press_and_release('ctrl+v')
        log_action(f"Paste successful. Current queue: {len(clipboard_manager)} items.")

def handle_clear_queue():
    with clipboard_lock:
        if not clipboard_manager:
            log_action("The queue is already empty.")
            return
        clipboard_manager.clear()
        log_action("Queue completely cleared.")

def main_loop():
    log_action("Sequential Clipboard Manager started.")
    log_action("The program overrides the default behavior of Ctrl+V.")
    log_action("Hotkeys:")
    log_action("- Ctrl+C: Add content to the queue.")
    log_action("- Ctrl+V: Paste the first item from the queue. If empty, pastes the default clipboard content.")
    log_action("- Ctrl+Shift+C: Clear the entire queue.")
    log_action("The program runs in the background. Close the terminal window to stop it.")
    
    keyboard.add_hotkey('ctrl+c', lambda: threading.Thread(target=handle_ctrl_c).start())
    
    keyboard.add_hotkey('ctrl+v', lambda: threading.Thread(target=handle_ctrl_v).start(), suppress=True)
    
    keyboard.add_hotkey('ctrl+shift+c', lambda: threading.Thread(target=handle_clear_queue).start())
    
    keyboard.wait()

if __name__ == "__main__":
    main_loop()