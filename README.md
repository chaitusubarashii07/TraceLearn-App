## 📱 Tracing App for Kids – Learn Letters & Numbers the Fun Way!

This educational app is designed for children under the age of 5, especially those just beginning school or preparing for it. At this early stage, many children may not yet have developed the fine motor skills to write with a pencil or on a slate. This app offers a more accessible and engaging alternative: learning to trace letters and numbers directly on a touchscreen.

🎯 Key Features:
✏️ Tracing Practice: Covers capital letters (A–Z), lowercase letters (a–z), and numbers with customizable ranges (1–10, 1–20, 1–50, and up to 1000).

🧠 Muscle Memory Building: Helps kids improve hand coordination and letter recognition through interactive tracing.

🏆 Reward System: Kids earn 10 points for every correctly traced shape to stay motivated and keep learning.

✅ Visual Feedback: Instant feedback with a green screen for correct traces and red for incorrect ones.

🧒 Kid-Friendly Design: Simple, intuitive interface with large elements, touch-optimized controls, and no distractions.

📶 Offline Access: Fully functional without any internet connection.

🐍 Built with Python & Kivy: Uses Python for logic and the Kivy framework for cross-platform UI.

---

## 🧠 Tech Stack

**Python** — core logic, tracing evaluation, app state.

**Kivy** — UI/screens, touch & gesture handling, custom drawing canvas, real-time feedback.

**Buildozer** — Android packaging & deployment (APK).

---

## 🗂️ Project Structure

 - **APK_file** - Final APK file for the Android devices
 - **fonts** - font styles for the UI
 - **kivy_files**
   - `backbar.kv` - Defines a reusable top bar widget with a Back button and live score display used across tracing screens.
   - `letters_menu_screen.kv` - Screen for selecting Capital or Small letter tracing sets.
   - `main_screen.kv` - Defines the custom SoundButton style and the main tracing screen layout.
   - `menu_screen.kv` - Main menu for selecting Letters or Numbers.
   - `numbers_menu_screen.kv` - Screen for selecting number ranges or a custom range for tracing.
 - **screens**
   - `letters_menu_screen.py` - Defines the LettersMenuScreen UI screen class.
   - `main_screen.py` - Manages letter/number loading, stroke evaluation, scoring, and feedback on the main tracing screen.
   - `menu_screen.py` - Plays the welcome sound once when the menu screen loads.
   - `numbers_menu_screen.py` - Opens a pop-up to set a custom tracing number range.
   - `tracing_area.py` - Handles touch drawing, stores user stroke points, and detects scribbling or invalid traces.
 - **sounds** - sounds for the navigation and feedback
 - **utils**
   - `soubd_mixin.py` - Mixin that adds a reusable click-sound function for UI elements.
 - **widgets**
   - `sound_button.py` - Custom animated button that plays a click sound and highlights on press.
 - `.gitignore` - Specifies files and folders to exclude from version control (build files, caches, temp data, etc.)
 - `README.md` — Project documentation
 - `app_icon.png` - Image for the App Icon
 - `buildozer.spec` - Build settings for packaging the Kivy app into an Android application.
 - `main.py` - Loads KV files, initializes all screens, runs the splash animation, and controls overall app navigation.
 - `requirements.txt` - Python runtime dependencies.
