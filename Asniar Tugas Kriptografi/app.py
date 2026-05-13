from flask import Flask, render_template, request, redirect, url_for, flash
import hashlib

app = Flask(__name__)
app.secret_key = 'kunci_rahasia_bebas'  # Diperlukan untuk fitur flash message

# Database sementara (disimpan di RAM)
# Format: {username: hashed_password}
users_db = {}

def hash_password(password):
    """Mengubah password teks biasa menjadi hash SHA-256."""
    return hashlib.sha256(password.encode()).hexdigest()

@app.route('/')
def index():
    # Menampilkan halaman utama dan mengirim data users_db ke HTML
    return render_template('index.html', users=users_db)

@app.route('/register', methods=['POST'])
def register():
    username = request.form.get('username')
    password = request.form.get('password')

    if not username or not password:
        flash('Username dan Password tidak boleh kosong!', 'danger')
        return redirect(url_for('index'))

    if username in users_db:
        flash('Username sudah terdaftar!', 'warning')
    else:
        # PROSES: Mengubah password menjadi hash sebelum disimpan
        hashed_pw = hash_password(password)
        users_db[username] = hashed_pw
        flash(f'Registrasi Berhasil! Password disimpan sebagai hash.', 'success')
    
    return redirect(url_for('index'))

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password_input = request.form.get('password')

    if username in users_db:
        # VERIFIKASI: Hash password input dan bandingkan dengan yang ada di database
        hashed_input = hash_password(password_input)
        if users_db[username] == hashed_input:
            flash(f'Login Berhasil! Selamat datang, {username}. (Status: OK)', 'primary')
        else:
            flash('Login Gagal! Password salah (Hash tidak cocok).', 'danger')
    else:
        flash('Username tidak ditemukan.', 'warning')
        
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)