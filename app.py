import os
import markdown
import frontmatter
from flask import Flask, render_template, abort

from config import Config

app = Flask(__name__)
app.config.from_object(Config)

def load_markdown_files(directory):
    """
    Load markdown files from a given directory.
    
    Args:
        directory (str): Path to the directory containing markdown files
    
    Returns:
        list: List of parsed markdown files with metadata
    """
    items = []
    if not os.path.exists(directory):
        return items
    
    for filename in os.listdir(directory):
        if filename.endswith('.md'):
            filepath = os.path.join(directory, filename)
            with open(filepath, 'r', encoding='utf-8') as f:
                post = frontmatter.load(f)
                
                # Convert markdown to HTML for preview and full content
                preview_html = markdown.markdown(post.content[:300] + '...')
                full_html = markdown.markdown(post.content)
                
                item = {
                    'id': os.path.splitext(filename)[0],
                    'title': post.get('title', 'Untitled'),
                    'date': post.get('date', ''),
                    'preview': preview_html,
                    'content': full_html,
                    'metadata': dict(post)
                }
                items.append(item)
    
    # Sort items by date if possible
    return sorted(items, key=lambda x: x.get('date', ''), reverse=True)

@app.route('/')
def home():
    """Render the home page with a brief resume."""
    return render_template('home.html', site_name=app.config['SITE_NAME'])

@app.route('/experiences')
def experiences():
    """Load and display experiences."""
    experiences = load_markdown_files(app.config['CONTENT_DIRS']['experiences'])
    return render_template('list_page.html', 
                           items=experiences, 
                           title='Professional Experiences')

@app.route('/formations')
def formations():
    """Load and display formations and certifications."""
    formations = load_markdown_files(app.config['CONTENT_DIRS']['formations'])
    return render_template('list_page.html', 
                           items=formations, 
                           title='Formations & Certifications')

@app.route('/projects')
def projects():
    """Load and display projects."""
    projects = load_markdown_files(app.config['CONTENT_DIRS']['projects'])
    return render_template('list_page.html', 
                           items=projects, 
                           title='Projects')

@app.route('/experiences/<id>')
def experience_detail(id):
    """Show detailed view of a specific experience."""
    experiences = load_markdown_files(app.config['CONTENT_DIRS']['experiences'])
    item = next((item for item in experiences if item['id'] == id), None)
    
    if not item:
        abort(404)
    
    return render_template('item_detail.html', item=item, section='experiences')

@app.route('/formations/<id>')
def formation_detail(id):
    """Show detailed view of a specific formation."""
    formations = load_markdown_files(app.config['CONTENT_DIRS']['formations'])
    item = next((item for item in formations if item['id'] == id), None)
    
    if not item:
        abort(404)
    
    return render_template('item_detail.html', item=item, section='formations')

@app.route('/projects/<id>')
def project_detail(id):
    """Show detailed view of a specific project."""
    projects = load_markdown_files(app.config['CONTENT_DIRS']['projects'])
    item = next((item for item in projects if item['id'] == id), None)
    
    if not item:
        abort(404)
    
    return render_template('item_detail.html', item=item, section='projects')

if __name__ == '__main__':
    app.run(debug=True, host='192.168.1.79')