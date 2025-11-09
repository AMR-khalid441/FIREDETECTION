# 🔥 Fire Detection System

A Streamlit web application for real-time fire detection in images and videos using a fine-tuned YOLO model.

## Demo

📹 **[Watch Demo Video](https://drive.google.com/file/d/1LNeyeSvFyW6aMraeDCHjgu2loOJWyPY9/view?usp=sharing)** - See the fire detection system in action

## Features

- **Real-time Frame-by-Frame Processing**: Process videos with live frame updates as detection happens
- **Image & Video Support**: Upload and process images (JPG, PNG) and videos (MP4, AVI, MOV)
- **Adjustable Confidence Threshold**: Customize detection sensitivity with a slider (0.1 to 1.0)
- **Live Progress Tracking**: See processing progress and detection count in real-time
- **Interactive Web Interface**: User-friendly Streamlit interface for easy fire detection
- **Automatic Video Playback**: Processed videos are automatically displayed and playable in the browser

## Quick Start

### Prerequisites

- Python 3.8 or higher
- Trained fire detection model (`best.pt` or `last.pt`)

### Installation

1. **Clone or download this repository**

2. **Create a virtual environment (recommended)**

   Using conda:
   ```bash
   conda create -n firedetection python=3.10
   conda activate firedetection
   ```

   Or using venv:
   ```bash
   python -m venv firedetection
   source firedetection/bin/activate  # On Windows: firedetection\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Download and place your model file**
   - Download the trained model weights: **[Model Weights (best.pt)](https://drive.google.com/file/d/1E4-KSPDMFR8P9LnuYzIzzEewhuuU1KfW/view?usp=drive_link)**
   - Place the downloaded model file (`best.pt`) in the `weights/` directory
   - The app will look for `weights/best.pt` by default

### Running the Application

1. **Start the Streamlit app**
   ```bash
   streamlit run app.py
   ```

2. **Open in browser**
   - The app will automatically open in your default browser
   - If not, navigate to `http://localhost:8501`

3. **Use the app**
   - Upload a video or image using the file uploader
   - Adjust the confidence threshold if needed
   - Click "Detect Fire" to start processing
   - Watch real-time frame-by-frame processing
   - View the final processed video/image

## Training Notebook

- **[Google Colab Notebook](https://colab.research.google.com/drive/19eu7Z-_KVGlYSPQ-SkF1O4VvZLvCFc_-?usp=sharing)** - Interactive notebook for training and experimenting with the fire detection model

## Project Structure

```
FIREDETECTION/
├── app.py                 # Streamlit web application
├── weights/               # Model files directory
│   └── best.pt           # Trained fire detection model
├── config/                # Configuration settings
│   └── settings.py       # Path configurations
├── docs/                  # Documentation
│   ├── USER_GUIDE.md     # Detailed user guide
│   └── TECHNICAL.md      # Technical documentation
├── input/                 # Input files directory (optional)
├── outputs/               # Output directory for results
│   └── streamlit/        # Processed files from Streamlit app
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Requirements

- `ultralytics>=8.0.0` - YOLO model framework
- `torch>=2.0.0` - PyTorch deep learning framework
- `torchvision>=0.15.0` - Computer vision utilities
- `streamlit>=1.28.0` - Web application framework
- `opencv-python>=4.8.0` - Video/image processing
- `Pillow>=10.0.0` - Image handling

## Basic Usage

1. **Upload File**: Click "Browse files" and select an image or video
2. **Adjust Confidence**: Use the slider to set detection sensitivity (default: 0.4)
3. **Process**: Click "Detect Fire" button
4. **View Results**: 
   - Watch frames process in real-time
   - See final processed video/image
   - Results are saved to `outputs/streamlit/`

## Confidence Threshold

The confidence threshold controls how certain the model must be to detect fire:

- **Low (0.2-0.4)**: More detections, may include false positives
- **Medium (0.5-0.7)**: Balanced detection (recommended)
- **High (0.8-0.9)**: Fewer detections, very strict

Adjust based on your needs and the type of content you're analyzing.

## Model Requirements

- **Format**: YOLO PyTorch model (`.pt` file)
- **Location**: `weights/best.pt`
- **Type**: Fine-tuned for fire detection
- **Input**: Accepts standard image/video formats
- **Download**: **[Model Weights (best.pt)](https://drive.google.com/file/d/1E4-KSPDMFR8P9LnuYzIzzEewhuuU1KfW/view?usp=drive_link)** - Download the trained model weights

## Output

- **Processed Videos**: Saved to `outputs/streamlit/` as MP4 files (prefixed with `detected_`)
- **Processed Images**: Displayed in the browser with detection annotations (not saved to disk)
- **Naming**: Video files are prefixed with `detected_` followed by original filename (without extension) + `.mp4`
- **Sample Output**: **[View Sample Output Video](https://drive.google.com/file/d/1bql4n3JBiTJhOlu3U_EcctwooM7D4hn2/view?usp=sharing)** - See an example of the fire detection system's output

## Documentation

- **[docs/USER_GUIDE.md](docs/USER_GUIDE.md)** - Detailed step-by-step user instructions
- **[docs/TECHNICAL.md](docs/TECHNICAL.md)** - Technical documentation and architecture details

## Troubleshooting

### App won't start
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check Python version: `python --version` (should be 3.8+)
- Verify Streamlit is installed: `streamlit --version`

### Model not found
- Ensure `best.pt` exists in `weights/` directory
- Check file path: `weights/best.pt`

### Video processing errors
- Verify video format is supported (MP4, AVI, MOV)
- Check video file is not corrupted
- Ensure sufficient disk space for output

### Display issues
- Clear browser cache and refresh
- Try a different browser
- Check browser console for errors

For more detailed troubleshooting, see [docs/USER_GUIDE.md](docs/USER_GUIDE.md).

## License

This project is provided as-is for fire detection purposes.

## Support

For issues and questions, please refer to the documentation files or check the code comments in `app.py`.
