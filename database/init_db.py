import bcrypt

from database.connection import Base
from database.connection import engine
from database.connection import SessionLocal

from database.models import Usuario

Base.metadata.create_all(bind=engine)

db = SessionLocal()

usuario = db.query(Usuario).filter(
    Usuario.usuario == "admin"
).first()

if not usuario:

    senha_hash = bcrypt.hashpw(
        "admin123".encode(),
        bcrypt.gensalt()
    ).decode()

    novo_usuario = Usuario(
        usuario="admin",
        senha=senha_hash
    )

    db.add(novo_usuario)
    db.commit()

db.close()

print("Banco criado com sucesso")
