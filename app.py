import streamlit as st
from ultralytics import YOLO
import tempfile
import os
from pathlib import Path
import cv2

st.title("🔥 Fire Detection System")

model = st.cache_resource(lambda: YOLO("weights/best.pt"))()

uploaded_file = st.file_uploader("Upload video or image", type=["mp4", "avi", "mov", "jpg", "jpeg", "png"])
conf = st.slider("Confidence", 0.1, 1.0, 0.4)

if uploaded_file and st.button("Detect Fire"):
    # Save file
    with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(uploaded_file.name)[1]) as f:
        f.write(uploaded_file.read())
        tmp_path = f.name
    
    is_video = uploaded_file.name.lower().endswith(('.mp4', '.avi', '.mov'))
    
    # Show original
    if is_video:
        st.video(tmp_path)
    else:
        st.image(tmp_path)
    
    # Process
    placeholder = st.empty()
    progress = st.progress(0)
    status = st.empty()
    
    if is_video:
        cap = cv2.VideoCapture(tmp_path)
        total, fps, w, h = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)), int(cap.get(cv2.CAP_PROP_FPS)) or 30, int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        cap.release()
        
        frames = []
        for i, r in enumerate(model.predict(source=tmp_path, conf=conf, stream=True, verbose=False)):
            frame = r.plot()
            placeholder.image(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB), channels="RGB", use_container_width=True)
            frames.append(frame)
            progress.progress((i + 1) / total if total > 0 else 0)
            status.text(f"Frame {i + 1}/{total} - {len(r.boxes)} fire")
        
        # Save video
        out_path = Path("outputs/streamlit") / f"detected_{os.path.splitext(uploaded_file.name)[0]}.mp4"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out = cv2.VideoWriter(str(out_path), cv2.VideoWriter_fourcc(*'mp4v'), fps, (w, h))
        for f in frames:
            out.write(f)
        out.release()
        
        # Display saved video
        if out_path.exists():
            st.subheader("Result")
            st.video(str(out_path))
    else:
        r = model.predict(source=tmp_path, conf=conf, verbose=False)[0]
        frame = cv2.cvtColor(r.plot(), cv2.COLOR_BGR2RGB)
        placeholder.image(frame, channels="RGB", use_container_width=True)
        status.text(f"✅ {len(r.boxes)} fire detected")
    
    os.unlink(tmp_path)
