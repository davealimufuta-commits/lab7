def lire_fichier_gcode(nom_fichier):
    try:
        with open(line.gcode, "r") as f:
            lignes = f.readlines()
        print(f"{len(lignes)} lignes lues depuis {nom_fichier}")
        return lignes
    except Exception as e:
        print("Erreur lecture fichier :", e)
        return []

def main():
    lignes = lire_fichier_gcode("tonfichier.gcode")
    for i, ligne in enumerate(lignes):
        print(f"{i+1:02d}: {ligne.split()}")

if __name__ == "__main__":
    main()
