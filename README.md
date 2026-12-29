🚀 PathPilot – AI Career Path Recommender

Your Personalized AI-Powered Career Guidance Platform

PathPilot is an AI-powered career recommendation web application designed to help students, interns, and beginners discover suitable technology career paths based on their skills, interests, education, and experience.

It provides personalized job role recommendations, structured learning paths, and progress tracking to help users achieve their career goals.

✨ Features

- User Profile Management: Add and manage personal information, education, skills, interests, and experience level.
- AI-Powered Career Recommendations: Get suitable technology job role recommendations based on your profile.
- Role Matching: Compare your skills with different technology career roles.
- Personalized Learning Paths: Get structured learning steps to develop the skills required for your selected career.
- Progress Tracking: Track completed learning steps and monitor your progress.
- Dashboard: View career matches, total learning steps, completed steps, and overall progress.
- Notifications: Receive updates about missing skills and areas that need improvement.
- Learning Path Management: Add, edit, view, and manage learning steps.
- Settings: Manage application preferences.

🛠️ Tech Stack

- Programming Language: Python 3.12
- Backend: Flask
- AI Integration: Google Gemini API
- Frontend: HTML, CSS, JavaScript
- Database: SQLite (if configured in the project)
- Machine Learning: Recommendation logic and model components
- Version Control: Git and GitHub

📁 Project Structure

ai-career-path-recommender/
│
├── data/
├── instance/
├── model/
├── static/
├── steps/
├── templates/
│
├── app.py
├── config.py
├── database.py
├── gemini_service.py
├── recommender.py
├── train_model.py
├── validators.py
│
├── requirements.txt
├── .env.example
├── .gitignore
├── Procfile
└── README.md

⚙️ Installation & Setup

1. Clone the Repository

git clone https://github.com/wardabkhan4456-ux/ai-career-path-recommender

2. Navigate to Project Directory

cd ai-career-path-recommender

3. Create Virtual Environment

python -m venv venv

4. Activate Virtual Environment

For Windows:

venv\Scripts\activate

5. Install Dependencies

pip install -r requirements.txt

6. Configure Environment Variables

Create a ".env" file using ".env.example" as a reference.

Add your Google Gemini API key and other required configuration values according to the example file.

Important: Never upload your actual ".env" file or API keys to GitHub.

7. Run the Application

python app.py

Open your browser and visit:

http://127.0.0.1:5000

🔑 API Configuration

PathPilot integrates Google Gemini API for AI-powered career guidance.

To configure the API:

1. Visit "Google AI Studio" (https://aistudio.google.com/).
2. Obtain your Gemini API key.
3. Add the required API configuration to your ".env" file.
4. Keep your API key private.

🎯 How It Works

1. Create or update your career profile.
2. Enter your education, skills, interests, and experience level.
3. Get recommended technology career roles.
4. Explore your matching career opportunities.
5. Create a personalized learning path.
6. Complete learning steps and track your progress.
7. Improve your skills based on identified skill gaps.

🚀 Deployment

The application can be deployed using a Python-compatible hosting platform such as Render.

Deployment requires:

- GitHub repository connection.
- Python environment configuration.
- Installation of project dependencies.
- Secure environment variable configuration.
- Appropriate Flask/Gunicorn start command.

🔒 Security

- API credentials should be stored in environment variables.
- ".env" should not be committed to GitHub.
- Sensitive configuration files should remain private.

👩‍💻 Author

Warda Bashir Khan

Software Engineering Student | Python Developer | AI/ML Enthusiast

📌 Project Information

Project Name: AI Career Path Recommender (PathPilot)

Project Type: Artificial Intelligence / Career Guidance Web Application

Purpose: To help students and interns identify suitable technology careers and follow personalized learning paths.

