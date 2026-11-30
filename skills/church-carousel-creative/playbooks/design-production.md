# Design Production Playbook

## Before building

Inspect the current TypeScript project and its conventions. Confirm the framework, installed dependencies, image loading approach, font availability, export mechanism and design components. Do not install dependencies without need. Do not overwrite unrelated user work.

## Canvas and export

- Default Instagram portrait carousel: 1080 × 1350 px (4:5), unless the user or platform requirement specifies another size.
- Keep essential text and logos inside a safe area; use consistent outer margins.
- Create separate artboards/files for each slide.
- Export PNG by default for image-rich slides; use JPEG/WebP only when appropriate and requested/allowed.
- Use sequential names: `slide-01.png`, `slide-02.png`, etc.
- Also create an overview preview if useful, clearly labelled as a contact sheet.

## Composition rules

- Use real text objects in the design engine for exact spelling and typography.
- Establish clear headline, body and footnote/source hierarchy.
- Maintain enough contrast and readable type at phone size.
- Use grid alignment, consistent spacing and intentional negative space.
- Do not place copy over faces or essential image details.
- Ensure image crop supports the composition; do not stretch images.
- Use restrained decorations. Every line, icon, shape, badge or number must serve hierarchy or meaning.
- Apply the approved logo asset without redrawing, distorting or changing its colours.
- If no official logo is available, reserve a logo position rather than inventing one.

## Sequence design

Review all slide thumbnails together. Check that the sequence has visual rhythm and one cohesive system. Vary layouts when the narrative calls for it, but retain consistent typography, palette, margins and brand markers.

## Engineering discipline

- Follow the project's existing architecture and coding standards.
- Keep slide content/data separate from rendering logic where practical.
- Use reusable components for repeated structures, but permit bespoke slide layouts.
- Test build/export and inspect the actual exported files.
- Keep source files editable and avoid destructive rewrites.
