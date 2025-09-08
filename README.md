# Taskboard (Django)

A simple tasks + notes board built with Django.

## Requirements
- Python 3.12+
- Django and dependencies (mentioned in`requirements.txt`)

Added tests (tests.py) for verification
used PEP 257 One Liner Docstring Format

## Docker Build Instructions (make sure you have docker installed):
- To Build the image:
    docker build -t taskboard:latest . 
- To run the build:
    docker run --rm -p 8000:8000 --name taskboard taskboard:latest
## How to Run Tests:
    python manage.py test
