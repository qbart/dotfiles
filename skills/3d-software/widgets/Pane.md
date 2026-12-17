# Pane

Pane is a resizable container docked to one side of the AppShell work area: left, right, top or bottom.
It holds other widgets (scene tree, properties, timeline, ...) and knows nothing about what is inside.
The side of the pane that faces the middle of the work area is its resize edge.
Grabbing the edge and dragging changes the pane's width (left / right pane) or height (top / bottom pane).
The other three sides are fixed to the AppShell and cannot be grabbed.
The Canvas fills whatever space the panes leave, and follows live while the edge is dragged.
The size is clamped between a minimum and a maximum; the maximum always leaves the Canvas its minimum size (see AppShell).
Which panes exist, who owns the corners and what happens on window resize is decided by AppShell.
Content that does not fit scrolls inside the pane; the pane never grows to fit its content.
The size is view state: saved with the app settings, not with the file, not on the undo stack.

## Input

Mouse -
Hover the edge - the cursor changes to a resize arrow (left-right or up-down) and the edge is highlighted.
LMB drag on the edge - resize; the edge follows the pointer, clamped to minimum and maximum.
Release LMB - keep the new size.
Esc or RMB while dragging - cancel, back to the size before the drag.
Double-click the edge - back to the default size.
The grab zone is wider than the visible line and lies over the border between the pane and its neighbour.
The edge wins over whatever is under it: the Canvas does not select, hover or orbit from the grab zone.
While dragging, the pointer belongs to the pane even when it leaves the edge or the window.

Keyboard - none. The edge never takes keyboard focus.
Shortcuts of other widgets are ignored while an edge is being dragged.

Touch - same as mouse, with a wider grab zone.

## Theme

Edge line - 1 pt, border colour
Edge hovered - 2 pt, accent colour, after a short delay so it does not flash when the pointer passes over
Edge dragged - 2 pt, accent colour
Grab zone - 6 pt for mouse, 16 pt for touch, centred on the edge line
Pane fill - panel fill
Padding - none; the content sets its own
Default size - 280 pt (left / right), 200 pt (top / bottom)
Minimum size - 160 pt (left / right), 96 pt (top / bottom)

## Ask human once

1. Should a pane collapse when dragged under its minimum, and how is it brought back (drag from the window border, a key, a button)?

## Depends on

Canvas
