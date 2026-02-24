# HTML5 Web APIs

A comprehensive collection of HTML5 modern web API demonstrations showcasing AJAX, layout systems, web storage, and speech recognition.

## Overview

This project provides interactive examples of cutting-edge HTML5 APIs and CSS layout techniques. Each demonstration shows practical use cases for modern web development features.

## Tech Stack

- **HTML5**: Semantic markup and web APIs
- **CSS3**: Flexbox, CSS Grid layouts
- **JavaScript**: XMLHttpRequest (AJAX), Web Storage API, Web Speech API
- **APIs**: AJAX, localStorage, sessionStorage, Web Speech

## Features

### AJAX (`ajax.html`)
- XMLHttpRequest-based API calls
- GitHub Emoji API integration
- Dynamic JSON parsing and table generation
- Real-time image rendering from API responses
- Error handling for HTTP responses

### Flexbox Layouts (`flexbox.html`)
- Flexible container layouts
- Responsive design using flexbox properties
- Container alignment and distribution techniques

### CSS Grid (`gridlayouts.html`)
- Modern CSS Grid layout system
- Multi-column and multi-row grid structures
- Responsive grid demonstrations

### Web Storage (`web_storage.html`)
- **localStorage**: Persistent data storage across sessions
- **sessionStorage**: Session-specific data storage
- Visit counter tracking
- Last visited timestamp storage
- Color preference saving
- Practical examples of client-side data persistence

### Web Speech API (`webspeech.html`)
- Speech recognition capabilities
- Voice input handling
- Text-to-speech demonstrations
- Browser audio integration

## Project Structure

```
html5-web-apis/
├── ajax.html             # AJAX and API integration
├── flexbox.html          # Flexbox layout examples
├── gridlayouts.html      # CSS Grid demonstrations
├── web_storage.html      # localStorage and sessionStorage
├── webspeech.html        # Web Speech API
└── src/                  # Supporting files
```

## How to Run

1. **Open in Browser**
   - Open any `.html` file directly in a modern web browser
   - No server required for static demonstrations

2. **AJAX Example**
   - Open `ajax.html`
   - Modify the URL field or use the default GitHub Emoji API
   - Click "ajax" button to fetch and display data

3. **Web Storage Example**
   - Open `web_storage.html`
   - Select a color using the color picker
   - Visit counter and last visited timestamp persist across sessions

4. **Speech API**
   - Open `webspeech.html`
   - Grant microphone permission when prompted
   - Use voice commands (browser and OS dependent)

## Key Concepts Demonstrated

- **AJAX**: XMLHttpRequest lifecycle, readyState handling, JSON parsing
- **Flexbox**: Container properties, item alignment, responsive design
- **CSS Grid**: Grid templates, column/row spans, auto-placement
- **Web Storage**:
  - `localStorage.setItem()` / `getItem()` for persistent data
  - `sessionStorage` for temporary session data
  - Data persistence across page reloads
- **Web Speech**:
  - Speech recognition input
  - Text-to-speech output
  - Browser permissions handling

## Browser Compatibility

- Modern browsers (Chrome, Firefox, Safari, Edge)
- Web Speech API: Limited browser support
- CSS Grid and Flexbox: Universal support in modern browsers
- localStorage/sessionStorage: Universal support

## API Integration

### GitHub Emoji API (ajax.html)
- Endpoint: `https://api.github.com/emojis`
- Returns JSON mapping of emoji names to URLs
- Demonstrates CORS and public API consumption

## Notes

- Web storage data is stored per origin (domain, protocol, port)
- localStorage persists indefinitely; sessionStorage clears on tab close
- Web Speech API requires HTTPS in production for security
