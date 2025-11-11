from datetime import datetime
import uuid
from flask  import Flask, redirect, request,render_template, url_for
import config

app = Flask(__name__)
app.config.from_object(config)

# 模拟数据库存储文章
# 在app.py中替换原有的articles = []
articles = [
    {
        'id': 'a1b2c3d4',
        'title': '大模型「幻觉」难题终获突破？中科院提出全新知识锚定技术',
        'tags': ['AI', '大模型', '人工智能'],
        'content': '在人工智能领域，大模型的「幻觉」问题一直是制约其商业化落地的关键瓶颈……',  # 此处填入完整文章内容
        'create_time': '2025-08-15 09:23',
        'views': 1286,
        'comments': [
            {'content': '这个技术太实用了，期待早日应用到医疗领域！', 'time': '2025-08-15 10:12'},
            {'content': '开源平台在哪里？想学习一下原理', 'time': '2025-08-15 14:03'}
        ]
    },
]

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
    
    return render_template('list.html', articles=articles)


@app.route('/detail/<article_id>')
def article_detail(article_id):
    """文章详情页"""
    article = next((a for a in articles if a['id'] == article_id), None)
    if not article:
        return "文章不存在", 404
    
    # 增加阅读量
    if 'views' not in article:
        article['views'] = 0
    article['views'] += 1

    if not article:
        return "文章不存在", 404
    return render_template('detail.html', article=article)

@app.route('/edit/<article_id>', methods=['GET', 'POST'])
def edit(article_id):
    """编辑文章"""
    article = next((a for a in articles if a['id'] == article_id), None)
    if not article:
        return "文章不存在", 404
    
    if request.method == 'POST':
        article['title'] = request.form.get('title')
        article['content'] = request.form.get('content')
        return redirect(url_for('article_detail', article_id=article_id))
    
    return render_template('edit.html', article=article)

@app.route('/delete/<article_id>', methods=['POST'])
def delete(article_id):
    """删除文章"""
    global articles
    articles = [a for a in articles if a['id'] != article_id]
    return redirect(url_for('index'))

@app.route('/comment/<article_id>', methods=['POST'])
def add_comment(article_id):
    """添加评论"""
    article = next((a for a in articles if a['id'] == article_id), None)
    if not article:
        return "文章不存在", 404
    
    comment_content = request.form.get('comment')
    if comment_content and comment_content.strip():
        # 初始化评论列表
        if 'comments' not in article:
            article['comments'] = []
        
        article['comments'].append({
            'content': comment_content,
            'time': datetime.now().strftime('%Y-%m-%d %H:%M')
        })
    
    return redirect(url_for('article_detail', article_id=article_id))

@app.route('/publish', methods=['GET', 'POST'])
def  article_pub():
    """发布文章页面"""
    if request.method == 'POST':
        # 获取表单数据
        title = request.form.get('title')
        content = request.form.get('content')
        tags = request.form.get('tags', '').split(',')  # 支持用逗号分隔多个标签
        tags = [tag.strip() for tag in tags if tag.strip()]  # 清理空标签

          # 创建文章对象（增加标签字段）
        article = {
            'id': str(uuid.uuid4())[:8],  # 生成短ID
            'title': title,
            'content': content,
            'tags': tags,  # 新增标签字段
            'create_time': datetime.now().strftime('%Y-%m-%d %H:%M'),
            'views': 0,  # 初始化阅读量
            'comments': []  # 初始化评论列表
        }
        
        # 保存文章（添加到列表头部，实现最新文章在前）
        articles.insert(0, article)
        return redirect(url_for('article_list'))
    
    # GET请求：展示发布表单
    return render_template('pub.html')

@app.route("/mytatic")
def  mytatic():
    return  render_template("static.html")

if __name__=="__main__":
    app.run(debug=True)