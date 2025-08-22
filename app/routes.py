from flask import Blueprint, request, render_template, session, flash, redirect, url_for
from app import db
from app.models import Post, Comment
from datetime import datetime
from functools import wraps

main_bp = Blueprint('main', __name__)

# Login required decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login first', 'error')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

# Homepage - Show recent posts
@main_bp.route('/')
def index():
    posts = Post.query.order_by(Post.created_at.desc()).limit(5).all()
    return render_template('index.html', posts=posts)

# All posts page
@main_bp.route('/posts')
def posts():
    posts = Post.query.order_by(Post.created_at.desc()).all()
    return render_template('posts.html', posts=posts)

# Create new post (GET: show form, POST: process form)
@main_bp.route('/posts/create', methods=['GET', 'POST'])
@login_required
def create_post():
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')
        
        if not title or not content:
            flash('Title and content are required', 'error')
            return render_template('create_post.html')
        
        post = Post(
            title=title,
            content=content,
            user_id=session['user_id'],  # Use user_id instead of author_id
            created_at=datetime.utcnow()
        )
        
        try:
            db.session.add(post)
            db.session.commit()
            flash('Post created successfully!', 'success')
            return redirect(url_for('main.posts'))
        except Exception as e:
            db.session.rollback()
            flash('Error creating post', 'error')
            return render_template('create_post.html')
    
    return render_template('create_post.html')

# Individual post detail with comments
@main_bp.route('/posts/<int:post_id>')
def post_detail(post_id):
    post = Post.query.get_or_404(post_id)
    comments = Comment.query.filter_by(post_id=post_id).order_by(Comment.created_at.asc()).all()
    return render_template('post_detail.html', post=post, comments=comments)

# Edit existing post
@main_bp.route('/posts/<int:post_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_post(post_id):
    post = Post.query.get_or_404(post_id)
    
    # Check if user owns the post
    if post.user_id != session['user_id']:
        flash('You are not authorized to edit this post', 'error')
        return redirect(url_for('main.posts'))
    
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')
        
        if not title or not content:
            flash('Title and content are required', 'error')
            return render_template('edit_post.html', post=post)
        
        post.title = title
        post.content = content
        post.updated_at = datetime.utcnow()
        
        try:
            db.session.commit()
            flash('Post updated successfully!', 'success')
            return redirect(url_for('main.post_detail', post_id=post.id))
        except Exception as e:
            db.session.rollback()
            flash('Error updating post', 'error')
            return render_template('edit_post.html', post=post)
    
    return render_template('edit_post.html', post=post)

# Delete post
@main_bp.route('/posts/<int:post_id>/delete', methods=['POST'])
@login_required
def delete_post(post_id):
    post = Post.query.get_or_404(post_id)
    
    # Check if user owns the post
    if post.user_id != session['user_id']:
        flash('You are not authorized to delete this post', 'error')
        return redirect(url_for('main.posts'))
    
    try:
        # Delete associated comments first
        Comment.query.filter_by(post_id=post_id).delete()
        # Then delete the post
        db.session.delete(post)
        db.session.commit()
        flash('Post deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Error deleting post', 'error')
    
    return redirect(url_for('main.posts'))

# Add comment to post
@main_bp.route('/posts/<int:post_id>/comment', methods=['POST'])
@login_required
def add_comment(post_id):
    content = request.form.get('content')
    
    if not content or not content.strip():
        flash('Comment content is required', 'error')
        return redirect(url_for('main.post_detail', post_id=post_id))
    
    comment = Comment(
        content=content.strip(), 
        user_id=session['user_id'], 
        post_id=post_id,
        created_at=datetime.utcnow()
    )
    
    try:
        db.session.add(comment)
        db.session.commit()
        flash('Comment added successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Error adding comment', 'error')
    
    return redirect(url_for('main.post_detail', post_id=post_id))
