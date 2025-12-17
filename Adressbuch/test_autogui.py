import pyautogui
import subprocess
import time
import os

# Sicherheitsfunktion: Maus in die Ecke ziehen bricht das Skript sofort ab
pyautogui.FAILSAFE = True 

def test_e2e_workflow():
    print("1. Starte Anwendung...")
    # Starte dein Adressbuch (Dateiname muss stimmen!)
    process = subprocess.Popen(["python", "adressbuch.py"])
    
    # Warte kurz, bis das Fenster wirklich da ist
    time.sleep(2) 

    try:
        print("2. Suche Label 'Name:' (als Anker)...")
        
        # Wir suchen den Text "Name:", weil der eindeutig ist.
        # confidence=0.8 braucht 'pip install opencv-python'. 
        # Falls du das nicht hast, lösche 'confidence=0.8' aus der Klammer.
        label_pos = pyautogui.locateCenterOnScreen('label_name.png', confidence=0.8)
        
        if label_pos:
            print(f"   Label gefunden bei {label_pos}.")
            
            # A) Maus zum Text "Name:" bewegen
            pyautogui.moveTo(label_pos)
            
            # B) Maus 25 Pixel nach UNTEN bewegen (in das weiße Feld darunter)
            # Falls er nicht trifft, ändere die 25 in 30 oder 20.
            pyautogui.moveRel(0, 25) 
            
            # C) Klicken, um das Feld zu aktivieren
            pyautogui.click()
            
            print("3. Fülle Formular aus...")
            # Jetzt tippen wir
            pyautogui.write("E2E Roboter", interval=0.1) 
            
            # Mit TAB ins nächste Feld (Adresse) springen
            pyautogui.press("tab") 
            pyautogui.write("Roboterstrasse 1", interval=0.1)
            
            # Mit TAB ins nächste Feld (Telefon) springen
            pyautogui.press("tab") 
            pyautogui.write("00000", interval=0.1)
            
            print("4. Suche Button 'Hinzufügen'...")
            add_btn_pos = pyautogui.locateCenterOnScreen('btn_add.png', confidence=0.8)
            
            if add_btn_pos:
                print("   Button gefunden. Klicke...")
                pyautogui.click(add_btn_pos)
                print("✅ Test erfolgreich: Formular ausgefüllt und abgeschickt.")
                
                # Optional: Kurze Pause, damit du das Ergebnis sehen kannst
                time.sleep(2)
            else:
                print("❌ FEHLER: Button 'Hinzufügen' nicht gefunden. Screenshot prüfen!")
                
        else:
            print("❌ FEHLER: Label 'Name:' nicht gefunden. Screenshot prüfen!")

    except Exception as e:
        print(f"❌ Ein Fehler ist aufgetreten: {e}")

    finally:
        print("5. Test beendet. Schließe Anwendung...")
        # Wir beenden das Adressbuch wieder sauber
        process.terminate() 

if __name__ == "__main__":
    test_e2e_workflow()