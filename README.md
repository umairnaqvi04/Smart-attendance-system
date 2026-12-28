# Face Attendance Suite

Takes attendance with face recognition, from a live camera or a group photo. It runs on
your own computer and keeps its data in one local SQLite file. The name, organization and
all settings can be changed without touching the code.

- **Live attendance** from a USB camera, or a network camera over MJPEG or RTSP, with
  automatic reconnection
- **Group photo attendance** from an upload or the browser's camera
- **Blink check** against printed and on-screen photos, which can be switched off
- **One mark per member per session**, with check-in and last-seen times
- **Reports** in CSV and formatted Excel, with attendance percentages and highlights for
  low attendance
- **Manual corrections** by the instructor or operator

> **Before you sell or use this commercially**, read
> [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). The default 68-point landmark model,
> which the blink check needs, is not cleared for commercial use.

## Install

You need Python 3.12 or 3.13. Installation compiles dlib, which takes several minutes and
needs CMake and a C++ compiler:

- **Windows:** install "Desktop development with C++" from Visual Studio Build Tools. To
  avoid compiling, replace the `dlib` line in `requirements.txt` with
  `dlib-bin==20.0.1.post1`, a copy pre-compiled by a third party.
- **macOS:** `xcode-select --install` and `brew install cmake`
- **Debian or Ubuntu:** `xargs sudo apt-get install -y < packages.txt`

```bash
python -m venv .venv
.venv\Scripts\activate            # Windows
source .venv/bin/activate         # macOS or Linux
python -m pip install -r requirements.txt
streamlit run main.py --server.address localhost
```

The last option keeps the application private to this computer. The database is created on
the first start.

## First use

1. **Setup:** add an operator, a program and a group.
2. **Members:** enroll each person with 3 to 5 photos.
3. **Setup > Group members:** choose who belongs to the group.
4. **Live attendance** or **Group photo:** take attendance.
5. **Reports:** check the results, correct mistakes and download files.

## Settings

Copy `.env.example` to `.env` and change the lines you need. Restart the application
afterwards. The most used settings are:

| Setting | Default | Meaning |
|---|---|---|
| `APP_NAME`, `ORGANIZATION_NAME` | | Your branding |
| `OPERATOR_PASSCODE` | none | Asked for before any page is shown |
| `CAMERA_SOURCE` | `0` | Camera number or stream URL |
| `MATCH_THRESHOLD` | `0.50` | Largest accepted face distance. Lower is stricter |
| `DETECTION_SCALE` | `0.5` | Raise it to find smaller faces in live video |
| `LIVENESS_ENABLED` | `true` | Blink check |
| `LANDMARK_POINTS` | `68` | `5` for the model that is free for commercial use |
| `LOW_ATTENDANCE_PERCENT` | `75` | Reports highlight members below this |

`smart_attendance/config.py` lists every setting, and explains how embeddings are stored
and compared.

## How it works

| Step | Module | What it does |
|---|---|---|
| 1 | `camera/stream_processor.py` | Reads the camera in one thread and recognizes faces in another |
| 2 | `vision/preprocessing.py` | Evens out lighting (CLAHE on the L channel of LAB), converts BGR to RGB |
| 3 | `vision/face_encoder.py` | Finds faces on a half-size copy of every 3rd frame, aligns them and computes 128-D embeddings |
| 4 | `vision/matcher.py` | Compares embeddings by Euclidean distance |
| 5 | `vision/liveness.py` | Looks for a blink with the eye aspect ratio |
| 6 | `attendance/session_logger.py` | Marks each member once, then updates the last-seen time |
| 7 | `reporting/report_exporter.py` | Builds CSV and Excel files |

`vision/recognizer.py` connects steps 2 to 5. The pages are in `smart_attendance/ui/`, and
the database schema is `smart_attendance/database/schema.sql`.

## Limits to know

- **Distance:** with the default settings, a face in live video must be about 160 pixels
  wide to be found. `DETECTION_SCALE=1.0` lowers that to about 80 pixels but takes about
  4 times as long. For a whole room, use a group photo: faces from about 40 pixels are found.
- **Speed:** identifying a face took about 0.1 seconds on a 4-core test machine, so a full
  room is identified over several seconds. The video stays live meanwhile.
- **Blink check:** it stops still photos, not video replays or masks. Do not use this
  application as the only control for access to a secure place.
- **Accuracy** depends on the camera, the light and the people. Measure it with your own
  photos before relying on it, and let an operator review the results.

## Measure accuracy

Collect photos in the folder layout described in `evaluation/benchmark.py`, then:

```bash
python -m evaluation.benchmark dataset --output results
python -m evaluation.plots results
```

This writes the accuracy, false acceptance and false rejection rates, timing, a confusion
matrix, and threshold and ROC curves.

## Privacy

Face embeddings are biometric data, and many countries and states regulate them. The
operator must confirm consent during enrollment, but the legal duties remain yours: ask a
lawyer about consent, notices and how long you may keep data.

- Photos are not saved. Embeddings are stored unencrypted in `data/attendance.db`, so use
  disk encryption and restrict access to the computer.
- **Members > Manage** deletes one person's face data or all their records.

## Tests

```bash
pytest
```

## Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for network cameras and the cloud demo.

## License

[MIT](LICENSE). You may use, change, rebrand and sell this software if you keep the license
text. Libraries and face models have their own terms: see
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
