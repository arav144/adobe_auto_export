import pyautogui
import threading
import time
import tkinter as tk
import os
from tkinter import messagebox

# ----- CONFIGURATION -----
running = False
start_button = None

# Input boxes (Global variables)
entry_popup_delay = None
entry_close_delay = None
entry_loop_delay = None

pyautogui.FAILSAFE = True 

# ----- POPUP DETECTION -----
def popup_visible():
    images = ["cancel.png", "bar.png", "processing.png"]
    for img in images:
        if os.path.exists(img):
            try:
                if pyautogui.locateOnScreen(img, confidence=0.8, grayscale=True):
                    return True
            except:
                pass
    return False

# ----- SAFETY CLOSE (LAPTOP FIX) -----
def close_tab_slowly():
    if not running: return 
    print("Action: Closing Tab...")
    
    # 1. Focus Fix (Click Center)
    screen_w, screen_h = pyautogui.size()
    pyautogui.click(screen_w // 2, screen_h // 2)
    time.sleep(0.5)

    if not running: return

    # 2. Slow Key Press
    pyautogui.keyDown('ctrl')
    time.sleep(0.2)
    pyautogui.press('w')
    time.sleep(0.2)
    pyautogui.keyUp('ctrl')

# ----- SMART WAIT (Stops instantly) -----
def smart_sleep(seconds):
    """
    Ye function wait karega, lekin agar STOP dabaya to turant ruk jayega.
    """
    steps = int(seconds * 10)
    for _ in range(steps):
        if not running: return
        time.sleep(0.1)

# ----- MAIN LOGIC -----
def automation_loop():
    # 1. READ VALUES FROM GUI
    try:
        t_popup_start = float(entry_popup_delay.get()) # 1+Enter ke baad wait
        t_before_close = float(entry_close_delay.get()) # Popup hatne ke baad wait
        t_next_loop = float(entry_loop_delay.get())    # Loop ke beech ka gap
    except ValueError:
        messagebox.showerror("Error", "Please enter numbers only in the boxes!")
        stop_auto()
        return

    print(f">>> Settings: PopupWait={t_popup_start}s, CloseWait={t_before_close}s, NextLoop={t_next_loop}s")
    smart_sleep(2) 

    while running:
        if not running: break
        print("\n--- NEW CYCLE ---")

        # STEP A: Press 1 + Enter
        print("Step A: Pressing 1 + Enter")
        pyautogui.press("1")
        time.sleep(0.5)
        if not running: break
        pyautogui.press("enter")

        # STEP B: USER WAIT (Before checking popup)
        print(f"Step B: Waiting {t_popup_start}s before looking for popup...")
        smart_sleep(t_popup_start)
        if not running: break

        # STEP C: FIND POPUP
        print("Step C: Looking for popup...")
        start_wait = time.time()
        popup_found = False
        
        # 10 second tak dhundega
        while time.time() - start_wait < 10:
            if not running: return
            if popup_visible():
                popup_found = True
                print(">>> Popup Found!")
                break
            time.sleep(0.5)

        # STEP D: WAIT FOR EXPORT TO FINISH
        if popup_found:
            print("Step D: Exporting... (Waiting for popup to vanish)")
            while running:
                if not popup_visible():
                    print(">>> Export Complete.")
                    break
                time.sleep(1)
        else:
            print("Warning: Popup nahi dikha (Skipping export wait)")

        if not running: return

        # STEP E: USER WAIT (Before Closing)
        print(f"Step E: Waiting {t_before_close}s before closing...")
        smart_sleep(t_before_close)

        # STEP F: CLOSE TAB
        close_tab_slowly()

        # STEP G: USER WAIT (Before Next Loop)
        print(f"Step G: Waiting {t_next_loop}s before restarting...")
        smart_sleep(t_next_loop)

# ----- GUI HANDLERS -----
def start_auto():
    global running
    running = True
    start_button.config(state="disabled", bg="#cccccc")
    threading.Thread(target=automation_loop, daemon=True).start()

def stop_auto():
    global running
    running = False
    start_button.config(state="normal", bg="SystemButtonFace")
    print(">>> STOPPED")

# ----- GUI DESIGN -----
root = tk.Tk()
root.title("Animate Pro Exporter")
root.geometry("300x350")
root.attributes("-topmost", True)

# Styles
label_font = ("Arial", 10)
entry_font = ("Arial", 12)

# --- INPUT 1 ---
tk.Label(root, text="1. Wait AFTER pressing 1+Enter (Sec):", font=label_font).pack(pady=(10, 0))
entry_popup_delay = tk.Entry(root, font=entry_font, justify='center', width=10)
entry_popup_delay.insert(0, "2") # Default
entry_popup_delay.pack(pady=2)

# --- INPUT 2 ---
tk.Label(root, text="2. Wait BEFORE pressing Ctrl+W (Sec):", font=label_font).pack(pady=(10, 0))
entry_close_delay = tk.Entry(root, font=entry_font, justify='center', width=10)
entry_close_delay.insert(0, "2") # Default
entry_close_delay.pack(pady=2)

# --- INPUT 3 ---
tk.Label(root, text="3. Wait BEFORE Next Loop (Sec):", font=label_font).pack(pady=(10, 0))
entry_loop_delay = tk.Entry(root, font=entry_font, justify='center', width=10)
entry_loop_delay.insert(0, "4") # Default
entry_loop_delay.pack(pady=2)

tk.Label(root, text="-------------------------", fg="gray").pack(pady=5)

# START BUTTON
start_button = tk.Button(root, text="START LOOP", font=("Arial", 14, "bold"), bg="lightgreen", command=start_auto)
start_button.pack(pady=5)

# STOP BUTTON
tk.Button(root, text="STOP", font=("Arial", 12), bg="#ff9999", command=stop_auto).pack(pady=5)

root.mainloop()