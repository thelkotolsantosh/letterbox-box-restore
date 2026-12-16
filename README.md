# Letterbox Box Restore

Map detector rectangles from padded model inputs to original pixels for
overlay review. A naive scale can shift every detection by the margin.
This offline tool clips partial detections and keeps empty rows aligned
with your original labels and scores.

## Quick start

Download or clone this repository and open its root with Python 3.10+.
Only the standard library is used. Configure dimensions in the JSON file.

    python restore.py examples/frame.json
    python -m unittest discover -s tests -v

In examples/frame.json a 1280×720 frame becomes 640×360 on a 640×640
canvas. Subtract 140 from each vertical edge and double both axes.
The first detection becomes [200, 40, 600, 240]. The second clips to
[0, 0, 100, 20]. The last falls entirely in padding and returns null.

## Geometry and interface

Pass a UTF-8 JSON object with source and canvas as [width, height]
(integer dimensions from 1 to 10 million). boxes is an array of
[left, top, right, bottom] in canvas pixels measured from the upper left.
Right and bottom are exclusive. Use finite coordinates within ±1 billion
and positive area. Bad input exits 2 with diagnostics on stderr.

In restore.py, layout fits the source to the canvas, allowing enlargement.
It rounds the non-limiting dimension half up with a one-pixel minimum
and places any odd extra padding on the right or bottom. restore(frame)
intersects each box with content, removes offsets and multiplies each
axis by its source-to-resized ratio. JSON output gives content_xywh
(left, top, width, height) and ordered detections marked ok, clipped
or outside. Outside includes boxes entirely beyond the canvas.

## Integration

Check preprocessing against the cases in tests before use. Different
rounding, top-left alignment or stride padding can shift results. Future
work could accept explicit offsets. Limit file sizes because JSON loads
in memory. No image data or credentials are required.

[FAQ](faq.md) · [Contributing](CONTRIBUTING.md) · [MIT license](LICENSE)
