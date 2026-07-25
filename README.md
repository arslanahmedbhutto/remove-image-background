# Remove Image Background

A simple Streamlit web app that removes the background from an uploaded image using [rembg](https://github.com/danielgatis/rembg).

## Features

- Upload a PNG/JPG/JPEG image
- Preview the original image
- Remove the background with one click
- Preview and download the result as a transparent PNG

## Demo

Run locally with the steps below — there's no hosted demo yet.

## Requirements

- Python 3.9+
- pip

## Installation

1. Clone the repository

   ```bash
   git clone https://github.com/Arslan3324/remove-image-background.git
   cd remove-image-background
   ```

2. (Optional but recommended) create a virtual environment

   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   source venv/bin/activate   # macOS/Linux
   ```

3. Install dependencies

   ```bash
   pip install -r requirements.txt
   ```

## Usage

Start the Streamlit app:

```bash
streamlit run app.py
```

Then open the URL Streamlit prints (usually `http://localhost:8501`) in your browser:

1. Upload an image (`.png`, `.jpg`, or `.jpeg`)
2. Click **Remove background**
3. Click **Download Image** to save the result as a transparent PNG

## How it works

The app uses [`rembg`](https://github.com/danielgatis/rembg), which runs a pretrained U^2-Net segmentation model to separate the subject from the background. On first run, `rembg` downloads the model weights automatically (requires an internet connection).

## Project structure

```
.
├── app.py             # Streamlit app
├── requirements.txt   # Python dependencies
└── README.md
```

## License

This project is provided as-is for educational/personal use.
