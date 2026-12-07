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

## Saved designs and a ballpark estimate

`demo.html` shows a ballpark estimate on the 3D model. It updates as the design changes. **Save design** copies a private link that reopens that design. **Request a real quote** is off until an address is set, and it does not email or submit anything.

Preview from the repo root:

```
python3 -m http.server 8765
```

Then open `http://127.0.0.1:8765/tools/shelter-builder/demo.html`. Choose the Viking tunnel and skip to the 3D model.

The published prices are the Viking tunnel arch and SteelX, in [`prices.js`](prices.js), with the public page each one came from. Roofing, the entrance, the emergency exit, and Quonset kits are not given a public price. Those lines ask the customer to contact Viking Shelters for exact pricing. Saved-design storage and the quote address are in [`save-config.js`](save-config.js). Leave them blank and Save still works: the design is encoded in the link. A free Supabase database is optional; the SQL is [`supabase/designs.sql`](supabase/designs.sql). Do not put a service role key in the config.

[`shelter-picker-embed-v1117f.html`](shelter-picker-embed-v1117f.html) is unchanged. It is still the Squarespace paste, without this estimate.

## Live

The builder runs on [vikingshelters.com/start-here](https://www.vikingshelters.com/start-here).

## Quote form

The form endpoint is a placeholder: `https://formsubmit.co/ajax/YOUR_EMAIL@example.com`. The address in the script is `YOUR_EMAIL@example.com`. Submitting the demo does not deliver a quote.
