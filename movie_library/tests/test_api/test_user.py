# Тестирование API пользователей
# Проверка регистрации авторизации и доступа к зжащищенным маршрутам

def register_test_user(client):
    return client.post(
        "/auth/register",
        json={
            "email": "test@example.com",
            "password": "password123",
            "first_name": "Юля",
            "last_name": "Бокова"
            },
    )
    
def test_register_test_user(client):
    response = register_test_user(client)
    
    assert response.status_code in (200, 201)
    assert response.json()["email"] == "test@example.com"
    
def test_login_user(client):
    register_test_user(client)
    
    response = client.post(
        "/auth/login",
        data={
            "username": "test@example.com",
            "password": "password123",
        },
    )
    print(response.json())
    
    assert response.status_code == 200
    assert "access_token" in response.json()
    
def test_get_current_user_without_tocen(client):
    response = client.get("/user/me")
    
    assert response.status_code == 401
    
def  test_get_current_user_with_tocen(client):         
     register_test_user(client)
      
     login_response = client.post(
         "/auth/login",
         data={
             "username": "test@example.com",
             "password": "password123",
         },
        
     )    
     token = login_response.json()["access_token"]
    
     response = client.get(
         "/user/me",
         headers={"Authorization": f"Bearer {token}"}
     ) 
     
     assert response.status_code == 200
     assert response.json()["email"] == "test@example.com"