# Third-party notices

This repository contains none of the software or model files below. `pip` downloads
them during installation, and each keeps its own license.

## Face models: read this before commercial use

All model files come from the `face_recognition_models` package.

| Model | Used for | Terms |
|---|---|---|
| `shape_predictor_68_face_landmarks.dat` | Landmarks and blink check (`LANDMARK_POINTS=68`, the default) | **Not cleared for commercial use** |
| `shape_predictor_5_face_landmarks.dat` | Landmarks without blink check (`LANDMARK_POINTS=5`) | Released into the public domain by its author |
| `dlib_face_recognition_resnet_model_v1.dat` | 128-D embeddings | Released into the public domain by its author |

The 68-point model was trained on the iBUG 300-W dataset, whose license excludes
commercial use. The model's author says that it therefore can't be used in a commercial
product without separate permission, and advises asking a lawyer:
<https://github.com/davisking/dlib-models#shape_predictor_68_face_landmarksdatbz2>

For commercial use, choose one:

1. Set `LANDMARK_POINTS=5`. Recognition works, but the blink check is off.
2. Get permission for the 68-point model.
3. Replace it with a 68-point model that you have the rights to. The file is loaded in
   `smart_attendance/vision/face_encoder.py`.

Enroll every member again after changing the landmark model.

## Libraries

| Library | License |
|---|---|
| dlib | Boost Software License 1.0 |
| OpenCV (`opencv-python-headless`) | Apache 2.0; its wheels include FFmpeg under LGPL 2.1 |
| Streamlit | Apache 2.0 |
| NumPy, pandas, seaborn, python-dotenv | BSD 3-Clause |
| Matplotlib | Matplotlib License (BSD-style); includes the DejaVu fonts |
| Pillow | MIT-CMU |
| openpyxl, pytest | MIT |

These libraries install others. List everything that is installed with
`pip install pip-licenses`, then `pip-licenses`.
