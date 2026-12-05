---
name: model-from-concept
description: Build and revise editable 3D models from concept art, annotated images, turnarounds, or a paintover. Use for props, characters, buildings and districts when the user wants reference fidelity, real model renders, iterative corrections, review questions, or game-ready exports.
---

# Model From Concept

Work in the actual 3D source. Use the latest approved model and concept. Interpret a paintover or generated image as an art target. Use a render from saved geometry as evidence of the build. Carry forward the user's latest corrections, including removals, across the source, views and exports. If the user changes a detail shown in older art, record it as an approved difference so future comparisons preserve the correction.

## 1. Establish the design

Inventory the target assets, approved views and marked regions. Separate design-defining references from mood references. Record the visible part count, silhouettes, major proportions, openings, repeated motifs, material transitions, light sources and attachments. Record exclusions and details the user explicitly locked. Resolve conflicting views using the latest user direction. Flag consequential hidden-side assumptions.

Record units, required dimensions, target runtime, output formats, texture and render resolutions, moving parts, and any per-mesh budget already specified. For an existing project, inspect the source and inherit its conventions. If requested, research the referenced style and translate observed features into original design choices. For a new concept, present the design or labeled alternatives before modeling when design selection matters.

## 2. Match the view and build the form

Build in Blender or the available editable 3D tool. Use separate named objects or collections for modules and moving parts. Match perspective or orthographic projection, horizon, lens, aspect ratio, crop and pose. Align several well-spaced landmarks in image coordinates, then lock a review camera. Judge proportions at a known scale. Set a repeatable lighting setup and save the camera and pose.

Make a silhouette render first. Correct mass, setbacks, negative space, spacing and scale. Check the side and rear where reference exists. For an edit, isolate the affected assembly and preserve surrounding design, camera, material assignments and rig.

## 3. Add the details that explain the design

Model visible seams, mounts, clearances, glazing depth, edge profiles, foliage and surface wear at their appropriate viewing distance. Trace visible connections to a plausible support or receiving opening. Keep variation deliberate. Distinguish repeated shops, roofs and machinery through construction and function. Remove unwanted geometry, its accessories and its shadows from the actual scene.

For architecture, align plans and elevations with the model, keep entrances and passages clear, and update requested floor plans or cutaways after scale and storey changes. For towers and districts, verify floor counts, tier heights, skyline silhouette, storefront variety, and the exact contact points of bridges and external supports. For a crane, inspect the slew axis, trolley travel, cable and hook alignment at each motion extreme. For characters or creatures, count limbs and attachment points, verify head features, joint axes and wing or tail clearance, and compare the neutral pose from each supplied side. For mechanisms, place pivots on their physical axes, bind rigid or deforming parts appropriately, test the motion envelope and export a representative action when requested. For game assets, preserve the requested triangle limit per mesh, units, origins, material slots and modularity. Use native-resolution UV textures and appropriate color spaces when materials are requested. Carry emissive assignments and high-resolution settings through delivery. Use figures or props for scale only when consistent with the brief.

## 4. Compare, correct, and compare again

Render the saved model from the locked camera. Place the original and render side by side. Inspect both the full silhouette and several matched crops, including **every annotated point**. For percentages on a contact sheet, locate the mark in the full sheet first, then map it into the selected panel. Use the user's orientation and label left/right explicitly.

Use the bundled Pillow helper for matched framing. First extract corresponding panels if the source is a sheet. Keep the aspect ratio, using the same normalized crop in both views:

`python scripts/compare_views.py concept.png model.png review.jpg --detail "bridge joint=0.12,0.32,0.39,0.63"`

For two renders, pass `--labels "Prior render" "Corrected render"`. Crop tightly enough to show small details at viewing size. Open and inspect the result. Use an aligned overlay or projected landmark measurements for a subtle spacing error. A raw pixel difference can be dominated by lighting and perspective; it cannot establish a 1-to-1 geometry match.

Track each finding with **region, expected detail, observed mismatch, source edit, recheck result**. Inspect large form first, then count and placement, then attachment gaps or clipping, handedness, trim thickness, leaf or panel shape, color, reflections, light spill and wear. Check silhouettes against a plain background where helpful. Move or model the actual part; adjust the camera only when the framing is wrong. Re-render the same view and crop after each fix. Recheck adjacent geometry and previously approved details for regressions. If a mismatch remains unresolved, show it with the reason or ask for the missing view. Avoid numerical fidelity scores without a defined measurement.

## 5. Verify and deliver

Open the saved source and reimport exported assets in a clean scene. Check dimensions, orientation, scale, origins, mesh counts and budgets, materials, texture paths, exclusions and moving parts. Check the first, extreme and return poses of a rig and inspect its deformed mesh. For playable spaces, sample floor support and headroom. Distinguish Blender checks from a live engine playtest. Use the target runtime when requested and available.

Deliver the requested editable master, individual assets and review renders at the promised pixel dimensions. Bundle textures with relative paths or pack them in the source; test the archive and image dimensions. Update district packages, plan sheets and before/after views when in scope. State which details were verified, which remain uncertain, and any decisions the user may want to revise.

## Review with the user after every completion

Treat the brief, blockout, detail pass, corrected proof, and delivery as natural completion points. Combine stages for a small edit. At **each completed stage**, show its actual result or preview, say what changed, and ask **one specific question** tied to something visible. Ask again after a correction pass and after final delivery. Keep routine implementation moving when the next step is independent. Wait before work that depends on the answer, including any explicit approval gate. Carry each response forward as a new constraint. Respect requests for uninterrupted work or a different review cadence.

For a building, ask “Does the bridge land on the correct floor, or should I lower it one bay?” For a rig, ask “Does the cable stay tight enough at the lowest hook position?” At delivery, ask which remaining detail or view the user wants corrected first.
