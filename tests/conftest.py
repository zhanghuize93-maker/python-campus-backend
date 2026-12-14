import os
import secrets

os.environ["SECRET_KEY"] = secrets.token_hex(32)
os.environ["COOKIE_SECURE"] = "false"
