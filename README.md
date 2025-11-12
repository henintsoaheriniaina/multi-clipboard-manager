# 📋 Sequential Copy-Paste Utility (Python)

This lightweight Python script enhances your clipboard functionality by turning it into a sequential queue. It allows you to copy multiple items and paste them back in the exact order they were copied (First In, First Out - FIFO).

Perfect for repetitive data transfer tasks, such as filling forms or moving data between columns where the order is critical.

---

## 🚀 How It Works

The utility overrides the standard behavior of `Ctrl+V` to manage a **queue** of copied text.

The core principle is:
**Copy (1) → Copy (2) → Copy (3) → Paste (1) → Paste (2) → Paste (3)**

1.  **Capturing:** Every time you press `Ctrl+C`, the script captures the content and adds it to an internal queue (up to 10 items).

2.  **Pasting:** When you press `Ctrl+V`, the script retrieves the oldest item from its queue, temporarily sets it to the system clipboard, simulates a paste action, and then removes it from the queue.

---

## ⚙️ Installation and Requirements

This script requires the Python interpreter and two main Python libraries: `keyboard` (for detecting and simulating keystrokes) and `pyperclip` (for accessing the system clipboard).

### 1. Requirements

**Ensure you have Python 3 installed on your system.**

Then, install the necessary libraries:
pip install keyboard pyperclip

### 2. Running the Script

You can run the script from your terminal:
Voici le contenu complet du README.md dans un seul bloc de code Markdown, comme demandé :

Markdown

# 📋 Sequential Copy-Paste Utility (Python)

This lightweight Python script enhances your clipboard functionality by turning it into a sequential queue. It allows you to copy multiple items and paste them back in the exact order they were copied (First In, First Out - FIFO).

Perfect for repetitive data transfer tasks, such as filling forms or moving data between columns where the order is critical.

---

## 🚀 How It Works

The utility overrides the standard behavior of `Ctrl+V` to manage a **queue** of copied text.

The core principle is:
**Copy (1) → Copy (2) → Copy (3) → Paste (1) → Paste (2) → Paste (3)**

1.  **Capturing:** Every time you press `Ctrl+C`, the script captures the content and adds it to an internal queue (up to 10 items).

2.  **Pasting:** When you press `Ctrl+V`, the script retrieves the oldest item from its queue, temporarily sets it to the system clipboard, simulates a paste action, and then removes it from the queue.

---

## ⚙️ Installation and Requirements

This script requires the Python interpreter and two main Python libraries: `keyboard` (for detecting and simulating keystrokes) and `pyperclip` (for accessing the system clipboard).

### 1. Requirements

**Ensure you have Python 3 installed on your system.**

Then, install the necessary libraries:

pip install keyboard pyperclip


### 2. Running the Script

You can run the script from your terminal:

python your_script_name.py


*(Replace `your_script_name.py` with the actual name of your file.)*

---

## ⌨️ Usage (Hotkeys)

Once the script is running, it operates in the background and uses the following hotkeys:

| Hotkey | Action | Description | 
| :--- | :--- | :--- |
| **`Ctrl + C`** | **Copy & Queue** | Adds the currently copied item to the sequential queue. | 
| **`Ctrl + V`** | **Sequential Paste** | Pastes the **first** item from the queue (FIFO). If the queue is empty, it executes the default system paste. | 
| **`Ctrl + Shift + C`** | **Clear Queue** | Empties the entire sequential queue instantly. | 

---

## 🛑 Stopping the Script

To stop the utility, simply close the terminal window where the script is running. The `keyboard.wait()` function keeps the process active until the window is closed or the process is manually terminated.

---

## ⚠️ Important Notes

* This script works by **overriding** the default `Ctrl+V` behavior while it is running.

* The queue size is limited to **10** items (`QUEUE_SIZE = 10`). Once full, the oldest item is automatically discarded when a new one is added.

* The script uses threading to ensure smooth, non-blocking operation, even when dealing with multiple rapid key presses.
