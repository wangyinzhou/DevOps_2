from app import create_app


def test_routes_status_code():
    app = create_app()
    client = app.test_client()
    for route in ["/login", "/dashboard", "/network", "/upgrade", "/firmware", "/jobs"]:
        assert client.get(route).status_code == 200
