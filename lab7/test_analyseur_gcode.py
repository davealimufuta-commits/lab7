def analyser_ligne_gcode(ligne):
    ligne = ligne.strip()
    if ligne == "" or ligne.startswith(";"):
        return (None, None)

    if ligne.startswith("G1"):
        params = ligne.split()
        angles = {}
        for p in params:
            if p.startswith("S"):
                angles["S"] = float(p[1:])
            elif p.startswith("E"):
                angles["E"] = float(p[1:])
        return ("G1", angles)

    elif ligne.startswith("M3"):
        return ("M3", None)
    elif ligne.startswith("M5"):
        return ("M5", None)
    elif ligne.startswith("M18"):
        return ("M18", None)
    else:
        return (None, None)

def main():
    with open("tonfichier.gcode", "r") as f:
        for ligne in f:
            cmd, params = analyser_ligne_gcode(ligne)
            print(f"→ {ligne.strip()}  ➜  {cmd}, {params}")

if __name__ == "__main__":
    main()
