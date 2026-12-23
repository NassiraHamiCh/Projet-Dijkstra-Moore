import base64
import math
import streamlit as st
from streamlit_option_menu import option_menu
from pathlib import Path


# Configuration de l'app 
st.set_page_config(
        page_title="Algorithme de Dijkstra-Moore", 
        layout="wide"
    )

# Style CSS
st.markdown(
    """
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
<style>

    /*sidebar*/
    [data-testid="stSidebar"] {
        background: #FFFFFF !important;
        color: black !important;
        padding: 20px 10px !important;
        border-top-right-radius: 25px;
        border-bottom-right-radius: 25px;
    }

    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1.5rem;
    }

    .block-container {
        padding-top: 3rem;
    }

    button[kind="primary"] {
        background-color: #0066CC;
        color: white;
        width: 300px;
        padding: 0.6rem 1.2rem;
        border: none;
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.2s ease-in-out;
    }

    div.stButton > button[kind="primary"]:hover {
        background-color: #004C99;
        transform: translateY(-2px);
        box-shadow: 0 4px 12px #64748B;
        color: white;
    }

    div.stButton > button[kind="primary"]:active {
        background-color: #004C99;
        transform: translateY(0);
    }

</style>
""", unsafe_allow_html=True,)

# Barre de navigation
selected = option_menu(
    menu_title=None,
    options=[
        "Accueil",
        "Théorie",
        "Biographie",
        "Utilité",
        "Processus",
        "Test",
        "À propos",
    ],
    icons=[
        "house",
        "book",
        "person-fill",
        "lightbulb",
        "gear",
        "play-circle",
        "info-circle",
    ],
    default_index=0,
    orientation="horizontal",
    styles={
        "container": {
            "padding": "0 !important",
            "background-color": "transparent",
        },
        "icon": {"font-size": "16px"},
        "nav-link": {
            "color": "#64748B",
            "font-size": "15px",
            "font-weight": "600",
            "text-align": "center",
            "margin": "0px 4px",
            "padding": "0.6rem 1.2rem",
            "border-radius": "8px",
            "transition": "all 0.2s ease-in-out",
            "--hover-color": "#6394ff",
        },
        "nav-link-selected": {
            "background-color": "#0066CC",
            "color": "white",
            "font-weight": "600",
            "box-shadow": "0 4px 12px rgba(0, 102, 204, 0.3)",
        },
    },
)


# Fonction : Dijkstra-Moore
def dijkstra_moore(sommets, aretes, s):

  # Construction du graphe oriente
  adj = {v: [] for v in sommets}

  for u, v, longueur in aretes:
    if longueur < 0:
      raise ValueError("Les longueurs négatives ne sont pas autorisées.")
    adj[u].append((v, longueur))


  # a - Initialisation
  Y = {s}
  Ybar = set(sommets) - Y
  D = {i: math.inf for i in sommets}
  D[s] = 0
  pred = {i: None for i in sommets}

  # Initialisation des voisins du sommet de départ et des prédécesseurs
  for voisin, longueur in adj[s]:
    if longueur < D[voisin]:
      D[voisin] = longueur
      pred[voisin] = s


  # b - Sélection du sommet j
  numero = 0

  while Ybar:
    numero += 1

    # Sélection du sommet de distance minimale
    j = min(Ybar, key=lambda i: (D[i], str(i)))

    # Retirer j de Ybar et l'ajouter à Y
    Ybar.remove(j)
    Y.add(j)

    # Si Ybar est vide : fin
    if len(Ybar) == 0:
      break

    # c - Mise à jour des distances et des prédécesseurs


# Fonction de reconstruction du chemin optimal
def reconstruire_chemin(pred, depart, arrivee):
        return

# Fonction d'affichage du graphe
def afficher_graphe(sommets, aretes):
    return

#fct pour charger les images 
def get_base64_image(image_path):
    with open(image_path, "rb") as img_file:
      return base64.b64encode(img_file.read()).decode()

BASE_DIR= Path(__file__).parent 
img_base64 = get_base64_image(BASE_DIR/"images/image5.jpg")
graphe_base64 = get_base64_image(BASE_DIR/"images/graphe.png")


#page accueil

if selected == "Accueil":
  #le bannière principale
  st.markdown(
      f"""
    <div style="
        padding: 45px 35px;
        background-image: url('data:image/jpeg;base64,{img_base64}');
        background-size: cover;
        background-position: center;
        border-radius: 14px;
        color: white;
        margin-bottom: 25px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
    ">
        <h1 style="color: white; margin: 0 0 10px 0; font-size: 32px; font-weight: 700;">
            Algorithme de Dijkstra-Moore (1959)
        </h1>
        <p style="color: #E2E8F0; margin: 0; font-size: 16px;">
            Une exploration interactive pour visualiser et comprendre le plus court chemin.
        </p>
    </div>
    """, unsafe_allow_html=True,)

  col1, col2 = st.columns([1.15, 1], gap="large")
  with col1:
    st.markdown(
        """
        <div style="
            background-color: #FFFFFF;
            padding: 28px;
            border-radius: 14px;
            border: 1px solid #E2E8F0;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.03);
            margin-bottom: 15px;
        ">
            <h3 style="color: #0F172A; margin-top: 0; margin-bottom: 14px; font-size: 22px;">
                Bienvenue dans Dijkstra App
            </h3>
            <p style="color: #475569; font-size: 15px; line-height: 1.6; margin-bottom: 12px;">
                Cette application interactive vous permet de découvrir et de comprendre le fonctionnement de l'algorithme de recherche du plus court chemin dans un graphe pondéré.
            </p>
            <p style="color: #475569; font-size: 15px; line-height: 1.6; margin-bottom: 0;">
                Explorez la théorie, testez vos propres graphes étape par étape et visualisez instantanément le trajet optimal entre deux sommets.
            </p>
        </div>
        """, unsafe_allow_html=True,)

    if st.button("Commencer le test", type="primary", use_container_width=True):
      st.info(
          "Sélectionnez l'onglet **Test** dans la barre en haut pour démarrer !"
      )

  with col2:
    st.markdown(
        f"""
        <div style="
            background-color: #FFFFFF;
            padding: 20px;
            border-radius: 14px;
            border: 1px solid #E2E8F0;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.03);
            display: flex;
            justify-content: center;
            align-items: center;
            height: 255px;
        ">
            <img src="data:image/png;base64,{graphe_base64}" style="max-height: 100%; max-width: 100%;">
        </div>
        """,
        unsafe_allow_html=True,
    )


# les autres section/onglets
# Théorie
elif selected == "Théorie":
    st.markdown(""" """, unsafe_allow_html=True)

# Biographie
elif selected == "Biographie":
    st.markdown(""" """, unsafe_allow_html=True)

 
# Utilité
elif selected == "Utilité":
    st.markdown(""" """, unsafe_allow_html=True)


# Processus
elif selected == "Processus":
    st.markdown(""" """, unsafe_allow_html=True)


# Test
elif selected == "Test":
    st.markdown(""" """, unsafe_allow_html=True)



# À propos
elif selected == "À propos":
    st.markdown(""" """, unsafe_allow_html=True)