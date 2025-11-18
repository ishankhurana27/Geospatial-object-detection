# testing_try.py
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from starlette.concurrency import run_in_threadpool

from ultralytics import YOLO
import cv2
import os
import shutil
import tempfile
from typing import List

app = FastAPI(title="YOLO Detection API (FastAPI)")

# CORS - allow your frontend origin(s) as needed
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # change to your frontend origin in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===== Model load once =====
MODEL_PATH = r"D:\Downloads New\Clg Project\App\runs\detect\ships_yolo11n\weights\best.pt"
model = YOLO(MODEL_PATH)  # will be loaded when module is imported

# ===== Output folder =====
OUTPUT_FOLDER = r"D:\Downloads New\Clg Project\App\annotation"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Keep your class labels
CLASSES: List[str] = [
    "Pakistan Auxilliary Feet",
    "Pakistan Corvettes ship",
    "Pakistan Fast Patrol Craft",
    "Pakistan Frigates",
    "Pakistan Mine Counter Measure vessels",
    "Pakistan Conventional Power Attacker Submarine",
    "Pakistan Hangor Submarine",
    "Pakistan Mid Jet Submarine",
    "Pakistan Airborne early warning control Aircraft",
    "Pakistan Combatt Aircraft",
    "Pakistan Electronic Warfare Aircraft",
    "Pakistan Trainer Aircraft",
    "Pakistan Transport Aircraft",
    "China Aircraft Carriers Ships",
    "China Amphibious Assault Ship",
    "China Amphibious Transport Ships",
    "China Auxillarie Ships",
    "China Corvettes Ships",
    "China Destroyers Ships",
    "China Frigates Ships",
    "China Gunboats Ships",
    "China Landing Ships",
    "China Mine Warfare Ships",
    "China Missile Boats Ships",
    "China Nuclear Ballistic Missile Submarines",
    "China Conventional Attack Submarines",
    "China Conventional Ballistic Missile Submarines",
    "China Nuclear Attack Submarines",
    "China AEW&C Aircraft",
    "China ASW & Maritime Patrol Aircraft",
    "China Attack Aircraft",
    "China Bombers Aircraft",
    "China Fighters Aircraft",
    "China Fighters Trainer Aircraft",
    "China Helicopters Aircraft",
    "China Recon Fighters Aircraft",
    "China Recon UAVs Aircraft",
    "China Trainer Aircraft",
    "China Transport Aircraft"
]

# Mount static files to serve results at /results/*
app.mount("/results", StaticFiles(directory=OUTPUT_FOLDER), name="results")


@app.get("/")
async def root():
    return {"message": "YOLO Detection API (FastAPI). POST an image to /detect"}


async def run_prediction_and_save(uploaded_path: str):
    """
    Runs model.predict on uploaded_path and writes:
      - annotated_result.jpg
      - annotated_result.txt
    into OUTPUT_FOLDER. Returns tuple(annotated_filename, txt_filename).
    """
    # Clear previous contents
    if os.path.exists(OUTPUT_FOLDER):
        shutil.rmtree(OUTPUT_FOLDER)
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    # Run prediction (blocking) inside threadpool
    results = await run_in_threadpool(lambda: model.predict(source=uploaded_path, conf=0.25, save=False, show=False))

    annotated_name = "annotated_result.jpg"
    txt_name = "annotated_result.txt"
    annotated_path = os.path.join(OUTPUT_FOLDER, annotated_name)
    txt_path = os.path.join(OUTPUT_FOLDER, txt_name)

    any_boxes = False

    for result in results:
        # result.plot() is usually a numpy array image
        annotated_frame = result.plot()
        # Save image (try as-is, else convert RGB->BGR)
        try:
            cv2.imwrite(annotated_path, annotated_frame)
        except Exception:
            try:
                cv2.imwrite(annotated_path, cv2.cvtColor(annotated_frame, cv2.COLOR_RGB2BGR))
            except Exception as e:
                raise RuntimeError(f"Failed to write annotated image: {e}")

        # Write out boxes in human-readable form (robust to different ultralytics versions)
        if hasattr(result, "boxes") and result.boxes is not None:
            any_boxes = True
            with open(txt_path, "w") as f:
                try:
                    for box in result.boxes:
                        # safe attribute extraction
                        cls_idx = None
                        conf = None
                        xywh = []
                        try:
                            cls_val = getattr(box, "cls", None)
                            if cls_val is not None:
                                cls_idx = int(cls_val.item()) if hasattr(cls_val, "item") else int(cls_val[0]) if hasattr(cls_val, "__len__") else int(cls_val)
                        except Exception:
                            cls_idx = -1
                        try:
                            conf_val = getattr(box, "conf", None)
                            if conf_val is not None:
                                conf = float(conf_val.item()) if hasattr(conf_val, "item") else float(conf_val[0])
                        except Exception:
                            conf = 0.0
                        try:
                            xywh_val = getattr(box, "xywh", None)
                            if xywh_val is not None:
                                try:
                                    xywh = xywh_val[0].tolist()
                                except Exception:
                                    try:
                                        xywh = xywh_val.tolist()
                                    except Exception:
                                        xywh = list(xywh_val)
                        except Exception:
                            xywh = []

                        cls_label = CLASSES[cls_idx] if (isinstance(cls_idx, int) and 0 <= cls_idx < len(CLASSES)) else f"Unknown({cls_idx})"
                        f.write(f"class: {cls_label}, conf: {conf:.3f}, box: {xywh}\n")
                except TypeError:
                    # fallback handling
                    try:
                        cls_list = getattr(result.boxes, "cls", None)
                        conf_list = getattr(result.boxes, "conf", None)
                        xywh_list = getattr(result.boxes, "xywh", None)
                        n = len(cls_list) if cls_list is not None else 0
                        for j in range(n):
                            cls_idx = int(cls_list[j].item()) if hasattr(cls_list[j], "item") else int(cls_list[j])
                            conf = float(conf_list[j].item()) if hasattr(conf_list[j], "item") else float(conf_list[j])
                            try:
                                xywh = xywh_list[j].tolist()
                            except Exception:
                                xywh = []
                            cls_label = CLASSES[cls_idx] if 0 <= cls_idx < len(CLASSES) else f"Unknown({cls_idx})"
                            with open(txt_path, "a") as fa:
                                fa.write(f"class: {cls_label}, conf: {conf:.3f}, box: {xywh}\n")
                    except Exception:
                        # give up quietly; file may be empty
                        pass

    if not any_boxes:
        # ensure .txt exists (empty)
        open(txt_path, "w").close()

    return annotated_name, txt_name


@app.post("/detect")
async def detect(file: UploadFile = File(...)):
    if file.filename == "":
        raise HTTPException(status_code=400, detail="No selected file")

    # Save uploaded file to a temp path
    try:
        suffix = os.path.splitext(file.filename)[1] or ".jpg"
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp_path = tmp.name
            contents = await file.read()
            tmp.write(contents)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save uploaded file: {e}")

    try:
        annotated_name, txt_name = await run_prediction_and_save(tmp_path)
    except Exception as e:
        # cleanup temp file
        try:
            os.remove(tmp_path)
        except Exception:
            pass
        raise HTTPException(status_code=500, detail=f"Prediction failed: {e}")

    # cleanup temp file
    try:
        os.remove(tmp_path)
    except Exception:
        pass

    return JSONResponse({
        "message": "Detection complete",
        "annotated_path": f"/results/{annotated_name}",
        "annotation_path": f"/results/{txt_name}"
    })


# Optional convenience endpoints to directly download results (FileResponse)
@app.get("/results/download/{filename}")
async def download_result(filename: str):
    file_path = os.path.join(OUTPUT_FOLDER, filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(path=file_path, filename=filename)
