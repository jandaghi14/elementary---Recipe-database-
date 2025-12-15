import pytest
import os
os.environ["TEST_DB"] = "test_tasks.db"

from app import app
import database as db

@pytest.fixture
def client():
    app.config['TESTING'] = True
    if os.path.exists("test_tasks.db"):
        os.remove("test_tasks.db")
    db.create_table()
    with app.test_client() as client:
        yield client
    
    db.close_all_connections()
    if os.path.exists("test_tasks.db"):
        os.remove("test_tasks.db")
    import time
    time.sleep(0.1)


def test_welcome(client):
    response = client.get('/get/')
    assert response.status_code == 200
    assert 'message' in response.json

def test_all_recipes(client):
    client.post('/post/' , json={'name' :'test1' ,"ingredients":'test2' , "instructions":'test3'})
    client.post('/post/' , json={'name' :'test2' ,"ingredients":'test2' , "instructions":'test3'})
    client.post('/post/' , json={'name' :'test3' ,"ingredients":'test2' , "instructions":'test3'})
    response = client.get('/get/recipes')
    assert response.status_code == 200
    assert len(response.json) == 3 

def test_get_single_recipe(client):
    client.post('/post/' , json={'name' :'test1' ,"ingredients":'test2' , "instructions":'test3'})
    client.post('/post/' , json={'name' :'FORTEST' ,"ingredients":'test2' , "instructions":'test3'})
    client.post('/post/' , json={'name' :'test3' ,"ingredients":'test2' , "instructions":'test3'})
    response = client.get('/get/recipes/2')
    assert response.status_code == 200
    assert response.json['id'] == 2
    assert response.json['name'] == 'FORTEST'

def test_invalide_get_single_recipe(client):
    client.post('/post/' , json={'name' :'test1' ,"ingredients":'test2' , "instructions":'test3'})
    client.post('/post/' , json={'name' :'FORTEST' ,"ingredients":'test2' , "instructions":'test3'})
    client.post('/post/' , json={'name' :'test3' ,"ingredients":'test2' , "instructions":'test3'})
    response = client.get('/get/recipes/1000')
    assert response.status_code == 404
    assert 'error' in response.json 

def test_delete(client):
    client.post('/post/' , json={'name' :'test1' ,"ingredients":'test2' , "instructions":'test3'})
    client.post('/post/' , json={'name' :'FORTEST' ,"ingredients":'test2' , "instructions":'test3'})
    client.post('/post/' , json={'name' :'test3' ,"ingredients":'test2' , "instructions":'test3'})
    response = client.delete('/recipes/2')
    assert 'message' in response.json
    assert response.status_code == 200

def test_invalide_add_recipe(client):
    with pytest.raises(KeyError):
        response =client.post('/post/' , json={'name' :'test1' , "instructions":'test3'})
        assert response.status_code == 404
        
def test_wrong_input_value(client):
    with pytest.raises(ValueError):    
        client.post('/post/' , json={'name' :True ,"ingredients":'test2' , "instructions":'test3'})

def test_add_a_recipe(client):
    response = client.post('/post/' , json={'name' :'test1' ,"ingredients":'test2' , "instructions":'test3'})
    assert 'message' in response.json
    assert response.status_code == 201