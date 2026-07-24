
from sqlalchemy import Integer, NotNullable, Nullable, create_engine, MetaData,Column,INTEGER,String,Table

engine = create_engine('sqlite:///myfirstdatabase.db', echo=True)

Meta=MetaData()
people=Table(
    "peopel",
    Meta,
    Column('id',Integer,primary_key=True),
    Column('name',String,nullable=False),
    Column('age',Integer)
)

Meta.create_all(engine)



