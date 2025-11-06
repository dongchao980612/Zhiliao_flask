from flask  import Flask, redirect, request
import config

app = Flask(__name__)
app.config.from_object(config)


@app.route('/')
def  hello_world():
    return  "Hello  world"

@app.route('/profile')
def  profile():
    return  "这是个人中心"

@app.route("/blog/<int:blog_id>")
def blog_detail(blog_id):
    return  f"获取到的博客id是:{blog_id}"

# path传参 
# /blog/1
@app.route("/blog/<int:blog_id>")
def blog_detail_path(blog_id):
    return  f"获取到的博客id是:{blog_id}"


# query string 传参数
# /blog?blog_id=1
@app.route("/blog")
def blog_detail_query():
    blog_id = request.args.get("blog_id")
    print(blog_id)
    return  f"获取到的博客id是:{blog_id}"

# /blog/list?page=1&size=10
@app.route("/blog/list")
def blog_list():
    page = request.args.get("page",1,type=int)
    size = request.args.get("size",10,type=int)

    return  f"获取到的博客page是:{page},size是{size}"

@app.route("/blog/add",methods=['POST'])
def blog_add():
    return "使用了post请求添加博客"


@app.get("/login")
def login():
    return "登录页面"



@app.get("/pub")
def pub():
    name = request.args.get("name")
    if  name is None:
        return redirect("/login")
    else:
        return "<h1>发布页面</h1>"
    

    
if __name__=="__main__":
    app.run(debug=True)