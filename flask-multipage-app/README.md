# Flask Multipage App

A comprehensive Flask web application featuring multiple pages with real-time communication capabilities.

## Overview

This project demonstrates a full-featured Flask web application with authentication flows, real-time chat functionality, direct messaging, and various informational pages. The application uses Flask-SocketIO to enable WebSocket-based real-time communication between users.

## Tech Stack

- **Backend**: Python 3, Flask, Flask-SocketIO
- **Frontend**: HTML5, Jinja2 Templates
- **Real-time Communication**: WebSocket (Flask-SocketIO)
- **Session Management**: Flask Sessions

## Features

- **Home Page**: Landing page with navigation
- **Authentication**: Login and registration pages
- **Chat System**: Create or join chat rooms with unique codes
  - Real-time messaging using WebSocket
  - Dynamic room creation with random 4-character codes
  - Room member tracking and management
- **Direct Messaging**: Private messaging interface
- **References Page**: Documentation and resource links
- **Contact Page**: Contact information and form
- **About Page**: Project information
- **Session Management**: Secure session handling for user data

## Project Structure

```
flask-multipage-app/
├── main.py              # Application entry point and route definitions
├── static/              # Static assets (CSS, JS, images)
└── templates/           # HTML templates
    ├── base.html        # Base template with navigation
    ├── home.html        # Home page
    ├── login.html       # Login page
    ├── register.html    # Registration page
    ├── chatHome.html    # Chat room selection
    ├── room.html        # Chat room interface
    ├── direct.html      # Direct messaging
    ├── references.html  # References page
    ├── contact.html     # Contact page
    ├── about.html       # About page
    └── source.html      # Source information
```

## How to Run

1. **Install Dependencies**
   ```bash
   pip install flask flask-socketio python-socketio
   ```

2. **Run the Application**
   ```bash
   python main.py
   ```

3. **Access the Application**
   - Open your browser and navigate to `http://localhost:5000`

4. **Chat Features**
   - Enter your name and create a new chat room, or join an existing one using a room code
   - Messages are broadcast in real-time to all users in the room
   - Rooms are automatically cleaned up when all members disconnect

## Key Implementation Details

- **Room Management**: Rooms are stored in a dictionary with member count and message history
- **WebSocket Events**:
  - `connect`: User joins a room and receives welcome message
  - `message`: User sends a message to the room
  - `disconnect`: User leaves the room and cleanup occurs
- **Session Security**: Secret key should be updated for production environments

## Notes

- The secret key in `main.py` should be changed to a secure, random string for production use
- Debug mode is enabled for development; disable for production deployments
