
from flask  import Flask, render_template
import commands
import config


from exts  import  db,migrate

import models

app = Flask(__name__)
app.config.from_object(config)

db.init_app(app)
migrate.init_app(app)



# 创建命令
# flask  init-category
app.cli.command("init-category")(commands.init_categories_and_vegetables)





@app.before_request
def  before_request():
    pass

@app.context_processor
def  context_processor():
    categories=db.session.scalars(db.select(models.Category)).all()
    # print(categories)
    return {
         "categories":categories
    }



# 创建数据库表（首次运行时需要）
with app.app_context():
    db.create_all()  # 如果表不存在则创建

@app.route("/") 
def  index():
     return  render_template("index.html")

@app.route("/login")
def  login():
     return  render_template("login.html")

@app.route("/register")
def  register():
     return  render_template("register.html")

@app.route("/pub")
def  pub():
     return  render_template("pub.html")


@app.route("/detail/<int:vegetable_id>")
def  detail(vegetable_id):
    # return  render_template("detail.html",vegetable_id=vegetable_id)
    return  render_template("detail.html")

@app.route("/about")
def  about():
    return  render_template("about.html")

@app.route("/contact")
def  contact():
     return  render_template("contact.html")


@app.route("/terms")
def  terms():
     return render_template("terms.html")

@app.route("/privacy")
def  privacy():
     return render_template("privacy.html")
if __name__=="__main__":
    app.run(debug=True)