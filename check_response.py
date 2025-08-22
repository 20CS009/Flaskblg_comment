from app import create_app

app = create_app()

with app.app_context():
    with app.test_client() as client:
        print("=== Testing Homepage Response ===")
        response = client.get('/')
        print("Response status:", response.status_code)
        print("Response data length:", len(response.get_data(as_text=True)))
        print("\nFirst 500 characters of response:")
        print("=" * 50)
        print(response.get_data(as_text=True)[:500])
        print("=" * 50)