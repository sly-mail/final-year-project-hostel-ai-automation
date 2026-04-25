from src.hostelai import create_app
from src.hostelai.extensions import db

app = create_app()

if __name__ == "__main__":
    with app.app_context():
        from src.hostelai.extensions import db
        db.create_all()

    app.run(debug=True)