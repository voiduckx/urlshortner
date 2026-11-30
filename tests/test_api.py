import helpers

def test_root_renders_form(client):
  response = client.get("/")
  assert response.status_code == 200
  assert "text/html" in response.headers["content-type"]

