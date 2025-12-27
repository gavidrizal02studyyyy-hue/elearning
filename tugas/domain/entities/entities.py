class Tugas:
    def __init__(
        self,
        id,
        nama_tugas,
        deskripsi,
        batas_tugas,
        id_kelas,
        nama_matakuliah,
        upload_tugas
    ):
        self.id = id
        self.nama_tugas = nama_tugas
        self.deskripsi = deskripsi
        self.batas_tugas = batas_tugas
        self.id_kelas = id_kelas
        self.nama_matakuliah = nama_matakuliah
        self.upload_tugas = upload_tugas


class PenyerahanTugas:
    def __init__(self, id, url, id_tugas):
        self.id = id
        self.url = url
        self.id_tugas = id_tugas


class Penilaian:
    def __init__(self, id, penilaian, id_penyerahan):
        self.id = id
        self.penilaian = penilaian
        self.id_penyerahan = id_penyerahan
