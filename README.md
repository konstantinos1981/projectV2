# Django API Project

A Django REST Framework API with user authentication and Google OAuth integration.

## 🚀 Features

- **Django REST Framework** - Full API functionality
- **User Authentication** - Built with Django Allauth
- **Google OAuth** - Social authentication integration
- **CORS Support** - Cross-origin resource sharing enabled
- **SQLite Database** - Default development database
- **Environment Configuration** - Secure settings management

## 📋 Prerequisites

- Python 3.8+
- pip (Python package manager)
- Git

## 🛠️ Installation

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd project_v2
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**

   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**

   ```bash
   pip install django djangorestframework django-allauth django-cors-headers python-dotenv
   ```

5. **Environment setup**

   - Copy `.env.example` to `.env` (if available)
   - Or create a `.env` file with the following variables:

   ```env
   SECRET_KEY=your-secret-key-here
   DEBUG=True
   ```

6. **Database setup**

   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

7. **Create a superuser** (optional)
   ```bash
   python manage.py createsuperuser
   ```

## 🏃‍♂️ Running the Application

1. **Start the development server**

   ```bash
   python manage.py runserver
   ```

2. **Access the application**
   - API: http://127.0.0.1:8000/
   - Admin Panel: http://127.0.0.1:8000/admin/

## 📚 API Endpoints

The API is built with Django REST Framework. Common endpoints include:

- `GET /admin/` - Django Admin interface
- Authentication endpoints provided by Django Allauth
- Custom API endpoints (to be documented as they're implemented)

## 🔧 Configuration

### CORS Settings

The application is configured to accept requests from:

- `http://localhost:8000`
- `http://127.0.0.1:8000`
- `http://localhost:5173` (Frontend development server)
- `http://127.0.0.1:5173`

### Google OAuth Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable the Google+ API
4. Create OAuth 2.0 credentials
5. Add your credentials to Django Admin under Social Applications

## 📁 Project Structure

```
project_v2/
├── api/                    # Main Django project
│   ├── __init__.py
│   ├── asgi.py            # ASGI configuration
│   ├── settings.py        # Django settings
│   ├── urls.py            # URL routing
│   └── wsgi.py            # WSGI configuration
├── users/                 # Users app
│   ├── __init__.py
│   ├── admin.py           # Admin configuration
│   ├── apps.py            # App configuration
│   ├── models.py          # Data models
│   ├── tests.py           # Unit tests
│   ├── views.py           # API views
│   └── migrations/        # Database migrations
├── db.sqlite3             # SQLite database
├── manage.py              # Django management script
└── .env                   # Environment variables
```

## 🧪 Testing

Run the test suite:

```bash
python manage.py test
```

## 📦 Dependencies

- **Django** - Web framework
- **Django REST Framework** - API framework
- **django-allauth** - Authentication system
- **django-cors-headers** - CORS handling
- **python-dotenv** - Environment variable management

## 🔒 Security Notes

- Keep your `SECRET_KEY` secure and never commit it to version control
- Set `DEBUG=False` in production
- Configure proper `ALLOWED_HOSTS` for production deployment
- Review and update CORS settings for production use

## 🚀 Deployment

For production deployment:

1. Set environment variables:

   ```env
   DEBUG=False
   SECRET_KEY=your-production-secret-key
   ALLOWED_HOSTS=your-domain.com
   ```

2. Configure a production database (PostgreSQL recommended)
3. Set up static file serving
4. Configure HTTPS
5. Set up proper logging

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Create a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📞 Support

For support and questions, please open an issue on GitHub.

---

**Note**: This project is currently in development. More features and documentation will be added as the project evolves.
