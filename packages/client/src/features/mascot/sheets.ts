/**
 * The rat's animations (features/mascot/crab.ts), drawn by scripts/art/draw-rat.py
 * and scripts/art/draw-chase.py into packages/assets/src/mascot/crab/: one colour
 * sheet and one ink mask each, inlined by the build as CRAB_SHEET_URLS. The theme's
 * internal names still say "crab", the character whose seat the rat took.
 *
 * He stands on a 52×36 grid of cells at 2px a cell, feet on the bottom row. A sheet
 * holds its frames eight to a row, each cropped to `box` — `[x, y, width, height]`
 * in cells — and every frame lasts CRAB_FRAME_MS. `still` is the frame shown under
 * reduced motion. `chase` opens a second grid to his left, hence its negative x.
 */
export const CRAB_FRAME_MS = 80
/**
 * The transparent margin, in cells, the build lays around every frame of the
 * rat's sheets (gutterCrabSheets in scripts/build/build.mjs). The art is drawn
 * edge to edge, and at a fractional device scale the window around a frame
 * takes in a sliver of the cell beside it: the neighbouring frame's whiskers,
 * read on the page as a one-device-pixel line down the rat's left side.
 */
export const CRAB_GUTTER = 1
export const CRAB_SHEETS: Record<string, { frames: number, box: number[], still: number }> = {
  'idle': { frames: 24, box: [0, 0, 52, 36], still: 0 },
  'idle-look': { frames: 31, box: [0, 0, 52, 36], still: 0 },
  'idle-wave': { frames: 12, box: [0, 0, 52, 36], still: 0 },
  'idle-laptop': { frames: 43, box: [0, 0, 52, 36], still: 0 },
  'chase': { frames: 135, box: [-52, 0, 104, 36], still: 0 },
  'thinking': { frames: 48, box: [0, 0, 52, 36], still: 24 },
  'typing': { frames: 6, box: [0, 0, 52, 36], still: 0 },
  'music': { frames: 16, box: [0, 0, 52, 36], still: 0 },
  'conducting': { frames: 24, box: [0, 0, 52, 36], still: 0 },
  'building': { frames: 6, box: [0, 0, 52, 36], still: 0 },
  'error': { frames: 24, box: [0, 0, 52, 36], still: 4 },
  'happy': { frames: 32, box: [0, 0, 52, 36], still: 3 },
  'notification': { frames: 16, box: [0, 0, 52, 36], still: 0 },
  'compacting': { frames: 20, box: [0, 0, 52, 36], still: 3 },
  'sleeping': { frames: 32, box: [0, 0, 52, 36], still: 0 },
  'waking': { frames: 12, box: [0, 0, 52, 36], still: 11 },
  'poke-left': { frames: 10, box: [0, 0, 52, 36], still: 0 },
  'poke-right': { frames: 10, box: [0, 0, 52, 36], still: 0 },
  'tickle': { frames: 16, box: [0, 0, 52, 36], still: 0 },
  'drag': { frames: 8, box: [0, 0, 52, 36], still: 0 },
}
