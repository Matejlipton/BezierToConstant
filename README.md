# Bezier ⇄ Constant Toggle for Blender

A tiny Blender add-on that toggles the interpolation of selected keyframes between **Bezier** and **Constant** with a single operator — handy for switching between blocking (stepped) and spline passes while animating.

## How it works

- Looks at the first selected keyframe to decide the direction:
  - if it is **Bezier**, all selected keyframes become **Constant**;
  - otherwise, all selected keyframes become **Bezier**.
- Changes the keyframe data directly, so it works from the Graph Editor and the Dope Sheet without context errors.
- Supports Undo.

## Requirements

Blender 3.0 or newer.

## Installation

1. Download `bezierConstantToggle.py`.
2. In Blender, open **Edit → Preferences → Add-ons**.
3. Click **Install…** (in Blender 4.2+: the dropdown in the top right → **Install from Disk…**) and pick the file.
4. Enable **Toggle Interpolation (Bezier/Constant)**.

## Assigning a shortcut

The add-on doesn't set a hotkey on its own, so you can choose your own:

1. Open **Edit → Preferences → Keymap**.
2. Expand **Graph Editor → Graph Editor Generic** (and/or **Dopesheet → Dopesheet Generic**).
3. Click **Add New** at the bottom of the section.
4. Set the operator ID to `action.toggle_interpolation` and assign a key.

Alternatively, press **F3** in the Graph Editor or Dope Sheet and search for **Toggle Interpolation**.

## Usage

1. Select keyframes in the Graph Editor or Dope Sheet.
2. Run the operator (your shortcut or F3 search).
3. Run it again to flip back.

## License

[MIT](LICENSE)
