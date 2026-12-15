# Default code workflow

## Route and output

Use code-drawn SVG for topic-only and ordinary illustration requests. Use an image generator only when explicitly requested. Never switch because a drawing is difficult or a renderer is unavailable. Explain a blocked dependency and preserve usable outputs; a missing PNG means incomplete delivery.

Deliver: `illustration.svg`, `preview.png`, runnable drawing source (including local helpers/resources), `parameters.json`, and `review.md`. Use a new versioned output directory. Do not overwrite previous work.

## Self-contained resources

- `scripts/geometry.py`: cubic sampling, independent contour envelopes and the approved M1 transfer method.
- `assets/line-calibration-parameters.json`: accepted source parameters; loaded relative to the helper, never from a working directory or conversation history.
- `scripts/render_svg.py`: SVG to PNG renderer.
- `scripts/requirements.txt`: third-party Python rendering dependencies. Self-contained means no external project files or historical scripts, not zero runtime dependencies. Use an available Python environment with these packages; report missing dependencies rather than claiming success.
- `scripts/example_odyssey.py`: regression example for the approved local drawing. It is not the default composition for other topics.

## Drawing procedure

1. Inspect relevant bundled reference images and retain the existing concept/line rules. Choose the subject and relation for this particular request.
2. Create a topic-specific Python source. Use `samples(start, cubic_segments)` and `transfer(points)` from the bundled helper when suitable; `transfer` returns the SVG closed contour and the actual physical-distance envelope. Arrange ivory shapes and black paths in intentional layer order. Do not replace topic design with rerunning the example.
3. Keep geometry and widths in the same local coordinate system; scale the whole drawing together. The bundled envelope supports positive paths up to 700 local units. For longer gestures, explicitly design and record an extended envelope using the low-level `ribbon` function, or split at meaningful endpoints. Do not stretch/repeat the profile automatically. Custom paths and envelopes remain allowed under the existing style rules.
4. Save the source with the construction coordinates, canvas, palette and transforms. Save actual per-path envelopes in `parameters.json`; retain any custom settings needed for reproduction. Package helper code under `scripts/` and its fixture under `assets/` beside the source, preserving relative imports. Include renderer requirements. Do not depend on absolute paths to this Skill, another project, AST-extracted historical scripts, or conversation state.
5. Keep distinct ivory objects separately identifiable in the drawing source. Check their geometry or independent render masks for overlap/contact, recording resolution and clearance; do not hide intersections beneath black strokes. Centre the full group, then verify perceptual balance rather than treating a bounding-box centre as sufficient. Render and inspect the PNG at full size and as a thumbnail. Apply the existing acceptance checks in `prompt-guide.md`. Generated review stubs start at `not checked`; update them only after visual inspection. Technical reproduction does not establish reference fit or user acceptance.
6. Deliver all five outputs and state remaining limitations. Wait for user feedback only when a review loop was requested; ordinary generation does not require an extra permission step.

## Portable smoke example

From any working directory, with the required Python packages available:

```text
python <skill-root>/scripts/example_odyssey.py --output <new-output-directory>
```

This exports the five deliverables including a relative source bundle. Reproduce it using:

```text
python <output-directory>/scripts/example_odyssey.py --output <another-new-directory>
```

For a new subject, author a new script and bundle its own source; the example name and ship geometry are not universal templates. The helper requires only Python's standard library; PNG rendering requires the declared packages. System fonts may affect drawings containing text, so record fonts when requested text is present.
