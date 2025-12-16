
# Employee Performance Dashboard

A comprehensive data science dashboard for monitoring employee performance and predicting recruitment risk. Built with FastHTML and powered by a custom Python package for SQL database queries.

## Overview

This dashboard allows managers to:
- Monitor individual employee or team performance metrics
- View cumulative positive and negative performance events over time
- See machine learning predictions for employee recruitment risk
- Access manager notes and historical performance data

## Features

- **Python Package (`employee_events`)**: A reusable API for querying the employee events database
- **FastHTML Dashboard**: Interactive web interface with visualizations
- **ML Integration**: Logistic regression model for recruitment risk prediction
- **OOP Architecture**: Clean, extensible codebase using inheritance and mixins
- **CI/CD**: Automated testing with GitHub Actions

### Repository Structure
```
├── README.md
├── assets
│   ├── model.pkl
│   └── report.css
├── env
├── python-package
│   ├── employee_events
│   │   ├── __init__.py
│   │   ├── employee.py
│   │   ├── employee_events.db
│   │   ├── query_base.py
│   │   ├── sql_execution.py
│   │   └── team.py
│   ├── requirements.txt
│   ├── setup.py
├── report
│   ├── base_components
│   │   ├── __init__.py
│   │   ├── base_component.py
│   │   ├── data_table.py
│   │   ├── dropdown.py
│   │   ├── matplotlib_viz.py
│   │   └── radio.py
│   ├── combined_components
│   │   ├── __init__.py
│   │   ├── combined_component.py
│   │   └── form_group.py
│   ├── dashboard.py
│   └── utils.py
├── requirements.txt
├── start
├── tests
    └── test_employee_events.py
```

### employee_events.db

```mermaid
erDiagram

  employee {
    INTEGER employee_id PK
    TEXT first_name
    TEXT last_name
    INTEGER team_id
    
  }

  employee_events {
    TEXT event_date
    INTEGER employee_id FK
    INTEGER team_id FK
    INTEGER positive_events
    INTEGER negative_events
  }

  notes {
    INTEGER employee_id PK
    INTEGER team_id PK
    TEXT note
    TEXT note_date PK
  }

  team {
    INTEGER team_id PK
    TEXT team_name
    TEXT shift
    TEXT manager_name
  }

  team ||--o{ employee_events : "team_id"
  employee ||--o{ employee_events : "employee_id"
  notes }o--o{ employee_events : ""
```

## Installation

### Prerequisites

- Python 3.10 or higher
- pip package manager

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd dsnd-dashboard-project-main
```

### Step 2: Install Dependencies

Install all required Python packages:

```bash
pip install -r requirements.txt
```

This will install:
- scikit-learn (ML model)
- python-fasthtml (Web framework)
- matplotlib (Visualizations)
- pandas (Data manipulation)
- pytest (Testing)
- The `employee_events` package (automatically installed from `./python-package`)

### Step 3: Verify Installation

Run the test suite to ensure everything is set up correctly:

```bash
pytest tests/ -v
```

You should see all tests pass:
```
tests/test_employee_events.py::test_db_exists PASSED
tests/test_employee_events.py::test_employee_table_exists PASSED
tests/test_employee_events.py::test_team_table_exists PASSED
tests/test_employee_events.py::test_employee_events_table_exists PASSED
```

## Usage

### Running the Dashboard

Navigate to the `report` directory and start the FastHTML server:

```bash
cd report
python dashboard.py
```

The dashboard will start on `http://localhost:5001` (or another port if specified).

### Accessing Different Views

- **Home**: `http://localhost:5001/` - Shows employee with ID 1
- **Specific Employee**: `http://localhost:5001/employee/5` - Shows employee with ID 5
- **Team View**: `http://localhost:5001/team/2` - Shows team with ID 2

### Using the Python Package

You can also use the `employee_events` package programmatically:

```python
from employee_events import Employee, Team

# Query employee data
employee = Employee()
names = employee.names()  # Get all employees
print(names[:3])  # [('Alex Martinez', 1), ('Brittany Williams', 2), ...]

# Get employee performance events
events = employee.event_counts(employee_id=1)
print(events.head())

# Get manager notes
notes = employee.notes(employee_id=1)
print(notes)

# Get ML model data
model_data = employee.model_data(employee_id=1)
print(model_data)

# Query team data
team = Team()
team_names = team.names()  # Get all teams
print(team_names[:3])  # [('Bravo Team', 2), ('Alpha Team', 1), ...]

# Get team performance
team_events = team.event_counts(team_id=2)
print(team_events.head())
```

## Dashboard Components

The dashboard consists of several interactive components:

1. **Header**: Displays the current view type (employee/team)
2. **Filter Controls**: 
   - Radio buttons to switch between Employee and Team views
   - Dropdown to select specific employee or team
3. **Line Chart**: Cumulative performance events over time
4. **Bar Chart**: ML prediction for recruitment risk (0-1 scale)
5. **Notes Table**: Historical manager notes and observations

## Development

### Running Tests

```bash
# Run all tests
pytest tests/

# Run with verbose output
pytest tests/ -v

# Run specific test
pytest tests/test_employee_events.py::test_db_exists
```

### Code Structure

- **`python-package/employee_events/`**: SQL query API
  - `sql_execution.py`: Database connection mixin
  - `query_base.py`: Base class with shared queries
  - `employee.py`: Employee-specific queries
  - `team.py`: Team-specific queries

- **`report/`**: FastHTML dashboard
  - `dashboard.py`: Main application and component definitions
  - `utils.py`: Helper functions (model loading)
  - `base_components/`: Reusable UI components
  - `combined_components/`: Composite UI components

- **`tests/`**: Pytest test suite
- **`assets/`**: ML model and CSS styles

### Continuous Integration

This project uses GitHub Actions for automated testing. Every push to the main branch triggers:
1. Python environment setup
2. Dependency installation
3. Package installation
4. Test execution

See `.github/workflows/test.yml` for configuration.

## Database Schema

The `employee_events.db` SQLite database contains four tables:

- **employee**: Employee information (ID, name, team)
- **team**: Team information (ID, name, shift, manager)
- **employee_events**: Performance events (date, employee, positive/negative counts)
- **notes**: Manager notes (employee/team, note text, date)

See the ER diagram above for relationships.

## Project Architecture

```mermaid
graph LR
    A[SQLite Database] --> B[employee_events Package]
    B --> C[Employee Class]
    B --> D[Team Class]
    C --> E[FastHTML Dashboard]
    D --> E
    F[ML Model] --> E
    E --> G[Web Browser]
```

## Troubleshooting

### Module Not Found Errors

If you encounter import errors:
```bash
cd python-package
pip install -e .
```

### Port Already in Use

If port 5001 is busy, FastHTML will automatically use the next available port. Check the console output for the actual port number.

### Database Locked

If you get database locked errors, ensure no other process is accessing `employee_events.db`.

## Contributing

1. Create a feature branch
2. Make your changes
3. Run tests: `pytest tests/ -v`
4. Submit a pull request

## License

See `LICENSE.txt` for details.
