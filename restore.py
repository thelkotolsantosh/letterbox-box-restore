"""Undo centered letterboxing for pixel-edge detection boxes."""
import argparse
import json
import math
from pathlib import Path


def dimensions(value):
    if (not isinstance(value, list) or len(value) != 2 or
            any(type(n) is not int or not 1 <= n <= 10**7 for n in value)):
        raise ValueError("expected [width, height] integers from 1 to 10000000")
    return value


def layout(source, canvas):
    w, h = dimensions(source)
    cw, ch = dimensions(canvas)

    def nearest(a, b):
        return max(1, (2 * a + b) // (2 * b))

    if cw * h <= ch * w:
        rw, rh = cw, nearest(h * cw, w)
    else:
        rw, rh = nearest(w * ch, h), ch
    return (cw - rw) // 2, (ch - rh) // 2, rw, rh


def restore(frame):
    if not isinstance(frame, dict) or not isinstance(frame.get("boxes"), list):
        raise ValueError("expected a frame object with a boxes array")
    size = frame.get("source")
    left, top, rw, rh = layout(size, frame.get("canvas"))
    w, h = size
    result = []
    for i, box in enumerate(frame["boxes"]):
        if (not isinstance(box, list) or len(box) != 4 or
                any(type(v) not in (int, float) or abs(v) > 10**9 or
                    not math.isfinite(v) for v in box)):
            raise ValueError(f"box {i} requires four finite pixel coordinates within ±1e9")
        x, y, right, bottom = box
        if x >= right or y >= bottom:
            raise ValueError(f"box {i} has nonpositive area")
        a, b = max(x, left), max(y, top)
        c, d = min(right, left + rw), min(bottom, top + rh)
        if a >= c or b >= d:
            result.append({"status": "outside", "box": None})
            continue
        pixels = [(a-left)*w/rw, (b-top)*h/rh, (c-left)*w/rw, (d-top)*h/rh]
        status = "ok" if box == [a, b, c, d] else "clipped"
        result.append({"status": status, "box": pixels})
    return {"content_xywh": [left, top, rw, rh], "detections": result}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("frame", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(restore(json.loads(args.frame.read_text(encoding="utf-8")))))
    except (ValueError, OSError, RecursionError) as exc:
        parser.error(str(exc))
