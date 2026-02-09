from flask import Flask, render_template, request, redirect
from models import db, Place
from repositories import PlaceRepository

app = Flask(__name__)

# Konfigurasi Database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///bali_guide.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
repo = PlaceRepository()

# Buat tabel otomatis
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    # Ambil semua data
    semua_tempat = repo.get_all()
    return render_template('index.html', places=semua_tempat)

@app.route('/kategori/<nama_kategori>')
def filter_kategori(nama_kategori):
    data_filtered = repo.get_by_category(nama_kategori)
    return render_template('index.html', places=data_filtered)

@app.route('/detail/<int:place_id>')
def detail(place_id):
    place = repo.get_by_id(place_id)
    if not place:
        return "Tempat tidak ditemukan", 404
    return render_template('detail.html', place=place)

@app.route('/tambah', methods=['GET', 'POST'])
def tambah_tempat():
    if request.method == 'POST':
        repo.create(
            nama=request.form['nama'],
            kategori=request.form['kategori'],
            catatan_redaksi=request.form['catatan_redaksi'],
            map_html=request.form['map_html']
        )
        return redirect('/')
    return render_template('tambah.html')

if __name__ == '__main__':
    app.run(debug=True)