# Nathaniel Mathew - Flask Website with Database Integration

This Flask website now includes a Data Access Layer (DAL) and database integration for project management.

## Features Implemented

### 1. Data Access Layer (DAL.py)
- SQLite database integration
- Methods for CRUD operations on projects:
  - `get_all_projects()` - Retrieve all projects
  - `get_project_by_id(id)` - Get specific project
  - `add_project(title, description, image_filename)` - Add new project
  - `update_project(id, title, description, image_filename)` - Update project
  - `delete_project(id)` - Delete project
  - `project_exists(id)` - Check if project exists

### 2. Database (projects.db)
- SQLite database with `projects` table
- Columns: `id`, `title`, `description`, `image_filename`, `created_at`, `updated_at`
- Pre-populated with 3 sample projects

### 3. Projects Page
- Displays projects from database in HTML table format
- Shows project image, title, description, and creation date
- Responsive design with mobile support
- Fallback placeholder image for missing project images

### 4. Contact/Form Page
- Original contact form preserved
- New "Add New Project" form added
- Form validation for required fields
- Success/error flash messages
- Redirects back to contact page after submission

### 5. Flask Application Updates
- Integrated DAL into app.py
- New `/add_project` route for handling project submissions
- Flash message support for user feedback
- Database-driven projects page

## How to Use

1. **View Projects**: Visit `/projects` to see all projects from the database
2. **Add Projects**: Visit `/contact` and scroll down to the "Add New Project" form
3. **Image Management**: Place project images in `static/images/` folder and reference them by filename in the form

## File Structure
```
├── app.py                 # Main Flask application
├── DAL.py                 # Data Access Layer
├── projects.db            # SQLite database
├── static/
│   ├── css/styles.css     # Updated with alert styles
│   └── images/
│       ├── headshot.jpg   # Existing image
│       └── placeholder.jpg # Fallback image
└── templates/
    ├── base.html          # Base template with flash messages
    ├── projects.html      # Database-driven projects page
    └── contact.html       # Contact + Add Project form
```

## Database Schema
```sql
CREATE TABLE projects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    image_filename TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Running the Application
```bash
python app.py
```
The application will run on `http://localhost:5001`

## Docker (Run locally)

These instructions show how to build and run the site inside a local Docker container.

Build the image (run from the project root where the Dockerfile is):

```bash
docker build -t mathew-website:local .
```

Run the image, mapping port 5001 from the container to your host:

```bash
docker run --rm -p 5001:5001 mathew-website:local
```

Open your browser to `http://localhost:5001`.

Alternative with docker-compose (recommended for development):

```bash
docker-compose up --build
```

Stop the compose-run with Ctrl+C (or `docker-compose down` in another shell).

Notes:
- The `Dockerfile` uses `python:3.11-slim` and installs some system packages required by Pillow.
- The Flask app in `app.py` already listens on `0.0.0.0:5001`, so no extra changes are needed to expose the port.

