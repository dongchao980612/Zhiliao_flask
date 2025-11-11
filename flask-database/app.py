import datetime
from flask  import Flask
import config
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import Mapped, mapped_column,DeclarativeBase
from sqlalchemy import  MetaData
from  flask_migrate  import  Migrate
from sqlalchemy import  Integer,String,DateTime


app = Flask(__name__)
app.config.from_object(config)

class Base(DeclarativeBase):
    metadata=MetaData(naming_convention={
        "ix": "ix_%(column_0_label)s",          # 索引命名规则
        "uq": "uq_%(table_name)s_%(column_0_name)s",  # 唯一约束命名规则
        "ck": "ck_%(table_name)s_%(constraint_name)s", # 检查约束命名规则
        "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s", # 外键命名规则
        "pk": "pk_%(table_name)s"               # 主键命名规则
    })

db = SQLAlchemy(app,model_class=Base)
migrate = Migrate(app,db)


class User(db.Model):
    __tablename__="user"
    id : Mapped[int] = mapped_column(Integer, primary_key=True,autoincrement=True) 
    username:Mapped[str] = mapped_column(String(50), nullable=False)  
    password:Mapped[str]  = mapped_column(String(200), nullable=False)
    email:Mapped[str]=mapped_column(String(200),nullable=True)



# flask db init 
# flask db migrate  -m "备注信息"
# flask db upgrade
# 创建数据库表（首次运行时需要）
with app.app_context():
    db.create_all()  # 如果表不存在则创建

@app.route("/create")  # 确保装饰器语法正确
def  create():
    # user=User(username="张三",password="111111")
    # db.session.add(user)
    user1=User(username="李四",password="111111")
    user2=User(username="王五",password="111111")

    db.session.add_all([user1,user2])
    db.session.commit()
    return  "数据添加成功"


@app.route("/user/read")  # 确保装饰器语法正确
def  user_read():
    # 获取所有
    # users = db.session.execute(db.select(User)).scalars().all()
    
    users = db.session.scalars(db.select(User)).all()
    print(users)

    # 获取id是1的用户

    # filter_by 简单查询
    # user1 = db.session.scalars(db.select(User).filter_by(id=1)) 

    # where 复杂查询（SQLAlchemy 2.0+ 推荐）
    # user1 = db.session.execute(db.select(User).where(User.id==1)).scalars() 
    user1 = db.session.scalars(db.select(User).where(User.id==1))
    print(user1)

    # 根据username排序
    users = db.session.scalars(db.select(User).order_by(User.username.desc())).all()
    print(users)

    return  "数据查找成功"


if __name__=="__main__":
    app.run(debug=True)
