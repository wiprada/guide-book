from models import Place, db

class PlaceRepository:
    def get_all(self):
        return Place.query.all()

    def get_by_category(self, kategori):
        return Place.query.filter_by(kategori=kategori).all()

    def get_by_id(self, place_id):
        return Place.query.get(place_id)

    # Perhatikan: create() sekarang cuma butuh 4 hal
    def create(self, nama, kategori, catatan_redaksi, map_html):
        baru = Place(nama=nama, kategori=kategori, 
                     catatan_redaksi=catatan_redaksi, map_html=map_html)
        db.session.add(baru)
        db.session.commit()
        return baru