# Michael Jackson Tribute Website

A beautiful, responsive website dedicated to Michael Jackson - The King of Pop.

## Features

- 🎤 Responsive design for all devices
- 📊 Complete biography and career information
- 🎵 Album showcase with descriptions
- 🏆 Awards and achievements section
- 📅 Career timeline
- 🎬 Smooth navigation and animations
- 💜 Modern purple gradient theme

## Local Development

### Prerequisites
- Python 3.7 or higher
- pip

### Installation

1. Clone the repository:
```bash
git clone https://github.com/gunmayrattan/gunmaywebsitecode.git
cd gunmaywebsitecode
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python michael_jackson.py
```

4. Open your browser and go to:
```
http://localhost:5001
```

## Deployment

### Deploy to Heroku

1. Install Heroku CLI:
```bash
https://devcenter.heroku.com/articles/heroku-cli
```

2. Login to Heroku:
```bash
heroku login
```

3. Create a Heroku app:
```bash
heroku create your-app-name
```

4. Add gunicorn to requirements.txt:
```bash
pip install gunicorn
pip freeze > requirements.txt
```

5. Deploy:
```bash
git push heroku Main
```

6. Open your live site:
```bash
heroku open
```

### Deploy to PythonAnywhere

1. Go to https://www.pythonanywhere.com
2. Sign up for a free account
3. Upload your code
4. Create a new web app using Flask
5. Point to michael_jackson.py

### Deploy to Replit

1. Go to https://replit.com
2. Create a new Replit project from your GitHub repository
3. Install dependencies: `pip install flask`
4. Run: `python michael_jackson.py`
5. Your site will be live with a shareable URL

## Technologies Used

- Python
- Flask
- HTML5
- CSS3
- JavaScript

## Project Structure

```
├── michael_jackson.py     # Main Flask application
├── requirements.txt       # Python dependencies
├── Procfile              # Heroku deployment config
├── README.md             # This file
```

## Website Sections

- **About**: Biography and early life
- **Albums**: Notable albums from 1979-2001
- **Achievements**: Awards and records
- **Timeline**: Career milestones
- **Legacy**: Cultural impact and influence

## License

This is a tribute project created for educational purposes.

## Author

Created with ❤️ for Michael Jackson fans

---

**Made with Flask** 🎭 | **Hosted by Your Platform of Choice**
