# Expense Tracker

## Overview
The Expense Tracker project is a web application built using Flask that allows users to track their expenses efficiently. It provides a user-friendly interface to add, view, and manage expenses.

## Features
- User authentication using JWT
- Expense tracking with categorization
- Data visualization of expenses
- Integration with MongoDB for data storage

## Project Structure
```
expense_tracker
├── app
│   ├── __init__.py
│   ├── models
│   │   └── __init__.py
│   ├── routes
│   │   └── __init__.py
│   └── services
│       └── __init__.py
├── .env
├── config.py
├── run.py
├── requirements.txt
└── README.md
```

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   cd expense_tracker
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows:
     ```
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```
     source venv/bin/activate
     ```

4. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

5. Set up environment variables in the `.env` file.

## Usage
To run the application, execute the following command:
```
python run.py
```
The application will start on `http://127.0.0.1:5000`.

## Contributing
Contributions are welcome! Please open an issue or submit a pull request for any improvements or features.

## License
This project is licensed under the MIT License.