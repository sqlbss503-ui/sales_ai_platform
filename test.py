from app.db.database import engine

with engine.connect() as conn:
    result = conn.execute("SELECT TOP 1 * FROM X_LIGNE")
    print(result.fetchone())
