# API Testing Project - Game Leaderboard API

[![API Test Suite](https://github.com/YOUR_USERNAME/api-testing-project/actions/workflows/api-tests.yml/badge.svg)](https://github.com/YOUR_USERNAME/api-testing-project/actions/workflows/api-tests.yml)

## 📋 Overview

Automated API testing suite demonstrating industry-standard testing practices for RESTful APIs. Built with Python, pytest, and requests library, featuring comprehensive test coverage across GET, POST, PUT, PATCH, and DELETE operations with CI/CD integration.

## 🎯 Project Purpose

This project showcases professional QA automation skills applied to API testing, including:

- Full CRUD operation validation
- Negative testing and edge case coverage
- Data-driven testing with parametrization
- Performance validation
- Automated CI/CD pipeline execution

## 🛠️ Tech Stack

- **Python 3.11+** - Programming language
- **pytest** - Testing framework
- **requests** - HTTP library for API calls
- **pytest-html** - HTML test reporting
- **GitHub Actions** - CI/CD automation

## 📂 Project Structure

api-testing-project/
├── tests/
│   ├── test_users.py       # User API endpoint tests
│   ├── test_posts.py       # Posts API endpoint tests
│   └── conftest.py         # Shared pytest fixtures
├── utils/
│   └── api_client.py       # API client wrapper
├── .github/
│   └── workflows/
│       └── api-tests.yml   # CI/CD pipeline
├── requirements.txt        # Python dependencies
└── pytest.ini             # Pytest configuration

## 🧪 Test Coverage

### User API Tests (6 tests)

- ✅ Get user by valid ID
- ✅ Get user with invalid ID (404 validation)
- ✅ Get user with string ID (input validation)
- ✅ Get all users (collection endpoint)
- ✅ Response time validation (performance)
- ✅ Email format validation (data integrity)

### Posts API Tests (12 tests)

- ✅ Create post with valid data (POST)
- ✅ Create post with empty title (negative test)
- ✅ Create post with missing required fields (validation)
- ✅ Update post (PUT)
- ✅ Partial update post (PATCH)
- ✅ Delete post (DELETE)
- ✅ Delete non-existent post (error handling)
- ✅ Get posts by user ID (query parameters)
- ✅ Get posts by invalid user IDs - **4 parametrized tests** (0, -1, 99999, "invalid")

**Total: 18 automated tests**

## 🚀 Running Tests Locally

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. Clone the repository:

```bash
git clone https://github.com/ioanadaria/api-testing-project.git
cd api-testing-project
```

1. Create virtual environment:

```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
```

1. Install dependencies:

```bash
pip install -r requirements.txt
```

### Run Tests

```bash
# Run all tests
pytest -v

# Run specific test file
pytest tests/test_users.py -v

# Generate HTML report
pytest --html=reports/test_report.html --self-contained-html
```

## 🔄 CI/CD Pipeline

GitHub Actions automatically runs the test suite on:

- Every push to `main` branch
- Every pull request
- Manual trigger via GitHub UI

Pipeline steps:

1. Set up Python environment
2. Install dependencies
3. Execute all tests
4. Generate HTML report
5. Upload test artifacts (retained for 30 days)

## 📊 Key Testing Concepts Demonstrated

- **Arrange-Act-Assert (AAA) Pattern** - Industry-standard test structure
- **Negative Testing** - Invalid inputs, boundary conditions, error scenarios
- **Data-Driven Testing** - Parametrized tests for scalability
- **Performance Validation** - Response time assertions
- **Data Integrity Checks** - Email format, required fields, data types
- **HTTP Method Coverage** - GET, POST, PUT, PATCH, DELETE
- **Query Parameter Testing** - Filtering and search functionality
- **Error Handling Validation** - 404, 400 status code verification

## 🎓 Real-World Application

This project simulates testing a game leaderboard or social platform API where:

- **Users** represent player profiles
- **Posts** represent game achievements, forum posts, or player updates
- **Data validation** ensures player stats integrity
- **Performance tests** validate acceptable API response times for live services

## 📝 Test API

Tests run against [JSONPlaceholder](https://jsonplaceholder.typicode.com/) - a free fake REST API for testing and prototyping.

## 👤 Author

### Ioana Petrescu

- GitHub: [@ioanadaria](https://github.com/ioanadaria)
- LinkedIn: [linkedin.com/in/ioanapetrescu1](https://linkedin.com/in/ioanapetrescu1)
- Email: <ioana.petrescu.p@gmail.com>

## 📄 License

This project is open source and available for educational purposes.
