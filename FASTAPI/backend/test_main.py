from fastapi.testclient import TestClient
from TODOLIST.main import app

client = TestClient(app)

'''Basic Test just for the If EMAIL and PASSWORD match...
just basic practice ..not if the username or password doesnot match
'''
def test_root():
  response = client.get("/")
  assert response.status_code == 200
  assert response.json() == {
      "message": "Welcome to the Todo API! Go to /docs for Swagger UI."
  }


def test_signup_and_login():
  # 1signup check...
  signup_response = client.post(
      "/auth/signup", json={"email": "simpletest@gmail.com", "password": "mypassword"}
  )
  assert signup_response.status_code == 200

  # Login check....
  login_response = client.post(
      "/auth/login",
      data={
          "grant_type": "password",
          "username": "areebalatif406@gmail.com",
          "password": "Areeba",
      },
  )
  assert login_response.status_code == 200
  assert login_response.json()["message"] == "Login successful"