import database as db
from flask import Flask, request, jsonify
app = Flask(__name__)
db.create_table()
#GET---------------------------------------
@app.route('/get/', methods=['GET'],strict_slashes = False)
def welcome():
    return jsonify({"message": "Welcome to Recipe API"}) , 200
@app.route('/get/recipes',methods=['GET'],strict_slashes = False)
def all_recipes():
    response = db.all_recipes()
    return jsonify(response) , 200
@app.route('/get/recipes/<int:recipe_id>',methods=['GET'],strict_slashes = False)
def get_single_recipe(recipe_id):
    response = db.get_single_id(recipe_id)
    if 'error' in response:
        return jsonify(response) , 404
    return jsonify(response) , 200

#POST--------------------------------------
@app.route('/post/' , methods = ['POST'])
def add_recipe():
    data = request.get_json()
    
    if not (isinstance(data['name'] , str) and isinstance(data['ingredients'] , str) and isinstance(data['instructions'] , str)):
        raise ValueError
    try:
        response = db.add_a_recipe(data['name'] , data['ingredients'] , data['instructions'])
    except KeyError as e:
        return jsonify(e) , 400
    
    return jsonify(response) , 201

@app.route('/recipes/<int:recipe_id>' , methods = ['DELETE'])
def delete_recipe(recipe_id):
    
    response = db.delete_a_recipe(recipe_id)
    if 'error' in response:
        return jsonify(f"error no id {recipe_id} was found in database to delete") , 404
    return jsonify(response) , 200
if __name__ == '__main__':
    app.run(debug=True)
    
    
    