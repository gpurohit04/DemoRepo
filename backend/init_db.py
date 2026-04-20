#!/usr/bin/env python3
"""
Database initialization script.
Creates all tables and optionally seeds sample data.
"""

import os
import sys
from app.database import init_db, SessionLocal
from app.models.user import User
from app.models.job_description import JobDescription
from app.services.auth import get_password_hash


def create_sample_data():
    """Create sample data for testing."""
    db = SessionLocal()

    try:
        # Check if sample user already exists
        existing_user = db.query(User).filter(User.email == "recruiter@example.com").first()

        if not existing_user:
            print("Creating sample user...")
            sample_user = User(
                email="recruiter@example.com",
                hashed_password=get_password_hash("password123"),
                full_name="Sample Recruiter"
            )
            db.add(sample_user)
            db.commit()
            db.refresh(sample_user)

            print("Creating sample job description...")
            sample_job = JobDescription(
                user_id=sample_user.id,
                title="Senior Software Engineer",
                description="""We are seeking a Senior Software Engineer to join our team.

The ideal candidate will have strong experience in Python and React, with a proven track record of building scalable web applications.

Responsibilities:
- Design and develop robust backend services using Python
- Build responsive frontend interfaces with React
- Collaborate with cross-functional teams
- Mentor junior developers
- Participate in code reviews and architectural decisions

This is a full-time position with competitive compensation and benefits.""",
                required_skills="Python, React, REST APIs, SQL, Git",
                preferred_skills="FastAPI, TypeScript, Docker, AWS, CI/CD",
                experience_level="Senior (5+ years)",
                location="Remote"
            )
            db.add(sample_job)
            db.commit()

            print("\n✓ Sample data created successfully!")
            print(f"  Email: recruiter@example.com")
            print(f"  Password: password123")
            print(f"  Job: {sample_job.title}")
        else:
            print("Sample data already exists.")

    except Exception as e:
        print(f"Error creating sample data: {str(e)}")
        db.rollback()
    finally:
        db.close()


def main():
    """Initialize the database."""
    print("Initializing database...")

    try:
        init_db()
        print("✓ Database tables created successfully!")

        if "--with-sample-data" in sys.argv:
            create_sample_data()
        else:
            print("\nTo create sample data, run:")
            print("  python init_db.py --with-sample-data")

    except Exception as e:
        print(f"✗ Error initializing database: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
