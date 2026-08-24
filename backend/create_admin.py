from database import SessionLocal
from models import User


db = SessionLocal()


existing_admin = db.query(User).filter(
    User.role == "admin"
).first()


if existing_admin:

    print("Admin already exists")

else:

    admin = User(
        username="admin",
        password="admin123",
        role="admin"
    )

    db.add(admin)
    db.commit()

    print("Admin created successfully")


db.close()