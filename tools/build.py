"""Génère index.html à partir du contenu (data/ et ce fichier).

Usage : python3 tools/build.py
Le site reste 100 % statique : le HTML généré est commité, GitHub Pages le sert tel quel.
"""

from __future__ import annotations

import html
import json
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
DATA = RACINE / "data"

e = html.escape

NIVEAUX = {
    "na": ("Non acquis", 1),
    "ec": ("En cours d’acquisition", 2),
    "ec-a": ("En cours → acquis", 2.5),
    "a": ("Acquis", 3),
}

# ---------------------------------------------------------------- contenu

grilles = json.loads((DATA / "grilles.json").read_text(encoding="utf-8"))
guitare = json.loads((DATA / "guitare.json").read_text(encoding="utf-8"))
# Semestre 5, parcours A (Réalisation d'applications) : grilles écrites à partir du référentiel,
# niveau laissé vide tant qu'Antoine ne s'est pas positionné.
but3_s5 = json.loads((DATA / "but3-s5.json").read_text(encoding="utf-8"))

# Corrections de lecture : dans Mahara, ces lignes surlignaient des critères
# dans deux colonnes à la fois (positionnement entre deux niveaux).
grilles["but1"][0][0]["niveau"] = "ec-a"
grilles["but2"][5][0]["niveau"] = "ec-a"


def img(nom, legende, large=False):
    return {"type": "img", "src": f"assets/img/{nom}.webp", "legende": legende, "large": large}


def doc(fichier, titre, info):
    return {"type": "doc", "href": f"assets/docs/{fichier}.pdf", "apercu": f"assets/img/docs/{fichier}.webp", "titre": titre, "info": info}


def lien(href, titre, info):
    return {"type": "lien", "href": href, "titre": titre, "info": info}


def absent(titre, info, label="Sur Mahara"):
    return {"type": "absent", "titre": titre, "info": info, "label": label}


COMPETENCES = [
    {
        "n": 1, "id": "realiser", "verbe": "Réaliser", "titre": "Réaliser un développement d’application",
        "couleur": "c1",
        "but1": {
            "contexte": "R2.02 - Développement d’applications avec IHM",
            "justification": [
                "Ce projet m’a permis de consolider mes compétences en développement en réalisant une application complète et fonctionnelle. Mon code est organisé de manière claire et cohérente malgré quelques maladresses, pour cette raison je me suis mis « en cours d’acquisition », avec des méthodes compréhensibles et une structure facile à lire. J’ai pris soin d’éviter les répétitions en factorisant les parties du code qui se répétaient.",
                "Avant de coder, j’ai conçu précisément l’architecture du projet grâce à Figma, ce qui m’a aidé à visualiser les différentes pages et à mieux structurer mon travail. J’ai également documenté mes choix techniques pour expliquer mes décisions et assurer la clarté du projet.",
            ],
            "traces": [
                doc("rapport-morpion-javafx", "Rapport du projet Tic-Tac-Toe", "PDF - 10 pages - mai 2025"),
                img("morpion", "Le morpion en JavaFX"),
                lien("https://github.com/rioulantoine/morpion-javafx", "morpion-javafx", "Code source sur GitHub"),
            ],
        },
        "but2": {
            "contexte": "SAÉ 3.01 EcoGestUM - stage chez IWAN",
            "justification": [
                "Ce projet autour du site web EcoGestUM m’a permis de consolider mes compétences en développement en réalisant une application complète et fonctionnelle. Les méthodes utilisées sont compréhensibles et la structure du projet reste facile à lire. J’ai également veillé à limiter les répétitions en factorisant les parties de code communes.",
                "Avant de commencer le développement, j’ai conçu l’architecture du site à l’aide de Figma, ce qui m’a permis de visualiser les différentes pages, leur enchaînement et leur organisation. Cette étape de conception m’a aidé à mieux structurer mon travail et à anticiper les besoins du projet. J’ai aussi pris soin de documenter mes choix techniques afin d’expliquer mes décisions et de garantir une meilleure compréhension du fonctionnement global du site.",
                "De plus, lors de mon stage de fin de 2ème année, j’ai eu l’occasion de concevoir un site pour l’association Roulottes & Nature, destiné à des personnes en situation de handicap. Ce contexte exigeant a nécessité un respect strict de l’ergonomie. J’ai rendu le site totalement accessible en intégrant les balises ARIA, en gérant les contrastes et en assurant un design 100 % responsive. Le respect de ces bonnes pratiques a été vérifié et validé via des outils de diagnostic tels que Google Lighthouse, permettant d’offrir une interface fluide, intuitive et logique.",
                "Enfin, pour valider la qualité des applications développées, j’ai mis en place des phases de tests rigoureuses. Chaque fonctionnalité a été testée afin de s’assurer qu’elle répondait parfaitement aux critères d’acceptation définis dans les spécifications. Les bugs identifiés ont fait l’objet d’une analyse des écarts et ont été méthodiquement corrigés, garantissant ainsi la stabilité et la fiabilité du produit final.",
            ],
            "traces": [
                img("ecogestum-site", "EcoGestUM - page d’accueil du site"),
                img("figma-maquette", "Figma - maquette d’EcoGestUM"),
                img("roulottes-site", "Site conçu pendant le stage pour Roulottes & Nature", large=True),
                lien("https://resawan.fr/PHPSITE-ROULOTTEETNATURE/index.php?page=accueil", "Site Roulottes & Nature", "Voir le site en ligne"),
                lien("https://github.com/rioulantoine/EcoGestUM", "EcoGestUM", "Code source sur GitHub"),
            ],
        },
    },
    {
        "n": 2, "id": "optimiser", "verbe": "Optimiser", "titre": "Optimiser des applications",
        "couleur": "c2",
        "but1": {
            "contexte": "S2.02 - Exploration algorithmique d’un problème",
            "justification": [
                "Ce projet m’a appris à bien analyser un problème algorithmique afin de l’implémenter en Java, grâce à la SAÉ où il fallait transformer un donjon en graphe afin de comparer différents algorithmes. J’ai pu notamment analyser un problème complexe, en identifiant clairement les éléments clés à traiter : nœuds, arêtes…",
                "J’ai aussi comparé plusieurs algorithmes (A*, BFS et DFS) en testant leurs performances et en m’appuyant sur des critères concrets comme la rapidité selon différentes situations de donjons. Nous avons ainsi analysé les 3 algorithmes sur les 6 donjons donnés et 2 que nous avons créés, afin de montrer que certains algorithmes étaient plus efficaces que d’autres.",
                "Pour les 3 algorithmes, je me suis appuyé sur les algorithmes étudiés en cours afin de retranscrire les outils mis à disposition.",
            ],
            "traces": [
                doc("rapport-sae-2-02", "Rapport final SAÉ 2.02", "PDF - 10 pages - avec Marc Foucher"),
                lien("https://github.com/rioulantoine/ExplorationAlgorithmique", "ExplorationAlgorithmique", "Code source sur GitHub"),
            ],
        },
        "but2": {
            "contexte": "Chiffrement de Hill - paiement en ligne chez IWAN",
            "justification": [
                "Cet exercice m’a permis de consolider mes compétences en programmation et en algorithmique à travers la mise en œuvre du chiffrement de Hill. J’ai notamment développé une fonction permettant de générer automatiquement une clé valide sous forme de matrice, en vérifiant que son déterminant est inversible modulo 26. Le code est structuré de manière claire et compréhensible, ce qui justifie mon positionnement quasiment total en « acquis ».",
                "L’une des demandes lors de mon stage a été la création d’une page de paiement en ligne à partir d’une URL. Pour cela, il m’a été demandé de choisir le meilleur chiffrement de données pour sécuriser l’URL. J’ai donc analysé les contraintes spécifiques liées au web et aux requêtes HTTP. Face au risque de falsification du prix en modifiant directement l’URL, j’ai opté pour un algorithme de chiffrement affine reposant sur la fonction f(x) = (ax + b) mod 95.",
                "J’ai justifié ce choix en comparant plusieurs approches : j’ai écarté les chiffrements complexes qui génèrent des blocs d’octets nécessitant de lourds encodages, car ils risquaient de corrompre la structure même de l’URL. L’algorithme affine s’est avéré le plus pertinent : il est extrêmement rapide pour masquer une donnée courte et ne génère que des caractères lisibles. Pour la récupération des données du site de Roulottes & Nature, il a aussi fallu utiliser l’algorithme le plus rapide afin que le site s’affiche le plus vite possible.",
            ],
            "code": {
                "titre": "Chiffrement de Hill - génération de la clé",
                "lang": "python",
                "texte": """from random import randint

def cle_hill():
    # la clé est une matrice A telle que det(A) soit inversible modulo 26
    # i.e. pgcd(ad - bc, 26) = 1
    while True:
        a = randint(0, 25)
        b = randint(0, 25)
        c = randint(0, 25)
        d = randint(0, 25)
        det = a*d - b*c
        if pgcd(det, 26) == 1 & inv_mod(det, 26) != -1:
            return [[a, b], [c, d]]

cle_hill()""",
            },
            "traces": [
                img("dechiffrement-affine", "Fonction de déchiffrement affine"),
                img("page-paiement", "Page de paiement générée à partir de l’URL chiffrée"),
            ],
        },
    },
    {
        "n": 3, "id": "administrer", "verbe": "Administrer", "titre": "Administrer des systèmes informatiques communicants complexes",
        "couleur": "c3",
        "but1": {
            "contexte": "S1.03 - S2.03 - projet perso : montage d’un PC",
            "justification": [
                "Grâce aux 2 SAÉ de la compétence 3 au cours des 2 derniers semestres, nous avons appris à installer une machine virtuelle et à la configurer afin de répondre à des exigences et des contraintes. Nous avons notamment utilisé le terminal de notre VM afin de configurer des applications avancées et de modifier des paramètres de l’OS.",
                "En outre, la SAÉ 2.03 a permis la configuration de différents rôles et permissions pour les utilisateurs d’un serveur, tout en utilisant les fonctionnalités de base d’un système multi-utilisateurs, puisque nous étions 3 sur le même serveur.",
                "Enfin, grâce aux SAÉ et au fait que j’ai monté un PC moi-même en février, j’ai pu comprendre au mieux l’utilité de chaque composant et savoir où les placer.",
            ],
            "traces": [
                img("montage-pc", "Projet personnel - le PC que j’ai monté"),
                absent("Guides de la SAÉ (GR11, GR03)", "Guide de conception, d’installation des services réseaux et d’utilisation : déposés sur Mahara"),
            ],
        },
        "but2": {
            "contexte": "R3.06 - TP iptables sous GNS3",
            "justification": [
                "Ce travail autour du TP iptables sous GNS3 m’a permis de renforcer mes compétences en administration des systèmes et des réseaux. J’ai appris à identifier les différents composants d’une architecture réseau (routeur, machines internes, machines externes) ainsi que leur rôle dans la communication. La configuration des interfaces, des routes et des règles de filtrage m’a aidé à mieux comprendre le fonctionnement d’un système communicant.",
                "J’ai mis en place des règles de NAT, de redirection de ports et de filtrage, ce qui m’a permis de contrôler les accès aux services (HTTP, SSH) et de sécuriser les échanges entre les différentes machines. Même si certaines manipulations demandaient de la rigueur et plusieurs essais, j’ai réussi à appliquer les commandes nécessaires et à vérifier leur bon fonctionnement à l’aide de tests et de captures réseau. Cela justifie mon positionnement « en cours d’acquisition ».",
                "Ce travail m’a permis de mieux comprendre la logique des règles iptables, l’organisation des tables et des chaînes, ainsi que l’importance de la configuration réseau pour assurer à la fois la connectivité et la sécurité d’un système.",
            ],
            "traces": [
                img("gns3-topologie", "Topologie du TP sous GNS3"),
                img("logo-gns3", "GNS3, le simulateur réseau utilisé"),
                "TP6",
            ],
        },
    },
    {
        "n": 4, "id": "gerer", "verbe": "Gérer", "titre": "Gérer des données de l’information",
        "couleur": "c4",
        "but1": {
            "contexte": "R2.06 - Exploitation d’une base de données - TD7",
            "justification": [
                "Ce TD7, qui avait pour but la création d’une BDD sur les ressources humaines d’une entreprise, m’a permis d’exprimer ma compétence dans la conception de bases de données relationnelles à partir d’un cahier des charges, puis de travailler sur ces données en les visualisant, notamment en créant des vues (VIEW) et des jointures (JOIN). Cela montre que je maîtrise à la fois la syntaxe SQL et la logique pour me déplacer dans la BDD et en extraire les données qui m’intéressent.",
            ],
            "enonce": {
                "titre": "Règles de gestion - BDD ressources_humaines",
                "intro": "Les ressources humaines de l’entreprise ont besoin d’une nouvelle base de données pour gérer les salariés et leur organisation.",
                "regles": [
                    "Un salarié est défini par un <b>nom</b> et un <b>salaire</b> (en €).",
                    "Chaque salarié a un <b>supérieur hiérarchique</b>, qui est lui-même un salarié ; un supérieur peut encadrer plusieurs subordonnés.",
                    "Chaque salarié est rattaché à <b>un et un seul département</b>.",
                    "L’entreprise compte <b>cinq départements</b> : Informatique, Ressources Humaines, Marketing, Finance, Production.",
                    "Chaque département est dirigé par <b>un et un seul directeur</b> ; un directeur peut diriger plusieurs départements.",
                    "Un projet est organisé par <b>un et un seul département</b> ; l’entreprise compte <b>55 projets</b>, chacun a un nom.",
                    "Un salarié participe à des <b>tâches</b> dans le cadre d’un projet.",
                    "Une tâche est exécutée par <b>un seul salarié</b>, à une <b>date donnée</b> et dure un <b>temps déterminé</b> (en heures).",
                    "Chaque tâche est associée à <b>un projet</b> ; un projet est composé de <b>plusieurs tâches</b>.",
                ],
            },
            "traces": [],
        },
        "but2": {
            "contexte": "SAÉ 3.01 - base de données d’EcoGestUM",
            "justification": [
                "Cette partie de la SAÉ 3.01, qui avait pour but la création d’une BDD pour le site de gestion des déchets de l’université du Mans, m’a permis d’exprimer ma compétence dans la conception de bases de données relationnelles à partir d’un cahier des charges, puis de travailler sur ces données en les visualisant, notamment en créant des vues (VIEW), des jointures (JOIN), des procédures, des triggers… Cela montre que je maîtrise à la fois la syntaxe SQL et la logique pour me déplacer dans la BDD et en extraire les données qui m’intéressent.",
            ],
            "traces": [
                img("mcd-ecogestum", "SQL - MCD d’EcoGestUM", large=True),
                img("php-bdd", "PHP - utilisation de la BDD (requêtes préparées, variables d’environnement)"),
            ],
        },
    },
    {
        "n": 5, "id": "conduire", "verbe": "Conduire", "titre": "Conduire un projet",
        "couleur": "c5",
        "but1": {
            "contexte": "R2.10 - SAÉ 2.05",
            "justification": [
                "Les travaux réalisés en R2.10 et dans la SAÉ 2.05 m’ont permis de prendre en compte les besoins du client et de l’utilisateur final facilement et rapidement. Les différents dossiers de R2.10 et le cahier des charges que nous avons rédigé montrent une analyse des différents profils utilisateurs (étudiants, enseignants, visiteurs, entreprises…).",
                "La SAÉ m’a permis de participer à l’utilisation d’outils tels que GANTT, PERT, QQOQCP, ISHIKAWA… Ces projets ont renforcé mes compétences en gestion de projet, que ce soit sur l’organisation au sein du groupe, la gestion du temps ou la répartition des tâches.",
            ],
            "traces": [
                absent("Dossier de spécification", "Rioul - Foucher - déposé sur Mahara (.docx)"),
                absent("Dossier d’analyse des besoins", "Rioul - Foucher - déposé sur Mahara (.docx)"),
                absent("Cahier des charges SAÉ 2.05", "Déposé sur Mahara (PDF, 5,9 Mo)"),
            ],
        },
        "but2": {
            "contexte": "SAÉ 3.01 - stage chez IWAN",
            "justification": [
                "Grâce aux travaux réalisés lors de la SAÉ 3.01 et à mon stage de deuxième année chez IWAN, j’ai pu consolider l’ensemble de mes compétences en gestion et conduite de projet.",
                "Durant la SAÉ 3.01, l’analyse initiale et la rédaction du cahier des charges nous ont permis d’identifier clairement les différents profils d’utilisateurs (étudiants, enseignants, visiteurs) et de traduire leurs attentes spécifiques. J’ai également participé à la mise en place d’outils de gestion de projet (ClickUp, Trello) pour organiser le travail en équipe, répartir les tâches et suivre l’avancement global du développement.",
                "Mon stage chez IWAN est venu renforcer ces acquis dans un contexte professionnel particulièrement formateur. Travaillant sans cahier des charges formel pour la refonte du site de l’association Roulottes & Nature, j’ai dû appréhender et clarifier les besoins du client à partir d’échanges oraux et de réunions régulières. J’ai défini les objectifs (accessibilité, filtres, modularité) en distinguant clairement les besoins fonctionnels des contraintes techniques (utilisation stricte du XML pour la norme HDS).",
                "Pour mener à bien ce projet, j’ai mis en œuvre une démarche de suivi itérative basée sur la méthode Agile. J’utilisais des listes de tâches structurées (via Notion) pour prioriser mes développements sous forme de « sprints ». Cette organisation m’a permis d’assurer un suivi rigoureux et de communiquer avec mes tuteurs. Lors des réunions avec le client, je pouvais repérer les demandes pas encore implémentées. Cette expérience a renforcé ma capacité à piloter un projet de bout en bout, de l’expression du besoin jusqu’à la livraison finale, dans un véritable contexte d’entreprise.",
            ],
            "traces": [
                img("use-case-roulottes", "Use case diagram - analyse des besoins du site Roulottes & Nature"),
                absent("Cahier des charges EcoGestUM", "109 pages - Marhadour, Hajadi, Rioul - septembre 2025"),
            ],
        },
    },
    {
        "n": 6, "id": "collaborer", "verbe": "Collaborer", "titre": "Collaborer au sein d’une équipe informatique",
        "couleur": "c6",
        "but1": {
            "contexte": "SAÉ 2.06 - Organisation d’un travail d’équipe",
            "justification": [
                "Pendant ce projet, j’ai participé à l’organisation du travail en groupe. Dès le début, j’ai aidé à bien répartir les rôles pour que chaque groupe de 3 sache quoi faire. Nous avons beaucoup échangé au sein du TP afin de satisfaire au mieux les demandes de chacun, tout en utilisant les outils de gestion.",
            ],
            "traces": [
                doc("synthese-sae-2-06", "Synthèse de la SAÉ 2.06", "PDF - 40 pages - groupe 12C"),
            ],
        },
        "but2": {
            "contexte": "SAÉ 3.01 - ScrumLand - stage",
            "justification": [
                "Pendant la SAÉ 3.01 et le projet ScrumLand, j’ai participé activement à l’organisation du travail en groupe. Dès le début, j’ai contribué à la répartition des rôles afin que chaque groupe de trois sache clairement ses missions. Nous avons échangé régulièrement au sein du TP pour coordonner notre travail et prendre en compte les besoins et idées de chacun en réalisant des sprints. Les outils de gestion (Excel, ClickUp) nous ont permis de suivre l’avancement et de mieux nous organiser tout au long du projet.",
                "Mon stage m’a aussi permis de renforcer ma capacité à rendre compte de mon activité journalière en entreprise. Néanmoins, l’entreprise étant petite (2 personnes), il m’a été compliqué de saisir toute la diversité d’une organisation.",
            ],
            "traces": [
                img("scrumland-kanban", "ScrumLand - management des SI", large=True),
                doc("taches-sae-3-01", "SAÉ 3.01 - gestion des tâches", "PDF - 2 pages"),
                img("repartition-sae", "Répartition du travail de la SAÉ"),
                lien("https://github.com/jaajjj/Mairie-ScrumLand", "Mairie-ScrumLand", "Code source sur GitHub"),
                "RAPPORT_STAGE",
            ],
        },
    },
]

FILMS = [
    ("Andor (S1-S2)", "Un rebelle se forme avant de rejoindre la Résistance. Série sur Star Wars et le personnage de Cassian Andor.", "VOSTA"),
    ("The Day of the Jackal (S1-S2)", "Un tueur planifie l’assassinat d’un chef d’État.", "VA"),
    ("Family Guy (S4-S6)", "Le quotidien absurde d’une famille américaine, axé sur l’humour.", "VA"),
    ("Invincible (S1-S3)", "Un ado découvre ses pouvoirs.", "VOSTA"),
    ("Mr. Robot (S1-S2)", "Un hacker affronte un système corrompu et ses propres démons.", "VOSTFR"),
    ("The Punisher (S1-S2)", "Un justicier venge la mort de sa famille par la violence.", "VA"),
    ("Snowden", "Un lanceur d’alerte révèle la surveillance de masse. Film sur les révélations d’Edward Snowden.", "VOSTA"),
    ("Mickey 17", "Un clone jetable, utilisé comme cobaye et recréé par une imprimante 3D humaine, remet en question son rôle.", "VOSTA"),
    ("Shutter Island", "Un enquêteur découvre une vérité troublante dans un asile ; le film traite de la maladie mentale, notamment celle de l’enquêteur.", "VA"),
    ("Rain Man", "Raymond, un homme autiste aux capacités hors norme, est pris en charge par son frère qui souhaite récupérer sa part d’héritage.", "VA"),
    ("Warfare", "Des soldats affrontent la dure réalité du combat moderne, pendant la guerre d’Irak.", "VOSTA"),
    ("V for Vendetta", "Un homme masqué lutte contre un régime autoritaire. Mon film préféré parmi ceux que j’ai vus.", "VA", True),
    ("The Accountant", "Un comptable surdoué mène une double vie dangereuse.", "VA"),
    ("The Godfather", "Une famille mafieuse entre pouvoir, trahison et loyauté.", "VOSTFR"),
]

DOCUMENTAIRES = [
    ("Syrie", [
        ("La frontière turque, une zone de conflit intense qui touche les journalistes depuis le Printemps arabe de 2011", "https://www.youtube.com/watch?v=OPOWk6ymDlA"),
        ("Raqqa - le Stade noir, les récits d’un torturé par le terrorisme", "https://www.youtube.com/watch?v=BVnAgEmczOQ"),
        ("Quels dangers encourent les journalistes de guerre dans ces zones de conflit, 2011-2021", "https://www.youtube.com/watch?v=OXfKbJ92Gzs"),
    ]),
    ("Afghanistan", [("Les talibans au pouvoir et ce que cela implique", "https://www.youtube.com/watch?v=aDyP7ja75rY")]),
    ("Israël / Palestine", [("60 ans de violence, de l’origine du conflit jusqu’au conflit actuel", "https://www.youtube.com/watch?v=pMZM0TCTYr8&t=2338s")]),
    ("Irak", [("48 h avec un démineur dans la guerre en Irak", "https://www.youtube.com/watch?v=uAMaZqd2jDU")]),
    ("Personnalités liées aux conflits", [
        ("La véritable histoire de Bachar al-Assad", "https://www.youtube.com/watch?v=Ok8C39o2k7w"),
        ("How the CIA Found Osama bin Laden", "https://www.youtube.com/watch?v=WrX2QVJ2c3Q"),
        ("What Was on Bin Laden’s Hard Drive?", "https://www.youtube.com/watch?v=23yVLxPvRfY"),
    ]),
    ("Iran", [
        ("Le virus le plus flippant de l’Histoire - l’Iran et le nucléaire (partie 1)", "https://www.youtube.com/watch?v=gXtp6C-3JKo"),
        ("L’attaque informatique la plus sophistiquée de l’Histoire", "https://www.youtube.com/watch?v=WQBLPYToLME"),
        ("How the CIA destroyed Iran’s Nuclear Program", "https://www.youtube.com/watch?v=WyBlh8Tq6_Q"),
    ]),
    ("Moyen-Orient", [("Les guerres au Moyen-Orient - un siècle de conflits résumé", "https://www.youtube.com/watch?v=neR6pIg_Kcw")]),
]

# Documents gardés hors ligne tant qu'Antoine n'a pas validé leur publication
# (adresse personnelle, rapport de stage, sujet de TP). Mettre à True pour les publier.
PUBLIER = {"TP6": True, "RAPPORT_STAGE": True, "LM": False}
DOCS_PRIVES = {
    "TP6": (doc("tp6-iptables-gns3", "TP6 - iptables sous GNS3", "PDF - 7 pages - mes réponses"),
            absent("TP6 - iptables sous GNS3", "Compte rendu de 7 pages", "Sur demande")),
    "RAPPORT_STAGE": (doc("rapport-stage-iwan", "Rapport de stage BUT2 - IWAN", "PDF - 35 pages"),
                      absent("Rapport de stage BUT2 - IWAN", "Création d’un site web de gestion de séjours - 35 pages", "Sur demande")),
    "LM": (doc("lettre-motivation-iwan", "Lettre de motivation - IWAN", "PDF - 1 page"),
           absent("Lettre de motivation - IWAN", "Candidature spontanée, novembre 2025", "Sur demande")),
}


def resoudre(t):
    if isinstance(t, str):
        publie, cache = DOCS_PRIVES[t]
        return publie if PUBLIER[t] else cache
    return t


# ---------------------------------------------------------------- rendu

def rendu_niveau(code):
    nom, val = NIVEAUX[code]
    segs = "".join(
        f'<i class="{"on" if val >= i else ("mi" if val >= i - 0.5 else "")}"></i>' for i in (1, 2, 3)
    )
    return f'<span class="niv niv-{code}" title="{e(nom)}"><span class="niv-segs" aria-hidden="true">{segs}</span><span class="niv-txt">{e(nom)}</span></span>'


def separer_ac(label):
    """'AC1 – Élaborer…' -> ('AC1', 'Élaborer…')"""
    label = (label or "").replace("AC ", "AC")
    code, _, reste = label.partition(" ")
    if not code.startswith("AC"):
        return "", label
    return code.rstrip(":–-"), reste.lstrip(":–- ").strip()


ENTETES = ("Non acquis", "En cours d’acquisition", "Acquis")


def colonnes_choisies(niveau):
    return {"na": {0}, "ec": {1}, "ec-a": {1, 2}, "a": {2}}.get(niveau, set())


def rendu_tableau(acs, surligne=None, avec_ac=True):
    """Tableau d'auto-évaluation tel que sur Mahara : une ligne par AC,
    une colonne par niveau, la ou les cases retenues sont surlignées."""
    tete = ('<th scope="col">Apprentissage critique</th>' if avec_ac else "") + "".join(
        f'<th scope="col" class="col-{i}">{t}</th>' for i, t in enumerate(ENTETES)
    )
    lignes = []
    for r, ac in enumerate(acs):
        choisies = colonnes_choisies(ac["niveau"]) if avec_ac else set()
        cellules = ""
        if avec_ac:
            code, nom = separer_ac(ac["label"])
            cellules += f'<th scope="row"><span class="ac-code">{e(code)}</span>{e(nom)}{rendu_niveau(ac["niveau"]) if ac["niveau"] else ""}</th>'
        for i, crit in enumerate(ac["criteres"]):
            lis = "".join(
                f'<li{" class=\"coche\"" if surligne and (i, j) in surligne else ""}>{e(x)}</li>'
                for j, x in enumerate(crit)
            )
            choisi = i in choisies
            marque = '<span class="marque">Mon niveau</span>' if choisi else ""
            cellules += f'<td class="col-{i}{" choisi" if choisi else ""}" data-niveau="{ENTETES[i]}">{marque}<ul>{lis}</ul></td>'
        lignes.append(f"<tr>{cellules}</tr>")
    return f'<div class="tableau-cadre"><table class="tableau{"" if avec_ac else " tableau-c7"}"><thead><tr>{tete}</tr></thead><tbody>{"".join(lignes)}</tbody></table></div>'


def rendu_trace(t):
    t = resoudre(t)
    if t["type"] == "img":
        return f"""<figure class="trace trace-img{" large" if t["large"] else ""}"><button class="zoom" data-src="{t["src"]}" data-legende="{e(t["legende"])}" aria-label="Agrandir : {e(t["legende"])}"><img src="{t["src"]}" alt="{e(t["legende"])}" loading="lazy"></button><figcaption>{e(t["legende"])}</figcaption></figure>"""
    if t["type"] == "doc":
        return f"""<a class="trace trace-doc" href="{t["href"]}" target="_blank" rel="noopener"><img src="{t["apercu"]}" alt="" loading="lazy"><span><b>{e(t["titre"])}</b><small>{e(t["info"])}</small></span><em>PDF ↗</em></a>"""
    if t["type"] == "lien":
        return f"""<a class="trace trace-lien" href="{e(t["href"])}" target="_blank" rel="noopener"><span><b>{e(t["titre"])}</b><small>{e(t["info"])}</small></span><em>↗</em></a>"""
    return f"""<div class="trace trace-absent"><span><i class="trace-label">{e(t["label"])}</i><b>{e(t["titre"])}</b><small>{e(t["info"])}</small></span></div>"""


def rendu_competence_annee(c, annee, idx):
    a = c[annee]
    acs = grilles[annee][idx]
    paras = "".join(f"<p>{e(p)}</p>" for p in a["justification"])
    extra = ""
    if "code" in a:
        extra += f"""<figure class="code"><figcaption>{e(a["code"]["titre"])}</figcaption><pre><code>{e(a["code"]["texte"])}</code></pre></figure>"""
    if "enonce" in a:
        en = a["enonce"]
        extra += f"""<div class="enonce"><h5>{e(en["titre"])}</h5><p>{e(en["intro"])}</p><ol>{"".join(f"<li>{r}</li>" for r in en["regles"])}</ol></div>"""
    traces = "".join(rendu_trace(t) for t in a["traces"])
    nb_acquis = sum(1 for x in acs if x["niveau"] == "a")
    ident = c["id"] if annee == "but2" else f'{c["id"]}-{annee}'
    return f"""<article class="comp {c["couleur"]}" id="{ident}">
<header class="comp-tete">
<span class="comp-n">{c["n"]}</span>
<div><p class="comp-verbe">Compétence {c["n"]} - {e(c["verbe"])}</p><h3>{e(c["titre"])}</h3></div>
<p class="comp-score"><b>{nb_acquis}/{len(acs)}</b> AC acquis</p>
</header>
<div class="annee">
<p class="annee-contexte"><span>Trace principale</span>{e(a["contexte"])}</p>
<h4>Mon auto-évaluation</h4>
{rendu_tableau(acs)}
<div class="justif"><h4>Ma justification</h4><div class="justif-texte">{paras}</div>{extra}</div>
{f'<div class="traces"><h4>Traces</h4><div class="traces-grille">{traces}</div></div>' if traces else ""}
</div>
</article>"""


ANNEES = [
    ("but1", "BUT 1", "2024 – 2025"),
    ("but2", "BUT 2", "2025 – 2026"),
    ("but3", "BUT 3", "2026 – 2027"),
]


def rendu_competence_s5(c):
    acs = c["acs"]
    nb_acquis = sum(1 for x in acs if x.get("niveau") == "a")
    paras = "".join(f"<p>{e(p)}</p>" for p in c["justification"])
    traces = "".join(rendu_trace(t) for t in c["traces"])
    return f"""<article class="comp {c["couleur"]}" id="{c["id"]}">
<header class="comp-tete">
<span class="comp-n">{c["n"]}</span>
<div><p class="comp-verbe">Compétence {c["n"]} - {e(c["verbe"])} - niveau 3</p><h3>{e(c["titre"])}</h3></div>
<p class="comp-score"><b>{nb_acquis}/{len(acs)}</b> AC acquis</p>
</header>
<div class="annee">
<p class="annee-contexte"><span>Semestre 5</span>{e(c["contexte"])}</p>
<h4>Mon auto-évaluation</h4>
{rendu_tableau(acs)}
<div class="justif"><h4>Ma justification</h4><div class="justif-texte">{paras}</div></div>
<div class="traces"><h4>Traces</h4><div class="traces-grille">{traces}</div></div>
</div>
</article>"""


def rendu_but3():
    cartes = "\n".join(rendu_competence_s5(c) for c in but3_s5)
    return f"""<div class="but3">
<article class="carte c6">
<p class="carte-sur">En cours - alternance</p>
<h3>Troisième année chez VEZIM, à Rennes</h3>
<p>Je suis développeur en alternance de septembre 2026 à août 2027, en parcours A : réalisation d’applications (conception, développement, validation). Au semestre 5, trois compétences sont travaillées au niveau 3 : Réaliser, Optimiser et Collaborer. Voici mon positionnement au point d’étape du semestre 5.</p>
<ul class="puces">
<li><b>Semestre 5</b> : mise à jour de mon profil technique avec l’expérience d’alternance, et une infographie sur la recherche.</li>
<li><b>Semestre 6</b> : un CV entièrement par compétences et une infographie sur mes ambitions professionnelles (métier, structure, domaine).</li>
<li><b>Projet de groupe</b> : AI Game Master, un jeu de rôle multijoueur mené par une IA (React, NestJS, Prisma, PostgreSQL), en équipe de quatre.</li>
</ul>
</article>
</div>
{cartes}"""


def rendu_onglets():
    boutons, panneaux = [], []
    for code, nom, dates in ANNEES:
        actif = code == "but2"
        if code == "but3":
            acs5 = [x for c in but3_s5 for x in c["acs"]]
            score, contenu = f'S5 {sum(1 for x in acs5 if x["niveau"] == "a")}/{len(acs5)} AC acquis', rendu_but3()
        else:
            tous = [x for t in grilles[code][:6] for x in t]
            score = f'{sum(1 for x in tous if x["niveau"] == "a")}/{len(tous)} AC acquis'
            contenu = "\n".join(rendu_competence_annee(c, code, i) for i, c in enumerate(COMPETENCES))
        boutons.append(
            f'<button role="tab" id="onglet-{code}" aria-controls="panneau-{code}" aria-selected="{str(actif).lower()}" tabindex="{0 if actif else -1}" data-annee="{code}">'
            f'<b>{nom}</b><span>{dates} - {score}</span></button>'
        )
        panneaux.append(
            f'<div class="panneau" role="tabpanel" id="panneau-{code}" aria-labelledby="onglet-{code}" tabindex="0"{"" if actif else " hidden"}><div class="comps">{contenu}</div></div>'
        )
    return f'<div class="onglets" role="tablist" aria-label="Année du BUT">{"".join(boutons)}</div>{"".join(panneaux)}'


def rendu_films():
    lignes = []
    for f in FILMS:
        titre, syn, v = f[:3]
        fav = len(f) > 3
        lignes.append(f"""<li class="film{" fav" if fav else ""}"><b>{e(titre)}</b><span>{e(syn)}</span><em class="vo vo-{v.lower()}">{v}</em></li>""")
    return "".join(lignes)


def rendu_docus():
    out = []
    for pays, liens in DOCUMENTAIRES:
        lis = "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a></li>' for t, u in liens)
        out.append(f"<div class=\"docu\"><h5>{e(pays)}</h5><ul>{lis}</ul></div>")
    return "".join(out)


def rendu_guitare():
    jours = []
    joues = 0
    for date, oui, rem in guitare:
        ok = oui.lower().startswith("o")
        joues += ok
        jours.append(f'<li class="{"oui" if ok else "non"}" title="{e(date)} - {e(rem or ("Session" if ok else "Pas de session"))}"><span>{e(date.split()[1])}</span></li>')
    return "".join(jours), joues, len(guitare)


def rendu_niveaux_c7(titre, colonnes, surligne):
    return f'<h4 class="titre-tableau">{e(titre)}</h4>' + rendu_tableau([{"label": None, "criteres": colonnes, "niveau": None}], surligne, avec_ac=False)


def c7_grilles():
    g1 = grilles["but1"][6][0]["criteres"]
    g3 = grilles["but2"][6][0]["criteres"]
    g4 = grilles["but2"][7][0]["criteres"]
    return (
        rendu_niveaux_c7("Mon auto-évaluation - comprendre l’anglais", g1, {(2, 0), (2, 1), (2, 2)}),
        rendu_niveaux_c7("Mon auto-évaluation - suivre l’actualité", g3, {(1, 2), (2, 0), (2, 1)}),
        rendu_niveaux_c7("Mon auto-évaluation - la guitare", g4, {(1, 3), (2, 0), (2, 1), (2, 3)}),
    )


def tous_les_documents():
    docs = []
    for c in COMPETENCES:
        for an in ("but1", "but2"):
            for t in c[an]["traces"]:
                t = resoudre(t)
                if t["type"] == "doc":
                    docs.append((t, c))
    return docs


def main():
    gabarit = (RACINE / "tools" / "gabarit.html").read_text(encoding="utf-8")
    comps = rendu_onglets()
    jours, joues, total = rendu_guitare()
    g1, g3, g4 = c7_grilles()

    docs = tous_les_documents()
    extra_docs = [
        (doc("culture-generale-conflits", "Culture générale - les conflits dans le monde", "PDF - 6 pages - S3"), "Culture"),
        (doc("cv-antoine-rioul", "Mon CV", "PDF - 1 page - 2026"), "Profil"),
    ]
    if PUBLIER["LM"]:
        extra_docs.append((DOCS_PRIVES["LM"][0], "Profil"))
    biblio = []
    for t, c in docs + extra_docs:
        badge = f'<span class="badge {c["couleur"]}">C{c["n"]} - {e(c["verbe"])}</span>' if isinstance(c, dict) else f'<span class="badge c7">{e(c)}</span>'
        biblio.append(f"""<a class="biblio-item" href="{t["href"]}" target="_blank" rel="noopener"><img src="{t["apercu"]}" alt="" loading="lazy">{badge}<b>{e(t["titre"])}</b><small>{e(t["info"])}</small></a>""")
    lettre = rendu_trace("LM")

    total_ac = sum(len(t) for t in grilles["but1"][:6]) + sum(len(t) for t in grilles["but2"][:6])
    acquis = sum(1 for an in ("but1", "but2") for t in grilles[an][:6] for x in t if x["niveau"] == "a")

    page = (
        gabarit.replace("{{COMPETENCES}}", comps)
        .replace("{{FILMS}}", rendu_films())
        .replace("{{DOCUS}}", rendu_docus())
        .replace("{{GUITARE}}", jours)
        .replace("{{GUITARE_JOUES}}", str(joues))
        .replace("{{GUITARE_TOTAL}}", str(total))
        .replace("{{GRILLE_C7_1}}", g1)
        .replace("{{GRILLE_C7_3}}", g3)
        .replace("{{GRILLE_C7_4}}", g4)
        .replace("{{BIBLIO}}", "".join(biblio))
        .replace("{{LETTRE}}", lettre)
        .replace("{{NB_AC}}", str(total_ac))
        .replace("{{NB_ACQUIS}}", str(acquis))
        .replace("{{NB_DOCS}}", str(len(biblio)))
    )
    (RACINE / "index.html").write_text(page, encoding="utf-8")
    print(f"index.html : {len(page) // 1024} Ko, {acquis}/{total_ac} AC acquis, {len(biblio)} documents")


if __name__ == "__main__":
    main()
