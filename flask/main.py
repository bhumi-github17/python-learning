#build URL dynamically with jinja 2 template engine

from flask import Flask,render_template,request,jsonify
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

###### put and delete- http verbs and woerking with API's(JSON)
## TO-DO LIST DATA
items = [
    {"id":1, "name": "Item 1","description": "This is item 1"},
    {"id":2, "name": "Item 2","description": "This is item 2"},
]

@app.route('/')
def home():
    return "Welcome to TO-DO List APP!"

# get: retrieval of data
@app.route('/items', methods = ['GET'])
def get_items():
    return jsonify(items)

# get: retrieval of data by ID
@app.route('/items/<int:item_id>', methods = ['GET'])
def get_item(item_id):
    item = next((item for item in items if item["id"]== item_id),None)
    if item is None:
        return jsonify({"error": "item not found"})
    return jsonify(item)

# post: create task
@app.route('/items', methods = ['POST'])
def create_item():
    if not request.json or not 'name' in request.json:
        return jsonify({"error": "item not found"})
    new_item = {
        "id": items[-1]["id"] + 1 if items else 1,
        "name": request.json['name'],
        "description":request.json["description"]
        }
    items.append(new_item)
    return jsonify(new_item)

# put: update task
@app.route('/items/<int:item_id>', methods = ['PUT'])
def update_item(item_id):
    item = next((item for item in items if item["id"] == item_id),None)
    if item is None:
        return jsonify({"error": "item not found"})
    item['name'] = request.json.get('name',item['name'])
    item['description'] = request.json.get('description',item['description'])
    return jsonify(item)

# delete: delete task
@app.route('/items/<int:item_id>', methods = ['DELETE'])
def delete_item(item_id):
    global items
    items = [item for item in items if item["id"]!= item_id]
    return jsonify({"result": "item deleted"})

if __name__ == "__main__":
    app.run(debug=True)