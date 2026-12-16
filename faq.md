# FAQ

## 1. What is letterboxing?

An image is scaled to fit a canvas and padded along unused space.

## 2. Why are my overlays shifted?

Scaling coordinates directly also scales the padding offset.

## 3. Who can use this utility?

Vision developers checking model predictions against original frames.

## 4. What does it preserve?

Input order and fractional edges survive mapping, including a row for every rejected detection outside the content.

## 5. Which language is used?

Python implements both geometry and the command line.

## 6. Which vision framework is needed?

None. The tool processes coordinates with standard library modules.

## 7. What runtime is required?

Use Python 3.10+ and enough memory for one JSON frame.

## 8. How do I install it?

Download the checkout and open its root without installing packages.

## 9. Where do I specify the target resolution?

Set canvas to the actual model input width and height in pixels.

## 10. How do I run the sample?

Run python restore.py examples/frame.json.

## 11. Where are the fixtures?

examples holds the CLI sample and tests contains numeric edge cases.

## 12. Why use separate horizontal and vertical ratios?

Rounding resized dimensions to pixels can slightly change their ratio.

## 13. Can I pass normalized boxes?

Multiply horizontal edges by canvas width and vertical edges by canvas height first.

## 14. What does outside mean?

The box has no positive-area overlap with image content. Its output coordinates are null.

## 15. How do I integrate confidence scores?

Keep them in a parallel list and pair results by index.

## 16. What happens on reversed edges?

The entire request fails with the offending zero-based index.

## 17. Why is one margin wider?

An odd spare pixel goes to the right or bottom.

## 18. How do I diagnose a one-pixel mismatch?

Compare content_xywh with the actual resized shape and padding offsets in preprocessing.

## 19. How do I test geometry?

Run python -m unittest discover -s tests -v.

## 20. How should I contribute a regression?

Provide source and canvas dimensions, a sample box and expected mapped edges.

## 21. Does this support rotated rectangles?

Only axis-aligned rectangles with ordered edges are supported.

## 22. Can I use it in production?

Verify parity with your exact resize policy and enforce resource limits before deployment.

## 23. What could be added?

Explicit transform metadata would support asymmetric padding.

## 24. Do images leave the computer?

No network calls or image reads occur. Protect coordinate files if they describe private scenes.

## 25. Where is the coordinate convention documented?

See the README geometry section and layout in restore.py.
