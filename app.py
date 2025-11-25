from flask import Flask, request

app = Flask(__name__)

# ❌ VULNÉRABILITÉ 1 : Clé secrète laissée en dur dans le code
# Un pirate qui voit ce code peut forger ses propres cookies de session.
app.secret_key = "ma_cle_secrete_super_dangereuse"

@app.route('/')
def home():
    return "Bienvenue sur l'application DevSecOps vulnérable !"

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')
    
    # ❌ VULNÉRABILITÉ 2 : Mot de passe en dur
    # Si quelqu'un accède au code, il a accès à l'admin.
    if username == "admin" and password == "123456": 
        return "Accès autorisé !"
    else:
        return "Accès refusé."

if __name__ == '__main__':
    # ❌ VULNÉRABILITÉ 3 : Mode debug activé
    # En production, cela peut afficher des infos techniques sensibles aux pirates en cas d'erreur.
    app.run(debug=True, host='0.0.0.0')