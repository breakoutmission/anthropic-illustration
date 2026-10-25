# Prompt guide

Use [the abstraction method](concept-abstraction.md) to preserve subject identity before simplifying. Describe the recognizable subjects and one action, relation, or characteristic state concretely. Use a relational metaphor only when it improves communication; keep pure abstraction for explicit requests. The concept card is a reasoning aid, not text to paste wholesale into the generator.

```text
Use case: stylized-concept
Asset type: [editorial illustration / cover / social image]
Primary request: Make [actual topic] recognizable through [one economical action, relation, characteristic state, or appropriate metaphor].
Identity cues: [required subjects/features to preserve; no fixed quota; include counts only when necessary].
Subject: [compact subject or group, simplified forms, and the intended action, relation, or state].
Detail economy: [omit the relevant redundant details; do not remove user-required features or invent extra props].
Scene/backdrop: uniform full-bleed opaque [name, hex] field; broad empty margins.
Line choreography: [a few long gestures, where their widths swell/narrow, which unequal loops turn back, and where contours intentionally stop].
Style/medium: Anthropic editorial gestures in opaque near-black #141413; contour-scale weight with local width variation, modestly swollen round ends, broad irregular curves, unequal return loops, incomplete contours. Lines remain contours, not thick ribbons. Ivory is a flat shape, never a shaded fold. Shape-level irregularity without surface texture.
Ivory role: #FAF9F5 depicts [specific object fill / connected nodes / object-shaped backing]. [Name any edge defined by the fill alone and its meaningful contact with a black path; omit inapplicable roles rather than forcing gaps.] No generic halo or enclosing blob unless the metaphor needs it.
Composition/framing: [ratio]; one compact focal cluster around [adapted size], balanced but asymmetric, readable small, background visible inside open contours.
Text: [none, or exact requested wording and placement].
Avoid: literal object catalogue, uniform technical outline, broad black bands, shaded 3D ribbons, perfect ellipses, identical parallel loops, double-outlined tool shapes, copied motifs, heavy stencil, busy scene, grain, gradients, shadows, gloss, extra colors, unrequested typography, logo, watermark.
```

## Reference handling

Inspect local references before using them. Label each input as a style reference or an edit target. Follow the actual generator's current API rules: use reference-image parameters only for operations it explicitly supports. If a new-image operation requires omitting references, keep the call valid and translate the inspected grammar into concrete prompt instructions. Never claim the generator received files that were only viewed by the agent.

For edits, preserve the actual target's requested composition or identity. A reference is not authorization to edit that file. Generate a new composition for a new topic.

## One correction at a time

Inspect topic recognition, line character, abstraction, spacing and flatness separately. For a generic metaphor, restore the essential subjects before styling. For excessive literal detail, remove nonessential details and simplify forms before replacing the subject. Review internal detail separately from frame occupancy; shrinking the whole group is not a detail correction. For line mismatch, redraw path rhythm rather than adding texture or blindly thinning every mark. Preserve already-correct requirements; replace the concept only when necessary.

## Output checks

Use an image viewer for line character, concept, density, and spacing. File metadata can confirm actual dimensions, ratio, color mode, and alpha. Pixel samples can reveal nonuniform flat fields, but do not prove visual similarity. Do not claim an exact color match from one sample or quality from dimensions alone.

Keep prompts beside final project images. Save a sibling output for revisions unless replacement is explicitly requested. If the tool is unavailable, report the limitation and use a fallback only when authorized by the user and the applicable image-generation instructions.
