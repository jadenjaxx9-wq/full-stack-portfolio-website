# Jaden Full Stack Website

A complete full-stack portfolio website with contact form, visitor tracking, and admin dashboard.

## 📁 Project Structure

```
├── index.html              # Frontend - Portfolio page
├── admin.html              # Frontend - Admin dashboard
├── style.css               # Styling - Main stylesheet
├── script.js               # Frontend Logic - Contact form, visitor count
├── server.py               # Backend - Flask API server
├── database.py             # Database - SQLite operations
├── requirements.txt        # Python dependencies
├── .env                    # Configuration file
├── run.bat                 # Windows startup script
├── portfolio.db            # SQLite database (auto-created)
└── images/                 # Directory for images
    └── profile.jpg         # Profile image (add your image here)
```

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Installation & Running on Windows

**Option 1: Using the batch script (Easiest)**
1. Double-click `run.bat` in the project folder
2. The script will:
   - Create a virtual environment
   - Install dependencies
   - Start the Flask server
3. Open http://localhost:5000 in your browser

**Option 2: Manual Setup**
```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate virtual environment
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the server
python server.py
```

## 📝 Features

### Frontend
- **Portfolio Page** (index.html)
  - Professional hero section
  - About section with skills
  - Projects showcase
  - Contact form with validation
  - Visitor counter
  
- **Admin Dashboard** (admin.html)
  - Protected admin login
  - View all messages
  - View visitor statistics
  - Delete messages
  - Real-time stats updates

### Backend (Flask API)
- **Endpoints:**
  - `GET /api/visitor` - Get visitor count
  - `POST /api/contact` - Submit contact form
  - `POST /api/admin/login` - Admin login
  - `GET /api/admin/stats` - Get admin statistics
  - `GET /api/admin/messages` - Get all messages
  - `DELETE /api/admin/messages/<id>` - Delete message

### Database (SQLite)
- **Tables:**
  - `messages` - Contact form submissions
  - `visitors` - Visitor tracking records
  - `daily_stats` - Daily statistics

## ⚙️ Configuration

Edit `.env` file to customize:
```env
# Flask Configuration
FLASK_ENV=development
DEBUG=True
PORT=5000

# Admin Configuration
ADMIN_PASSWORD=admin123        # Change this!
SECRET_KEY=your-secret-key     # Change this!
```

## 🛠️ Customization

### Update Profile Image
1. Add your profile image to the `images/` folder
2. Name it `profile.jpg` or update the image path in `index.html`

### Customize Admin Password
1. Edit `.env` file
2. Change `ADMIN_PASSWORD=admin123` to your desired password

### Modify Styling
- Edit `style.css` for global styles
- CSS variables are defined at the top of the file for easy customization

### Update Content
- Edit `index.html` to change portfolio content
- Edit `script.js` to modify frontend logic

## 📱 Browser Compatibility
- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers (responsive design)

## 🔒 Security Notes

**Important for Production:**
1. Change `ADMIN_PASSWORD` in `.env`
2. Change `SECRET_KEY` in `.env`
3. Set `DEBUG=False` in `.env`
4. Implement proper authentication (JWT tokens recommended)
5. Use environment variables for sensitive data
6. Add rate limiting to API endpoints
7. Validate and sanitize all user input
8. Use HTTPS for production

## 🐛 Troubleshooting

**Port 5000 already in use:**
- Change PORT in `.env` to another port (e.g., 5001)

**Module not found errors:**
- Make sure virtual environment is activated
- Run `pip install -r requirements.txt` again

**Database errors:**
- Delete `portfolio.db` to reset the database
- It will be recreated automatically on next run

**Permission denied on run.bat (Windows):**
- Right-click run.bat → Properties → Unblock
- Or run PowerShell as administrator

## 📧 Contact Form

The contact form:
- Validates email format
- Requires minimum 10 characters in message
- Sends data to backend API
- Data is stored in SQLite database
- Admin can view and delete messages

## 👥 Visitor Tracking

- Automatically tracks visits
- Stores daily visitor statistics
- Displays total visitors and today's count
- Data is persistent in database

## 📊 Admin Dashboard

**Access:** http://localhost:5000/admin
**Default Password:** admin123

Features:
- View visitor statistics
- View all contact messages
- Delete messages
- Real-time data updates
- Navigation between dashboard pages

## 📦 Dependencies

- **Flask** - Web framework
- **Flask-CORS** - Cross-origin resource sharing
- **python-dotenv** - Environment variable management
- **Werkzeug** - WSGI utilities

## 📄 License

Free to use and modify for personal or commercial projects.

## 🤝 Support

For issues or questions, check the code comments and documentation in each file.

---

**Version:** 1.0.0
**Last Updated:** 2026

Happy coding! 🎉
