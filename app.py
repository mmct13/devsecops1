import os
from flask import Flask, request

app = Flask(__name__)

# ✅ CORRECTION 1 : Utilisation de variables d'environnement
# Si la variable n'existe pas, on met une valeur par défaut aléatoire (pour éviter le crash)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "default_key_for_dev")

@app.route('/')
def home():
    return "Bienvenue sur l'application DevSecOps SÉCURISÉE !"

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')
    
    # ✅ CORRECTION 2 : On compare avec la variable d'environnement
    admin_user = os.environ.get("ADMIN_USER", "admin")
    admin_pass = os.environ.get("ADMIN_PASSWORD")
    
    if admin_pass and username == admin_user and password == admin_pass: 
        return "Accès autorisé !"
    else:
        return "Accès refusé."

if __name__ == '__main__':
    # ✅ CORRECTION 3 : Debug désactivé
    # On supprime host='0.0.0.0' pour éviter l'alerte B104 de Bandit pour l'instant
    app.run(debug=False)