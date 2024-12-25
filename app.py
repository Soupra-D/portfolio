import os
import markdown
import frontmatter
from flask import Flask, render_template, abort, session, request, redirect, url_for

from config import Config

app = Flask(__name__)
app.config.from_object(Config)
# app.secret_key = 'your-secret-key'  # Make sure to set this securely in production

SUPPORTED_LANGUAGES = ['en', 'fr']
DEFAULT_LANGUAGE = 'en'
TRANSLATIONS = {
        'en': {
            'nav_home': 'Home',
            'nav_experiences': 'Experiences',
            'nav_formations': 'Formations',
            'nav_projects': 'Projects',
            'hero_title': 'Hello, I am [Your Name]',
            'hero_subtitle': 'Full Stack Developer',
            'view_projects': 'View Projects',
            'about_me': 'About Me',
            'development': 'Development',
            'dev_description': 'Full stack development with modern technologies',
            'design': 'Design',
            'design_description': 'Clean and intuitive user interfaces',
            'innovation': 'Innovation',
            'innovation_description': 'Creative solutions to complex problems',
            'years_experience': 'Years Experience',
            'projects_completed': 'Projects Completed',
            'happy_clients': 'Happy Clients'
        },
        'fr': {
            'nav_home': 'Accueil',
            'nav_experiences': 'Expériences',
            'nav_formations': 'Formations',
            'nav_projects': 'Projets',
            'hero_title': 'Bonjour, Je suis [Votre Nom]',
            'hero_subtitle': 'Développeur Full Stack',
            'view_projects': 'Voir les Projets',
            'about_me': 'Mes Experiences',
            'development': 'Développement',
            'dev_description': 'Développement full stack avec technologies modernes',
            'design': 'Design',
            'design_description': 'Interfaces utilisateur propres et intuitives',
            'innovation': 'Innovation',
            'innovation_description': 'Solutions créatives aux problèmes complexes',
            'years_experience': 'Années d\'Expérience',
            'projects_completed': 'Projets Réalisés',
            'happy_clients': 'Clients Satisfaits'
        }
    }

@app.context_processor
def inject_translations():
    return dict(TRANSLATIONS=TRANSLATIONS)

def get_current_language():
    """Get the current language from session or default to English."""
    return session.get('language', DEFAULT_LANGUAGE)


def load_markdown_files(directory, language=None):
    """
    Load markdown files from a given directory with language support.

    Args:
        directory (str): Base path to the content directory
        language (str): Language code (en/fr)

    Returns:
        list: List of parsed markdown files with metadata
    """
    items = []
    if language is None:
        language = get_current_language()

    # Debug print
    print(f"Loading files from directory: {directory}")
    print(f"Current language: {language}")

    # Construct the full path including language
    # Make sure we're using the correct path structure
    base_content_dir = os.path.join('content', language)
    content_type = os.path.basename(directory)  # This will get 'experiences', 'formations', or 'projects'
    full_directory = os.path.join(base_content_dir, content_type)

    print(f"Full directory path: {full_directory}")

    if not os.path.exists(full_directory):
        print(f"Directory does not exist: {full_directory}")
        return items

    for filename in os.listdir(full_directory):
        if filename.endswith('.md'):
            filepath = os.path.join(full_directory, filename)
            with open(filepath, 'r', encoding='utf-8') as f:
                post = frontmatter.load(f)

                preview_html = markdown.markdown(post.content[:300] + '...')
                full_html = markdown.markdown(post.content)

                item = {
                    'id': os.path.splitext(filename)[0],
                    'title': post.get('title', 'Untitled'),
                    'date': post.get('date', ''),
                    'preview': preview_html,
                    'content': full_html,
                    'metadata': dict(post),
                    'language': language
                }
                items.append(item)

    return sorted(items, key=lambda x: x.get('date', ''), reverse=True)


@app.route('/switch-language/<language>')
def switch_language(language):
    """Switch the current language."""
    if language in SUPPORTED_LANGUAGES:
        session['language'] = language
    return redirect(request.referrer or url_for('home'))


@app.route('/')
def home():
    """Render the home page with a brief resume."""

    return render_template('home.html',
                           site_name=app.config['SITE_NAME'],
                           current_language=get_current_language(),
                           TRANSLATIONS=TRANSLATIONS)


@app.route('/experiences')
def experiences():
    """Load and display experiences."""
    current_lang = get_current_language()
    match current_lang:
        case 'en':
            title = 'Professional Experiences'
        case 'fr':
            title = 'Experiences Professionel'
        case _:
            title = 'Professional Experiences'

    experiences_dir = os.path.join(app.config['BASE_DIR'], current_lang,
                                   app.config['CONTENT_DIRS']['experiences'])
    experiences = load_markdown_files(experiences_dir)
    return render_template('list_page.html',
                           items=experiences,
                           title=title,
                           current_language=current_lang)


@app.route('/formations')
def formations():
    """Load and display formations and certifications."""
    formations = load_markdown_files(app.config['CONTENT_DIRS']['formations'])

    current_lang = get_current_language()
    match current_lang:
        case 'en':
            title = 'Formations & Certifications'
        case 'fr':
            title = 'Formations & Certifications'
        case _:
            title = 'Formations & Certifications'

    return render_template('list_page.html',
                           items=formations,
                           title=title,
                           current_language=current_lang)

@app.route('/projects')
def projects():
    """Load and display projects."""
    projects = load_markdown_files(app.config['CONTENT_DIRS']['projects'])

    current_lang = get_current_language()
    match current_lang:
        case 'en':
            title = 'Formations & Certifications'
        case 'fr':
            title = 'Formations & Certifications'
        case _:
            title = 'Formations & Certifications'

    return render_template('list_page.html',
                           items=projects,
                           title=title,
                           current_language=current_lang)


@app.route('/experiences/<id>')
def experience_detail(id):
    """Show detailed view of a specific experience."""
    experiences = load_markdown_files(app.config['CONTENT_DIRS']['experiences'])
    item = next((item for item in experiences if item['id'] == id), None)

    if not item:
        abort(404)

    return render_template('item_detail.html',
                           item=item,
                           section='experiences',
                           current_language=current_lang)


@app.route('/formations/<id>')
def formation_detail(id):
    """Show detailed view of a specific formation."""
    formations = load_markdown_files(app.config['CONTENT_DIRS']['formations'])
    item = next((item for item in formations if item['id'] == id), None)

    if not item:
        abort(404)

    return render_template('item_detail.html',
                           item=item,
                           section='formations',
                           current_language=get_current_language())


@app.route('/projects/<id>')
def project_detail(id):
    """Show detailed view of a specific project."""
    projects = load_markdown_files(app.config['CONTENT_DIRS']['projects'])
    item = next((item for item in projects if item['id'] == id), None)

    if not item:
        abort(404)

    return render_template('item_detail.html',
                           item=item,
                           section='projects',
                           current_language=get_current_language())


if __name__ == '__main__':
    app.run(debug=True)