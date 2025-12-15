# Recipe API

A REST API for managing cooking recipes, built with Flask and SQLite as part of my Python learning journey (Day 52 - Consolidation Phase).

## 🎯 Project Goal
Build a Flask API **from memory** to solidify my understanding of:
- Flask routing and REST principles
- SQLite database operations
- JSON responses and HTTP status codes
- pytest testing with Flask

## ✨ Features
- Add new recipes with name, ingredients, and instructions
- View all recipes in the database
- View a specific recipe by ID
- Delete recipes by ID
- Full error handling (404 for not found, validation for inputs)
- Comprehensive test coverage (8 tests)

## 🛠️ Tech Stack
- **Python 3.x**
- **Flask** - Web framework
- **SQLite3** - Database
- **pytest** - Testing framework

## 📁 Project Structure
```
recipe-api/
├── app.py              # Flask routes and endpoints
├── database.py         # Database operations and connection
├── test_app.py         # pytest test suite (8 tests)
├── recipes.db          # SQLite database (auto-created)
├── requirements.txt    # Python dependencies
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## 🚀 Installation & Setup

1. **Clone the repository**
```bash
git clone https://github.com/jandaghi14/recipe-api.git
cd recipe-api
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the application**
```bash
python app.py
```

Server will start at: `http://127.0.0.1:5000`

## 📡 API Endpoints

### 1. Welcome Message
```
GET /get/
Response: {"message": "Welcome to Recipe API"}
Status: 200
```

### 2. Get All Recipes
```
GET /get/recipes
Response: Array of recipe objects
Status: 200
```

Example response:
```json
[
  {
    "id": 1,
    "name": "Chocolate Cake",
    "ingredients": "flour, sugar, cocoa",
    "instructions": "Mix and bake at 350F"
  }
]
```

### 3. Get Single Recipe
```
GET /get/recipes/<id>
Response: Recipe object or error
Status: 200 (found) or 404 (not found)
```

### 4. Add Recipe
```
POST /post/
Body: {
  "name": "Recipe Name",
  "ingredients": "ingredient list",
  "instructions": "cooking steps"
}
Response: Success message
Status: 201
```

### 5. Delete Recipe
```
DELETE /recipes/<id>
Response: Success message or error
Status: 200 (deleted) or 404 (not found)
```

## 🧪 Running Tests

Run all tests:
```bash
pytest test_app.py -v
```

Run specific test:
```bash
pytest test_app.py::test_welcome -v
```

### Test Coverage (8 tests)
✅ Welcome endpoint  
✅ Add recipe  
✅ Get all recipes  
✅ Get single recipe (valid ID)  
✅ Get single recipe (invalid ID - 404)  
✅ Delete recipe  
✅ Missing fields validation  
✅ Wrong input type validation  

## 🗄️ Database Schema

**Table:** `recipes`

| Column | Type | Constraints |
|--------|------|-------------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT |
| name | TEXT | NOT NULL |
| ingredients | TEXT | NOT NULL |
| instructions | TEXT | NOT NULL |

## 📚 What I Learned

### Successfully implemented from memory:
- Flask routing with multiple HTTP methods
- SQLite CRUD operations with parameterized queries
- JSON request/response handling
- HTTP status codes (200, 201, 404)
- pytest fixtures for test isolation
- Error handling and validation

### Challenges overcome:
- Windows file locking during test cleanup
- pytest.raises() with Flask context
- Test database isolation
- Consistent error response formatting

## 🔄 Future Improvements
- Add update (PUT) endpoint
- Implement search/filter functionality
- Add categories or tags for recipes
- Input validation with more detailed error messages
- Add pagination for large recipe lists

## 📝 Notes
This project was built as part of a 10-day Python consolidation challenge. The goal was to build from memory without tutorials, focusing on transforming knowledge into practical skills.

**Day:** 52/60  
**Time Spent:** ~4 hours  
**Tests:** 8/6 required ✅  
**Built from memory:** ~70% ✅  

## 👤 Author
Built by [Your Name] as part of my Python learning journey.

## 📄 License
This is a learning project - feel free to use it for educational purposes!