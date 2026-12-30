---
name: "3d"
description: "3D scenes, models and explainers: design, build, check. Use when a task creates, changes or reviews something in 3D, such as a WebGL or Three.js scene, a Blender model or a 3D animation."
argument-hint: "a 3D task, e.g. 'turn the loading bar into flowing blood cells'"
labels: [3d, threejs, blender, visualization]
---

# 3D work

For creating, changing or reviewing anything in 3D. For flat interface motion, the UI expert is enough.

## Rules

- Use the skill `3dviz-pro-max`, if installed. These rules win where it differs.
- Keep the project's own stack. A new library, a build tool or an outside asset needs my OK.
- Take only assets whose licence allows the use, and record source and licence.
- Where the scene explains something real, check the facts against a source and say what is simplified.
- Respect reduced motion, keep controls usable by keyboard and give a still fallback where 3D cannot run.
- Stop rendering while nothing changes or the scene is out of view.
- Apps are written in Blood. They cannot run web scenes such as Three.js: draw in Blood, or use exported models, images or video. Find out what works and propose it before building.

## Steps

1. Agree with me on the purpose of the scene and the screens it has to run on.
2. Show me a first view of the hardest part before building the rest.
3. Test it in the real app or page, including every control and the reduced motion setting, and keep screenshots as evidence.

A review runs step 3 and reports without changing anything.

## Report

What was built, what was seen and measured, what is still simplified or untested, and the sources and licences of assets.
