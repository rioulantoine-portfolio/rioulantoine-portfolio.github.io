# Portfolio BUT Informatique · Antoine Rioul

Site : **https://rioulantoine-portfolio.github.io**

Version claire et colorée de mon e-portfolio Mahara (Le Mans Université, BUT 1 et BUT 2) :
les six compétences du BUT avec mon positionnement sur chaque apprentissage critique,
mes justifications et mes traces, la culture générale, mon projet professionnel,
l’espace recruteur et la bibliothèque de documents.

## Modifier le contenu

Le site est 100 % statique (HTML, CSS, un peu de JS, aucune dépendance).
`index.html` est généré, ne pas le modifier à la main :

| Quoi | Où |
| --- | --- |
| Textes des compétences, traces, films, documentaires | `tools/build.py` |
| Grilles des apprentissages critiques (niveaux) | `data/grilles.json` |
| Suivi des sessions de guitare | `data/guitare.json` |
| Structure de la page, autres sections | `tools/gabarit.html` |
| Style | `assets/style.css` |

Puis :

```sh
python3 tools/build.py
```

Pour publier un document gardé hors ligne (TP6, rapport de stage, lettre de motivation),
déposer le PDF dans `assets/docs/` et passer sa valeur à `True` dans `PUBLIER` (`tools/build.py`).

## Aperçu local

```sh
python3 -m http.server
```

## Crédits

Polices Archivo et Geist sous licence SIL Open Font License (voir `assets/fonts/`).
