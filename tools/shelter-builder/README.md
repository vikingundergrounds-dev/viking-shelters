# 3D shelter builder

Pick a shelter, walk around it, and send a quote request.

The Viking tunnel is a 12 ft steel arch, buried in a hillside. The Quonset is the wider half-round hut, from 16 ft up. Both show a rough layout, SteelX boxes, and an emergency exit. The model is here so a visitor can see how a shelter goes together.

![Shelter chooser](screenshots/builder-v1117e-desktop-picker-1125.jpg)

![Viking tunnel in 3D](screenshots/builder-v1117e-desktop-viking-3d-after-skip-1125.jpg)

## Run it

Open [`demo.html`](demo.html) in a browser. That is the full page.

[`shelter-picker-embed-v1117f.html`](shelter-picker-embed-v1117f.html) is the Squarespace embed. Paste that whole file into one Code Block.

`src/v1117f-viking.html` and `src/v1117f-quonset.html` are the two builder pages inside the picker. `build_v1117f.py` and `qa_v1117f.py` produced this version. They expect earlier files that are not in this public repo. The HTML here is the finished build.

The 3D view loads Three.js from a CDN. It needs a network connection. A local static server, or GitHub Pages, is the reliable way to see the model.

## Live

The builder runs on [vikingshelters.com/start-here](https://www.vikingshelters.com/start-here).

## Quote form

The form endpoint is a placeholder: `https://formsubmit.co/ajax/YOUR_EMAIL@example.com`. The address in the script is `YOUR_EMAIL@example.com`. Submitting the demo does not deliver a quote.
