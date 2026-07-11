from .utils import *
from ..Routers.users import get_db, get_current_user
from fastapi import status
from ..models import Users

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user

def test_return_user(test_user):
    response = client.get("/user")
    assert response.status_code == status.HTTP_200_OK
    assert response.json()['username'] == 'Newname'

def test_change_password_sucess(test_user):
    response = client.put("/user/password", json={"password": "testpassword",
                                                  "new_password": "Shivam"})
    assert response.status_code == status.HTTP_204_NO_CONTENT

def test_change_password_invalid(test_user):
    response = client.put("/user/password", json={"password": "wrongpass",
                                                  "new_password": "Shivam"})
    assert response.status_code == status.HTTP_401_UNAUTHORIZED
    assert response.json() == {'detail': 'Error on password change'}