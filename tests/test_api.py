import requests

#API publica de practica
URL_API = "https://jsonplaceholder.typicode.com"

#GET: trae un usuario
def test_obtener_usuario():
    respuesta = requests.get(f"{URL_API}/users/1", timeout=10)
    assert respuesta.status_code == 200
    assert respuesta.json()["id"] == 1
    assert "email" in respuesta.json()

#GET negativo: usuario que no existe
def test_usuario_inexistente():
    respuesta = requests.get(f"{URL_API}/users/9999", timeout=10)
    assert respuesta.status_code == 404

#POST: crea una publicacion
def test_crear_publicacion():
    datos = {"title": "Prueba Heidi", "body": "Automatizando API", "userId": 1}
    respuesta = requests.post(f"{URL_API}/posts", json=datos, timeout=10)
    assert respuesta.status_code == 201
    assert respuesta.json()["title"] == datos["title"]

#DELETE: borra una publicacion
def test_eliminar_publicacion():
    respuesta = requests.delete(f"{URL_API}/posts/1", timeout=10)
    assert respuesta.status_code == 200
    assert respuesta.json() == {}

#encadenamiento: con el resultado de una peticion hacemos otra
def test_autor_de_publicacion():
    publicacion = requests.get(f"{URL_API}/posts/1", timeout=10).json()
    respuesta = requests.get(f"{URL_API}/users/{publicacion['userId']}", timeout=10)
    assert respuesta.status_code == 200
    assert respuesta.json()["id"] == publicacion["userId"]