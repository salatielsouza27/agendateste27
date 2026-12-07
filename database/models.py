from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    Float,
    Date,
    Time,
    ForeignKey
)

from sqlalchemy.orm import relationship

from database.connection import Base


class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True)

    usuario = Column(String(100), unique=True)
    senha = Column(String(255))


class Cliente(Base):
    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True)

    nome = Column(String(200), nullable=False)
    telefone = Column(String(50))
    email = Column(String(200))

    ativo = Column(Boolean, default=True)


class Profissional(Base):
    __tablename__ = "profissionais"

    id = Column(Integer, primary_key=True)

    nome = Column(String(200), nullable=False)
    telefone = Column(String(50))

    especialidade = Column(String(100))

    ativo = Column(Boolean, default=True)


class Servico(Base):
    __tablename__ = "servicos"

    id = Column(Integer, primary_key=True)

    descricao = Column(String(200))

    valor = Column(Float)

    duracao = Column(Integer)

    ativo = Column(Boolean, default=True)


class Agendamento(Base):
    __tablename__ = "agendamentos"

    id = Column(Integer, primary_key=True)

    cliente_id = Column(
        Integer,
        ForeignKey("clientes.id")
    )

    profissional_id = Column(
        Integer,
        ForeignKey("profissionais.id")
    )

    servico_id = Column(
        Integer,
        ForeignKey("servicos.id")
    )

    data = Column(Date)

    hora = Column(Time)

    status = Column(String(50))

    cliente = relationship("Cliente")
    profissional = relationship("Profissional")
    servico = relationship("Servico")
