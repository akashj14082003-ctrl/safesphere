# SafeSphere
## Pandemic Response Toolkit (Django Web Application)

SafeSphere is a pandemic response toolkit designed to help individuals and communities during health crises by providing healthcare resources, mental health support, and community collaboration on a single platform.

This project was developed as a hackathon submission using Django and follows clean, scalable web application practices.

---

## Problem Statement

During pandemics, people face:
- Lack of reliable information
- Difficulty accessing healthcare resources
- Increased mental health stress
- Poor community coordination

There is a need for a centralized, easy-to-use platform that addresses these challenges.

---

## Solution Overview

SafeSphere acts as a one-stop solution that enables users to:
- Access verified healthcare and emergency resources
- Get mental health guidance and helpline support
- Collaborate with the community by requesting or offering help
- Use a secure, user-authenticated system

The application is designed with simplicity, accessibility, and real-world usability in mind.

---

## Features

### Home Dashboard
- Clean and intuitive landing page
- Quick navigation to all modules

### Community Help Board
- Users can post requests or offer help
- Location-based help visibility
- Authentication-protected posting

### Healthcare Resources
- Hospitals
- Emergency helplines
- Telemedicine contacts
- Vaccination centers

### Mental Health Support
- Stress management tips
- Mindfulness guidance
- Mental health helpline numbers

### User Authentication
- Register
- Login
- Logout
- Secure access control

### UI & UX
- Common header and footer across all pages
- Active navbar highlighting
- Mobile-responsive design using Bootstrap

---

## Tech Stack

- Backend: Python, Django
- Frontend: HTML, CSS, Bootstrap
- Database: SQLite
- Authentication: Django Authentication
- Version Control: Git, GitHub

---

## Project Structure

```text
safesphere/
├── community/
├── healthcare/
├── infohub/
├── users/
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── community/
│   ├── healthcare/
│   ├── infohub/
│   └── users/
├── safesphere/
│   ├── settings.py
│   └── urls.py
├── manage.py
├── .gitignore
└── README.md
```
## How to Run the Project Locally

### 1. Clone the Repository
```bash
git clone https://github.com/akashj14082003-ctrl/safesphere.git
cd safesphere/safesphere
```
### 2.Create Virtual Environment
```bash
python -m venv venv
```
### 3.Activate Virtual Environment (Windows – Git Bash)
```bash
source venv/Scripts/activate
```
### 4.Install Dependencies
```bash
pip install django
```
### 5.Apply Migrations
```bash
python manage.py migrate
```
### 6.Create Admin User (Optional)
```bash
python manage.py createsuperuser
```
#### 7.Run the Development Server
```bash
python manage.py runserver
```
#### 8.Open in Browser
```bash
http://127.0.0.1:8000/
```

---

## Application Routes

| Feature | URL |
|-------|-----|
| Home | / |
| Community Help | /community/ |
| Create Post | /community/create/ |
| Healthcare | /healthcare/ |
| Mental Health | /info/mental-health/ |
| Admin Panel | /admin/ |

---

## Demo Video

(Add your Google Drive or YouTube unlisted demo video link here)

---

## Figma Prototype

Implemented directly using Django templates and Bootstrap.

---

## Future Enhancements

- Real-time health data integration
- Location-based search and filtering
- Multilingual support
- Mobile application
- Notification system
- AI-based symptom checker

---

## Author

Akash J  
B.Tech Computer Science Graduate  
Aspiring Python Full-Stack Developer

---

## Final Note

SafeSphere is a scalable MVP built with real-world impact in mind.  
The project focuses on clarity, usability, and meaningful problem solving rather than unnecessary complexity.
