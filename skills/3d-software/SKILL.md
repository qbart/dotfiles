---
name: 3d-software
description: Briefs for building desktop 3D software (editor, modeller, viewer) with a Blender-like feel - repo setup, app shell with main menu, status bar and resizable panes, 3D canvas with axes gizmo and render modes, grab / rotate / scale, scene model, undo/redo and async jobs. Use whenever the user starts or extends a 3D application or asks for one of these parts (viewport, gizmo, pane, menu, status bar, transform keys, scene, job scheduler), even if they do not name the skill. Prefers Rust with bevy and egui.
---

# 3D software

Each file in this skill is a brief for one part of a 3D application: what it is, how it reacts to input and how it looks.
The briefs are the spec. Build what they say; do not swap in the habits of another editor or UI library.
Read only the briefs for the parts you are building, plus the ones they depend on.

## Workflow

1. New application - start with `init/Setup.md`, before any code.
2. Read the brief of the part you are building, then every brief under its `Depends on`.
3. Ask the questions under `Ask human once` before building that part. Ask all of them in one go.
4. Write the answers to `DECISIONS.md` in the application's repo. Check that file first and never ask the same question twice.
5. If the human skips a decision, write it to `DEFERRED.md` in the application's repo, pick the preferred or simplest option and carry on.
6. Colours and sizes from `Theme` and `Layout` go into the theme file from `init/Setup.md`, never as literals in widget code.
7. Logic goes into the core module, drawing and input into the visualisation layer (see `init/Setup.md`).

## Sections of a brief

Top text - what the part is and how it behaves
`Input` - mouse, keyboard and touch
`Feedback` - what is drawn while the action is running: cursor, lines
`Layout` - sizes and positions, in pt; keep them exactly
`Theme` - colours and fonts
`Ask human once` - decisions only the human can make
`Depends on` - briefs to read together with this one

A brief does not need every section. A missing section means there is nothing to say, not that anything goes.
If two briefs disagree or a brief leaves something open, ask the human instead of guessing.

## Briefs

Init
- `init/Setup.md` - repo layout, theme file, questions about name, language and libraries, preferred Rust crates

Models (data and logic, no drawing)
- `models/Scene.md` - hierarchy of elements shown on the Canvas
- `models/UndoRedo.md` - undo / redo stack. Not written yet: ask the human how it should work before building it
- `models/JobScheduler.md` - multi-threaded async jobs for heavy operations

Actions (commands the user runs)
- `actions/Transformation.md` - grab, rotate and scale with G / R / S and axis constraints

Widgets (what is on screen)
- `widgets/AppShell.md` - layout of the main window: MainMenu, StatusBar, Panes and Canvas, and who gets the pointer and the keys
- `widgets/MainMenu.md` - top bar with logo, text menus and workspace tabs
- `widgets/StatusBar.md` - bottom bar with the key legend and the report of the last action
- `widgets/Pane.md` - container docked to a side of the AppShell, resized by dragging its edge
- `widgets/Canvas.md` - 3D viewport: select, orbit, zoom, pan
- `widgets/Axes3D.md` - axes gizmo in a corner of the Canvas, also switches to ortho views
- `widgets/RenderModeSwitch.md` - X-ray toggle and Wireframe / Solid / Material buttons in the Canvas
