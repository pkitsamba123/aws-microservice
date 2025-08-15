from flask import Flask
import time

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from AWS EC2 Auto Scaling Demo!"

# Simulate CPU work if needed
@app.route("/load")
def load():
    start = time.time()
    while time.time() - start < 5:
        pass
    return "CPU load simulated!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
