from sqlalchemy import create_engine, Integer, String, ForeignKey, DateTime, Text, Table, Column
from sqlalchemy.orm import declarative_base, relationship, sessionmaker, Mapped, mapped_column
from datetime import datetime


def setup_database():
    engine = create_engine('sqlite:///clinic.db', echo=False)
    Base.metadata.create_all(bind=engine)
    Session = sessionmaker(bind=engine)
    return Session

Base = declarative_base()

class Owner(Base):
    __tablename__ = 'owners'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    phone: Mapped[str] = mapped_column(String, nullable=False)
    email: Mapped[str] = mapped_column(String, unique=True)

    pets: Mapped[list['Pet']] = relationship('Pet', back_populates='owner')

class Pet(Base):
    __tablename__ = 'pets'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    species: Mapped[str] = mapped_column(String, nullable=False)
    breed: Mapped[str] = mapped_column(String)
    age: Mapped[int] = mapped_column(Integer)
    owner_id: Mapped[int] = mapped_column(ForeignKey('owners.id'))

    owner: Mapped['Owner'] = relationship('Owner', back_populates='pets')
    appointments: Mapped[list['Appointment']] = relationship('Appointment', back_populates='pet')

class Veterinarian(Base):
    __tablename__ = 'veterinarians'    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    specialization: Mapped[str] = mapped_column(String, nullable=False)
    email: Mapped[str] = mapped_column(String, unique=True)

    appointments: Mapped[list['Appointment']] = relationship('Appointment', back_populates='veterinarian')

class Appointment(Base):
    __tablename__ = 'appointments'
    id: Mapped[int] = mapped_column(primary_key=True)
    pet_id: Mapped[int] = mapped_column(ForeignKey('pets.id'))
    veterinarian_id: Mapped[int] = mapped_column(ForeignKey('veterinarians.id'))
    appointment_date: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    notes: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String, default='Scheduled')

    pet: Mapped['Pet'] = relationship('Pet', back_populates='appointments')
    veterinarian: Mapped['Veterinarian'] = relationship('Veterinarian', back_populates='appointments')



Session = setup_database()
session = Session()

owner1 = Owner(name="Daniel Ocampo", phone="813-502-3412", email="dannytravels033@gmail.com")
owner2 = Owner(name="Ana Arcila", phone="201-407-1905", email="anaarcila1@hotmail.com")
owner3 = Owner(name="Olga Sierra", phone="813-279-4130", email="olgasierra2751@yahoo.com")

pet1 = Pet(name="Kosita", species="Dog", breed="Pekinese", age=6, owner=owner1)
pet2 = Pet(name="Snowy", species="Dog", breed="French Poodle", age=18, owner=owner2)
pet3 = Pet(name="Ringo", species="Dog", breed="Weiner", age=18, owner=owner2)
pet4 = Pet(name="Oscar", species="Dog", breed="Mixed Poodle", age=3, owner=owner1)
pet5 = Pet(name="Lexus", species="Cat", breed="feline", age=9, owner=owner3)
pet6 = Pet(name="Hennessy", species="Cat", breed="feline", age=10, owner=owner3)

vet1= Veterinarian(name="Dr.Sarah Pontiac", specialization="General", email="sarahpontiac33@yahoo.com")
vet2= Veterinarian(name="Dr.Tom Espinoza", specialization="Surgery", email="topdogsurgeon2@outlook.com")

appt1 = Appointment(pet=pet1, veterinarian=vet1, appointment_date=datetime(2025,5,15,12,20) , notes="Regular check-up", status="Completed")
appt2 = Appointment(pet=pet2, veterinarian=vet1, appointment_date=datetime(2025,5,20,9,20) , notes="Leg surgery", status="Scheduled")
appt3 = Appointment(pet=pet3, veterinarian=vet1, appointment_date=datetime(2025,5,26,17,20) , notes="Food poisoning", status="Scheduled")
appt4 = Appointment(pet=pet1, veterinarian=vet1, appointment_date=datetime(2025,6,1,11,50) , notes="Obstructed bowels", status="Scheduled")


session.add_all([
    owner1, owner2, owner3,
    pet1, pet2, pet3, pet4, pet5, pet6,
    vet1, vet2,
    appt1, appt2, appt3, appt4
])
    
session.commit()
