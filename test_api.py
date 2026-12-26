from playwright.sync_api import Page

def test_get_post(page: Page):
    response = page.request.get("https://jsonplaceholder.typicode.com/posts/1")
    assert response.status == 200
    assert response.json()["id"] == 1

def test_create_post(page: Page):
    response = page.request.post(
        "https://jsonplaceholder.typicode.com/posts",
        data={"title": "Ummar", "body": "API test", "userId": 1},
    )
    assert response.status == 201
    assert response.json()["title"] == "Ummar"
