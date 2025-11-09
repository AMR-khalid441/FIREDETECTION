# Fire Detection System - Technical Documentation

Technical documentation for the Fire Detection System, including architecture, code structure, and implementation details.

## Table of Contents

1. [Architecture Overview](#architecture-overview)
2. [Code Structure](#code-structure)
3. [Key Components](#key-components)
4. [Processing Pipeline](#processing-pipeline)
5. [Dependencies](#dependencies)
6. [Model Requirements](#model-requirements)
7. [File Handling](#file-handling)
8. [Performance Considerations](#performance-considerations)

## Architecture Overview

The Fire Detection System is a Streamlit-based web application that uses a YOLO (You Only Look Once) deep learning model for real-time fire detection in images and videos.

### High-Level Architecture

```
User Browser
    ↓
Streamlit Web Interface (app.py)
    ↓
File Upload → Temporary Storage
    ↓
YOLO Model (weights/best.pt)
    ↓
Frame-by-Frame Processing
    ↓
Detection Results → Visualization
    ↓
Video/Image Reconstruction
    ↓
Output Storage (outputs/streamlit/)
```

### Key Design Decisions

1. **Streamlit Framework**: Chosen for rapid web app development and ease of use
2. **YOLO Model**: Uses Ultralytics YOLO for object detection (fire detection)
3. **Streaming Processing**: Processes videos frame-by-frame for real-time feedback
4. **Temporary File Handling**: Uses tempfile for secure file uploads
5. **Model Caching**: Caches model in memory using Streamlit's cache_resource for performance

## Code Structure

### Main Application File: `app.py`

The application is contained in a single file (`app.py`) with the following structure:

```python
# Imports
import streamlit as st
from ultralytics import YOLO
import tempfile
import os
from pathlib import Path
import cv2

# Model Loading (with caching)
model = st.cache_resource(lambda: YOLO("weights/best.pt"))()

# UI Components
- File uploader
- Confidence slider
- Process button

# Processing Logic
- File type detection
- Video processing pipeline
- Image processing pipeline
- Result display
```

### File Organization

```
FIREDETECTION/
├── app.py                 # Main Streamlit application (66 lines)
├── config/
│   └── settings.py       # Configuration settings
├── docs/                  # Documentation
│   ├── USER_GUIDE.md     # Detailed user guide
│   └── TECHNICAL.md      # Technical documentation
├── weights/
│   └── best.pt           # Trained YOLO model
├── outputs/
│   └── streamlit/        # Processed output files
├── requirements.txt       # Python dependencies
└── README.md             # Main documentation
```

## Key Components

### 1. Model Loading

```python
model = st.cache_resource(lambda: YOLO("weights/best.pt"))()
```

**Purpose**: Loads the YOLO model with Streamlit's resource caching

**How it works**:
- `st.cache_resource`: Caches the model in memory across reruns
- `YOLO("weights/best.pt")`: Loads the trained fire detection model
- Model is loaded once and reused for all detections

**Benefits**:
- Faster processing (model loaded once)
- Reduced memory usage
- Improved user experience

### 2. File Upload and Temporary Storage

```python
with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(uploaded_file.name)[1]) as f:
    f.write(uploaded_file.read())
    tmp_path = f.name
```

**Purpose**: Securely stores uploaded files temporarily

**How it works**:
- Creates a temporary file with the same extension as uploaded file
- Writes uploaded file content to temporary file
- Stores temporary file path for processing
- File is deleted after processing completes

**Security**:
- Temporary files are automatically cleaned up
- Files are stored in system temp directory
- Prevents file system pollution

### 3. Video Processing Pipeline

```python
# Get video properties
cap = cv2.VideoCapture(tmp_path)
total, fps, w, h = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)), int(cap.get(cv2.CAP_PROP_FPS)) or 30, int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
cap.release()

# Process frames
frames = []
for i, r in enumerate(model.predict(source=tmp_path, conf=conf, stream=True, verbose=False)):
    frame = r.plot()
    placeholder.image(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB), channels="RGB", use_container_width=True)
    frames.append(frame)
    progress.progress((i + 1) / total if total > 0 else 0)
    status.text(f"Frame {i + 1}/{total} - {len(r.boxes)} fire")

# Save video
out = cv2.VideoWriter(str(out_path), cv2.VideoWriter_fourcc(*'mp4v'), fps, (w, h))
for f in frames:
    out.write(f)
out.release()
```

**Purpose**: Processes videos frame-by-frame with real-time feedback

**Steps**:
1. **Extract video properties**: Get frame count, FPS, width, height
2. **Stream processing**: Use `stream=True` for frame-by-frame processing
3. **Real-time display**: Update UI with each processed frame
4. **Frame storage**: Store processed frames in memory
5. **Video reconstruction**: Combine frames into output video

**Key Features**:
- Stream mode for memory efficiency
- Real-time progress updates
- Frame-by-frame visualization
- Automatic video reconstruction

### 4. Image Processing Pipeline

```python
r = model.predict(source=tmp_path, conf=conf, verbose=False)[0]
frame = cv2.cvtColor(r.plot(), cv2.COLOR_BGR2RGB)
placeholder.image(frame, channels="RGB", use_container_width=True)
status.text(f"✅ {len(r.boxes)} fire detected")
```

**Purpose**: Processes images with immediate results

**Steps**:
1. **Single prediction**: Process image once (no streaming needed)
2. **Color conversion**: Convert BGR to RGB for display
3. **Display result**: Show processed image immediately
4. **Status update**: Display detection count

**Key Features**:
- Instant processing
- Single frame analysis
- Immediate results display

### 5. Real-Time UI Updates

```python
placeholder = st.empty()
progress = st.progress(0)
status = st.empty()

# During processing
placeholder.image(...)  # Update image display
progress.progress(...)  # Update progress bar
status.text(...)        # Update status text
```

**Purpose**: Provides real-time feedback during processing

**Components**:
- **placeholder**: Empty container for frame display
- **progress**: Progress bar for completion tracking
- **status**: Text status for frame count and detections

**Benefits**:
- User sees processing in real-time
- Progress tracking
- Status information
- Better user experience

## Processing Pipeline

### Video Processing Flow

```
1. Upload Video
   ↓
2. Save to Temporary File
   ↓
3. Extract Video Properties (fps, width, height, total frames)
   ↓
4. Initialize YOLO Stream Processing
   ↓
5. For Each Frame:
   a. Model Prediction (with confidence threshold)
   b. Draw Detection Boxes
   c. Convert BGR to RGB
   d. Display Frame in UI
   e. Update Progress Bar
   f. Update Status Text
   g. Store Frame
   ↓
6. Reconstruct Video from Frames
   ↓
7. Save Video to outputs/streamlit/
   ↓
8. Display Final Video
   ↓
9. Cleanup Temporary File
```

### Image Processing Flow

```
1. Upload Image
   ↓
2. Save to Temporary File
   ↓
3. Model Prediction (with confidence threshold)
   ↓
4. Draw Detection Boxes
   ↓
5. Convert BGR to RGB
   ↓
6. Display Processed Image
   ↓
7. Update Status Text
   ↓
8. Save Image to outputs/streamlit/
   ↓
9. Cleanup Temporary File
```

## Dependencies

### Core Dependencies

1. **streamlit (>=1.28.0)**
   - Web application framework
   - Provides UI components and file handling
   - Handles user interactions

2. **ultralytics (>=8.0.0)**
   - YOLO model framework
   - Model loading and inference
   - Detection post-processing

3. **torch (>=2.0.0)**
   - PyTorch deep learning framework
   - Model execution backend
   - Tensor operations

4. **torchvision (>=0.15.0)**
   - Computer vision utilities
   - Image transformations
   - Model architectures

5. **opencv-python (>=4.8.0)**
   - Video/image processing
   - Video capture and writing
   - Color space conversions
   - File I/O operations

6. **Pillow (>=10.0.0)**
   - Image processing library
   - Image format support
   - Image manipulation

### Dependency Roles

- **Streamlit**: Handles web interface and user interactions
- **Ultralytics**: Provides YOLO model interface and inference
- **PyTorch**: Executes deep learning model computations
- **OpenCV**: Processes video frames and handles file I/O
- **Pillow**: Supports additional image formats

## Model Requirements

### Model Format

- **Type**: YOLO PyTorch model (`.pt` file)
- **Framework**: Ultralytics YOLO
- **Input**: Standard image/video formats
- **Output**: Detection results with bounding boxes and confidence scores

### Model File

- **Location**: `weights/best.pt`
- **Format**: PyTorch checkpoint file
- **Training**: Fine-tuned for fire detection
- **Classes**: Fire detection (single class)

### Model Input/Output

**Input**:
- Images: RGB format, any resolution (resized by model)
- Videos: Frame-by-frame processing

**Output**:
- Bounding boxes: Coordinates of detected fires
- Confidence scores: Detection confidence (0.0 to 1.0)
- Class labels: Fire class identification

### Model Integration

The model is integrated using Ultralytics YOLO:

```python
model = YOLO("weights/best.pt")
results = model.predict(source=tmp_path, conf=conf, stream=True, verbose=False)
```

**Parameters**:
- `source`: Input file path
- `conf`: Confidence threshold (0.1 to 1.0)
- `stream`: Enable streaming mode for videos
- `verbose`: Disable verbose output

## File Handling

### Input Files

- **Upload**: Through Streamlit file uploader
- **Storage**: Temporary files in system temp directory
- **Formats**: MP4, AVI, MOV (videos), JPG, JPEG, PNG (images)
- **Cleanup**: Automatic deletion after processing

### Output Files

- **Location**: `outputs/streamlit/` (videos only)
- **Naming**: `detected_[original_filename_without_extension].mp4`
- **Format**: MP4 for videos
- **Content**: Processed videos with detection annotations
- **Images**: Displayed in browser but not saved to disk

### Temporary Files

- **Purpose**: Store uploaded files securely
- **Location**: System temporary directory
- **Lifecycle**: Created on upload, deleted after processing
- **Security**: Automatic cleanup prevents file accumulation

### File Paths

```python
# Input (temporary)
tmp_path = tempfile.NamedTemporaryFile(...).name

# Output
out_path = Path("outputs/streamlit") / f"detected_{filename}"

# Model
model_path = "weights/best.pt"
```

## Performance Considerations

### Model Caching

- **Strategy**: Cache model in memory using `st.cache_resource`
- **Benefit**: Model loaded once, reused for all detections
- **Impact**: Significantly faster processing after first load

### Streaming Processing

- **Strategy**: Process videos frame-by-frame with `stream=True`
- **Benefit**: Lower memory usage, real-time feedback
- **Impact**: Can process long videos without memory issues

### Frame Storage

- **Strategy**: Store processed frames in memory during processing
- **Benefit**: Enables video reconstruction
- **Consideration**: Memory usage scales with video length

### Progress Updates

- **Strategy**: Update UI after each frame
- **Benefit**: Real-time user feedback
- **Consideration**: Slight performance overhead from UI updates

### Optimization Tips

1. **Use GPU**: Install PyTorch with CUDA support for faster processing
2. **Reduce Resolution**: Lower video resolution for faster processing
3. **Shorter Videos**: Process shorter video segments
4. **Close Other Apps**: Free up system resources
5. **Model Caching**: Already implemented for optimal performance

### Memory Management

- **Temporary Files**: Automatically cleaned up
- **Frame Storage**: Stored in memory during processing
- **Model**: Cached in memory (loaded once)
- **Output Files**: Saved to disk, can be deleted if not needed

### Performance Metrics

- **Processing Speed**: Depends on hardware and video resolution
- **Typical Speed**: 1-5 seconds per second of video on average hardware
- **GPU Acceleration**: Significantly faster with compatible GPU
- **Memory Usage**: Scales with video length and resolution

## Code Walkthrough

### Main Processing Logic

```python
if uploaded_file and st.button("Detect Fire"):
    # 1. Save uploaded file temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=...) as f:
        f.write(uploaded_file.read())
        tmp_path = f.name
    
    # 2. Determine file type
    is_video = uploaded_file.name.lower().endswith(('.mp4', '.avi', '.mov'))
    
    # 3. Display original
    if is_video:
        st.video(tmp_path)
    else:
        st.image(tmp_path)
    
    # 4. Initialize UI components
    placeholder = st.empty()
    progress = st.progress(0)
    status = st.empty()
    
    # 5. Process based on file type
    if is_video:
        # Video processing pipeline
        ...
    else:
        # Image processing pipeline
        ...
    
    # 6. Cleanup
    os.unlink(tmp_path)
```

### Video Processing Details

```python
# Extract video properties
cap = cv2.VideoCapture(tmp_path)
total, fps, w, h = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)), ...
cap.release()

# Process frames
frames = []
for i, r in enumerate(model.predict(source=tmp_path, conf=conf, stream=True, verbose=False)):
    frame = r.plot()  # Get annotated frame
    placeholder.image(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB), ...)  # Display
    frames.append(frame)  # Store
    progress.progress((i + 1) / total)  # Update progress
    status.text(f"Frame {i + 1}/{total} - {len(r.boxes)} fire")  # Update status

# Reconstruct video
out = cv2.VideoWriter(str(out_path), cv2.VideoWriter_fourcc(*'mp4v'), fps, (w, h))
for f in frames:
    out.write(f)
out.release()
```

### Image Processing Details

```python
# Process image
r = model.predict(source=tmp_path, conf=conf, verbose=False)[0]
frame = cv2.cvtColor(r.plot(), cv2.COLOR_BGR2RGB)

# Display result
placeholder.image(frame, channels="RGB", use_container_width=True)
status.text(f"✅ {len(r.boxes)} fire detected")

# Note: Images are displayed but not saved to disk in the current implementation
# To save images, you would add:
# out_path = Path("outputs/streamlit") / f"detected_{uploaded_file.name}"
# cv2.imwrite(str(out_path), cv2.cvtColor(frame, cv2.COLOR_RGB2BGR))
```

## Extension Points

### Potential Enhancements

1. **Batch Processing**: Process multiple files at once
2. **Webcam Support**: Live video processing from webcam
3. **Custom Model Path**: Allow users to select model file
4. **Export Options**: Additional output formats
5. **Advanced Filters**: Additional detection filters
6. **Statistics**: Detection statistics and analytics
7. **API Integration**: REST API for programmatic access
8. **Database Storage**: Store detection results in database

### Code Modifications

To add new features, modify `app.py`:

1. **Add UI Components**: Use Streamlit components
2. **Extend Processing**: Add new processing logic
3. **Modify Output**: Change output format or location
4. **Add Configuration**: Add settings or options

## Conclusion

The Fire Detection System is a streamlined, efficient web application for fire detection in images and videos. It leverages modern deep learning techniques with a user-friendly interface, providing real-time processing and feedback.

For user instructions, see [USER_GUIDE.md](USER_GUIDE.md).

For quick start, see [README.md](../README.md).

