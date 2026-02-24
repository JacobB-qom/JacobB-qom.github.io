# Wavelength Secure Messenger

A full-stack secure messaging application built for real-time communication with encryption support and user authentication. This senior capstone project demonstrates comprehensive web application architecture with database design, real-time networking, and security best practices.

## Features

- **User Authentication**: Secure registration and login with password hashing
- **Real-time Messaging**: WebSocket-based instant messaging via Flask-SocketIO
- **Direct Messaging**: One-on-one encrypted conversations between users
- **Multi-room Chat**: Create and join chat rooms with unique identifiers
- **User Profiles**: Persistent user data with profile customization
- **Encryption Support**: Base64-encoded symmetric key exchange for message security
- **Database Persistence**: User accounts, messages, and conversations stored with SQLAlchemy ORM

## Tech Stack

- **Backend**: Flask, Flask-SocketIO, Flask-Login
- **Database**: SQLite with SQLAlchemy ORM
- **Security**: Werkzeug password hashing, encryption support
- **Real-time Communication**: WebSockets
- **Frontend**: HTML5, Jinja2 templating

## Getting Started

### Prerequisites

- Python 3.7+
- pip

### Installation

```bash
cd Wavelength-v2
pip install -r requirements.txt
```

### Running the Application

```bash
cd Wavelength-v2
python main.py
```

The application will be available at `http://localhost:5000`

## Project Structure

```
Wavelength-v2/
├── main.py              # Flask application and WebSocket handlers
├── templates/           # HTML templates
├── static/             # CSS, JavaScript, and assets
└── users.db            # SQLite database
```

## Key Components

- **Database Models**: User, Message, Mailbox, and DirectRoom models for managing users and conversations
- **Authentication**: Flask-Login integration with password hashing
- **Real-time Events**: SocketIO event handlers for messaging, room management, and user presence

## Team

- Lead Developer: Jacob Brenner