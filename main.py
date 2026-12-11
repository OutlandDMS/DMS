# Railway entry point - forwards to the real app factory in app.py
from app import app

if __name__ == "__main__":
    app.run()
