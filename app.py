from flask import Flask

app = Flask(__name__)

@app.route("/health")
def health():
    return "OK"

@app.route("/")
def hello():
    return "Hello from Proxmox CI/CD!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
