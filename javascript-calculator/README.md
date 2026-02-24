# JavaScript Calculator

A fully functional web-based calculator built with HTML5, CSS, and vanilla JavaScript. This project demonstrates DOM manipulation, event handling, and basic arithmetic operations.

## Features

- **Standard Arithmetic**: Addition, subtraction, multiplication, and division operations
- **Clear Function**: Reset calculator to initial state
- **Input Display**: Real-time display of entered values and results
- **Event-driven Interface**: Button clicks trigger calculation events
- **Responsive Design**: Clean, accessible calculator interface

## Tech Stack

- **Frontend**: HTML5, CSS3, JavaScript (ES5+)
- **Build Tool**: Webpack (development and production configs)
- **Package Manager**: npm

## Getting Started

### Prerequisites

- Node.js and npm

### Installation

```bash
npm install
```

### Running in Development

```bash
npm run dev
```

Development server with hot-reload will start.

### Building for Production

```bash
npm run build
```

Creates optimized bundle in dist/ directory.

## Project Structure

```
javascript-calculator/
├── calculator.html       # Main HTML file with calculator interface
├── css/                 # Stylesheets
├── js/                  # JavaScript source files
├── package.json         # npm configuration
├── webpack.common.js    # Shared webpack config
├── webpack.config.dev.js # Development config
└── webpack.config.prod.js # Production config
```

## Usage

1. Click number buttons (0-9) to enter values
2. Select an operation (+, -, *, /)
3. Enter second operand
4. Click equals to see result
5. Click clear to reset

## Features

- **Button Grid**: 10 numeric buttons and 4 operation buttons
- **Output Display**: Shows current input and results
- **Keyboard Support**: DOM event listeners for all buttons
- **No Dependencies**: Pure JavaScript implementation

## Build Configuration

- **Development**: webpack-dev-server with source maps
- **Production**: Minified bundle with optimization

