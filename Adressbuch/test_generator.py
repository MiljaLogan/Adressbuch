import ast
import random

class UniversalTestGenerator(ast.NodeVisitor):
    def __init__(self, modul_name):
        self.modul_name = modul_name
        self.test_data = [] 
        self.current_function_name = None

    def visit_FunctionDef(self, node):
        # Wir merken uns, in welcher Funktion wir gerade sind
        self.current_function_name = node.name
        self.generic_visit(node)

    def visit_If(self, node):
        if isinstance(node.test, ast.Compare):
            self._sammle_daten(node.test, node.lineno)
        self.generic_visit(node)

    def _sammle_daten(self, compare_node, zeilennummer):
        # Nur einfache Vergleiche: Variable <OP> Zahl
        if not (isinstance(compare_node.left, ast.Name) and isinstance(compare_node.comparators[0], ast.Constant)):
            return

        op = compare_node.ops[0]
        grenzwert = compare_node.comparators[0].value

        # Nur Zahlen verarbeiten
        if not isinstance(grenzwert, (int, float)):
            return

        # --- LOGIK: Grenzwerte UND Äquivalenzklassen ---
        
        # Offset für Zufallswerte (damit wir nicht direkt an der Grenze landen)
        offset = random.randint(5, 15)

        if isinstance(op, ast.Gt): # >
            # 1. Grenzwerte (2-Wert)
            self.test_data.append((grenzwert, f"Grenzwert (Nein): {grenzwert} ist nicht > {grenzwert}", self.current_function_name))
            self.test_data.append((grenzwert + 1, f"Grenzwert (Ja): {grenzwert+1} ist > {grenzwert}", self.current_function_name))
            
            # 2. Äquivalenzklasse (Mitten drin)
            ak_wert = grenzwert + offset
            self.test_data.append((ak_wert, f"ÄK Vertreter (Positiv): {ak_wert} ist deutlich > {grenzwert}", self.current_function_name))
            
        elif isinstance(op, ast.GtE): # >=
            # 1. Grenzwerte
            self.test_data.append((grenzwert - 1, f"Grenzwert (Nein): {grenzwert-1} ist nicht >= {grenzwert}", self.current_function_name))
            self.test_data.append((grenzwert, f"Grenzwert (Ja): {grenzwert} ist >= {grenzwert}", self.current_function_name))
            
            # 2. Äquivalenzklasse
            ak_wert = grenzwert + offset
            self.test_data.append((ak_wert, f"ÄK Vertreter (Positiv): {ak_wert} ist deutlich >= {grenzwert}", self.current_function_name))

        elif isinstance(op, ast.Lt): # <
            # 1. Grenzwerte
            self.test_data.append((grenzwert, f"Grenzwert (Nein): {grenzwert} ist nicht < {grenzwert}", self.current_function_name))
            self.test_data.append((grenzwert - 1, f"Grenzwert (Ja): {grenzwert-1} ist < {grenzwert}", self.current_function_name))
            
            # 2. Äquivalenzklasse
            ak_wert = grenzwert - offset
            self.test_data.append((ak_wert, f"ÄK Vertreter (Positiv): {ak_wert} ist deutlich < {grenzwert}", self.current_function_name))

        elif isinstance(op, ast.LtE): # <=
            # 1. Grenzwerte
            self.test_data.append((grenzwert + 1, f"Grenzwert (Nein): {grenzwert+1} ist nicht <= {grenzwert}", self.current_function_name))
            self.test_data.append((grenzwert, f"Grenzwert (Ja): {grenzwert} ist <= {grenzwert}", self.current_function_name))
            
            # 2. Äquivalenzklasse
            ak_wert = grenzwert - offset
            self.test_data.append((ak_wert, f"ÄK Vertreter (Positiv): {ak_wert} ist deutlich <= {grenzwert}", self.current_function_name))

    def save_to_file(self, filename):
        content = "import pytest\n"
        content += f"from {self.modul_name} import *\n\n"
        
        content += "# Format: (Eingabewert, Beschreibung, Funktionsname)\n"
        content += "test_daten = [\n"
        for wert, beschreibung, func_name in self.test_data:
            # Wir speichern den Funktionsnamen als String im Tupel
            content += f"    ({wert}, '{beschreibung}', '{func_name}'),\n"
        content += "]\n\n"

        content += "@pytest.mark.parametrize('eingabe, beschreibung, func_name', test_daten)\n"
        content += "def test_logik_automatisch(eingabe, beschreibung, func_name):\n"
        content += "    print(f'Teste {func_name} mit: {beschreibung}')\n"
        content += "    \n"
        content += "    # Dynamischer Funktionsaufruf basierend auf dem Namen\n"
        content += "    func = globals()[func_name]\n"
        content += "    ergebnis = func(eingabe)\n"
        content += "    \n"
        content += "    assert ergebnis is not None\n"

        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"✅ Testdatei '{filename}' mit ÄK und Grenzwerten erstellt!")

def generate_final_tests(source_file, output_file):
    modul_name = source_file.replace(".py", "")
    with open(source_file, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read())
    
    generator = UniversalTestGenerator(modul_name)
    generator.visit(tree)
    generator.save_to_file(output_file)

if __name__ == "__main__":
    generate_final_tests("notenrechner.py", "test_final.py")