# Model From Concept

A skill for building editable 3D models from concept art, checking real renders against the reference, and correcting visible discrepancies. It works with props, creatures, buildings and districts.

[Read the complete skill](SKILL.md).

## Use the skill

In a compatible skill-enabled assistant, add the folder containing `SKILL.md` to your personal skills. Attach the concept and the existing model when revising a build. For example:

> Use $model-from-concept to build this tower as an editable model. Match the concept camera, check all four marked details, and show me a comparison after each stage.

The workflow covers the brief, silhouette blockout, detail modeling, corrections, rig and export checks. Each completed stage includes a preview and one focused review question. Approved changes carry forward when an earlier illustration shows a different detail.

## Make a comparison sheet

The bundled Python helper accepts a concept and a render. Give it two views with matching camera framing. For a contact sheet, extract the matching panel from each image first. Install Pillow with:

```sh
python -m pip install -r requirements.txt
```

Then run:

```sh
python scripts/compare_views.py concept.png render.png review.jpg \
  --detail "Crane hook=0.40,0.10,0.55,0.32" \
  --detail "Skybridge joint=0.62,0.46,0.75,0.61"
```

Coordinates are left, top, right, bottom, each from 0 to 1 with the origin at the upper left. Use `--labels "Prior render" "Corrected render"` for revision comparisons. Open the review sheet, inspect each crop, correct the editable source, then render and compare again.
