import time
from pynput.keyboard import Key, Controller, Listener
import threading
import pyperclip
import sys

INSCRIPTIONS = [
"""%register
NEW ERA 
ne
<@1399707407067910237>""",
"""%register
ENDLESS E-SPORT 
es
<@1205076271424348184>""",
"""%register
TEAM WEED 
w
<@870699095398969384>"""
]

TOUCHE_DECLENCHEUR = Key.f10
TIMEOUT = 0.03  # 100ms
keyboard = Controller()

def reset_clipboard():
    try:
        pyperclip.copy("")
    except pyperclip.PyperclipException:
        print("Avertissement: Impossible de réinitialiser le presse-papier au lancement.")

def send_registrations():
    print("Début de l'envoi rapide...")
    
    try:
        clipboard_backup = pyperclip.paste()
    except pyperclip.PyperclipException:
        clipboard_backup = None

    for i, inscription_texte in enumerate(INSCRIPTIONS):
        try:
            pyperclip.copy(inscription_texte)
            time.sleep(TIMEOUT)

            with keyboard.pressed(Key.ctrl):
                keyboard.press('v')
                keyboard.release('v')
            time.sleep(TIMEOUT)

            keyboard.press(Key.enter)
            keyboard.release(Key.enter)
            time.sleep(TIMEOUT)

            
            print(f"Équipe {i + 1} envoyée.")
        except pyperclip.PyperclipException:
            print("Erreur: Impossible de manipuler le presse-papier. Le script s'arrête.")
            break
        except Exception as e:
            print(f"Une erreur inattendue est survenue : {e}")
            break

    if clipboard_backup:
        pyperclip.copy(clipboard_backup)
        time.sleep(TIMEOUT)

        
    print("✅ 3 inscriptions envoyées!")

def on_release(key):
    try:
        if key == TOUCHE_DECLENCHEUR:
            threading.Thread(target=send_registrations).start()
        elif hasattr(key, 'char') and key.char == 'q':
            print("Arrêt du script.")
            sys.exit(0)
    except AttributeError:
        pass

def start_script():
    print(f"--- Envoi Rapide Discord Optimisé ---")
    
    reset_clipboard()
    
    print(f"1. Ouvrez Discord et cliquez dans le champ de texte.")
    print(f"2. Appuyez sur la touche {TOUCHE_DECLENCHEUR.name} pour lancer l'envoi.")
    print(f"3. Appuyez sur Q pour arrêter le script.")
    
    with Listener(on_release=on_release) as listener:
        listener.join()

if __name__ == "__main__":
    try:
        import pyperclip
    except ImportError:
        print("Erreur: La librairie 'pyperclip' est manquante (pip install pyperclip).")
        sys.exit(1)
    
    try:
        start_script()
    except Exception as e:
        print(f"Une erreur fatale s'est produite: {e}")
