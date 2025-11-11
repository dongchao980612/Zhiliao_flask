from flask_sqlalchemy import SQLAlchemy
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import Mapped, mapped_column,DeclarativeBase
from sqlalchemy import  MetaData
from  flask_migrate  import  Migrate

class Base(DeclarativeBase):
    metadata=MetaData(naming_convention={
        "ix": "ix_%(column_0_label)s",          # 索引命名规则
        "uq": "uq_%(table_name)s_%(column_0_name)s",  # 唯一约束命名规则
        "ck": "ck_%(table_name)s_%(constraint_name)s", # 检查约束命名规则
        "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s", # 外键命名规则
        "pk": "pk_%(table_name)s"               # 主键命名规则
    })


db = SQLAlchemy(model_class=Base)
migrate = Migrate(db)
