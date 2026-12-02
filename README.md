# Disappearing Text

A simple and fun writing challenge built with Python and Tkinter.

## 📝 About

Disappearing Text is a distraction-free writing application that encourages continuous typing. The rule is simple:

**If you stop typing for 5 seconds, all of your text disappears.**

The application is designed to help writers overcome perfectionism and maintain a steady writing flow by focusing on getting words onto the page rather than constantly editing.

## 🚀 Features

- Clean and minimal writing interface
- Real-time typing detection
- 5-second inactivity timer
- Automatically deletes all text after 5 seconds of no typing
- Built with Python's built-in Tkinter GUI library

## 📸 How It Works

1. Launch the application.
2. Start typing in the text area.
3. Every key press resets the inactivity timer.
4. If no key is pressed for 5 seconds:
   - The entire text area is cleared.
   - Your writing is lost.
5. Keep typing to preserve your work.

## 🛠 Technologies Used

- Python 3
- Tkinter

## Installation

Clone the repository:

```bash
git clone https://github.com/ChrisKabumba/Disappearing-text-program.git
cd disappearing-text
```

Run the application:

```bash
python main.py
```

## Project Structure

```text
disappearing-text/
│
├── main.py
├── README.md
└── assets/
```

## Why This Project?

This project is inspired by the concept of "The Most Dangerous Writing App," which encourages users to keep writing without stopping. It is a great exercise for learning:

- Tkinter event handling
- Key press detection
- Timers and callbacks (`after()` method)
- GUI application development in Python

## Future Improvements

- Word count tracking
- Customizable timeout duration
- Dark mode
- Save session statistics
- Full-screen writing mode

## License

This project is open source and available under the MIT License.
