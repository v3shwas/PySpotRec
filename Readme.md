# PySpotRec - Personalized Spotify Recommendation Engine

A simple Python script that generates personalized song recommendations based on your personal Spotify listening history.



This script connects directly to the Spotify API, authenticates with your account, and then fetches song recommendations based on your most-played tracks.

## 🚀 Features

* **Personalized:** Uses your account's top-played tracks as seeds.
* **Dynamic:** Connects directly to the Spotify API for real-time data.
* **Simple:** A single-script application that's easy to run.

## ⚙️ Setup & Installation

### 1. Set up your Spotify Developer App

You cannot use this script without API keys.

1.  Go to the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard/) and log in.
2.  Click **"Create an App"**.
3.  Click **"Edit Settings"** and add a **Redirect URI**. For this project, use `https://www.google.com/`.
4.  **Save** your settings.
5.  Copy your **`Client ID`** and **`Client Secret`**.

### 2. Set up the Local Project

1.  Download `PySpotRec.py` and `README.md`.
2.  Install the `spotipy` library:
    ```bash
    pip install spotipy
    ```
3.  **Edit the script:**
    Open `PySpotRec.py` in an editor. Paste your `Client ID` and `Client Secret` into the placeholder variables at the top of the file.

## ▶️ How to Run

1.  Run the main script from your terminal:
    ```bash
    python PySpotRec.py
    ```

2.  The script will print a URL. **Copy this URL** and paste it into your browser.

3.  Authorize the app in your browser. You will be redirected to `google.com`.

4.  **Copy the entire URL** from your browser's address bar (it will be very long).

5.  **Paste the long URL** back into your terminal and press **Enter**.

6.  Done! Your recommendations will be printed in the terminal.