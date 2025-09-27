"""
Script to set up the database and seed with sample data
"""
from app.database import create_tables
from app.seed_data import seed_database

def setup_database():
    """Set up database and seed with sample data"""
    print("Setting up database...")
    create_tables()
    print("Database tables created successfully!")
    
    print("Seeding database with sample data...")
    seed_database()
    print("Database setup completed!")

if __name__ == "__main__":
    setup_database()
