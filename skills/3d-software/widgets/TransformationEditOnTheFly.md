# TransformationEditOnTheFly

Typing an exact value while a move, rotate or scale mode is running.
Extends Transformation: the typed number takes over from the pointer as the source of the value, and the elements follow live after every key.
It is not a text field: no focus, no caret, no selection, no click target. The keys go straight to the running mode and the text is shown in the readout.
The typed value is the change (move by 2, turn by 45, scale by 0.5), never the final position, angle or size.
Part of undo/redo stack: keys typed are not undo steps; the applied transformation is one step, the same as when driven by the pointer.
Outside a mode these keys keep their normal meaning.

## Input

Start typing (inside any mode):
0-9 - append the digit; the first one starts typing
. - append the decimal point; starts typing too; ignored when the value already has one
- (minus) - flip the sign of the value: adds a leading minus, or removes it; starts typing too
Numpad digits, numpad decimal and numpad minus do the same as the main keys. While a mode runs they type, they do not change the view.

While typing:
Tab - go to the next slot; after the last slot back to the first
Backspace - delete the last character of the active slot
Backspace on an empty active slot - stop typing: every typed value is dropped, in every slot, and the pointer drives again
Enter or LMB - apply with the typed values and exit the mode
Esc or RMB - exit the mode, nothing applied (Esc does not just leave typing)
Tab and Backspace do nothing when typing has not started.
Every other key is ignored by typing and keeps the meaning it has in the mode.

Slots:
A slot is one number. The mode and the constraint decide how many there are.
Move, no constraint - 3 slots: x, y, z
Move, 2-axis constraint - 2 slots: the two free axes, in x, y, z order
Move, 1-axis constraint - 1 slot
Rotate - always 1 slot: the angle
Scale, no constraint - 1 slot for all axes until the first Tab; the first Tab splits it into 3 slots (x, y, z) and goes to y
Scale, 2-axis constraint - 2 slots
Scale, 1-axis constraint - 1 slot
Typing always starts in the first slot.
With one slot Tab stays where it is.
There is no key for the previous slot; Tab wraps round.

Value of a slot:
Move - distance in scene units along that axis
Rotate - angle in degrees; positive is anticlockwise as seen on screen, or anticlockwise looking down the constrained axis from its positive end
Scale - factor; 1 is no change, 2 is double, 0.5 is half
A slot with nothing typed reads as 0 for move and rotate.
A scale slot with nothing typed reads as the first slot's value, so 2 alone is a uniform 2 even after the split; when the first slot is empty too it reads as 1.
Text that is not yet a number (empty, "-", ".", "-.") counts as nothing typed.
".5" is 0.5, "5." is 5, "-.5" is -0.5, "007" is 7.
There is no limit on length and no thousands separator; the decimal separator is always the dot.
Scale never goes below 0.01: a smaller, zero or negative factor is applied as 0.01. The readout still shows the text as typed.
A mode that moves in whole steps rounds the typed value to the nearest step (1.5 becomes 2). The readout still shows the text as typed.

Axes and pivot:
Typed values use the same axes as the constraint letters (the current transform orientation) and the same pivot as the pointer.
A typed angle with no constraint turns around the view axis.
In trackball rotate the typed angle turns around the axis the drag had when typing started; with no drag yet, the view axis.

Constraint while typing:
Axis letters still work: set, replace or remove the constraint.
What was typed is kept and applied to the new axes at once.
Values belong to slots, not to axes: slots are refilled in order. With x 2 and y 3 typed, pressing Y leaves one slot holding 2, now applied to Y.
Slots that no longer exist are dropped from the end; they do not come back when the constraint is removed. New slots start empty.
The active slot goes back to the first.
A scale that was split by Tab stays split.

Mode keys while typing:
Switching to another mode (G, R, S) drops the typed text with everything else done in the previous mode.
A key that only changes how the same mode reads the value (whole steps or fractions, for example) keeps the text and applies it again in the new reading.

Pointer while typing:
Moving the pointer does not change the value.
The pivot line still follows the pointer.
Snapping, the step modifiers (Ctrl, Shift) and any other way of rounding are ignored: what is typed is what is applied.
The Canvas still does not select or orbit.

Back to the pointer:
After Backspace on an empty slot the value jumps to what the pointer says now, measured from where the mode started, not from where typing stopped.
Snapping and step modifiers work again from that moment.
Typing can be started again with a digit, the dot or the minus.

Apply:
Enter or LMB writes exactly the typed values, one undo step.
A result that changes nothing (move 0, angle 0, scale 1, or nothing typed in any slot) exits the mode and writes no undo step.

Key handling:
Keys are read in the order they were pressed, also when several arrive in one frame: 2, Tab, 3 typed fast is x 2, y 3.
Keys are taken from the physical digit, dot and minus keys, not from text input, so keyboard layout and IME do not get in the way.
While a text field elsewhere in the app has the keyboard, the mode gets no keys.

## Feedback

Readout:
One line of text at the top of the Canvas, shown the whole time a mode runs, also when the pointer drives.
It goes the moment the mode is applied or cancelled.
It is the only place the typed text is shown; nothing is drawn at the pointer or at the element.

Readout driven by the pointer (2 decimals):
Move - `Dx: 1.00 Dy: 0.00 Dz: 0.00`
Move, 2-axis constraint - `Dx: 1.00 Dy: 0.00` (the two free axes)
Move, 1-axis constraint - `D: 1.00 along X`
Rotate - `Rotation: 45.00`
Scale - `Scale: 2.00`
Scale, 2-axis constraint - `Scale X: 2.00 Y: 2.00`
Scale, 1-axis constraint - `Scale: 2.00 along X`

Readout while typing:
Active slot - the typed text in square brackets, exactly as typed: `[45]`, `[-.5]`, `[-]`; empty brackets `[]` when nothing is in it yet
Other slot with text - the text as typed, no brackets, not reformatted: `2`, not `2.00`
Other slot without text - the value in use, 2 decimals: `0.00` for move, the mirrored factor for scale
Scale before the first Tab - `Scale: [2]`
Scale after the first Tab - `Scale X: 2 Y: [] Z: 2.00`
The labels and their order are the same as when the pointer drives; only the numbers change.
The brackets are the only sign of typing: no caret, no blinking, no colour change.

Elements:
They move, turn or scale after every key, not only on Enter.
An empty or unfinished slot shows the element at 0 (or at the mirrored factor), so deleting all digits puts it back where it started while typing stays on.

Lines and cursor:
Axis lines of the constraint stay and follow the constraint keys.
The pivot line stays and follows the pointer, though the pointer no longer changes the value.
The mode cursor stays.

Walkthrough, rotate:
R - `Rotation: 0.00`
4 5 - `Rotation: [45]`, element at 45
pointer moves a quarter turn round the pivot - no change
minus - `Rotation: [-45]`, element at -45
minus - `Rotation: [45]`
Backspace - `Rotation: [4]`
Backspace - `Rotation: []`, element at 0
Backspace - `Rotation: 90.00`, the pointer drives again
. 5 . - `Rotation: [.5]`, the second dot is ignored
Enter - applied, one undo step

Walkthrough, move:
G 2 - `Dx: [2] Dy: 0.00 Dz: 0.00`
Tab 3 - `Dx: 2 Dy: [3] Dz: 0.00`
minus - `Dx: 2 Dy: [-3] Dz: 0.00`
Tab Tab - `Dx: [2] Dy: -3 Dz: 0.00`, Tab wrapped round
X - `D: [2] along X`, y is dropped
Enter - moved by 2 along X

Walkthrough, scale (pointer not moved):
S 2 0 - `Scale: [20]`, all axes 20
Backspace - `Scale: [2]`, all axes 2
Tab - `Scale X: 2 Y: [] Z: 2.00`, still all axes 2
1 . 5 - `Scale X: 2 Y: [1.5] Z: 2.00`
Shift + Z - `Scale X: [2] Y: 1.5`, z back to 1
Backspace - `Scale X: [] Y: 1.5`, x mirrors nothing and reads 1
Backspace - `Scale X: 1.00 Y: 1.00`, typing stopped, the 1.5 is dropped too

## Theme

Readout - a pill centred across the Canvas (not the window, so it shifts with side panels), its top edge 44 pt below the top of the Canvas
Pill - panel background, 6 pt corner radius, padding 12 pt left and right, 6 pt top and bottom
Text - 16 pt, monospace so the numbers do not jitter while typing, text colour (#e6e6e6)
One line, never wrapped; the pill is as wide as its text and grows from the centre
Drawn over the scene and over the lines; it takes no pointer input, clicks go through it to the Canvas
Brackets - the plain `[` and `]` characters in the same colour as the text

## Ask human once

1. Should a negative scale mirror the element, or stay clamped to 0.01 as here?
2. Should Esc while typing only go back to the pointer, with a second Esc cancelling the mode, instead of cancelling at once?
3. Should typing take expressions and units (2*3, 1/3, 90deg, 1m) or numbers only? or if skip decision, add to DEFERRED.md
4. Should there be a key for the previous slot (Shift + Tab), given Tab only goes forward?
