# Flask Real-time Chat

A lightweight real-time chat application using Flask and WebSockets. Users can create or join chat rooms with unique codes and communicate instantly with other participants.

## Features

- **Room Creation**: Generate unique 4-character room codes for isolated chat spaces
- **Real-time Messaging**: WebSocket-based instant message delivery via Flask-SocketIO
- **Room Joining**: Join existing rooms with a valid code
- **User Sessions**: Session-based user identity management
- **Message History**: Messages stored per room during session
- **Responsive UI**: Clean, user-friendly interface

## Tech Stack

- **Backend**: Flask, Flask-SocketIO
- **Real-time Communication**: WebSockets
- **Frontend**: HTML5, CSS, JavaScript
- **Session Management**: Flask sessions

## Getting Started

### Prerequisites

- Python 3.7+
- pip

### Installation

```bash
pip install flask flask-socketio
```

### Running the Application

```bash
python main.py
```

The application will be available at `http://localhost:5000`

## Project Structure

```
flask-realtime-chat/
├── main.py         # Flask application and SocketIO handlers
├── templates/      # HTML templates (home.html, room.html)
└── static/        # CSS and JavaScript assets
```

## How to Use

1. **Start the Application**: Run `python main.py`
2. **Enter Name**: Provide a username on the home page
3. **Create Room**: Click "Create Room" to generate a unique code, or
4. **Join Room**: Enter an existing room code to join
5. **Chat**: Send messages to all users in the room in real-time

## SocketIO Events

- **message**: Broadcast user messages to room members
- **join_room**: Add user to room and notify others
- **leave_room**: Remove user from room
- **response**: Server acknowledgment of client events

## Features

- **Unique Room Codes**: Random 4-character alphanumeric codes
- **User Count**: Track active members in each room
- **Message Broadcasting**: All room members receive messages instantly
- **Session Isolation**: Separate message histories per room

