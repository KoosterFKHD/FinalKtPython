from app.main import app


def test_health_route_exists():
    route = next(route for route in app.routes if getattr(route, "path", None) == "/health")
    assert route.path == "/health"
