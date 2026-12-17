# StatusBar

StatusBar is a thin bar along the bottom of the App Shell with two parts.
Left: a legend of what the mouse buttons and keys do right now.
Right: a report of what the last action did, or why it was refused.
The legend changes with what the editor is doing: idle, box select, a popup menu open, a running transform (move, rotate, scale).
Each legend entry is a key followed by an action word, e.g. `Left 🖱 select`, `Shift+Middle 🖱 pan`, `X/Y/Z axis`.
Mouse buttons are written as words (Left, Middle, Right) followed by a mouse icon, never as LMB / MMB / RMB.
The legend lists only what works in the current state, most used first; it is not a full list of shortcuts.
A report is one line of two kinds:
Info - what was done ("saved scene.ext", "3 objects deleted")
Warning - what was refused and why ("nothing selected", a failed save)
A report stays 6 seconds, then goes. A new report replaces the old one, and a repeat of the same text restarts the 6 seconds.
Every command that changes nothing on screen, or refuses, must report: the user is never left guessing.
Reports are view state: not saved with the file, not on the undo stack.
The bar is shown only in workspaces that show the Canvas.
Also statusbar is good place for spinner for async jobs.

## Input

Mouse - none, display only. Nothing is clickable or hoverable.

Keyboard - none. The bar never takes keyboard focus; it only reflects the state the keys put the editor in.

Touch - none, display only.

## Layout

All sizes in pt. Keep these exactly.

Bar - full width of the App Shell, docked to the bottom, about 28 high, not resizable
Padding - 8 left and right, 4 top and bottom
Legend - starts at the left edge, entries in one row, vertically centred
Legend entry - key, mouse icon straight after the button word (no gap), 4 gap, action word, 12 gap to the next entry
Mouse icon - 14 x 14
Report - right aligned, vertically centred
Warning pill - padding 8 left and right, 2 top and bottom, corner radius 4

## Theme

Bar - chrome fill (#181818), no border; the same fill as the MainMenu
Key - monospace 12, bold, text colour (#e6e6e6)
Mouse icon - text colour (#e6e6e6)
Action word - UI font 12.5, muted text colour (#b0b0b0)
Info report - UI font 12.5, italic, text colour, no background
Warning report - UI font 12.5, dark text (#181818) on warning orange (#e08a2a)

## Ask human once

1. Which actions report as info, and which as a warning? or if skip decision, add to DEFERRED.md

## Depends on

AppShell
Canvas
