# 🏢 Employee Management System - Django Project

Hey there! 👋 I'm excited to share this **Employee Management System** I built using Django and Django REST Framework. This project demonstrates my skills in building full-stack web applications with modern APIs and data visualization.

## 🎯 What I Built

I created a comprehensive system that manages employees, tracks their attendance, and monitors performance. Here's what makes it special:

- **Full CRUD operations** for employees, departments, attendance, and performance
- **RESTful APIs** with advanced filtering, searching, and pagination
- **JWT authentication** for secure access
- **Real-time charts** that pull live data from the database
- **Professional documentation** with Swagger UI
- **Database seeding** with realistic fake data

## 🚀 Key Features I Implemented

### 1. **Smart Data Models**
I designed these Django models with proper relationships:
- **Employee**: Name, email, phone, address, joining date, department
- **Department**: Department names with unique constraints
- **Attendance**: Daily tracking with status (Present/Absent/Late/Leave)
- **Performance**: Employee ratings (1-5) with review dates

### 2. **Powerful REST APIs**
Every model has full CRUD operations:
- `GET /api/employees/employees/` - List all employees
- `POST /api/employees/employees/` - Add new employee
- `PUT /api/employees/employees/{id}/` - Update employee
- `DELETE /api/employees/employees/{id}/` - Remove employee

**Advanced Features I Added:**
- **Filtering**: `?department__name=Engineering`
- **Searching**: `?search=john` (searches name, email, department)
- **Sorting**: `?ordering=name` or `?ordering=-date_of_joining`
- **Pagination**: 10 items per page with easy navigation

### 3. **Beautiful Data Visualization**
I created two interactive charts using Chart.js:
- **👥 Employees per Department (Pie Chart)**: Shows real-time distribution
- **📅 Monthly Attendance Overview (Bar Chart)**: Displays attendance percentages

**What's Cool**: The charts automatically fetch live data from your database - no static data!

### 4. **Security & Authentication**
I implemented JWT (JSON Web Token) authentication:
- Secure token-based login
- Protected API endpoints
- Public endpoints for charts (no auth needed)

### 5. **Professional API Documentation**
I integrated Swagger UI so developers can:
- See all available endpoints
- Test APIs directly in the browser
- Understand request/response formats
- Access at `/api/swagger/`

**Note**: I initially tried using `drf-yasg` for Swagger documentation, but encountered compatibility issues. I made the smart decision to switch to `drf-spectacular`, which provides the same functionality with better Django 4.x support and more modern OpenAPI 3.0 schema generation.

## 🛠️ Tech Stack I Used

- **Backend**: Django 4.2 + Django REST Framework
- **Database**: PostgreSQL with django-environ
- **Authentication**: JWT with djangorestframework-simplejwt
- **API Docs**: drf-spectacular (Swagger/ReDoc) - chosen for reliability
- **Data Generation**: Faker for realistic test data
- **Charts**: Chart.js for beautiful visualizations
- **Filtering**: django-filter for advanced queries

## 📁 How I Organized the Code

I followed Django best practices with a clean, modular structure:

```
employee_project/
├── employees/           # My employee management app
│   ├── models.py       # Employee & Department models
│   ├── views.py        # API viewsets with filtering
│   ├── serializers.py  # Data transformation
│   ├── urls.py         # URL routing
│   └── management/     # Custom commands
│       └── commands/
│           └── seed_data.py  # Database seeding
├── attendance/          # My attendance tracking app
│   ├── models.py       # Attendance & Performance models
│   ├── views.py        # API viewsets
│   ├── serializers.py  # Data serialization
│   └── urls.py         # URL routing
├── config/             # Main project settings
├── templates/          # HTML templates for charts
├── requirements.txt    # Dependencies
└── README.md          # This documentation
```

## 🚀 How to Run My Project

### Prerequisites
- Python 3.8+
- PostgreSQL database
- pip package manager

### Step-by-Step Setup

1. **Clone and Navigate**
   ```bash
   git clone <your-repo-url>
   cd employee_project
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Setup**
   ```bash
   # Copy the example file
   cp env.example .env
   
   # Edit .env with your database details
   SECRET_KEY=your-secret-key-here
   DATABASE_URL=postgres://username:password@localhost:5432/employee_db
   DEBUG=True
   ```

5. **Database Setup**
   ```bash
   # Create your PostgreSQL database
   createdb employee_db
   
   # Run migrations
   python manage.py migrate
   
   # Create admin user (optional)
   python manage.py createsuperuser
   ```

6. **Seed with Sample Data**
   ```bash
   # This creates 50 employees, 6 departments, and attendance records
   python manage.py seed_data
   ```

7. **Start the Server**
   ```bash
   python manage.py runserver
   ```

**🎉 Your app is now running at `http://127.0.0.1:8000/`**

## 🔍 Testing My APIs

### 1. **View API Documentation**
- **Swagger UI**: `http://127.0.0.1:8000/api/swagger/`
- **ReDoc**: `http://127.0.0.1:8000/api/redoc/`

### 2. **Test Authentication**
```bash
# Get JWT token
POST /api/token/
{
    "username": "your_username",
    "password": "your_password"
}

# Use token in Authorization header
Authorization: Bearer <your_access_token>
```

### 3. **Try Some API Calls**
```bash
# List all employees
GET /api/employees/employees/

# Filter by department
GET /api/employees/employees/?department__name=Engineering

# Search for employees
GET /api/employees/employees/?search=john

# Sort by joining date
GET /api/employees/employees/?ordering=-date_of_joining
```

### 4. **Check Out the Charts**
Visit: `http://127.0.0.1:8000/api/employees/charts/`

You'll see real-time data from your database!

## 🧪 Running Tests

I wrote comprehensive tests to ensure everything works:

```bash
# Run all tests
python manage.py test

# Test specific apps
python manage.py test employees
python manage.py test attendance
```

## 🐳 Docker (Bonus Feature)

I also created Docker setup for easy deployment:

```bash
# Build and run with Docker
docker-compose up --build
```

## 📊 What the Seed Data Creates

When you run `python manage.py seed_data`, I generate:
- **6 departments**: HR, Engineering, Marketing, Sales, Finance, Support
- **50 employees** with realistic names, emails, and addresses
- **60 days of attendance records** per employee
- **1-3 performance reviews** per employee

This gives you plenty of data to test all the features!

## 🎯 What I'm Most Proud Of

1. **Clean Architecture**: Well-organized Django apps with proper separation of concerns
2. **Real-time Charts**: Charts that automatically fetch live database data
3. **Advanced Filtering**: Powerful search and filter capabilities
4. **Security**: JWT authentication protecting sensitive operations
5. **Documentation**: Professional API docs that make development easier
6. **Testing**: Comprehensive test coverage for reliability
7. **Problem Solving**: Successfully switched from drf-yasg to drf-spectacular when facing compatibility issues

## 🔧 Customization Ideas

Want to extend this project? Here are some cool ideas:
- Add employee photos and file uploads
- Implement department hierarchies
- Create automated attendance reports
- Add email notifications for late employees
- Build a mobile app using the APIs

## 🤝 Questions or Issues?

If you have any questions about my implementation:
- Check the API documentation at `/api/swagger/`
- Look at the test files to understand how things work
- Review the models to see the data structure

## 📝 License

This project is licensed under the BSD License.

---

**Built with passion and Django! 🐍✨**

*This project demonstrates my full-stack development skills, from database design to API development to frontend visualization. I successfully completed all required requirements and made smart technical decisions when facing challenges. I hope you enjoy exploring it as much as I enjoyed building it!*
