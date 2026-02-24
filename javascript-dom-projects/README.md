# JavaScript DOM Projects

A collection of interactive JavaScript projects demonstrating DOM manipulation, event handling, and dynamic HTML generation.

## Overview

This project contains two main interactive demonstrations: a dynamic HTML table generator and an interactive magic box with event-driven color changes. Both projects showcase JavaScript DOM manipulation techniques and event handling patterns.

## Tech Stack

- **HTML5**: Semantic markup, form elements
- **JavaScript**: DOM manipulation, event listeners, dynamic content generation
- **CSS**: Styling and layout

## Features

### Carpentry Project (`carpentry.html`)
- **Dynamic Table Generator**: Creates customizable HTML tables based on user input
- **User Input**: Accepts number of rows and columns via form inputs
- **Alternating Colors**: Cells alternate between deepskyblue and salmon colors
- **Random Content**: Each cell contains a random number (0-9)
- **DOM Manipulation**: Uses `document.writeln()` for dynamic HTML generation

### Magic Box Project (`magicbox.html`)
- **Interactive Color Box**: Clickable box that changes color on mouse interaction
- **Mouse Events**: Left-click triggers random color selection
- **Keyboard Events**: Keyboard input resets the box to default color
- **Color Palette**: 10 different color options (yellow, blue, green, red, pink, purple, teal, orange, magenta, black)
- **Event Handling**: Demonstrates mousedown and keydown event listeners
- **Console Logging**: Developer-friendly logging for debugging

## Project Structure

```
javascript-dom-projects/
├── carpentry.html        # Dynamic table generator
├── magicbox.html         # Interactive color-changing box
├── js/                   # JavaScript modules (if applicable)
├── css/                  # Stylesheets
└── img/                  # Images and assets
```

## How to Run

1. **Open in Browser**
   - Open either `.html` file directly in a modern web browser
   - No build process or server required

### Carpentry Example
```
1. Open carpentry.html
2. Enter number of rows (e.g., 5)
3. Enter number of columns (e.g., 8)
4. Click the "Submit" button
5. Dynamic table appears with alternating colors and random numbers
```

### Magic Box Example
```
1. Open magicbox.html
2. Click the blue box to change it to a random color
3. Press any key to reset it to deepskyblue
4. Observe the event logging in the browser console
```

## Key Concepts Demonstrated

### DOM Manipulation
- Dynamic HTML generation with `document.writeln()`
- Inline style modification via `element.style.backgroundColor`
- Element selection with `getElementById()`
- Event-driven content creation

### Event Handling
- **Load Events**: `window.addEventListener("load", ...)`
- **Mouse Events**: `mousedown` for click detection, `mousemove` for tracking
- **Keyboard Events**: `keydown` for key press detection
- **Event Objects**: Reading button/key information from event objects

### JavaScript Patterns
- Function-based event handlers
- Conditional logic for color selection
- Loop-based HTML generation
- Console logging for debugging

## Browser Compatibility

- Modern browsers (Chrome, Firefox, Safari, Edge)
- ES5+ JavaScript support required
- Console API for logging

## Notes

- The Magic Box's `mousemove` feature is incomplete (cursor following disabled)
- Table generation uses `document.writeln()` which replaces entire page content
- Event listeners demonstrate both inline and modern addEventListener approaches
- Console debugging is active; check browser developer tools for logs

## Development Tips

1. **Console Inspection**: Open browser DevTools (F12) to see event logging
2. **Table Generation**: Modify row/column inputs to generate different table sizes
3. **Color Customization**: Edit the color array in `magicbox.html` to add/remove colors
4. **Testing**: Use browser console to test DOM manipulation directly
