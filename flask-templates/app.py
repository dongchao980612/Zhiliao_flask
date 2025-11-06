from datetime import datetime
import uuid
from flask  import Flask, redirect, request,render_template, url_for
import config

app = Flask(__name__)
app.config.from_object(config)

# 模拟数据库存储文章
articles = []

class User:
    def __init__(self,username,email):
        self.username=username
        self.email=email
        


@app.route('/')
def  index():
    return  render_template("index.html")


@app.route("/variable")
def variable():
    hobby="游戏"
    person={
        "name":"张三",
        "age":18
    }
    user=User("李四","xx@qq.com")
    return render_template("variable.html",hobby=hobby,person=person,user=user)



@app.route('/age')
def  if_statement():
    age=19
    return  render_template("if.html",age=age)


@app.route('/persons')
def  for_statement():
    persons=[
        {"name":"zhangsan","age":18},
         {"name":"lisi","age":20}
    ]
    return  render_template("for.html",persons=persons)


@app.route("/list")
def  article_list():

    return  render_template("list.html")


@app.route('/detail/<article_id>')
def article_detail(article_id):
    """文章详情页"""
    # 查找对应的文章
    article = next((a for a in articles if a['id'] == article_id), None)
    if not article:
        return "文章不存在", 404
    return render_template('detail.html', article=article)


@app.route('/publish', methods=['GET', 'POST'])
def  article_pub():
    """发布文章页面"""
    if request.method == 'POST':
        # 获取表单数据
        title = request.form.get('title')
        content = request.form.get('content')
        
        # 创建文章对象
        article = {
            'id': str(uuid.uuid4())[:8],  # 生成短ID
            'title': title,
            'content': content,
            'create_time': datetime.now().strftime('%Y-%m-%d %H:%M')
        }
        
        # 保存文章
        articles.append(article)
        return redirect(url_for('article_list'))
    
    # GET请求：展示发布表单
    return render_template('pub.html')

@app.route("/mytatic")
def  mytatic():
    return  render_template("static.html")

if __name__=="__main__":
    app.run(debug=True)