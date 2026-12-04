import os
from FlaskWebProject1.app import app

if __name__ == "__main__":
    host = os.environ.get("SERVER_HOST", "0.0.0.0")
    try:
        port = int(os.environ.get("SERVER_PORT", "8080"))
    except ValueError:
        port = 8080

    app.run(host=host, port=port)
