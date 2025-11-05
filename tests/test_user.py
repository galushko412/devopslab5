from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

# Существующие пользователи
users = [
    {
        'id': 1,
        'name': 'Ivan Ivanov',
        'email': 'i.i.ivanov@mail.com',
    },
    {
        'id': 2,
        'name': 'Petr Petrov',
        'email': 'p.p.petrov@mail.com',
    }
]

def test_get_existed_user():
    '''Получение существующего пользователя'''
    response = client.get("/api/v1/user", params={'email': users[0]['email']})
    assert response.status_code == 200
    assert response.json() == users[0]

def test_get_unexisted_user():
    '''Получение несуществующего пользователя'''
    response = client.get("/api/v1/user", params={'email': 'unexisted@mail.com'})
    # Ожидаем 404 Not Found
    assert response.status_code == 404 
    assert response.json()['detail'] == "User not found"

def test_create_user_with_valid_email():
    '''Создание пользователя с уникальной почтой'''
    new_user = {
        "name": "Sidor Sidorov",
        "email": "s.s.sidorov@mail.com"
    }
    response = client.post("/api/v1/user", json=new_user)
    # Ожидаем 201 Created и ID нового пользователя
    assert response.status_code == 201
    assert response.json() == 3

def test_create_user_with_invalid_email():
    '''Создание пользователя с почтой, которую использует другой пользователь'''
    invalid_user = {
        "name": "Duplicate User",
        "email": users[0]['email']  # Используем email Ивана Иванова
    }
    response = client.post("/api/v1/user", json=invalid_user)
    # Ожидаем 409 Conflict
    assert response.status_code == 409
    assert response.json()['detail'] == "User with this email already exists"

def test_delete_user():
    '''Удаление пользователя'''
    email_to_delete = users[1]['email'] # Удаляем Петра Петрова
    # Отправляем запрос на удаление
    response = client.delete("/api/v1/user", params={'email': email_to_delete})
    # Ожидаем 204 No Content
    assert response.status_code == 204
    
