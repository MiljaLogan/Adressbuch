# notenrechner.py

def berechne_note(punkte):
    if punkte < 0:
        return "Ungültig (zu klein)"
    
    if punkte > 100:
        return "Ungültig (zu groß)"

    if punkte >= 90:
        return "Sehr Gut"
    
    if punkte >= 75:
        return "Gut"
        
    if punkte >= 50:
        return "Bestanden"
        
    return "Nicht bestanden"