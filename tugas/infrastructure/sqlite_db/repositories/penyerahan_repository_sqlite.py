from perkuliahan.infrastructure.sqlite_db.db_settings import get_connection # type: ignore
from perkuliahan.infrastructure.sqlite_db.mappers import map_penyerahan # type: ignore

class PenyerahanTugasRepositorySQLite:

    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM penyerahan_tugas")
        rows = cursor.fetchall()
        conn.close()
        return [map_penyerahan(row) for row in rows]

    def add(self, penyerahan):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO penyerahan_tugas (url, id_tugas)
            VALUES (?, ?)
        """, (penyerahan.url, penyerahan.id_tugas))
        conn.commit()
        conn.close()

    def edit(self, penyerahan):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE penyerahan_tugas
            SET url=?, id_tugas=?
            WHERE id=?
        """, (penyerahan.url, penyerahan.id_tugas, penyerahan.id))
        conn.commit()
        conn.close()

    def delete_by_id(self, id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM penyerahan_tugas WHERE id=?", (id,))
        conn.commit()
        conn.close()
