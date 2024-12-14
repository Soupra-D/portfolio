# Project Structure
portfolio_website/
│
├── app.py                 # Main Flask application
├── config.py              # Configuration file
│
├── static/
│   ├── css/
│   │   └── styles.css     # Custom CSS styles
│   └── js/
│       └── main.js        # JavaScript for interactive elements
│
├── templates/
│   ├── base.html          # Base template with common layout
│   ├── home.html          # Home page template
│   ├── list_page.html     # Template for experiences, formations, projects
│   └── item_detail.html   # Template for expanded item view
│
├── content/
│   ├── experiences/       # Markdown files for experiences
│   │   ├── job1.md
│   │   └── job2.md
│   ├── formations/        # Markdown files for formations
│   │   ├── degree1.md
│   │   └── certification1.md
│   └── projects/          # Markdown files for projects
│       ├── project1.md
│       └── project2.md
│
└── requirements.txt       # Python dependencies
