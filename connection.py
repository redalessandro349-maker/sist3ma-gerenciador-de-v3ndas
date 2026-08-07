import sqlite3 
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "sistema_vendas.db"
SCHEMA_PATH = Path(__file__).resolve().parent / "schema.sql"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db():
    if not SCHEMA_PATH.exists():
        print(f"[Error] Arquivo de schema não encontrado em {SCHEMA_PATH}")
        return
    with open(SCHEMA_PATH, "r", encoding= "utf-8") as f:
        schema_sql = f.read()
        conn = get_connection()

        try:
            cursor = conn.cursor()
            cursor.executescript(schema_sql)
            conn.commit()
            print("[DATABASE] Banco de dados inicializado com sucesso.")
        except sqlite3.Error as e:
            print(f"[ERRO] Erro ao inicializar o Banco de dados: {e}")
            conn.rollback()
        finally:
            conn.close()    

if __name__ == "__main__":
    init_db()         