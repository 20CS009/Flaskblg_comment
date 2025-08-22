from app import create_app

app = create_app()

with app.app_context():
    print("=== Registered Endpoints ===")
    for rule in app.url_map.iter_rules():
        print(f"{rule.endpoint}: {rule.rule}")
    
    print("\n=== Checking Auth Endpoints ===")
    auth_endpoints = [rule for rule in app.url_map.iter_rules() if rule.endpoint.startswith('auth.')]
    for endpoint in auth_endpoints:
        print(f"{endpoint.endpoint}: {endpoint.rule}")