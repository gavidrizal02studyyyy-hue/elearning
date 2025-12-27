from connection import get_connection

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.executescript("""
    CREATE TABLE IF NOT EXISTS tugas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nama_tugas TEXT NOT NULL,
        deskripsi TEXT,
        batas_tugas TEXT NOT NULL,
        id_kelas INTEGER NOT NULL,
        nama_matakuliah TEXT NOT NULL,
        upload_tugas TEXT,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    );

    CREATE TABLE IF NOT EXISTS penyerahan_tugas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        url TEXT NOT NULL,
        id_tugas INTEGER NOT NULL,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (id_tugas)
            REFERENCES tugas(id)
            ON DELETE CASCADE
    );

    CREATE TABLE IF NOT EXISTS penilaian (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        penilaian INTEGER NOT NULL,
        id_penyerahan INTEGER NOT NULL,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (id_penyerahan)
            REFERENCES penyerahan_tugas(id)
            ON DELETE CASCADE
    );
    """)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Database berhasil dibuat")
