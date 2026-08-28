# 🎬 Video Text Remover

A web application that removes text or watermarks from videos using **OpenCV inpainting**. Upload a video, select the region containing unwanted text, and download a clean version.

## ✨ Features

- **Upload** any video file via a simple web interface
- **Visual selection** — draw a rectangle over the text/watermark you want removed
- **AI-powered inpainting** using OpenCV's Telea algorithm to fill in the selected region
- **Download** the processed video in MP4 format

## 🏗️ Tech Stack

| Layer    | Technology              |
|----------|-------------------------|
| Frontend | HTML, CSS, JavaScript   |
| Backend  | Node.js, Express        |
| Processing | Python, OpenCV (cv2)  |
| Encoding | FFmpeg                  |

## 📁 Project Structure

```
video-remover/
├── frontend/
│   └── index.html          # Web UI with canvas-based region selector
├── backend/
│   ├── server.js            # Express server handling uploads & processing
│   └── python/
│       └── remove_text.py   # OpenCV inpainting script
├── uploads/                 # Temporary uploaded videos
├── outputs/                 # Processed output videos
├── package.json
├── requirements.txt
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- **Node.js** (v16+)
- **Python 3** with pip
- **FFmpeg** installed and available in PATH

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/ogakashog/video-remover-.git
   cd video-remover-
   ```

2. **Install Node.js dependencies**
   ```bash
   npm install
   ```

3. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create required directories**
   ```bash
   mkdir uploads outputs
   ```

### Run the App

```bash
npm start
```

Open your browser and go to **http://localhost:3000**

## 📖 How to Use

1. Click **"Choose File"** and select a video
2. A preview frame will appear on the canvas
3. **Click and drag** to draw a rectangle over the text/watermark you want to remove
4. Click **"Process Video"**
5. Wait for processing to complete, then click the **download link**

## ⚙️ How It Works

1. The frontend captures a frame from the uploaded video and displays it on a canvas
2. The user draws a bounding box over the unwanted text region
3. Coordinates are scaled to match the original video resolution and sent to the server
4. The Python script processes every frame using **OpenCV's inpainting** (`cv2.inpaint` with `INPAINT_TELEA`) to intelligently fill in the selected region
5. The result is re-encoded to MP4 using FFmpeg

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
