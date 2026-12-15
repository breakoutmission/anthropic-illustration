# Prompt guide and shared acceptance checks

Default: follow [code workflow](code-workflow.md). The prompt template and generator reference-input rules below apply only when the user explicitly requests image generation. Output checks and acceptance criteria apply to both routes.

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
Composition/framing: [ratio]; one compact focal cluster around [adapted size], internally asymmetric if useful but with the whole group's visual centre of gravity at the canvas centre; readable small, background visible inside open contours; visible background gaps between distinct ivory forms.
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

### Separation, centring and action checks

Inspect distinct ivory forms for overlap or contact, including intersections hidden beneath black lines. For code drawings, retain separate semantic shapes and use geometry or separately rendered masks for overlap checks, then inspect visible gaps in the full-size image and thumbnail. Mask resolution and any clearance threshold belong in the review; no single pixel clearance is universal across output sizes.

Inspect visual centring of the complete group, not only each object or the bounding box. For action-bearing input, verify a visible actor and a recognizable action instant. Reject a stiff or arbitrary handoff/contact even when all components are individually recognizable. Keep stable object geometry separate from the organic treatment of figures and gestures.

### Acceptance record

Review identity, line/fill cooperation, line character, detail economy, spacing (including whole-group visual centring), ivory separation, action expression where applicable, and flatness separately. For each, record `pass` (meets the relevant request/reference), `partial` (usable with a specific remaining deviation), or `fail` (does not meet it), plus one short observation tied to the image. Use thumbnails for recognition and balance, and full size for contours and fills. Uninspected criteria are `not checked`, never assumed to pass. Respect explicit pure-abstraction requests when evaluating identity.

Wrong subject, lost user-required features, unrequested text, unintended subject clipping, overlapping/touching distinct ivory forms, clearly off-centre overall visual weight, or a missing action expression when the meaning requires it block acceptance. Correct the worst failure once by default and reassess all criteria, including previously correct ones. A remaining blocker means an unaccepted candidate; a remaining style deviation means a candidate with disclosed limitations. Do not average away an identity failure, equate a saved file with approval, or claim verified reference fit when criteria remain partial, failed, or unchecked. Further generation requires an expanded user request or an already authorized iteration budget, not an automatic retry loop.

Keep this record compact and beside the image: original request; skill Git revision (or file hashes, noting uncommitted changes); generator; references actually passed versus only inspected; generation and correction prompts; output filename/hash and actual dimensions; criterion statuses and observations. Record unavailable metadata as unknown rather than inventing it. Include paths and only the material remaining issues in the user-facing response.

Keep prompts beside final project images. Save a sibling output for revisions unless replacement is explicitly requested. If the tool is unavailable, report the limitation and use a fallback only when authorized by the user and the applicable image-generation instructions.

## Calibrated line instruction

Use the [reviewed line calibration](line-calibration.md) for line-sensitive requests. Describe locally uneven, nonparallel black edges with a few visible bulges, narrowed stretches and slightly flatter stretches; retain solid ink and blunt ends. Avoid pristine variable-width vector splines, periodic width waves, noise, curvature-driven thickening and broad ribbons. “More hand drawn” alone is insufficient.

For default SVG/code work, save the drawing source, parameters, SVG and inspected preview instead of inventing a generator prompt. In a user-requested review loop, render one bounded comparison round and wait for feedback. Record preference separately from final acceptance.
