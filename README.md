# WhySea / YuCee Studios — Portfolio

## Deploy (Netlify)
1. Drag this whole folder into Netlify's "Deploy manually" drop zone, or
   push it to a GitHub repo and connect that repo in Netlify.
2. Netlify auto-detects the contact form because of `data-netlify="true"`
   in `index.html`. No extra config needed.
3. Site settings → Forms → Form notifications → Email notification →
   add yc.studios99@gmail.com so you get pinged on every submission.

## Swap the headshot
Replace `assets/headshot.jpg` with a new file of the same name, same
aspect ratio (square works best — the site crops it into a circle).
That's it, no code changes.

## Add / edit / remove a Proof of Work project
Open `index.html`, search for `var projects = [`. Each project is one
object: `cat`, `title`, `hue` (fallback gradient color), `img` (path to
a real file once you have one), `desc` (shown on hover, truncated, and
in full when the tile is clicked). Add an object to add a project,
delete one to remove it.

## Watermark real images before uploading
```
pip install Pillow --break-system-packages
python3 scripts/watermark.py ./your-raw-folder ./assets/work
```
Run it once per batch — it processes every image in the folder in one
pass. See `scripts/watermark.py` for options (`--opacity`, `--mode`).

## Analytics
Uncomment the Cloudflare Web Analytics `<script>` tag near the top of
`index.html` and paste in your token from a free account at
dash.cloudflare.com. Free, no cookie banner required.

## Next step: admin portal
For a real password-protected editing UI (swap images, edit projects,
no code) look at Decap CMS — free, git-based, sits at `/admin` on your
own domain. Worth scoping as its own build once the site is live.
