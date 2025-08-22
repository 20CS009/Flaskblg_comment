import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app

app = create_app()

with app.app_context():
    print("=== ALL REGISTERED ROUTES ===")
    for rule in app.url_map.iter_rules():
        methods = ','.join(sorted(rule.methods))
        print(f"{rule.endpoint:20} {methods:15} {rule.rule}")
    
    print("\n=== CHECKING FOR SIGNUP ROUTE ===")
    signup_routes = [rule for rule in app.url_map.iter_rules() if 'signup' in rule.rule]
    if signup_routes:
        for route in signup_routes:
            print(f"Found: {route.rule}")
    else:
        print("No signup route found!")
