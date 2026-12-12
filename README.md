<div align="center">

<img src="docs/rat-avatar.png" width="140" alt="The Rat" />

# Rat Code Style

**A potion-green theme with tavern lettering for [DeepSeek Harness](https://www.npmjs.com/package/@deepseek-ai/dsh) (dsh), with a mad-scientist rat living on your message box.**

A fork of [dsh-claude-style](https://github.com/Nwflower/dsh-claude-style) by [Nwflower](https://github.com/Nwflower).

<img src="docs/chase.gif" alt="An orange cat with a bow and a bat chases the Rat and his little friend" />

</div>

## What's different from the original

- **The Rat** replaces the original mascots. He thinks, types, celebrates, naps and gets poked, and every so often a furious cat with a pink bow chases him and his small friend off the screen.
- **Green accents** on plain light and dark backgrounds.
- **Rat Lab logo:** a rat's head with two flasks.
- **Tavern lettering** on the logo, the home greeting and page titles. Buttons, chat and code keep their plain fonts.

| Light | Dark |
| --- | --- |
| ![Home page, light](docs/rat-style-light.png) | ![Home page, dark](docs/rat-style-dark.png) |

Everything else (layouts, colour cards, fonts, settings) comes from dsh-claude-style 0.22.9.

## Install

Needs dsh 0.2.2-rc.3 or later, Node.js and Git.

```bash
git clone https://github.com/mad-rat-lab/dsh-rat-code-style
cd dsh-rat-code-style
npm ci --ignore-scripts
npm run build
dsh plugin --profile desktop add "link:/full/path/to/dsh-rat-code-style"
```

Use `--profile web` for the browser version. Turn off any other theme, then restart dsh.

## Changing it

| What | Where |
| --- | --- |
| Colours | the first card in `packages/client/src/theme/tokens.json` |
| Logo and lettering | `packages/assets/src/brand/` |
| The Rat | `python scripts/art/draw-rat.py` |
| The cat chase | `python scripts/art/draw-chase.py` |

The drawing scripts need Python with Pillow. Run `npm run build` after any change, and `npx vitest run` for the tests.

## Contributors

<table>
  <tr>
    <td align="center"><a href="https://github.com/mad-rat-lab"><img src="docs/rat-avatar.png" width="96" alt="The Rat" /></a><br /><b>The Rat</b><br />Mascot, head of potions</td>
    <td align="center"><a href="https://github.com/zackhng"><img src="https://github.com/zackhng.png" width="96" alt="zackhng" /><br /><b>zackhng</b></a><br />Rat Code Style</td>
    <td align="center"><a href="https://github.com/Nwflower"><img src="https://github.com/Nwflower.png" width="96" alt="Nwflower" /><br /><b>Nwflower</b></a><br />Original dsh-claude-style</td>
  </tr>
</table>

## Licence

MIT, with exceptions listed in [LICENSE](LICENSE) and [docs/NOTICE.md](docs/NOTICE.md): the Sodium rendering engine is under the [PolyForm Shield License 1.0.0](packages/client/src/features/sodium/LICENSE), and the bundled open fonts are under the SIL Open Font License 1.1. Other borrowed code is credited in [docs/THIRD_PARTY_NOTICES.md](docs/THIRD_PARTY_NOTICES.md).

This is an unofficial fan project, not affiliated with or endorsed by Nwflower, DeepSeek or Anthropic.
