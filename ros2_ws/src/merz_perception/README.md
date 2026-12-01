# merz_perception

**Status: IMPLEMENTED - built with `colcon build` on the Jetson (ROS 2 Humble, 2026-11-10); never run on hardware.** There is no trained Merz model yet, and the sharpness
threshold is a placeholder. The room code format is set from real signs: `C\d{3}` (decisions #39), and the rest of the
sign is kept as the room name (decisions #40).

Finds landmarks with YOLO and reads room numbers from door signs (O3).

## How it works
1. `detector_node` runs at a few Hz, once per camera. The D455 instance finds all landmark types, as it has depth. The
   C920 instance looks only for `room_sign`, as it has the detail for text. Each output keeps its image's timestamp.
2. `sign_reader_node` runs only when a sign is detected. It crops the sign and rejects blur (variance of Laplacian). It
   upscales small crops, runs OCR, then normalises and validates the text with a regex. A number is only published
   once read the same way twice within 10 s, as one misread must not create a false room.
3. `merz_semantic_map` takes these and works out positions.

Engine choice is a parameter (`ultralytics` or `tensorrt`); see `tools/export_tensorrt.md`. Training data: use
`tools/extract_frames.py` on recorded bags.

## Run without ROS
```powershell
python -m merz_perception.offline_batch --images frames --out results.csv --weights merz.pt
python -m merz_perception.offline_batch --images crops --out ocr.csv --no-detector --ocr rapid
```

## Known limitation
The robot does not stop for signs. At full speed the sharpness check may reject most crops, which would hurt O3 and
would show up in the `sharp_enough` column. If so, lower the exploration speed or add stops near signs.

## Unit tests that pass on Windows
`test/test_perception_core.py`: normaliser, validator and repair, read agreement, sharpness on sharp and blurred images,
CSV output, label filter, box clipping, rate limiter, engine selection errors, parsing of OCR result formats.
**Not covered on Windows:** real inference (needs a model and libraries), `detector_node`, `sign_reader_node`.
