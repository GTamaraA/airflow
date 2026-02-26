import datetime
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy import Column, Integer, VARCHAR, create_engine, Date, Float, Time
from sqlalchemy.orm import DeclarativeBase
import requests


class Base(DeclarativeBase):
    pass


class Weather(Base):
    __tablename__ = 'weather'
    __table_args__ = {"schema": "toma"}
    id = Column(Integer, nullable=False, primary_key=True)
    city = Column(VARCHAR(50), nullable=False, index=True)
    date = Column(Date, nullable=False)
    time = Column(Time, nullable=False)
    temp = Column(Float)
    feelslike_temp = Column(Float)
    description = Column(VARCHAR(50))


weather_token = '27a3a8e0bcd1487bbb6171826260402'
weather_city = 'Chelyabinsk'
weather_url = f'http://api.weatherapi.com/v1/current.json?'
DB_URL = f'postgresql://toma:123@192.168.0.134:5432/test'
weather_date = datetime.datetime.now()

engine = create_engine(DB_URL, echo=True)
Base.metadata.create_all(bind=engine, checkfirst=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=True, bind=engine)
sessionlocal = SessionLocal()

r = requests.get(weather_url + f'key={weather_token}&q={weather_city}&aqi=no')
raw_data = r.json()

new_record = Weather(
    city=weather_city,
    date=weather_date.date(),
    time=datetime.time(weather_date.hour,weather_date.minute,weather_date.second),
    temp=raw_data['current']['temp_c'],
    feelslike_temp=raw_data['current']['feelslike_c'],
    description=raw_data['current']['condition']['text']
    )
sessionlocal.add(new_record)

sessionlocal.commit()

