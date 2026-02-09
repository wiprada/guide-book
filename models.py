from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Place(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(100), nullable=False)
    kategori = db.Column(db.String(50), nullable=False)
    
    # Ini pengganti "Kata Gw" yang lebih formal
    catatan_redaksi = db.Column(db.Text, nullable=False) 
    
    # Ini buat nyimpen kode: <iframe src="..."> dari Google
    map_html = db.Column(db.Text, nullable=False)

    def __repr__(self):
        return f'<Place {self.nama}>'
    
    