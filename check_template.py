import os

def check_templates():
    template_dir = os.path.join('app', 'templates')
    print(f"Checking templates in: {template_dir}")
    
    templates = ['base.html', 'index.html', 'login.html', 'signup.html', 'posts.html']
    
    for template in templates:
        template_path = os.path.join(template_dir, template)
        if os.path.exists(template_path):
            with open(template_path, 'r', encoding='utf-8') as f:
                content = f.read()
            print(f"✓ {template}: {len(content)} characters")
            if len(content.strip()) == 0:
                print(f"  WARNING: {template} is empty!")
        else:
            print(f"✗ {template}: MISSING")

if __name__ == '__main__':
    check_templates()