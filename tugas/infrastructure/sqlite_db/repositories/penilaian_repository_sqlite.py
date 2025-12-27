from perkuliahan.infrastructure.sqlite_db.db_settings import get_connection # pyright: ignore[reportMissingImports]
from perkuliahan.infrastructure.sqlite_db.mappers import map_penilaian # type: ignore

class PenilaianRepositorySQLite:

    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM penilaian")
        rows = cursor.fetchall()
        conn.close()
        return [map_penilaian(row) for row in rows]

    def add(self, penilaian):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO penilaian (penilaian, id_penyerahan)
            VALUES (?, ?)
        """, (penilaian.penilaian, penilaian.id_penyerahan))
        conn.commit()
        conn.close()

    def edit(self, penilaian):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE penilaian
            SET penilaian=?, id_penyerahan=?
            WHERE id=?
        """, (penilaian.penilaian, penilaian.id_penyerahan, penilaian.id))
        conn.commit()
        conn.close()

    def delete_by_id(self, id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM penilaian WHERE id=?", (id,))
        conn.commit()
        conn.close()
