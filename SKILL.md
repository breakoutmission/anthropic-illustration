---
name: anthropic-illustration
description: "Create recognizable conceptual Anthropic-style or Claude-style editorial illustrations. Use for Anthropic illustration, Claude illustration, Anthropic 风格插画, Claude 风格插画, or Anthropic cover references: simplified subjects, gestural black lines, ivory forms, flat backgrounds. Exclude brand logos, photorealism, 3D, dense infographics, slide decks, transparent icon sets."
---

# Anthropic Illustration

Read [line grammar](references/style-grammar.md), [abstraction method](references/concept-abstraction.md), and [prompt guide](references/prompt-guide.md). Inspect two relevant `assets/` images. User references take priority.

## Workflow

1. Extract topic, use, ratio, and text. Default to 1:1, no text, recognizable simplification. Reserve pure abstraction for explicit requests.
2. Identify the minimum distinguishing cues and one action, relation, or characteristic state. For action-bearing meanings, show an acting element and the most recognizable instant. Compare three concepts; prioritize topic recognition, then economy. Preserve user-required features; simplify details and scenery.
3. Assign black paths and ivory edges distinct roles. Apply [line calibration](references/line-calibration.md): physical-scale edge variation, not noise or broad bands. Stable objects may be regular; figures and actions stay organic.
4. Default to SVG code using [code workflow](references/code-workflow.md) and bundled `scripts/`. Image generation requires an explicit request, never an automatic fallback. Preserve versions; wait for feedback between requested review rounds.
5. Inspect full-size and thumbnail PNGs using the prompt guide. Correct the worst failure once, recheck, and record pass/partial/fail with image evidence; disclose remaining issues.
6. Deliver SVG, PNG, runnable source/resources, parameters and review; for requested image generation, image, actual prompt and review. Report path, ratio and status. Preserve existing files.

## Gates

Keep subject and action/relation/state inferable without a caption. Distinct ivory forms must neither overlap nor touch; preserve visible background gaps. Centre the whole composition's visual weight even when action is directional. Use black, ivory and one opaque flat background; space dominates. Reject identity loss, uniform gesture outlines, catalogues, arbitrary geometry, grain, shadows, badges, tangles, copied layouts and unrequested text. User requirements override defaults. See [adoption evidence](reports/user-composition-feedback-20261028.md) for the scope of user feedback.
