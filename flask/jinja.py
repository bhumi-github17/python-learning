#build URL dynamically with jinja 2 template engine
#variable rule

from flask import Flask,render_template,request,redirect,url_for
# it creates an instance of the flask class which will be your WSGI(Web Server Gateway Interface) app
app = Flask(__name__)

@app.route("/")
def welcome():
    return "<html><h1> Welcome Home! This is the FLASK APP </h1></html>"

@app.route("/index")
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

'''@app.route('/form',methods=['GET','POST'])
def form():
    if request.method == 'POST':
        name = request.form['name']
        return f"Hello {name}!"
    return render_template('form.html')'''

@app.route('/submit',methods=['GET','POST'])
def form():
    if request.method == 'POST':
        name = request.form['name']
        return f"Hello {name}!"
    return render_template('form.html')

#variable rule
@app.route('/success/<int:score>')
def success(score):
    result =""
    if score >= 50:
        result="PASS"
    else:
        result="FAIL"
    return render_template('result.html', result=result)    

@app.route('/success_result/<int:score>')
def success_result(score):
    result =""
    if score >= 50:
        result="PASS"
    else:
        result="FAIL"
    exp = {'score': score, 'result': result}
    return render_template('success_result.html', result=exp)    

#IF condition
@app.route('/successIF/<int:score>')
def successIF(score):
    return render_template('result.html', result=score)   

@app.route('/fail/<int:score>')
def fail(score):
    
    return render_template('success_result.html', result=score)    

@app.route('/submit_result',methods=['POST','GET'])
def submit_result():
    total = 0
    if request.method == "POST":
        science = float(request.form['science'])
        maths = float(request.form['maths'])
        c = float(request.form['c'])
        datascience = float(request.form['datascience'])
        total = (science+maths+c+datascience) / 4
    else:
        return render_template('get_result.html') 
    return redirect(url_for('success_result', score=total))
        
        

if __name__ == "__main__":
    app.run(debug=True)