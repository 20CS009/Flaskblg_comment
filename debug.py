from app import create_app, db
from app.models import User, Post, Comment

app = create_app()

with app.app_context():
    print("Checking database...")
    
    # New way to get table names in SQLAlchemy
    inspector = db.inspect(db.engine)
    table_names = inspector.get_table_names()
    print("Tables:", table_names)
    
    # Test if we can render a simple template
    with app.test_client() as client:
        response = client.get('/')
        print("Homepage status:", response.status_code)
        
        response = client.get('/test')
        print("Test route status:", response.status_code)
        if response.status_code == 200:
            print("Test route response:", response.get_data(as_text=True))
        else:
            print("Test route failed with status:", response.status_code)

print("Debug completed")