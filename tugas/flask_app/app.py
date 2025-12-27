from flask import Flask, render_template, request, redirect, url_for, session, flash
from infrastructure.sqlite_db.connection import get_connection
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = "secret-key-elearning"

# =========================
# FOLDER UPLOAD
# =========================
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# =========================
# HALAMAN UTAMA
# =========================
@app.route("/")
def index():
    return render_template("index.html")

# =========================
# LOGIN ROLE
# =========================
@app.route("/login-dosen")
def login_dosen():
    session["role"] = "dosen"
    return redirect(url_for("halaman_dosen"))

@app.route("/login-siswa")
def login_siswa():
    session["role"] = "siswa"
    return redirect(url_for("halaman_siswa"))

# =========================
# DOSEN - TAMBAH TUGAS
# =========================
@app.route("/tambah-tugas", methods=["GET", "POST"])
def tambah_tugas():
    if request.method == "POST":
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO tugas 
            (nama_tugas, deskripsi, batas_tugas, id_kelas, nama_matakuliah)
            VALUES (?, ?, ?, ?, ?)
        """, (
            request.form["nama_tugas"],
            request.form["deskripsi"],
            request.form["batas_tugas"],
            request.form["id_kelas"],
            request.form["nama_matakuliah"]
        ))

        conn.commit()
        conn.close()
        return redirect(url_for("index"))

    return render_template("tambah_tugas.html")

# =========================
# SISWA - DETAIL TUGAS (TANPA NOW)
# =========================
@app.route("/tugas/<int:id_tugas>")
def detail_tugas_singkat(id_tugas):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tugas WHERE id = ?", (id_tugas,))
    tugas = cursor.fetchone()
    conn.close()

    return render_template("detail_tugas.html", tugas=tugas)

# =========================
# SISWA - DETAIL TUGAS (DENGAN NOW)
# =========================
from datetime import datetime

@app.route("/detail/<int:id>")
def detail_tugas(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tugas WHERE id = ?", (id,))
    tugas = cursor.fetchone()
    conn.close()

    # Ubah parsing datetime agar hanya membaca tanggal
    batas = datetime.strptime(tugas["batas_tugas"], "%Y-%m-%d")

    return render_template(
        "detail_tugas.html",
        tugas=tugas,
        batas_tugas=batas,
        now=datetime.now()
    )

# =========================
# SISWA - KUMPUL TUGAS
# =========================
from flask import flash

@app.route("/kumpul/<int:id_tugas>", methods=["POST"])
def kumpul_tugas(id_tugas):
    conn = get_connection()
    cursor = conn.cursor()

    # Ambil batas tugas
    cursor.execute("SELECT batas_tugas FROM tugas WHERE id = ?", (id_tugas,))
    tugas = cursor.fetchone()

    # Parsing tanggal
    batas = datetime.strptime(tugas["batas_tugas"], "%Y-%m-%d")

    # BLOKIR JIKA LEWAT BATAS (hanya berdasarkan tanggal)
    if datetime.now().date() > batas.date():
        conn.close()
        flash("Batas pengumpulan sudah lewat!", "error")
        return redirect(url_for("detail_tugas", id=id_tugas))

    # LANJUT SIMPAN FILE
    file = request.files["file_jawaban"]
    filename = file.filename
    file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

    cursor.execute("""
        INSERT INTO penyerahan_tugas (url, id_tugas, created_at)
        VALUES (?, ?, ?)
    """, (filename, id_tugas, datetime.now()))

    conn.commit()
    conn.close()

    flash("Tugas berhasil dikumpulkan!", "success")
    return redirect(url_for("detail_tugas", id=id_tugas))

# =========================
# DOSEN - LIHAT PENYERAHAN
# =========================
@app.route("/penyerahan/lihat/<int:id_tugas>")
def lihat_penyerahan(id_tugas):
    """Menampilkan semua penyerahan untuk satu tugas"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT pt.id, pt.url, pt.created_at, p.penilaian
        FROM penyerahan_tugas pt
        LEFT JOIN penilaian p ON pt.id = p.id_penyerahan
        WHERE pt.id_tugas = ?
    """, (id_tugas,))
    data = cursor.fetchall()
    conn.close()

    data_list = []
    for d in data:
        item = dict(d)
        created = item['created_at']
        try:
            item['created_at'] = datetime.strptime(created, '%Y-%m-%d %H:%M:%S.%f')
        except ValueError:
            try:
                item['created_at'] = datetime.strptime(created, '%Y-%m-%d %H:%M:%S')
            except ValueError:
                item['created_at'] = datetime.strptime(created, '%Y-%m-%d')
        data_list.append(item)

    return render_template("nilai.html", data=data_list, id_tugas=id_tugas)

@app.route("/penyerahan/nilai/<int:id_penyerahan>", methods=["GET", "POST"])
def beri_edit_nilai(id_penyerahan):
    conn = get_connection()
    cursor = conn.cursor()

    if request.method == "POST":
        nilai = request.form["nilai"]
        id_tugas = request.form["id_tugas"]  # ambil id_tugas dari form hidden

        # Cek apakah nilai sudah ada
        cursor.execute("SELECT * FROM penilaian WHERE id_penyerahan = ?", (id_penyerahan,))
        existing = cursor.fetchone()

        if existing:
            # Update nilai
            cursor.execute("UPDATE penilaian SET penilaian = ? WHERE id_penyerahan = ?", (nilai, id_penyerahan))
        else:
            # Insert nilai baru
            cursor.execute("INSERT INTO penilaian (penilaian, id_penyerahan) VALUES (?, ?)", (nilai, id_penyerahan))

        conn.commit()
        conn.close()
        flash("Nilai berhasil disimpan!", "success")

        # Kembali ke halaman daftar penyerahan agar nilai terbaru muncul
        return redirect(url_for("lihat_penyerahan", id_tugas=id_tugas))

    # Ambil nilai lama
    cursor.execute("""
        SELECT penilaian, id_tugas
        FROM penilaian 
        JOIN penyerahan_tugas pt ON pt.id = penilaian.id_penyerahan
        WHERE id_penyerahan = ?
    """, (id_penyerahan,))
    data = cursor.fetchone()
    conn.close()

    nilai_lama = data["penilaian"] if data else ""
    id_tugas = data["id_tugas"] if data else 0

    return render_template("nilai_form.html", nilai_lama=nilai_lama, id_tugas=id_tugas)


@app.route("/nilai/hapus/<int:id_penyerahan>")
def hapus_nilai(id_penyerahan):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM penilaian WHERE id_penyerahan = ?", (id_penyerahan,))
    conn.commit()
    conn.close()
    flash("Nilai berhasil dihapus!", "success")
    return redirect(request.referrer or url_for("index"))

# =========================
# DOSEN - BERI NILAI
# =========================
@app.route("/nilai/<int:id_penyerahan>", methods=["GET", "POST"])
def beri_nilai(id_penyerahan):
    if request.method == "POST":
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO penilaian (penilaian, id_penyerahan)
            VALUES (?, ?)
        """, (request.form["nilai"], id_penyerahan))

        conn.commit()
        conn.close()
        return redirect(url_for("index"))

    return render_template("nilai.html")

# =========================
# EDIT & HAPUS TUGAS
# =========================
@app.route("/edit-tugas/<int:id_tugas>", methods=["GET", "POST"])
def edit_tugas(id_tugas):
    conn = get_connection()
    cursor = conn.cursor()

    if request.method == "POST":
        cursor.execute("""
            UPDATE tugas SET
                nama_tugas=?,
                deskripsi=?,
                batas_tugas=?,
                id_kelas=?,
                nama_matakuliah=?
            WHERE id=?
        """, (
            request.form["nama_tugas"],
            request.form["deskripsi"],
            request.form["batas_tugas"],
            request.form["id_kelas"],
            request.form["nama_matakuliah"],
            id_tugas
        ))

        conn.commit()
        conn.close()
        return redirect(url_for("index"))

    cursor.execute("SELECT * FROM tugas WHERE id = ?", (id_tugas,))
    tugas = cursor.fetchone()
    conn.close()
    return render_template("edit_tugas.html", tugas=tugas)

@app.route("/hapus-tugas/<int:id_tugas>")
def hapus_tugas(id_tugas):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tugas WHERE id = ?", (id_tugas,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))

# =========================
# DASHBOARD
# =========================
@app.route("/dosen/")
def halaman_dosen():
    if session.get("role") != "dosen":
        return redirect(url_for("index"))

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tugas")
    tugas = cursor.fetchall()
    conn.close()
    return render_template("dosen.html", tugas=tugas)

@app.route("/siswa/")
def halaman_siswa():
    if session.get("role") != "siswa":
        return redirect(url_for("index"))

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tugas")
    tugas = cursor.fetchall()
    conn.close()
    return render_template("siswa.html", tugas=tugas)

# =========================
# RUN APP
# =========================
if __name__ == "__main__":
    app.run(debug=True)
