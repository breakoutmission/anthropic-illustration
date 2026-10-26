# User-reviewed line calibration

## Evidence boundary

Derived from visual inspection of all 23 user-supplied anthropic cover screenshots and five SVG review rounds. Some references are recolorings of the same drawing. These are local visual targets, not official brand specifications or evidence of a particular drawing tool.

The user preferred B3 over the first candidates, found T2 too smooth, preferred N1 over N2, requested stronger edge variation, selected M1 over M2, then accepted the cross-shape tests with “不需要调整了，将现有的规则写入skill”. This acceptance applies to the reviewed line family and test shapes, not every future composition or an automatically improved image-generation success rate.

## Drawing rules

1. Start with a legible gesture and a relatively stable base weight. Add localized bulges, narrower stretches and slightly flatter edge stretches. Do not leave every segment as a polished variable-width spline.
2. Control the two edges separately. A swelling may occur mainly on one side; both edges should not remain mechanically parallel. Solid black interior, clean antialiased boundary, no grain or distressed surface.
3. Place changes at concrete locations along the physical stroke, independent of Bézier segment boundaries. Do not stretch a short width profile over an entire long path: this made T2 too smooth. Scale the stroke width and local change distances together when resizing a complete drawing.
4. Do not use periodic sine modulation, uniform random jitter, or a rule that greater curvature means greater thickness. Some tight return turns are thin; some straighter runs are thicker. Deliberately allocate weight by local shape.
5. Preserve modest blunt or rounded ends. End shapes can differ; do not add identical circular blobs everywhere or sharp calligraphic spikes. Adapt the final short stretch separately.
6. Use unequal return loops and a few directional changes. Do not confuse this with dense squiggles, jagged edges or a uniformly wavy centerline. The user preferred edge-only N1 over the path-drift variant N2 in this test.
7. Keep lines at contour scale. Increasing local variation is not uniformly thickening the whole path. M1 was preferred over the more exaggerated M2.
8. Assign boundary roles: black can convey motion, turn into an object edge, cross ivory or be interrupted by it; ivory can define the remaining silhouette. Open contours are optional, not a quota.
9. At tight corners, inspect offset contours for self-intersections, holes and spikes. Use a small intentional rounded transition or hand-shaped closed outline when needed; do not average away a rendering defect.

## SVG implementation and reusable baseline

Use closed filled contour paths or independent edge envelopes when variable strokes are needed. Arc-length anchors, left/right widths and terminal treatment should be explicit and reproducible. Sparse hand-placed anchors with mixed linear/smooth interpolation can retain small changes of slope without noise.

The accepted M1 experiment doubled deviations of each half-width from its own mean, keeping center path and anchor spacing fixed. The rejected stronger candidate used three times the deviations. These multipliers are meaningful only with the supplied baseline parameters; they are not universal style constants or measured reference ratios.

See [accepted M1 and cross-shape SVG](../assets/line-calibration-approved.svg) and [accepted parameter fixture](../assets/line-calibration-parameters.json). The fixture records original edge anchors, the M1 example and the actual S1/S2/S3 envelopes. Parameters use viewBox units. Do not normalize them blindly to a whole new path. Adapt placements to the new subject while retaining comparable local distances relative to stroke width.

For the reviewed transfer tests, stroke changes kept their physical spacing and M1 amplitude; a short terminal zone returned to a blunt endpoint. S1 tested a long arc, S2 a three-sided near-right-angle frame, and S3 a partial ivory star boundary. Reusing the fixture is a starting point, not a substitute for inspecting the new result.

## Review loop when requested by the user

1. Inspect the full user-requested reference set; record each reference and note duplicate/recolored motifs.
2. Write observed rules separately from unverified drawing parameters.
3. Make a small SVG comparison with stable IDs and a retained baseline. Change one variable family per round.
4. Render and inspect the SVG; fix technical artifacts before review. Preserve earlier rounds and save source, parameters and a preview.
5. Present the comparison, then wait for user review. Record the exact preference and its scope; do not automatically declare a new variant accepted.
6. Update rules from feedback, test transfer to materially different shapes, and stop or promote only when the user accepts. A later request for a new composition still requires its own visual checks.

Code/SVG is the default route, including topic-only requests. Follow [code workflow](code-workflow.md) and use the bundled implementation. Image generation remains available only on explicit user request; do not silently replace either an explicitly requested route or a blocked code workflow with the other route.
