# Viking Shelters

**Design the shelter before you dig.**

3D tools for a Pacific Northwest company that sells DIY underground preparedness shelters. Steel-arch Viking tunnels. Quonset huts when you want to go wider than 12 feet. Built with Grok Bot. Live on [vikingshelters.com](https://www.vikingshelters.com).

![Mark](assets/mark.svg)

## The tools

<p>
  <img src="tools/shelter-builder/screenshots/builder-v1117e-desktop-picker-1125.jpg" width="49%" alt="Pick a Viking tunnel or a Quonset hut">
  <img src="tools/shelter-builder/screenshots/builder-v1117e-desktop-viking-3d-after-skip-1125.jpg" width="49%" alt="Viking tunnel model on a hillside">
</p>
<p>
  <img src="tools/shelter-builder/screenshots/builder-v1117e-desktop-quonset-3d-after-skip-1125.jpg" width="49%" alt="Quonset hut model">
  <img src="tools/steelx-calculator/screenshots/screenshot-v1.1.png" width="49%" alt="SteelX dosage calculator">
</p>

| Tool | What it does | Live | Demo |
| --- | --- | --- | --- |
| [3D shelter builder](tools/shelter-builder/) | Viking tunnel and Quonset in 3D, plus a quote form | [Start Here](https://www.vikingshelters.com/start-here) | [demo.html](tools/shelter-builder/demo.html) |
| [Start Here](tools/start-here/) | Three steps that route a visitor to the right shelter | [vikingshelters.com/start-here](https://www.vikingshelters.com/start-here) | [demo.html](tools/start-here/demo.html) |
| [SteelX calculator](tools/steelx-calculator/) | Steel-fiber shotcrete dosing. Boxes, pounds, a rough price | [SteelX calculator](https://www.vikingshelters.com/steelx-calculator) | [index.html](tools/steelx-calculator/index.html) |
| [Quonset designer](tools/quonset-builder/) | Earlier tunnel designer. Source modules plus a standalone page | [Home](https://www.vikingshelters.com) | [combined.html](tools/quonset-builder/combined.html) |
| [Watch Our Builds](tools/watch-our-builds/) | A dark video gallery of real Viking builds | [Watch our builds](https://www.vikingshelters.com/watch-our-builds) | [demo.html](tools/watch-our-builds/demo.html) |

Home: [https://www.vikingshelters.com](https://www.vikingshelters.com)

Open any demo HTML file. The 3D views load Three.js from a CDN, so they need a network connection. GitHub Pages serves them the same way the live site does.

## Built with Grok

Grok Bot designed and wrote these tools with the Viking Shelters team. The 3D layout. The quote flow. The Start Here path. The SteelX math. This repository is the public record of that work.

## Tech notes

- Plain HTML, CSS, and JavaScript. No app framework.
- 3D is Three.js r160, loaded from jsDelivr, with an esm.sh fallback in the shelter builder.
- Each live tool is one Squarespace Code Block. The embed files are the paste. The demo files are the full pages.
- Numbers are rough estimates. A licensed engineer reviews and stamps the final design for the site.
- Quote forms post to a placeholder endpoint, `YOUR_EMAIL@example.com`. The phone on Start Here is `(555) 555-0100`. Neither one delivers a real message from this repo.

## GitHub Pages

This repo is ready to serve from the repository root. `index.html` is the gallery. `.nojekyll` keeps Pages from rewriting the files.

After this lands on `main`, turn Pages on:

1. Settings → Pages
2. Build and deployment → Deploy from a branch
3. Branch: `main`
4. Folder: `/ (root)`
5. Save

The gallery will be at `https://vikingundergrounds-dev.github.io/viking-shelters/`.

## License

All rights reserved, Viking Shelters. See [LICENSE](LICENSE).
