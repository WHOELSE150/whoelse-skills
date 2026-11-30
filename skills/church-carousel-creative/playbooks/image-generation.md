# Image Generation and Refinement Playbook

## Separation of responsibilities

The creative director determines the message, story, art direction and composition. The image model's job is to generate one requested visual asset. Do not ask the image model to design the whole campaign unless the tool is explicitly built for complete design generation and the user requests that.

## One asset per request

Default: generate one clean visual per slide. Do not generate a contact sheet, storyboard grid or multiple panels unless the user explicitly requests a preview. A combined grid is not a substitute for individual slide files.

## Prompt compiler

Convert the detailed art-direction brief into a prompt the chosen model can follow. Keep the prompt as simple as possible without losing the essential visual idea.

Recommended template:

> Create a [photographic/illustrated/conceptual] image of [subject] [action] in [setting]. Compose it as [framing/angle/subject placement], with [lighting] and [mood]. Use [palette/treatment]. Leave [specified negative space] for later typography. [Aspect ratio]. No text, logo, watermark, border or collage.

Adapt to the model's actual prompt grammar and limits. Avoid giving a small model several conflicting styles or asking it to solve copywriting, typography and multi-slide continuity at once.

## Use of reference images

Only pass references when the model/tool supports them. State what each reference is for: composition, mood, subject identity, colour treatment, or an existing asset to edit. Do not assume an image model will preserve identity perfectly. Do not use a reference photo of a real person to impersonate or misrepresent them.

## Consistency

When the same fictional person/object must recur, create a short subject description and reuse it. Keep wardrobe, age range, environment and visual treatment stable. Use supported reference-image or seed functions only when verified. If continuity is unreliable, prefer a visual motif or recurring environment rather than pretending the person will remain identical.

## Inspection checklist

Inspect:
- correct subject, count and action;
- realistic anatomy, hands, faces and perspective;
- believable cultural/environmental details;
- emotional expression and body language;
- focal hierarchy and room for text;
- lighting, palette and visual style;
- crop and aspect ratio;
- unintended text, logos, watermarks or artifacts;
- continuity with approved images.

## Refinement loop

State the defect precisely, then choose the smallest corrective action. If editing is supported, edit the existing asset. If not, regenerate with a corrected prompt. Do not change approved parts unnecessarily. Keep version labels and select the best approved asset.

## Fallbacks

If the selected model cannot achieve the task, choose a model with verified capabilities. If no suitable model exists, simplify the visual, use a licensed/user-provided asset, or clearly report the limitation. Never fabricate a successful generation.
