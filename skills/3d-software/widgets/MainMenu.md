# MainMenu

MainMenu is a bar along the top of the App Shell: the app logo, the text menus, a separator, then the workspace tabs.
Default menus: File, Edit, Add, Object, Help.
File - Save, Quit (and New, Open, Save As when the app has them)
Edit - Undo, Redo, then below a rule Select All, Select None, Delete, Duplicate
Object - commands for the selected elements
Help - About, Licenses
A menu opens a dropdown below its button. A row is an icon column, a label and a dimmed shortcut on the right.
A row can be a toggle: it shows a check box in the icon column instead of an icon.
Rows are grouped by dim headings and thin rules.
Choosing a row runs the same command as its shortcut, so it follows the same undo stack, then closes the menu.
The menu holds no logic of its own: every row maps to a command that also works without the menu.
A row under a still pointer shows a hint after 0.6 s: its name, what it does and its shortcut.
Workspace tabs switch the whole App Shell between arrangements (e.g. Layout, Modeling, Scripting). Exactly one is active.
Each workspace keeps its own view. Switching cancels a running transform as Esc would.
In a workspace that does not show the Scene, menus and rows that act on it are left out.
The active workspace is view state: not saved with the file, not on the undo stack.

## Input

Mouse - click a menu to open it, click a row to run it, click away to close.
With one menu open, moving over another menu button opens that one instead.
Click a workspace tab to switch. Clicking the active tab does nothing.

Keyboard - no navigation inside menus. Buttons, rows and tabs never take keyboard focus, so Tab never lands in the bar and the editor keeps every key.
Each row lists its shortcut and the shortcut works without opening the menu.
Esc - closes an open dropdown
Ctrl + S - Save
Ctrl + Q - Quit
Ctrl + Z - Undo
Ctrl + Shift + Z - Redo
A - Select All
Alt + A - Select None
X - Delete
Shift + D - Duplicate
Shift + A - Add menu at the pointer
All are ignored while a text field has focus.

Touch - same as mouse, tap instead of click. No hints, as there is no hover.

## Layout

All sizes in pt. Keep these exactly.

Bar - full width of the App Shell, docked to the top, about 30 high, not resizable
Padding - 8 left and right, 4 top and bottom
Order, left to right - logo, menus, separator, workspace tabs. All vertically centred, nothing right aligned.
Item spacing - 6 between items

Logo - 20 x 20, the app image scaled down with linear filtering, then a 6 gap
If the image fails to load the bar draws without it.

Menu button - text only, padding 8 left and right, 4 top and bottom, corner radius 4
Separator - 4 space, a 1 wide vertical rule, 4 space

Workspace tab - text plus 12 padding left and right, full inner height of the bar (at least 22), corner radius 4
Tabs touch each other, 0 gap. Text centred in the tab.

Dropdown - opens under its button, margin 6 on every side, corner radius 6, 1 border
Dropdown width - the longest label and shortcut side by side, at least 160
Row - 24 high, hover block corner radius 4
Icon column - 26 wide, icon 16 centred in it, label starts after it
Check box - 14 x 14, corner radius 3, centred in the icon column, tick stroke 2
Shortcut - right aligned, 8 from the right edge, at least 24 after the label
Heading - 20 high, text starts after the icon column
Rule - 9 high block, a 1 line through its middle, inset 4 left and right
Rows touch, 0 spacing between them

## Theme

Bar - chrome fill (#181818), no border; the same fill as the StatusBar
Logo - full colour, never tinted
Text - UI font 12.5, text colour (#e6e6e6)

Menu button - no fill at rest, #2c2c2c on hover and while open
Separator - border colour (#3a3a3a)

Active tab - accent fill, text in the on-accent colour (#ffffff)
Tab at rest - no fill, muted text colour (#b0b0b0)
Tab hovered - #2c2c2c fill, text colour (#e6e6e6)

Dropdown - popup fill (#1e1e1e), border colour (#3a3a3a), shadow offset (0, 4), blur 12, black 38 %
Row hovered - #474747
Label, icon - text colour (#e6e6e6)
Shortcut, heading - muted text colour (#b0b0b0)
Rule - border colour (#3a3a3a)
Check box on - accent fill with a white tick
Check box off - #545454

## Ask human once

1. Which menus and entries do I want, and in what order? or if skip decision, add to DEFERRED.md
2. Which workspace tabs do I want, and which one is active at start?
3. Where is the logo image?

## Depends on

AppShell
Canvas
UndoRedo
