from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_list_get_update_delete_book():
    response = client.post("/books/", json={"title": "Test Book", "author": "Author"})
    assert response.status_code == 200
    data = response.json()
    book_id = data["id"]
    
    response = client.get("/books/")
    assert response.status_code == 200
    assert len(response.json()) >= 1

    response = client.get(f"/books/{book_id}")
    assert response.status_code == 200

    response = client.put(f"/books/{book_id}", json={"title": "Updated", "author": "Author"})
    assert response.status_code == 200
    assert response.json()["title"] == "Updated"

    response = client.delete(f"/books/{book_id}")
    assert response.status_code == 200
    assert response.json()["detail"] == "Book deleted"
