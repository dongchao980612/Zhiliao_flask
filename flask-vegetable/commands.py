
# 初始化蔬菜分类
from flask import Flask
from exts import db
from models import Vegetable, Category
def init_categories_and_vegetables():
    categories = [
       "菠菜", "生菜", "油菜","胡萝卜"
    ]

    vegetable_models = [ Category(name=category) for category in categories ]

    db.session.add_all(vegetable_models)
    db.session.commit()
    print("蔬菜分类初始化完成！")

