from exts  import  db
from datetime import datetime

from sqlalchemy.orm import Mapped, mapped_column


from sqlalchemy import  Integer,String,Text,Float,DateTime

from werkzeug.security import generate_password_hash,check_password_hash


class User(db.Model):
    __tablename__="user"
    id : Mapped[int] = mapped_column(Integer, primary_key=True,autoincrement=True) 
    email:Mapped[str]=mapped_column(String(100),nullable=True)

    username:Mapped[str] = mapped_column(String(50))  
    _password:Mapped[str]  = mapped_column(String(200))

    vegetables:Mapped[list["Vegetable"]]=db.relationship("Vegetable",back_populates="publisher")


    def __init__(self,*args,**kwargs):
        password=kwargs.get("password")
        if password:
            kwargs.pop("password")
        super().__init__(*args,**kwargs)
        self._password = password

    

    @property
    def password(self):
        return self._password
    
    @password.setter
    def password(self,raw_password):
        self._password=generate_password_hash(raw_password)

    def check_password(self,raw_password):
        return check_password_hash(self._password,raw_password) 


class Category(db.Model):
    __tablename__="category"
    id : Mapped[int] = mapped_column(Integer, primary_key=True,autoincrement=True) 
    name:Mapped[str]=mapped_column(String(10),nullable=False,unique=True)
    
    vegetables:Mapped[list["Vegetable"]]=db.relationship("Vegetable",back_populates="category")

class Vegetable(db.Model):
    __tablename__="vegetable"
    id : Mapped[int] = mapped_column(Integer, primary_key=True,autoincrement=True) 
    name:Mapped[str]=mapped_column(String(100))
    description:Mapped[str]=mapped_column(Text)
    price:Mapped[float]=mapped_column(Float)
    picture:Mapped[str]=mapped_column(String(200))
    mobile:Mapped[str]=mapped_column(String(20))
    place:Mapped[str]=mapped_column(String(100))
    privider:Mapped[str]=mapped_column(String(100))
    pub_date:Mapped[datetime.datetime]=mapped_column(DateTime,default=datetime.now)

    category_id:Mapped[int]=mapped_column(Integer,db.ForeignKey("category.id"))
    category:Mapped["Category"]=db.relationship("Category",back_populates="vegetables")


    publisher_id:Mapped[int]=mapped_column(Integer,db.ForeignKey("user.id"))
    publisher:Mapped["User"]=db.relationship("User",back_populates="vegetables")