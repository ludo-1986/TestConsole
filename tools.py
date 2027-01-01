import json
import os
from pathlib import Path
from rich import print
import shutil
import sys

def get_base_dir() -> Path:
    """Retourne le dossier des assets statiques (lecture seule dans l'APK)"""
    return Path(__file__).parent.parent / "assets"

def get_data_dir() -> Path:
    """Retourne le dossier persistant et inscriptible officiel de Flet"""
    # Flet fournit automatiquement ce chemin sur mobile et desktop
    app_storage_data = os.getenv("FLET_APP_STORAGE_DATA")
    dev = sys.platform == "linux"
    
    if app_storage_data and not dev:
        data_path = Path(app_storage_data)
        data_path.mkdir(parents=True, exist_ok=True)
        return data_path
    
    # En développement local sur ton PC (Ubuntu)
    local_dir = Path(__file__).parent / "assets"
    local_dir.mkdir(parents=True, exist_ok=True)
    return local_dir

# Initialisation des chemins
assets_dir = get_base_dir()
data_dir = get_data_dir()

# Variable utilitaire
except_colors = [
    "PRIMARY", "ON_PRIMARY", "PRIMARY_CONTAINER", "ON_PRIMARY_CONTAINER", "PRIMARY_FIXED", "PRIMARY_FIXED_DIM", "ON_PRIMARY_FIXED", "ON_PRIMARY_FIXED_VARIANT",
    "SECONDARY", "ON_SECONDARY", "SECONDARY_CONTAINER", "ON_SECONDARY_CONTAINER", "SECONDARY_FIXED", "SECONDARY_FIXED_DIM", "ON_SECONDARY_FIXED", "ON_SECONDARY_FIXED_VARIANT",
    "TERTIARY", "ON_TERTIARY", "TERTIARY_CONTAINER", "ON_TERTIARY_CONTAINER", "TERTIARY_FIXED", "TERTIARY_FIXED_DIM", "ON_TERTIARY_FIXED", "ON_TERTIARY_FIXED_VARIANT",
    "ERROR", "ON_ERROR", "ERROR_CONTAINER", "ON_ERROR_CONTAINER",
    "SURFACE", "ON_SURFACE", "ON_SURFACE_VARIANT", "SURFACE_TINT", "SURFACE_DIM", "SURFACE_BRIGHT", "SURFACE_CONTAINER", "SURFACE_CONTAINER_LOW", "SURFACE_CONTAINER_LOWEST", "SURFACE_CONTAINER_HIGH", "SURFACE_CONTAINER_HIGHEST",
    "OUTLINE",
    "OUTLINE_VARIANT",
    "SHADOW",
    "SCRIM",
    "INVERSE_SURFACE",
    "ON_INVERSE_SURFACE",
    "INVERSE_PRIMARY",
    "BLACK",
    "WHITE",
    "TRANSPARENT"
]
except_nb = ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9")

# load a JSON file
def read_file(dir: str="data", file_name: str="config.json") -> dict|list[dict]|bool:
    
    """
        Lecture des fichiers Json
        
        dir : STR -> nom du dossier dans lequel se trouve le fichier
        file_name : STR -> nom du fichier source
        
        return : DICT | LIST -> Le contenu du fichier Json
    """
    
    # Si on lit des données utilisateur, on cherche dans le dossier de données persistant
    if dir in ["data", "imgdata"]:
        file_path = data_dir / dir / file_name
    else:
        file_path = assets_dir / dir / file_name
    
    try:
        with file_path.open("r", encoding="utf-8") as f:
            
            return json.load(f)
        
    except FileNotFoundError:
        return False
    
    
def save_file(data: dict|list|str, file_name: str, old: str|bool=False, is_json: bool=True) -> tuple|None:
    """
        Sauvegarde des données dans un fichier JSON et copie des images
        
        data : 
            dict | list -> Les données à enregistrer 
            str -> chemin de l'image à copier
                return : if data == str:
                    (str|bool, str)
                    
        dir : str 
            -> nom du dossier dans lequel se trouve le fichier JSON
            -> nom du dossier dans lequel se copie l'image
            
        file_name : str -> nom du fichier de destination
        
    """
    
    if not isinstance(data, (dict, list)):
        # Sauvegarde de l'image dans le dossier persistant
        dir_path = data_dir / "imgdata" / file_name
        dir_path.parent.mkdir(parents=True, exist_ok=True)
        src_path = Path(data).resolve()
        shutil.copy(src_path, dir_path)
        message = "Pas d'ancienne image"
            
        if old:
            
            try:
                os.remove(os.path.join(data_dir, old))
                message = f"Image - {old.split('/')[-1]} - supprimée"
                
            except:
                message = f"Chemin : {old} introuvable !!!"
                
        return f"imgdata/{file_name}", message
            
    else:
        # Sauvegarde du JSON dans le dossier persistant
        file_path = data_dir / "data" / file_name
        file_path.parent.mkdir(parents=True, exist_ok=True)
        if is_json:
            with file_path.open("w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=4)
        else:
            with file_path.open("w", encoding="utf-8") as f:
                for i in data:
                    f.write(str(i).expandtabs(4) + "\n")
    
def validate_mandatory_fields(input_data: dict, fields_to_check: list[tuple[str, str]]) -> list[str]:
    """
    Vérifie une liste de champs obligatoires.
    :param input_data: Le dictionnaire contenant les données des champs.
    :param fields_to_check: Une liste de tuples (clé_du_champ, nom_affichable).
    :return: La liste des noms des champs qui sont vides.
    """
    missing_fields = []
    
    field = {
        "profile" : [
            ("first_name", "Prénom"),
            ("last_name", "Nom"),
            ("height", "Taille")
        ],
        "news" : [
            ("feel", "Humeur"),
            ("title", "Titre de la journée")
        ],
        "walking" : [
            ("title", "Titre"),
            ("feet", "Nombre de pas"),
            ("difficult", "Niveau de difficulté")
        ],
        "receipt" : [
            ("title", "Titre"),
            ("ingredient", "Liste des ingrédients"),
            ("description", "Description")
        ],
        "idea" : [
            ("title", "Titre"),
            ("description", "Description")
        ]
    }
    
    for key, label in field.get(fields_to_check):
        value = input_data.get(key)
        # On vérifie si la valeur est absente, None ou vide
        if not value or (isinstance(value, str) and not value.strip()):
            missing_fields.append(label)
    return missing_fields

def replace_char(word: str, to_change: dict) -> str:
        replacements = str.maketrans(to_change)
        return word.lower().translate(replacements)

def ask_number(question: str, integer: bool = False, date: bool = False) -> str | int:
    """
    Return answer str or int
    
    question : mandatory : str -> Question to ask the user
    integer : bool -> False : default -> return str | True -> return int
    date : bool -> True : validates length (6 or 8 digits)
    """
    nb_min_max = [6, 8]
    
    display_question = question
    if date:
        display_question = f"{question} ({min(nb_min_max)} ou {max(nb_min_max)} chiffres)"
    
    while True:
        answer = input(f"{display_question.capitalize().strip()} --> ").strip()
        
        if not answer.isdigit():
            print(f"[{'#812203'}]ERROR : ONLY NUMBERS; you must enter only numbers.[/]")
            continue
            
        if date and len(answer) not in nb_min_max:
            print(f"[{'#812203'}]ERROR : ONLY {min(nb_min_max)} OR {max(nb_min_max)} DIGITS.[/]")
            continue
            
        if integer:
            return int(answer)
        return answer
    
def info(strong: bool=False, *args):
    color = "#FF2500" if strong else "#FFFF25"
    for i in args:
        return print(f"[{color}]{i}[/]")
