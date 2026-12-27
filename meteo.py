import requests

# Indiquer le nom de votre ville
ville = "Québec"

CODES_METEO = {
    0: "Ciel dégagé",
    1: "Principalement dégagé",
    2: "Partiellement nuageux",
    3: "Couvert",
    45: "Brouillard",
    48: "Brouillard givrant",
    51: "Bruine légère",
    53: "Bruine modérée",
    55: "Bruine dense",
    56: "Bruine verglaçante légère",
    57: "Bruine verglaçante dense",
    61: "Pluie légère",
    63: "Pluie modérée",
    65: "Pluie forte",
    66: "Pluie verglaçante légère",
    67: "Pluie verglaçante forte",
    71: "Chute de neige légère",
    73: "Chute de neige modérée",
    75: "Chute de neige forte",
    77: "Grains de neige",
    80: "Averses de pluie légères",
    81: "Averses de pluie modérées",
    82: "Averses de pluie violentes",
    85: "Averses de neige légères",
    86: "Averses de neige fortes",
    95: "Orage",
    96: "Orage avec grêle légère",
    97: "Orage violent",
    99: "Orage avec grêle forte",
}

RESET = "\033[0m"
VERT = "\033[92m"
JAUNE = "\033[93m"
ORANGE = "\033[38;5;208m"
ROUGE = "\033[91m"
MAGENTA = "\033[95m"

def niveau_uv(uv):
    if uv <= 2:
        return "faible", VERT
    elif uv <= 5:
        return "modéré", JAUNE
    elif uv <= 7:
        return "haut", ORANGE
    elif uv <= 10:
        return "très haut", ROUGE
    else:
        return "extrême", MAGENTA
        
def niveau_vent(vitesse):
    if vitesse < 1:
        return "Calme", "\033[38;5;46m"              # Vert vif
    elif vitesse <= 5:
        return "Très légère brise", "\033[38;5;82m"  # Vert clair
    elif vitesse <= 11:
        return "Légère brise", "\033[38;5;118m"      # Vert lime
    elif vitesse <= 19:
        return "Petite brise", "\033[38;5;154m"      # Vert-jaune
    elif vitesse <= 28:
        return "Jolie brise", "\033[38;5;190m"       # Jaune-vert
    elif vitesse <= 38:
        return "Bonne brise", "\033[38;5;226m"       # Jaune
    elif vitesse <= 49:
        return "Vent frais", "\033[38;5;220m"        # Jaune-or
    elif vitesse <= 61:
        return "Grand frais", "\033[38;5;214m"       # Orange clair
    elif vitesse <= 74:
        return "Coup de vent", "\033[38;5;208m"      # Orange
    elif vitesse <= 88:
        return "Fort coup de vent", "\033[38;5;202m" # Orange-rouge
    elif vitesse <= 102:
        return "Tempête", "\033[38;5;196m"           # Rouge
    elif vitesse <= 117:
        return "Violente tempête", "\033[38;5;198m"  # Rouge-magenta
    else:
        return "Ouragan", "\033[38;5;201m"           # Magenta

def niveau_precipitation(mm):
    if mm < 1.0:
        return "Faible", "\033[38;5;46m"    # Vert vif
    elif mm < 2.0:
        return "Faible", "\033[38;5;82m"    # Vert clair
    elif mm < 4.0:
        return "Modérée", "\033[38;5;118m"  # Vert lime
    elif mm < 8.0:
        return "Modérée", "\033[38;5;154m"  # Vert-jaune
    elif mm < 12.0:
        return "Modérée", "\033[38;5;190m"  # Jaune-vert
    elif mm < 16.0:
        return "Modérée", "\033[38;5;226m"  # Jaune
    elif mm < 24.0:
        return "Modérée", "\033[38;5;220m"  # Jaune-or
    elif mm < 32.0:
        return "Modérée", "\033[38;5;214m"  # Orange clair
    elif mm < 50.0:
        return "Modérée", "\033[38;5;208m"  # Orange
    elif mm < 64.0:
        return "Modérée", "\033[38;5;202m"  # Orange-rouge
    elif mm < 100.0:
        return "Forte", "\033[38;5;196m"    # Rouge
    elif mm < 125.0:
        return "Forte", "\033[38;5;197m"    # Rouge-rosé
    elif mm < 200.0:
        return "Forte", "\033[38;5;198m"    # Rouge-magenta
    else:
        return "Forte", "\033[38;5;201m"    # Magenta

def niveau_neige(cm):
    if cm < 0.2:
        return "Faible", "\033[38;5;46m"    # Vert vif
    elif cm < 0.3:
        return "Faible", "\033[38;5;82m"    # Vert clair
    elif cm < 0.5:
        return "Modérée", "\033[38;5;118m"  # Vert lime
    elif cm < 0.75:
        return "Modérée", "\033[38;5;154m"  # Vert-jaune
    elif cm < 1.0:
        return "Modérée", "\033[38;5;190m"  # Jaune-vert
    elif cm < 1.5:
        return "Modérée", "\033[38;5;226m"  # Jaune
    elif cm < 2.0:
        return "Modérée", "\033[38;5;220m"  # Jaune-or
    elif cm < 3.0:
        return "Modérée", "\033[38;5;214m"  # Orange clair
    elif cm < 4.0:
        return "Modérée", "\033[38;5;208m"  # Orange
    elif cm < 5.0:
        return "Modérée", "\033[38;5;202m"  # Orange-rouge
    elif cm < 7.5:
        return "Forte", "\033[38;5;196m"    # Rouge
    elif cm < 10.0:
        return "Forte", "\033[38;5;197m"    # Rouge-rosé
    elif cm < 20.0:
        return "Forte", "\033[38;5;198m"    # Rouge-magenta
    else:
        return "Forte", "\033[38;5;201m"    # Magenta

def niveau_ressenti(temp):
    # Chaleur : vert -> magenta
    if temp >= 46:
        return "Danger, risque coup de chaleur", "\033[38;5;201m"  # Magenta
    elif temp >= 40:
        return "Chaleur très inconfortable", "\033[38;5;196m"      # Rouge
    elif temp >= 30:
        return "Chaleur inconfortable", "\033[38;5;208m"           # Orange
    elif temp >= 20:
        return "Chaleur légère", "\033[38;5;226m"                  # Jaune
    elif temp >= 1:
        return "Bien si habillé", "\033[38;5;46m"                  # Vert vif
    # Froid : vert-cyan -> bleu foncé
    elif temp >= -9.9:
        return "Légère fraicheur", "\033[38;5;49m"                  # Vert-turquoise
    elif temp >= -27.9:
        return "Froid inconfortable", "\033[38;5;51m"                    # Cyan
    elif temp >= -39.9:
        return "Gelures en 10-30 min.", "\033[38;5;39m"            # Bleu clair
    elif temp >= -47.9:
        return "Gelures en 5-10 min.", "\033[38;5;27m"             # Bleu moyen
    elif temp >= -54.9:
        return "Gelures en 2-5 min.", "\033[38;5;21m"              # Bleu vif
    else:
        return "Gelures en moins de 2 min.", "\033[38;5;19m"       # Bleu foncé
        
def temp_actuel(temp):
    # Chaleur : vert -> magenta
    if temp >= 46:
        return "Danger, risque coup de chaleur", "\033[38;5;201m"  # Magenta
    elif temp >= 40:
        return "Chaleur très inconfortable", "\033[38;5;196m"      # Rouge
    elif temp >= 30:
        return "Chaleur inconfortable", "\033[38;5;208m"           # Orange
    elif temp >= 20:
        return "Chaleur légère", "\033[38;5;226m"                  # Jaune
    elif temp >= 1:
        return "Bien si habillé", "\033[38;5;46m"                  # Vert vif
    # Froid : vert-cyan -> bleu foncé
    elif temp >= -9.9:
        return "Légère fraicheur", "\033[38;5;49m"                  # Vert-turquoise
    elif temp >= -27.9:
        return "Froid inconfortable", "\033[38;5;51m"                    # Cyan
    elif temp >= -39.9:
        return "Gelures en 10-30 min.", "\033[38;5;39m"            # Bleu clair
    elif temp >= -47.9:
        return "Gelures en 5-10 min.", "\033[38;5;27m"             # Bleu moyen
    elif temp >= -54.9:
        return "Gelures en 2-5 min.", "\033[38;5;21m"              # Bleu vif
    else:
        return "Gelures en moins de 2 min.", "\033[38;5;19m"       # Bleu foncé

def afficher_meteo(ville):
    # 1. Trouver les coordonnées de la ville
    geo = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": ville, "count": 1, "language": "fr", "format": "json"},
        timeout=10,
    )
    geo.raise_for_status()
    resultats = geo.json().get("results")
    if not resultats:
        print("Ville introuvable.")
        return

    lieu = resultats[0]
    lat, lon = lieu["latitude"], lieu["longitude"]
    nom_affiche = f"{lieu['name']}, {lieu.get('country', '')}".strip(", ")

    # 2. Récupérer la météo actuelle + les variables horaires correspondantes
    meteo_rep = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": lat,
            "longitude": lon,
            "current": (
                "temperature_2m,relative_humidity_2m,apparent_temperature,"
                "precipitation,rain,showers,snowfall,cloud_cover,wind_speed_10m,"
                "weather_code"
            ),
            "hourly": (
                "snow_depth,precipitation_probability,dew_point_2m,"
                "visibility,cloud_cover_low,cloud_cover_mid,cloud_cover_high,uv_index"
            ),
            "forecast_days": 1,
            "timezone": "auto",
        },
        timeout=10,
    )
    meteo_rep.raise_for_status()
    data = meteo_rep.json()
    actuel = data["current"]
    horaire = data["hourly"]

    # Trouver l'index horaire correspondant à l'heure actuelle (format YYYY-MM-DDTHH:00)
    heure_actuelle = actuel["time"][:13] + ":00"
    idx = horaire["time"].index(heure_actuelle)

    ligne = "=" * 40
    print(f"\n{ligne}")
    print(f"Météo actuelle à {nom_affiche}")
    print(ligne)
    temperature = actuel["temperature_2m"]
    texte_temperature, couleur_temperature = temp_actuel(temperature)
    print(f"Température          : {couleur_temperature}{temperature} °C ({texte_temperature}){RESET}")
    ressenti = actuel["apparent_temperature"]
    texte_ressenti, couleur_ressenti = niveau_ressenti(ressenti)
    print(f"Ressenti             : {couleur_ressenti}{ressenti} °C ({texte_ressenti}){RESET}")
    print(f"Humidité             : {actuel['relative_humidity_2m']} %")
    vent = actuel["wind_speed_10m"]
    texte_vent, couleur_vent = niveau_vent(vent)
    print(f"Vent                 : {couleur_vent}{vent} km/h ({texte_vent}){RESET}")
    print(ligne)
    print(f"Prob. précip.        : {horaire['precipitation_probability'][idx]} % de précipitations pour la prochaine heure")
    print(f"Pluie                : {actuel['rain']} mm de pluie en continu")
    pluie_heure = actuel["showers"]
    texte_pluie, couleur_pluie = niveau_precipitation(pluie_heure)
    print(f"Total de pluie       : {couleur_pluie}{pluie_heure} mm ({texte_pluie}){RESET} dans la dernière heure")
    neige = actuel["snowfall"]
    texte_neige, couleur_neige = niveau_neige(neige)
    print(f"Chute neige          : {couleur_neige}{neige} cm ({texte_neige}){RESET} dans la dernière heure")
    print(f"Total précipitation  : {actuel['precipitation']} mm/h (pluie + total de pluie + chute de neige)")
    print(f"Épaisseur neige      : {horaire['snow_depth'][idx]} m de neige au sol")
    print(ligne)
    print(f"Point de rosée       : {horaire['dew_point_2m'][idx]} °C")
    print(f"Visibilité           : {horaire['visibility'][idx] / 1000:.1f} km")
    print(f"Couverture nuageuse  : {actuel['cloud_cover']} %")
    print(f"Nuage/brouillard bas : {horaire['cloud_cover_low'][idx]} %")
    print(f"Nuage modéré         : {horaire['cloud_cover_mid'][idx]} %")
    print(f"Nuage haut           : {horaire['cloud_cover_high'][idx]} %")
    print(ligne)
    uv = horaire["uv_index"][idx]
    texte_uv, couleur = niveau_uv(uv)
    print(f"Indice UV            : {couleur}{uv} ({texte_uv}){RESET}")
    code = actuel["weather_code"]
    description = CODES_METEO.get(code, f"Code inconnu ({code})")
    print(f"Spécial              : {JAUNE}{description}{RESET}")
    
try:
    afficher_meteo(ville)
except requests.exceptions.RequestException as e:
    print(f"Impossible de récupérer la météo : {e}")
except (KeyError, IndexError, ValueError) as e:
    print(f"Données météo invalides : {e}")

