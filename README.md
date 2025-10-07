# Telegram Video Circle Bot

This Telegram bot converts any video sent to it into a "Video Note" (a video circle) with audio. It automatically crops the video into a square, scales it, and overlays a rotating image (logo) on top.

## ✨ Features

-   **Convert to Video Note**: Transforms any video into Telegram's video message format.
-   **Automatic Cropping**: Crops the video to a 1:1 aspect ratio (a square).
-   **Logo Overlay**: Adds a rotating `overlay.png` on top of the video.
-   **Preserves Audio**: The audio track from the original video is kept.
-   **Easy to Use**: Simply send a video file to the bot.

## ⚙️ How It Works

1.  A user sends a video to the bot.
2.  The bot downloads the video to the server.
3.  Using the **FFmpeg** library, the video is cropped, scaled, and the looping, rotating `overlay.png` image is applied.
4.  The final result is sent back to the user as a Video Note.
5.  Temporary files (the downloaded and processed videos) are deleted from the server.

---

## 🚀 Installation and Launch

To run the bot, you need **Python** and **FFmpeg** installed. The instructions below are separated by operating system.

### Step 1: Install Dependencies

#### 🐍 Python
You will need Python version 3.7 or higher.
-   **Windows**: Download the installer from the [official python.org website](https://www.python.org/downloads/). **Important**: During installation, make sure to check the box `Add Python to PATH`.
-   **macOS**: Python 3 is usually pre-installed. You can check with the command `python3 --version`. If it's not present, install it via Homebrew: `brew install python`.
-   **Linux (Debian/Ubuntu)**:
    ```bash
    sudo apt update
    sudo apt install python3 python3-pip python3-venv
    ```

#### 🎬 FFmpeg
This is the key dependency for video processing.
-   **Windows**:
    1.  Download the latest FFmpeg build from [gyan.dev](https://www.gyan.dev/ffmpeg/builds/) (choose `full_build.zip`).
    2.  Unzip the archive to a convenient location, for example, `C:\ffmpeg`.
    3.  Add the path to the `bin` folder inside `ffmpeg` to your system's `PATH` environment variables. A detailed guide can be found [here](https://www.howtogeek.com/118594/how-to-edit-your-system-path-for-easy-command-line-access/).
-   **macOS**: The easiest way is through Homebrew.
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
    # If you have git
    git clone [your_repository_address]
    cd [folder_name]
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

### Step 4: Launch

Make sure your virtual environment is activated and run the bot with the command:
```bash
python3 video_circle_bot.py
```
You should see the following messages in your console:
```
Starting the bot...
Bot is running and ready to work!
```
Now you can find your bot on Telegram and send it a video to process.

---

## 📂 Project Structure

```
/YourBotFolder/
├── video_circle_bot.py   # Your main script
├── overlay.png           # Your overlay image
├── requirements.txt      # The dependencies file
└── venv/                 # The virtual environment folder (created automatically)
```

## 🛠️ Troubleshooting

-   **Error `ffmpeg: command not found` or `FileNotFoundError`**
    -   **Cause**: FFmpeg is either not installed or its path has not been added to the system's `PATH` variable.
    -   **Solution**: Go back to [Step 1](#-ffmpeg) and ensure you have correctly installed FFmpeg for your OS. After adding the path to `PATH` on Windows, you may need to restart your terminal or your computer.

-   **Error `Error applying option 'expression' to filter 'rotate': Option not found`**
    -   **Cause**: Your version of FFmpeg is too old and does not support dynamic rotation angles via the `expression` parameter.
    -   **Solution**: Open `video_circle_bot.py` and replace the line with the `rotate` filter with a simpler version that is supported by most versions:
        ```python
        # Find this line:
        .filter('rotate', expression="-((1-cos(t/T*PI))/2)*2*PI", fillcolor='none')

        # And replace it with this (for constant rotation):
        .filter('rotate', angle='t*PI/2', fillcolor='none') 
        # PI/2 is the speed; you can change this value
        ```
