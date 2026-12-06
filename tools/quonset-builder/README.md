# Quonset designer

The earlier tunnel designer, before the shelter builder combined the Viking tunnel and the Quonset in one picker.

Set the length, lay out rooms, walk the build layers, and look at a rough SteelX count. `combined.html` is the full standalone page. `index.html` is the earlier page. The `.js` and `.css` files are the modules `mkcombined.py` stitches into that page.

![Quonset model in the current shelter builder](../shelter-builder/screenshots/builder-v1117e-desktop-quonset-3d-after-skip-1125.jpg)

The hillside model above is the current Quonset, which ships in the shelter builder. This folder is the designer that came first.

## Run it

Open [`combined.html`](combined.html).

Open [`index.html`](index.html) for the earlier four-tab page. It loads its script inline, not from the module files.

The 3D view loads Three.js from a CDN and needs a network connection.

`mkcombined.py` rebuilds `combined.html` from `index.html` plus local modules. A few of those modules (and an older backup it used to read) are not in this public repo. They are already compiled into `combined.html`. Run the script only if you still have those files.

## Live

The Quonset visitors use today is on [vikingshelters.com/start-here](https://www.vikingshelters.com/start-here). The company home is [vikingshelters.com](https://www.vikingshelters.com).

## Quote form

The form endpoint in `combined.html` is a placeholder: `https://formsubmit.co/ajax/YOUR_EMAIL@example.com`. The address is `YOUR_EMAIL@example.com`. Submitting the demo does not deliver a quote. `index.html` only opens a mail draft to that same placeholder address.
