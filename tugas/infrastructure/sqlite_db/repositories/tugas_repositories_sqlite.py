from perkuliahan.infrastructure.sqlite_db.db_settings import get_connection # type: ignore
from perkuliahan.infrastructure.sqlite_db.mappers import map_tugas # type: ignore

class TugasRepositorySQLite:

    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM tugas")
        rows = cursor.fetchall()
        conn.close()
        return [map_tugas(row) for row in rows]

    def add(self, tugas):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO tugas 
            (nama_tugas, deskripsi, batas_tugas, id_kelas, nama_matakuliah, upload_tugas)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            tugas.nama_tugas,
            tugas.deskripsi,
            tugas.batas_tugas,
            tugas.id_kelas,
            tugas.nama_matakuliah,
            tugas.upload_tugas
        ))
        conn.commit()
        conn.close()

    def edit(self, tugas):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE tugas SET
            nama_tugas=?,
            deskripsi=?,
            batas_tugas=?,
            id_kelas=?,
            nama_matakuliah=?,
            upload_tugas=?
            WHERE id=?
        """, (
            tugas.nama_tugas,
            tugas.deskripsi,
            tugas.batas_tugas,
            tugas.id_kelas,
            tugas.nama_matakuliah,
            tugas.upload_tugas,
            tugas.id
        ))
        conn.commit()
        conn.close()

    def delete_by_id(self, id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tugas WHERE id=?", (id,))
        conn.commit()
        conn.close()
