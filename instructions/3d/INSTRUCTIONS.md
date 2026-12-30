---
name: "3d"
description: "3D scenes, models and explainers: design, build, check. Use when a task creates or changes something in 3D, such as a WebGL or Three.js scene, a Blender model or a 3D animation."
argument-hint: "a 3D task, e.g. 'turn the loading bar into flowing blood cells'"
labels: [3d, threejs, blender, visualization]
---

# 3D work

For creating or changing anything in 3D. For flat interface motion, the UI expert is enough.

## Rules

- Use the skill `3dviz-pro-max`, if installed. These rules win where it differs.
- Keep the project's own stack. A new library, a build tool or an outside asset needs my OK.
- Take only assets whose licence allows the use, and record source and licence.
- Where the scene explains something real, check the facts against a source and say what is simplified.
- Respect reduced motion, keep controls usable by keyboard and give a still fallback where 3D cannot run.
- Stop rendering while nothing changes or the scene is out of view.
- The skill's output is for the web. A native app cannot run it: say so and propose how to get the result into the app before building.

## Steps

1. Settle what the viewer should see or understand, where it runs and at which size it is looked at.
2. Build the hardest or most distinctive object first and look at it before making more.
3. Run the scene and inspect real frames: overview, close-up and every control. Describe only what you saw.
4. Fix the weakest point and look again.

## Report

What was built, what was seen and measured, what is still simplified or untested, and the sources and licences of assets.
