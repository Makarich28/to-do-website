from flask import Flask
from routes.main_routes import main_bp
from routes.auth_routes import auth_bp
from extensions import global_init, login_manager
import config

app = Flask(__name__)
app.secret_key = config.secret_key

global_init("db/database.db")

app.register_blueprint(main_bp)
app.register_blueprint(auth_bp)
print("BP")

if __name__ == "__main__":
    login_manager.init_app(app)
    print("LOGINAMANGER")
    app.run(host="0.0.0.0", port=8080, debug=True)
