"""Local development launcher. Render uses wsgi.py instead."""
import os
from waitress import serve
from src.api import Yui

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    serve(Yui.app, host="0.0.0.0", port=port)
