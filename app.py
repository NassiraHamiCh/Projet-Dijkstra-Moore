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
    for voisin, longueur in adj[j]:
       if voisin in Ybar:
            if D[j] + longueur < D[voisin]:
                D[voisin] = D[j] + longueur
                pred[voisin] = j
  return D, pred
# Fonction de reconstruction du chemin optimal
def reconstruire_chemin(pred, depart, arrivee):
    chemin = []
    sommet = arrivee
    while sommet is not None:
        chemin.append(sommet)
        sommet = pred[sommet]
    chemin.reverse()
    if chemin[0] == depart:
        return chemin
    else:
        return []

# Fonction d'affichage du graphe
def afficher_graphe(sommets, aretes):
    G = nx.DiGraph()
    G.add_nodes_from(sommets)
    G.add_weighted_edges_from(aretes)
    pos = nx.spring_layout(G)
    plt.figure(figsize=(8, 6))
    nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=2000, font_size=12, font_weight='bold', arrows=True)
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
    plt.title("Représentation du graphe")
    plt.axis('off')
    plt.show()

#fct pour charger les images 
def get_base64_image(image_path):
    with open(image_path, "rb") as img_file:
      return base64.b64encode(img_file.read()).decode()

BASE_DIR= Path(__file__).parent 
img_base64 = get_base64_image(BASE_DIR/"images/image5.jpg")
graphe_base64 = get_base64_image(BASE_DIR/"images/graphe.png")
dijkstra_base64=get_base64_image(BASE_DIR/"images/dijkstra.png")
gps_base64=get_base64_image(BASE_DIR/"images/gps.jpg")
reseau_base64=get_base64_image(BASE_DIR/"images/reseau.jpg")
logistique_base64=get_base64_image(BASE_DIR/"images/logistique.webp")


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
    st.title("Algorithme de Dijkstra")

    with st.expander("1. Initialisation", expanded=False):
        st.write("On considère un graphe G = (X, U) et un sommet source s.")
        st.write("On initialise les ensembles :")
        st.write("Y = {s} ; Ȳ = X \\ Y")
        st.write("La distance de la source est : D(s) = 0")
        st.write("La distance des autres sommets :")
        st.write("D(i) = l(s,i) si i ∈ Γ(s)")
        st.write("D(i) = +∞ sinon")

    with st.expander("2. Sélection du sommet minimal"):
        st.write("Sélectionner j ∈ Ȳ tel que D(j) = min D(i) avec i ∈ Ȳ")
        st.write("On fait Ȳ ← Ȳ \\ {j}")
        st.write("Si Ȳ est vide, l'algorithme se termine. Sinon, aller à l'étape suivante.")

    with st.expander("3. Mise à jour des distances"):
        st.write("On examine les successeurs de j qui appartiennent à Ȳ.")
        st.write("Pour tout i ∈ Γ(j) ∩ Ȳ : D(i) = min {D(i), D(j) + l(j,i)}")
        st.write("Cette opération vérifie si le passage par j offre un chemin plus court.")

    with st.expander("Condition d'arrêt"):
        st.write("L'algorithme s'arrête lorsque tous les sommets ont été traités, c'est-à-dire lorsque Ȳ = ∅.")
    


# Biographie
elif selected == "Biographie":
     st.markdown(f"""
         <style>
         h2{{
             font-size: 50px !important;
             font-weight: bolder !important;
             text-align: center !important;
             padding: 40px !important;
            
         }}
        img{{
        display:inline-block;
        position:fixed;
        right: 20px;
        width: 600px;
        height: auto;
        opacity:0.5;
        
        }}
         .contenu{{
         border: 1px, solid, #E2E8F0;
         border-radius: 12px;
         padding: 20px;
         box-shadow: 0 2px 8px rgba(0, 0, 0, 0.03);
         }}
        </style>
        <div >
        <h2>Edsger Dijkstra</h2>
        <img src="data:image/png;base64,{dijkstra_base64}" alt="image de Dijkstra">
        <div class="contenu">
        <b>Edsger Wybe Dijkstra</b> est né à Rotterdam le11 mai 1930 et mort le 6 août 2002 , est un <b>mathématicien</b> et <b>informaticien</b> néerlandais du XXe. Il reçoit en 1972 le prix Turing pour ses contributions sur la science et l’art des langages de programmation et le langage ALGOL. Après des études de physique théorique, il s'engage dès 1955 dans le domaine de l’informatique alors naissante, dont il est l'un des pionniers les plus éclairés.
        <br><br>Dijkstra un adepte du bel algorithme, y compris pour des sujets difficiles à traiter en programmation structurée comme les perles de Dijkstra (disposer des perles de trois couleurs sur un fil de façon à ce qu'il n'y ait jamais deux séquences adjacentes identiques). Parmi ses contributions se trouve aussi un algorithme de calcul du plus court chemin dans les graphes, connu sous le nom d’algorithme de Dijkstra.
        <br><br>Constatant les dégâts provoqués par l'usage incontrôlé de l'instruction goto en programmation, il rédige en 1968 pour les Communications of the ACM un article qu'il nomme « A Case against the GOTO Statement » (« Un Procès contre l'instruction GOTO »). Voulant publier rapidement l'article sous la forme d'une lettre à l'éditeur, l'éditeur Niklaus Wirth le rebaptise « Go To Statement Considered Harmful » (« L'Instruction Go To considérée comme nuisible »). L'instruction goto est rapidement marginalisée, et presque éliminée, par la programmation structurée. En programmation structurée, le goto est remplacé par des instructions comme if... then ... else ..., while ... do, repeat ... until qui furent introduites par Wirth dans Algol W.
        <br><br>Dijkstra, connu pour son caractère difficile et son intransigeance, était réputé pour ses aphorismes, lesquels résumaient sa vision de la science informatique.
        <br><br><i>« Se demander si un ordinateur peut penser est aussi intéressant que de se demander si un  sous-marin peut nager. ».</i>
        <br><br><i>« Le plus court chemin d'un graphe n'est jamais celui que l'on croit, il peut surgir de nulle part, et la plupart du temps, il n'existe pas. ».</i>
        </div>
    """, unsafe_allow_html=True)



 
# Utilité
elif selected == "Utilité":
    css = f"""
<style>
.cartes {{
    display: flex;
    flex-direction: row;
    flex-wrap: nowrap;
    gap: 20px;
    align-items: flex-start;
}}
.p1:hover{{ transform: translateY(-5px); box-shadow: 0 8px 18px rgba(0,0,0,0.10); }}
.p2:hover{{ transform: translateY(-5px); box-shadow: 0 8px 18px rgba(0,0,0,0.10); }}
.p3:hover{{ transform: translateY(-5px); box-shadow: 0 8px 18px rgba(0,0,0,0.10); }}
.p1, .p2, .p3 {{
    flex: 1 1 0;
    min-width: 0;
    box-sizing: border-box;
    padding: 15px;
    border-radius: 20px;
    margin: 0;
}}
.p1 {{ border: 2px solid #d5ecdf; background: #E5EFE9; color: #397B5B; }}
.p2 {{ border: 2px solid #e0d5ec; background: #E8ECF7; color: #496D9B; }}
.p3 {{ border: 2px solid #ecd5db; background: #F1E7EB; color: #98677B; }}
.p1 img, .p2 img, .p3 img {{
    width: 80%;
    border-radius: 8px;
    display: block;
    margin: 10px auto 0 auto;
}}
h2{{ 
text-align: center; 
font-size: 30px; 
color: #34536F !important ;
margin-bottom: 28px; 
}}
.avantages-section {{ margin-top: 55px; margin-bottom: 40px; }}
.avantages-section h2 {{ text-align: center; font-size: 30px; color: #34536F; margin-bottom: 28px; }}
.avantages-grid {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 22px; }}
.avantage-card {{ padding: 25px; border-radius: 18px; min-height: 175px; transition: 0.3s ease; }}
.avantage-card:hover {{ transform: translateY(-5px); box-shadow: 0 8px 18px rgba(0,0,0,0.10); }}
.avantage-card i {{ font-size: 30px; margin-bottom: 15px; }}
.avantage-card h3 {{ font-size: 21px; margin-bottom: 10px; }}
.avantage-card p {{ font-size: 15px; line-height: 1.6; }}
.precision {{ background: #E5EFE9; color: #397B5B; }}
.polyvalence {{ background: #E8ECF7; color: #496D9B; }}
.optimisation {{ background: #EFE6CE; color: #A17B42; }}
.applications {{ background: #F1E7EB; color: #98677B; }}
.conclusion-box {{ margin-top: 45px; padding: 32px; background: #E8ECF7; border-radius: 22px; border: 1px solid #D5DDEC; }}
.conclusion-box h2 {{ color: #34536F; font-size: 27px; margin-bottom: 15px; }}
.conclusion-box p {{ color: #46566B; font-size: 16px; line-height: 1.8; }}
.conclusion-signature {{ text-align: right; color: #496D9B; font-weight: bold; margin-top: 20px; }}
@media (max-width: 650px) {{ .avantages-grid {{ grid-template-columns: 1fr; }} }}
</style>
"""

    html = f"""
<div class="avantages-section">
<h2>Pourquoi utiliser l'algorithme de Dijkstra ?</h2>
<div class="avantages-grid">
<div class="avantage-card precision">
<i class="fa-solid fa-bullseye"></i>
<h3>Précision</h3>
<p>Trouve les distances minimales entre la source et les autres sommets.</p>
</div>
<div class="avantage-card polyvalence">
<i class="fa-solid fa-diagram-project"></i>
<h3>Polyvalence</h3>
<p>S'adapte à différents problèmes de recherche de chemins.</p>
</div>
<div class="avantage-card optimisation">
<i class="fa-solid fa-route"></i>
<h3>Optimisation</h3>
<p>Permet de comparer plusieurs itinéraires et de choisir le plus court.</p>
</div>
<div class="avantage-card applications">
<i class="fa-solid fa-lightbulb"></i>
<h3>Applications</h3>
<p>Résout des problèmes concrets dans plusieurs domaines.</p>
</div>
</div>
</div>
<h2>Applications de l'algorithme de Dijkstra</h2>
<h6>L'algorithme de Dijkstra sert principalement à trouver le chemin de coût minimal (distance, temps, énergie) entre un sommet de départ et les autres sommets d'un graphe pondéré dont les poids sont positifs ou nuls<br></h6>
<div class="cartes">
<div class="p1">
<p><b>Navigation et GPS :</b> Calcul d'itinéraires routiers, urbains ou maritimes</p>
<img src="data:image/jpeg;base64,{gps_base64}" alt="image de gps">
</div>
<div class="p2">
<p><b>Réseaux informatiques :</b> Routage de paquets pour choisir la voie la plus rapide ou la moins congestionnée.<br>Il permet de déterminer les chemins les plus courts pour transmettre des données entre différents routeurs dans un réseau informatique.</p>
<img src="data:image/jpeg;base64,{reseau_base64}" alt="image de reseau">
</div>
<div class="p3">
<p><b>Logistique et transports :</b> Optimisation de tournées de livraison et de réseaux de transport en commun.<br>Il peut être utilisé pour rechercher un itinéraire entre plusieurs stations de métro, de train ou de bus, lorsque les trajets sont représentés par un graphe pondéré.</p>
<img src="data:image/jpeg;base64,{logistique_base64}" alt="image de logistique">
</div>
</div>
<div class="conclusion-box">
<h2>Un algorithme, plusieurs applications.</h2>
<p>Derrière chaque chemin optimisé se cache un problème de recherche du plus court chemin. L'algorithme de Dijkstra permet de transformer ces problèmes en solutions mathématiques.</p>
<div class="conclusion-signature">Dijkstra-Moore</div>
</div>
"""

    st.markdown(css + html, unsafe_allow_html=True)
    




# Processus
elif selected == "Processus":
    st.markdown(""" """, unsafe_allow_html=True)


# Test
elif selected == "Test":
    st.markdown(""" """, unsafe_allow_html=True)



# À propos
elif selected == "À propos":
    st.markdown(""" """, unsafe_allow_html=True)