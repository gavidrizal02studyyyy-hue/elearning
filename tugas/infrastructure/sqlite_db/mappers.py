from Tugas.domain.entities.entities import ( # type: ignore
    Tugas,
    PenyerahanTugas,
    Penilaian
)

def map_tugas(row):
    return Tugas(
        row["id"],
        row["nama_tugas"],
        row["deskripsi"],
        row["batas_tugas"],
        row["id_kelas"],
        row["nama_matakuliah"],
        row["upload_tugas"]
    )

def map_penyerahan(row):
    return PenyerahanTugas(
        row["id"],
        row["url"],
        row["id_tugas"]
    )

def map_penilaian(row):
    return Penilaian(
        row["id"],
        row["penilaian"],
        row["id_penyerahan"]
    )
