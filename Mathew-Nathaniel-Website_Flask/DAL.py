import sqlite3
import os
from typing import List, Dict, Optional

class DataAccessLayer:
    def __init__(self, db_path: str = "projects.db"):
        """Initialize the Data Access Layer with database path."""
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize the database and create tables if they don't exist."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS projects (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT NOT NULL,
                    image_filename TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            conn.commit()
    
    def get_connection(self):
        """Get a database connection."""
        return sqlite3.connect(self.db_path)
    
    def get_all_projects(self) -> List[Dict]:
        """Retrieve all projects from the database."""
        with self.get_connection() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM projects ORDER BY created_at DESC')
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
    
    def get_project_by_id(self, project_id: int) -> Optional[Dict]:
        """Retrieve a specific project by ID."""
        with self.get_connection() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM projects WHERE id = ?', (project_id,))
            row = cursor.fetchone()
            return dict(row) if row else None
    
    def add_project(self, title: str, description: str, image_filename: str) -> int:
        """Add a new project to the database."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO projects (title, description, image_filename)
                VALUES (?, ?, ?)
            ''', (title, description, image_filename))
            conn.commit()
            return cursor.lastrowid
    
    def update_project(self, project_id: int, title: str, description: str, image_filename: str) -> bool:
        """Update an existing project."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE projects 
                SET title = ?, description = ?, image_filename = ?, updated_at = CURRENT_TIMESTAMP
                WHERE id = ?
            ''', (title, description, image_filename, project_id))
            conn.commit()
            return cursor.rowcount > 0
    
    def delete_project(self, project_id: int) -> bool:
        """Delete a project from the database."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM projects WHERE id = ?', (project_id,))
            conn.commit()
            return cursor.rowcount > 0
    
    def project_exists(self, project_id: int) -> bool:
        """Check if a project exists by ID."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT 1 FROM projects WHERE id = ?', (project_id,))
            return cursor.fetchone() is not None
