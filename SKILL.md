---
name: anthropic-illustration
description: "Create recognizable conceptual Anthropic-style or Claude-style editorial illustrations. Use for Anthropic illustration, Claude illustration, Anthropic 风格插画, Claude 风格插画, or Anthropic cover references: simplified subjects, gestural black lines, ivory forms, flat backgrounds. Exclude brand logos, photorealism, 3D, dense infographics, slide decks, transparent icon sets."
---

# Anthropic Illustration

Read [line grammar](references/style-grammar.md), [abstraction method](references/concept-abstraction.md), and [prompt guide](references/prompt-guide.md). Inspect two relevant `assets/` images. User references take priority.

## Workflow

1. Extract topic, use, ratio, and text. Default to 1:1, no text, recognizable simplification. Reserve pure abstraction for explicit requests.
2. Identify the minimum distinguishing cues and one action, relation, or characteristic state. Compare three concepts; prioritize topic recognition, then economy. Preserve user-required features; simplify details and scenery.
3. Specify gestural paths: changing width, modestly swollen ends, asymmetric loops, purposeful gaps. Assign black lines and ivory edges distinct jobs using the concept card; a large carrier is optional. Avoid uniform outlines and broad bands. Apply the user-reviewed [line calibration](references/line-calibration.md): local edge variation at physical stroke scale, not periodic wobble or automatic thickening at bends.
4. Default to prompting and using the built-in image generator. When the user explicitly requests code/SVG drawing or line calibration, use the SVG workflow in [line calibration](references/line-calibration.md) instead; retain versioned tests and wait for user feedback between requested review rounds. Follow its reference-input contract; if references cannot be passed, describe inspected properties. References are not edit targets.
5. Check identity, line/fill cooperation, line character, detail economy, spacing, and flatness using the prompt guide. Correct the worst failure once by default; recheck and record pass, partial, or fail with image evidence. If issues remain, disclose them rather than claiming a style match.
6. Save the image, full prompt (or drawing source and parameters for SVG), and compact review record in the project; preserve existing files. Report path, ratio, and acceptance status.

## Gates

The topic and intended action, relation, or characteristic state remain inferable without a caption. Black strokes vary in shape, not noise. Ivory interacts with gestures; space dominates. Use black, ivory, one opaque flat background. Reject generic metaphors that lose identity, uniform outlines, catalogues, arbitrary geometry, grain, shadows, badges, tangles, copied layouts, and unrequested text. User requirements override defaults.
