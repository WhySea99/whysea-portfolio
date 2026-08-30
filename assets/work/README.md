# Proof of Work images

Drop real project stills here (e.g. `favrei-01.jpg`, `island-gyal-cover.jpg`).

Then open `index.html`, find the `projects` array inside the `<script>` tag,
and set the `img` field for that project to the filename:

    { cat: "UI/UX Design", title: "FAVREI Mobile App", hue: "134,42%,14%",
      img: "assets/work/favrei-01.jpg",
      desc: "..." }

Leave `img: ""` to keep the gradient placeholder for any project you
haven't shot/exported yet.

Run real images through `scripts/watermark.py` first if you want the
piracy-protected version baked in before they go live.
