# Fire Detection System - User Guide

Complete step-by-step guide for using the Fire Detection System web application.

## Table of Contents

1. [Getting Started](#getting-started)
2. [Installation](#installation)
3. [Launching the App](#launching-the-app)
4. [Using the Application](#using-the-application)
5. [Feature Explanations](#feature-explanations)
6. [Tips and Best Practices](#tips-and-best-practices)
7. [Troubleshooting](#troubleshooting)
8. [FAQ](#faq)

## Getting Started

The Fire Detection System is a web application that uses artificial intelligence to detect fire in images and videos. It processes your media files frame-by-frame and highlights any detected fires with bounding boxes.

## Installation

### Step 1: Prerequisites

Ensure you have Python 3.8 or higher installed on your system:
```bash
python --version
```

### Step 2: Set Up Virtual Environment

**Option A: Using Conda (Recommended)**
```bash
conda create -n firedetection python=3.10
conda activate firedetection
```

**Option B: Using venv**
```bash
python -m venv firedetection
# On Windows:
firedetection\Scripts\activate
# On macOS/Linux:
source firedetection/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Streamlit (web framework)
- Ultralytics (YOLO model framework)
- PyTorch (deep learning framework)
- OpenCV (video/image processing)
- Other required libraries

### Step 4: Prepare Model File

1. Ensure you have a trained fire detection model file (`best.pt`)
2. Place it in the `weights/` directory:
   ```
   weights/best.pt
   ```

## Launching the App

### Step 1: Start the Application

Navigate to the project directory and run:
```bash
streamlit run app.py
```

### Step 2: Open in Browser

- The app will automatically open in your default browser
- If it doesn't, manually navigate to: `http://localhost:8501`
- You should see the Fire Detection System interface

### Step 3: Verify Setup

- Check that the page loads without errors
- Ensure the file uploader is visible
- Verify the confidence slider is present

## Using the Application

### Uploading Files

1. **Click "Browse files"** or drag and drop a file
2. **Supported formats**:
   - **Images**: JPG, JPEG, PNG
   - **Videos**: MP4, AVI, MOV
3. **Wait for upload** to complete (progress bar will show)

### Adjusting Confidence Threshold

1. **Locate the confidence slider** below the file uploader
2. **Drag the slider** to adjust sensitivity:
   - **Left (0.1-0.3)**: Very sensitive, more detections
   - **Middle (0.4-0.6)**: Balanced (recommended starting point)
   - **Right (0.7-1.0)**: Strict, fewer detections
3. **Default value**: 0.4 (40% confidence)

### Processing Media

#### For Videos:

1. **Upload your video file**
2. **Adjust confidence** if needed
3. **Click "Detect Fire"** button
4. **Watch the processing**:
   - Original video displays first
   - Frames process one by one with live updates
   - Progress bar shows completion percentage
   - Status text shows current frame and detection count
5. **View results**:
   - Final processed video appears automatically
   - Video is saved to `outputs/streamlit/` directory
   - Video is playable directly in the browser

#### For Images:

1. **Upload your image file**
2. **Adjust confidence** if needed
3. **Click "Detect Fire"** button
4. **View results**:
   - Original image displays first
   - Processed image appears with fire detections highlighted
   - Detection count is shown
   - Image is displayed in the browser (not saved to disk)

### Understanding Results

- **Bounding boxes**: Red boxes around detected fires
- **Confidence scores**: Displayed on each detection (if visible)
- **Detection count**: Shown in status text during processing
- **Saved files**: Videos are saved to `outputs/streamlit/` with `detected_` prefix (images are displayed only, not saved)

## Feature Explanations

### Confidence Threshold

**What it means:**
- Confidence threshold determines how certain the AI must be to report a fire
- Lower values = more detections (may include false positives)
- Higher values = fewer detections (more strict, fewer false positives)

**How to adjust:**
- **Start with default (0.4)**: Good balance for most cases
- **Lower if missing fires**: Decrease to 0.2-0.3 to catch more potential fires
- **Raise if too many false alarms**: Increase to 0.6-0.7 for stricter detection

**Examples:**
- **0.2-0.3**: Very sensitive, good for safety-critical applications
- **0.4-0.5**: Balanced, recommended for general use
- **0.6-0.7**: Strict, good when you want high confidence only
- **0.8-0.9**: Very strict, only the most obvious fires detected

### Frame-by-Frame Processing

**How it works:**
- Videos are processed one frame at a time
- Each frame is analyzed by the AI model
- Detections are drawn on each frame
- Frames are displayed in real-time as they're processed
- All processed frames are combined into a new video

**What you'll see:**
- Frames updating in the interface
- Progress bar showing completion
- Status text with frame number and detection count
- Final video with all detections

### Video vs Image Processing

**Videos:**
- Processed frame-by-frame
- Takes longer (depends on video length)
- Shows progress during processing
- Creates MP4 output file
- All frames are analyzed

**Images:**
- Processed instantly
- Single frame analysis
- Immediate results
- Creates annotated image file
- Faster processing

## Tips and Best Practices

### Recommended Confidence Values

- **General use**: 0.4-0.5 (balanced)
- **Safety monitoring**: 0.2-0.3 (more sensitive)
- **Quality control**: 0.6-0.7 (strict)
- **Testing**: Start with 0.4 and adjust based on results

### File Format Recommendations

**Videos:**
- **MP4**: Recommended, best compatibility
- **AVI**: Supported but may be larger files
- **MOV**: Supported, good quality

**Images:**
- **JPG/JPEG**: Recommended, smaller file size
- **PNG**: Supported, better quality but larger files

### Performance Considerations

- **Video length**: Longer videos take more time to process
- **Video resolution**: Higher resolution = slower processing
- **File size**: Larger files take longer to upload and process
- **Hardware**: GPU acceleration improves processing speed (if available)

### Best Practices

1. **Start with default settings**: Use confidence 0.4 initially
2. **Test with sample files**: Try different videos/images to understand behavior
3. **Adjust confidence gradually**: Make small changes (0.1 increments)
4. **Check output files**: Review saved files in `outputs/streamlit/`
5. **Process in batches**: For multiple files, process one at a time
6. **Monitor progress**: Watch the progress bar and status updates

## Troubleshooting

### App Won't Start

**Problem**: `streamlit run app.py` doesn't work

**Solutions:**
1. Check Python installation: `python --version`
2. Verify Streamlit is installed: `pip install streamlit`
3. Check you're in the correct directory
4. Verify `app.py` exists in the current directory
5. Try: `python -m streamlit run app.py`

### Model Not Found

**Problem**: Error about `weights/best.pt` not found

**Solutions:**
1. Verify model file exists: `weights/best.pt`
2. Check file path is correct
3. Ensure file name is exactly `best.pt`
4. Verify file permissions (readable)
5. Check file isn't corrupted

### Video Processing Errors

**Problem**: Video won't process or shows errors

**Solutions:**
1. Verify video format is supported (MP4, AVI, MOV)
2. Check video file isn't corrupted
3. Try a different video file
4. Ensure sufficient disk space
5. Check video codec compatibility
6. Try converting video to MP4 format

### Display Issues

**Problem**: Video/image doesn't display properly

**Solutions:**
1. Clear browser cache
2. Refresh the page (F5)
3. Try a different browser
4. Check browser console for errors (F12)
5. Verify file uploaded correctly
6. Check file size isn't too large

### Slow Processing

**Problem**: Processing takes too long

**Solutions:**
1. Check video length (longer videos take more time)
2. Verify hardware resources (CPU/GPU)
3. Close other applications
4. Reduce video resolution if possible
5. Process shorter video clips
6. Check if GPU is being used (if available)

### Memory Errors

**Problem**: Out of memory errors

**Solutions:**
1. Process smaller files
2. Close other applications
3. Restart the app
4. Process videos in shorter segments
5. Check available RAM
6. Reduce video resolution

### No Detections Found

**Problem**: No fires detected when there should be

**Solutions:**
1. Lower confidence threshold (try 0.2-0.3)
2. Check video/image quality
3. Verify fire is visible in the media
4. Try different lighting conditions
5. Check if model is trained for your use case
6. Verify model file is correct

### Too Many False Detections

**Problem**: Detecting fires that aren't there

**Solutions:**
1. Increase confidence threshold (try 0.6-0.7)
2. Review detected areas carefully
3. Check for orange/red objects that might be confused
4. Adjust threshold gradually
5. Verify model training data matches your use case

## FAQ

### Q: What file formats are supported?

A: Images: JPG, JPEG, PNG. Videos: MP4, AVI, MOV.

### Q: How long does processing take?

A: Depends on video length and resolution. Generally 1-5 seconds per second of video on average hardware.

### Q: Can I process multiple files at once?

A: Currently, process one file at a time. Upload and process each file separately.

### Q: Where are results saved?

A: Videos are saved to `outputs/streamlit/` directory with `detected_` prefix. Images are displayed in the browser but not saved to disk.

### Q: Can I use my own trained model?

A: Yes, as long as it's in YOLO format (.pt file) and trained for fire detection. Place it as `weights/best.pt`.

### Q: Does it work offline?

A: Yes, once installed, the app works completely offline. No internet connection required.

### Q: Can I adjust detection sensitivity during processing?

A: No, confidence threshold must be set before clicking "Detect Fire". Adjust and reprocess if needed.

### Q: What's the best confidence value?

A: Start with 0.4 (default). Adjust based on your needs: lower for more detections, higher for stricter detection.

### Q: Can I process webcam/live video?

A: Currently, the app processes uploaded files only. Live webcam support is not included in this version.

### Q: How do I know if fire was detected?

A: Look for red bounding boxes around detected fires in the processed video/image. The status text also shows detection count.

### Q: Can I download the processed video?

A: Processed videos are automatically saved to `outputs/streamlit/` directory. You can access them from there.

### Q: What if the app crashes?

A: Check the error message, verify all dependencies are installed, ensure model file exists, and try again. See Troubleshooting section for more help.

### Q: Is GPU acceleration supported?

A: Yes, if you have a compatible GPU and PyTorch with CUDA support installed. The app will automatically use GPU if available.

### Q: Can I change the output directory?

A: Currently, outputs are saved to `outputs/streamlit/`. You can modify the code in `app.py` to change this path.

### Q: How accurate is the detection?

A: Accuracy depends on your trained model quality, video/image quality, lighting conditions, and confidence threshold settings.

---

For technical details and architecture information, see [TECHNICAL.md](TECHNICAL.md).

For quick start and overview, see [README.md](../README.md).

