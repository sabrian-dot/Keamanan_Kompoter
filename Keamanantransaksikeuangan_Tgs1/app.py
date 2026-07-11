from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "kunci_rahasia_asdos_aman"

# Saldo awal minimal Rp 100.000.000
data_akun = {
    "saldo": 100000000
}

riwayat_transaksi = []

@app.route('/')
def index():
    return render_template('index.html', saldo=data_akun["saldo"])

@app.route('/proses_transaksi', methods=['POST'])
def proses_transaksi():
    keamanan = request.form.get('keamanan')
    id_transaksi = request.form.get('id_transaksi')
    penerima = request.form.get('penerima')
    nominal_input = request.form.get('nominal')

    # Logika Mode Keamanan
    if keamanan == "tinggi":
        penerima_final = "999-SECURE-BANK (DIKUNCI)"
        nominal_final = 10000000  # 10 Juta otomatis terkunci
        status_keamanan = "Tinggi (Terkunci & Validasi Sistem)"
    else:
        penerima_final = penerima if penerima else "Tanpa Penerima"
        try:
            nominal_final = int(nominal_input) if nominal_input else 0
        except ValueError:
            nominal_final = 0
        status_keamanan = "Biasa (Input Bebas Berisiko)"

    # Validasi kecukupan saldo
    if nominal_final > data_akun["saldo"]:
        flash("Transaksi Gagal! Saldo Anda tidak mencukupi.")
        return redirect(url_for('index'))
    
    if nominal_final <= 0 and keamanan == "biasa":
        flash("Transaksi Gagal! Nominal harus lebih dari Rp 0.")
        return redirect(url_for('index'))

    # Potong saldo
    data_akun["saldo"] -= nominal_final

    # Simpan ke riwayat log transaksi
    riwayat_transaksi.append({
        "id": id_transaksi,
        "penerima": penerima_final,
        "nominal": f"Rp {nominal_final:,.0f}".replace(",", "."),
        "status": status_keamanan,
        "sisa_saldo": f"Rp {data_akun['saldo']:,.0f}".replace(",", ".")
    })

    flash(f"Transaksi sukses diproses! Saldo berkurang Rp {nominal_final:,.0f}".replace(",", "."))
    return redirect(url_for('riwayat'))

@app.route('/riwayat')
def riwayat():
    return render_template('riwayat.html', transaksi=riwayat_transaksi, saldo=data_akun["saldo"])

if __name__ == '__main__':
    app.run(debug=True)