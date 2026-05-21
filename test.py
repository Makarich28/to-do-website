from flask import Flask

app = Flask(__name__)


@app.route("/")
def index():
    return "hello"


print("BEFORE RUN")

app.run(host="127.0.0.1", port=5000)

print("AFTER RUN")