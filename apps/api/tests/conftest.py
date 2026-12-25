"""Settings the app needs at import time. The tests never connect to them."""

import os

os.environ.setdefault("DATABASE_URL", "postgresql+psycopg://test:test@localhost/test")
os.environ.setdefault("DIRECT_DATABASE_URL", "postgresql+psycopg://test:test@localhost/test")
