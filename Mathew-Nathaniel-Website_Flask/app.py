from flask import Flask, render_template, request, redirect, url_for, flash
from DAL import DataAccessLayer

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this to a random secret key

# Initialize the Data Access Layer
dal = DataAccessLayer()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/resume')
def resume():
    return render_template('resume.html')

@app.route('/projects')
def projects():
    # Get all projects from the database
    projects = dal.get_all_projects()
    return render_template('projects.html', projects=projects)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        # Get form data
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        
        # For now, just redirect to thank you page
        return redirect(url_for('thank_you'))
    
    return render_template('contact.html')

@app.route('/add_project', methods=['POST'])
def add_project():
    """Handle adding a new project to the database."""
    try:
        # Get form data
        title = request.form.get('title')
        description = request.form.get('description')
        image_filename = request.form.get('image_filename')
        
        # Validate required fields
        if not title or not description or not image_filename:
            flash('All fields are required!', 'error')
            return redirect(url_for('contact'))
        
        # Add project to database
        project_id = dal.add_project(title, description, image_filename)
        
        if project_id:
            flash(f'Project "{title}" added successfully!', 'success')
        else:
            flash('Failed to add project. Please try again.', 'error')
            
    except Exception as e:
        flash(f'An error occurred: {str(e)}', 'error')
    
    return redirect(url_for('contact'))

@app.route('/thankyou')
def thank_you():
    return render_template('thankyou.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
