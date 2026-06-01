from app.database.db import engine

try:

    connection = engine.connect()

    print("✅ Conexión exitosa a MySQL")

    connection.close()

except Exception as e:

    print("❌ Error:")
    print(e)