# Telegram Video Circle Bot

This Telegram bot converts any video sent to it into a "video circle" (Video Note) with sound. It automatically crops the video into a square, scales it, and overlays a rotating image (logo).

## ✨ Features

-   **Converts to Video Note**: Transforms any video into Telegram's video message format.
-   **Automatic Cropping**: Crops the video to a 1:1 aspect ratio (a square).
-   **Logo Overlay**: Adds a rotating `overlay.png` on top of the video.
-   **Preserves Audio**: The audio track from the original video is kept.
-   **Easy to Use**: Just send a video file to the bot.

## ⚙️ How It Works

1.  A user sends a video to the bot.
2.  The bot downloads the video to the server.
3.  Using the **FFmpeg** library, the video is cropped, scaled, and the looped, rotating `overlay.png` image is applied.
4.  The final result is sent back to the user as a video note.
5.  Temporary files (the downloaded and processed videos) are deleted from the server.

---

## Installation and Setup

To run the bot, you need **Python** and **FFmpeg** installed. The instructions below are separated by operating system.

### Step 1: Install Dependencies

#### 🐍 Python
You will need Python version 3.7 or higher.
-   **Windows**: Download the installer from the [official python.org website](https://www.python.org/downloads/). **Important**: During installation, make sure to check the box `Add Python to PATH`.
-   **macOS**: Python 3 is usually pre-installed. You can check with the command `python3 --version`. If it's not installed, use Homebrew: `brew install python`.
-   **Linux (Debian/Ubuntu)**:
    ```bash
    sudo apt update
    sudo apt install python3 python3-pip python3-venv
    ```

#### Install the FFmpeg library
-   **Windows**:
    1.  Download the latest FFmpeg build from [gyan.dev](https://www.gyan.dev/ffmpeg/builds/) (choose the `full_build.zip`).
    2.  Unzip the archive to a convenient location, such as `C:\ffmpeg`.
    3.  Add the path to the `bin` folder inside `ffmpeg` to your system's `PATH` environment variables. A detailed guide can be found [here](https://www.howtogeek.com/118594/how-to-edit-your-system-path-for-easy-command-line-access/).
-   **macOS**: The easiest way is via Homebrew.
    ```bash
    brew install ffmpeg
    ```
-   **Linux (Debian/Ubuntu)**:
    ```bash
    sudo apt install ffmpeg
    ```

### Step 2: Project Setup

1.  **Clone or download the repository.**
    ```bash
    git clone [your_repository_url]
    cd [project_folder_name]
    ```

2.  **Create a `requirements.txt` file** in the project folder with the following content:
    ```txt
    python-telegram-bot
    ffmpeg-python
    ```

3.  **Create and activate a virtual environment** (recommended):
    ```bash
    # Create the environment
    python3 -m venv venv

    # Activate it
    # Windows (Command Prompt):
    venv\Scripts\activate
    # macOS/Linux:
    source venv/bin/activate
    ```

4.  **Install the Python libraries:**
    ```bash
    pip install -r requirements.txt
    ```

### Step 3: Bot Configuration

1.  **Get a token from @BotFather** in Telegram.
2.  Open the `video_circle_bot.py` file and paste your token into the line:
    ```python
    BOT_TOKEN = "YOUR_TOKEN_HERE"
    ```
    > ⚠️ **Never publish your token in public repositories!**

3.  **Prepare your logo**. Place your logo file in the same folder as the script and name it `overlay.png`. Using an image with a transparent background is recommended.

### Step 4: Run the Bot

Make sure your virtual environment is activated and run the bot with the command:
```bash
python3 video_circle_bot.py
```
You should see the following messages in your console:
```
Starting the bot...
Bot is running and ready to work!
```
