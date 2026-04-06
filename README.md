# 🗳️ Mini E-Voting — TP Persistance des données

Application Flask de vote électronique avec MySQL et SQLAlchemy.

## Structure

```
evoting/
├── app.py          # Initialisation Flask + extensions
├── config.py       # Configuration base de données
├── models.py       # Modèles ORM (Electeur, Election, Candidat, Vote)
├── routes.py       # API REST + blueprint
├── templates/
│   └── index.html  # Interface web
└── requirements.txt
```

## Installation

```bash
pip install -r requirements.txt
```

## Configuration MySQL

Créer la base et modifier `config.py` :

```sql
CREATE DATABASE evoting_db CHARACTER SET utf8mb4;
```

## Lancement

```bash
flask db init
flask db migrate -m "initial schema"
flask db upgrade
python app.py
```

## Endpoints API

| Méthode | Route | Description |
|---------|-------|-------------|
| POST | `/electeurs` | Créer un électeur |
| GET  | `/electeurs` | Lister les électeurs |
| POST | `/elections` | Créer une élection |
| POST | `/candidats` | Ajouter un candidat |
| GET  | `/elections/<id>/candidats` | Lister les candidats |
| POST | `/vote` | Voter |
| GET  | `/elections/<id>/resultats` | Voir les résultats |

## Fonctionnalités de sécurité

- ✅ Hash des mots de passe (Werkzeug PBKDF2)
- ✅ Anti double-vote (contrainte unique en BDD + champ `has_voted`)
- ✅ Relation election → candidat (vote par élection)

## Auteur

Ndolo Junior — TP Persistance Flask & MySQL
