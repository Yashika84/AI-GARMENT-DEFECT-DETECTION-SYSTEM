
from sqlalchemy import text
from app.database.connection import engine

try:
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT DATABASE()")
        )

        database_name = result.scalar()

        print("MySQL connected successfully!")
        print("Connected database:", database_name)

except Exception as error:
    print("MySQL connection failed!")
    print("Error:", error)
