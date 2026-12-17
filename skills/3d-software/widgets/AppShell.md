# AppShell

AppShell is the layout of the main window. It owns no content, it only places the other widgets.
MainMenu is a strip across the full width at the top.
StatusBar is a strip across the full width at the bottom.
The work area is everything between them: Panes docked to its sides and the Canvas in the middle.
MainMenu and StatusBar keep their own height and never resize; Panes resize by their edge; the Canvas takes the rest.
Panes never reach over MainMenu or StatusBar.
When the window is resized, MainMenu, StatusBar and Panes keep their size and the Canvas absorbs the change.
If the window gets too small, Panes shrink down to their minimum before the Canvas goes under its minimum.
The window cannot be made smaller than MainMenu + StatusBar + every Pane at its minimum + the Canvas minimum.
The layout (which panes are shown and their sizes) is view state: saved with the app settings, not with the file, not on the undo stack.

## Input

AppShell has no input of its own. It decides who gets the pointer and the keys.

Mouse - the top-most widget under the pointer gets it, in this order:
an open menu of MainMenu, a Pane resize edge, the widget under the pointer, the Canvas.
A drag that started in one widget stays with it until the button is released.

Keyboard -
A focused text field gets every key first.
Otherwise shortcuts are global: they work no matter which Pane the pointer is over.
Shortcuts that act on the 3D view (Canvas, Axes3D, Transformation) work only while the pointer is over the Canvas.

Touch - same as mouse

## Theme

Window fill - panel fill
Border between regions - 1 pt, border colour; no gaps and no margins between regions
Canvas minimum - 320 x 240 pt

## Ask human once

1. Which Panes does the work area have (left, right, top, bottom) and what goes in each?
2. When two Panes meet in a corner, which one takes the full length: left / right or top / bottom?
3. Should there be a key that hides all Panes so the Canvas fills the work area?

## Depends on

MainMenu
StatusBar
Pane
Canvas
