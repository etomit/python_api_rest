# python_api_rest

Petite API REST de démonstration pour gérer des **utilisateurs** et leurs **tâches**, avec un client graphique tkinter.

Basé sur **Python**, **FastAPI**, **Uvicorn** et **SQLite**, avec un découpage modèles / repositories / services.

## Endpoints

| Méthode | Route | Description |
|---|---|---|
| GET | `/` | Message d'accueil |
| GET | `/user` | Liste des utilisateurs |
| POST | `/user` | Crée un utilisateur et renvoie son `id` |
| GET | `/user/{id}` | Détail d'un utilisateur |
| PUT | `/user/{id}` | Modifie un utilisateur |
| DELETE | `/user/{id}` | Supprime un utilisateur |
| GET | `/task` | Liste des tâches |
| POST | `/task` | Crée une tâche |
| GET | `/task/{id}` | Détail d'une tâche |
| PUT | `/task/{id}` | Modifie une tâche |
| DELETE | `/task/{id}` | Supprime une tâche |

Corps JSON attendus :

- utilisateur : `{"login": "alice", "password": "secret", "name": "Alice"}`
- tâche : `{"description": "Écrire le README", "status": "todo", "priority": 1, "user_id": 1}`

Les mots de passe sont stockés hachés (PBKDF2-SHA256) et ne sont jamais renvoyés par l'API.
La documentation interactive (Swagger) est disponible sur `/docs` une fois le serveur lancé.

## Lancer le projet

```bash
git clone https://github.com/etomit/python_api_rest.git
cd python_api_rest
python3 -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --port 8080
```

L'API répond sur http://localhost:8080. La base SQLite `demo.db` est créée automatiquement dans le dossier courant au démarrage.

Exemple :

```bash
curl -X POST http://localhost:8080/user -H "Content-Type: application/json" \
     -d '{"login": "alice", "password": "secret", "name": "Alice"}'
curl http://localhost:8080/user
```

### Client graphique (optionnel)

Avec le serveur lancé sur le port 8080, dans un autre terminal :

```bash
python tkinter_client.py
```

Il permet de créer et lister les utilisateurs et les tâches. Nécessite tkinter (fourni avec la plupart des installations de Python ; sous Debian/Ubuntu : `sudo apt install python3-tk`).

## Structure

```
app/
├── main.py           # routes FastAPI
├── db.py             # connexion SQLite et création des tables
├── models/           # schémas Pydantic (User, Task)
├── repositories/     # requêtes SQL
└── services/         # logique métier (hachage des mots de passe)
tkinter_client.py     # client graphique
```
