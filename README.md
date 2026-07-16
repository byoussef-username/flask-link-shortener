# Link Shortener  VIDEO EXCUTION https://youtu.be/CGr2wH9XxUU

Application de raccourcissement de liens avec Flask et MongoDB, incluant une interface graphique Tkinter.

## Fonctionnalités

- Raccourcissement d'URL avec génération de code unique
- Redirection vers l'URL d'origine
- Suivi du nombre de clics par lien
- Interface web (Flask) et interface graphique (Tkinter)

## Prérequis

- Python 3
- MongoDB en local sur le port 27017

## Installation

```
pip install flask pymongo
```

## Utilisation

Lancer le serveur Flask :

```
python app.py
```

Lancer l'interface graphique (optionnel, nécessite que app.py soit actif pour les redirections) :

```
python link_shortener_gui.py
```

Le site est accessible sur `http://127.0.0.1:5000`.

## Structure

```
link_shortener/
├── app.py
├── link_shortener_gui.py
└── templates/
    └── index.html
```
