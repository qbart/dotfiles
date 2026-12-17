# Transformation

Moves, rotates and scales the selected elements.
Part of undo/redo stack: one applied transformation is one undo step.
With nothing selected G, R and S do nothing.

## Input

G - grab mode (move)
R - rotate mode
S - scale mode
LMB or Enter - apply the transformation and exit the mode
Esc - exit the mode (transformation not applied)
RMB - exit the mode (transformation not applied)
G, R or S inside another mode - switch to that mode; what was done in the previous mode is dropped

Grab mode:
mouse move - move in the view plane
axis letter (x,y,z) - constraint to axis
Shift + axis letter - constraint to 2 axes (excluding current axis letter)

Rotate mode:
mouse move - rotate around the view axis (the one pointing at the camera) by the angle the pointer sweeps around the pivot
axis letter (x,y,z) - rotate around that axis
Shift + axis letter - ignored, rotation has only one axis
R - second r is trackball rotation

Scale mode:
mouse move - scale all axes equally; factor = pointer distance from the pivot / distance when the mode started
axis letter (x,y,z) - scale along that axis only
Shift + axis letter - scale along 2 axes (excluding current axis letter)

All modes:
same axis letter again - remove the constraint
other axis letter - replace the constraint
The element follows live while the pointer moves; the Canvas does not select or orbit until the mode is exited.

## Feedback

While a mode is running the Canvas shows what is being done with the cursor and with lines.
All of it goes the moment the mode is applied or cancelled: the lines disappear and the cursor is the normal arrow again.

Cursor:
Grab - four-way move arrows
Rotate - double-headed arrow at a right angle to the pivot line
Rotate, trackball - four-way move arrows
Scale - double-headed arrow along the pivot line
The double-headed arrow turns as the pointer goes around the pivot, so it always shows which way to move.
The cursor changes only over the Canvas; switching mode with G, R or S changes it at once.

Pivot line (rotate and scale):
A dashed line from the pivot to the pointer, following the pointer every frame.
It shows the angle being swept (rotate) or the distance being stretched (scale).
Grab has no pivot line.

Axis line (any mode with a constraint):
A line through the pivot along the constrained axis, across the whole Canvas, in the colour of that axis.
A 2-axis constraint shows both of its axes.
Removing the constraint removes the line.

Lines are drawn over the scene: never hidden behind objects, not lit, the same thickness at every zoom.

## Theme

Pivot line - 1 pt, dashed (4 pt on, 4 pt off), text colour
Axis line - 1 pt, solid, axis colour from Axes3D (X red, Y green, Z blue)
Cursor - drawn by the app in the text colour with a dark outline, about 24 pt; the system cursor is hidden while a mode is running

## Ask human once

1. What is the pivot for rotate and scale: centre of the selection, each element's own origin, or a 3D cursor?
2. Are axis constraints in world axes, or should pressing the letter twice switch to the element's local axes as in Blender?
3. Should typing a number set an exact value (G X 2, R Z 90, S 0.5) and should Ctrl snap to steps? or if skip decision, add to DEFERRED.md

## Depends on

Canvas
Axes3D
UndoRedo
