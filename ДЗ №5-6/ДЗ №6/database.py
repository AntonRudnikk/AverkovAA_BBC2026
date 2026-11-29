import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "currency.db"


#создаём бд
def create_db():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL,
            from_currency TEXT,
            to_currency TEXT,
            result REAL,
            date TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


#сохраняем конвертацию
def save_conversion(amount, from_currency, to_currency, result):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO history (
            amount,
            from_currency,
            to_currency,
            result
        )
        VALUES (?, ?, ?, ?)
    """, (amount, from_currency, to_currency, result))

    connection.commit()
    connection.close()


#получаем историю
def get_history():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, amount, from_currency, to_currency, result, date
        FROM history
        ORDER BY id DESC
    """)

    records = cursor.fetchall()

    connection.close()

    return records


#чистим историю
def clear_history():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("DELETE FROM history")

    connection.commit()
    connection.close()


#удаляем запись
def delete_record(record_id):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM history WHERE id = ?",
        (record_id,)
    )

    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_db()
    print("База данных успешно создана!")
    print(f"Путь к базе данных: {DB_PATH}")