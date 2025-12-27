class TugasUseCase:
    def __init__(self, repository):
        self.repository = repository

    def Lihat_Tugas(self):
        return self.repository.get_all()

    def Tambah_Tugas(self, tugas):
        self.repository.add(tugas)

    def Edit_Tugas(self, tugas):
        self.repository.edit(tugas)

    def Hapus_Tugas(self, id):
        self.repository.delete_by_id(id)


class PenyerahanTugasUseCase:
    def __init__(self, repository):
        self.repository = repository

    def Lihat_PenyerahanTugas(self):
        return self.repository.get_all()

    def Tambah_PenyerahanTugas(self, penyerahan):
        self.repository.add(penyerahan)

    def Edit_PenyerahanTugas(self, penyerahan):
        self.repository.edit(penyerahan)

    def Hapus_PenyerahanTugas(self, id):
        self.repository.delete_by_id(id)


class PenilaianUseCase:
    def __init__(self, repository):
        self.repository = repository

    def Lihat_Penilaian(self):
        return self.repository.get_all()

    def Tambah_Penilaian(self, penilaian):
        self.repository.add(penilaian)

    def Edit_Penilaian(self, penilaian):
        self.repository.edit(penilaian)

    def Hapus_Penilaian(self, id):
        self.repository.delete_by_id(id)
