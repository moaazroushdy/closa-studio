---
name: image-harvest
description: Get a generated image off a website at its native resolution when the site only offers a viewer. Covers the share-link-plus-asset-URL pattern with Google's =s0 suffix, canvas export through page evaluation with chunked transfer, viewport-sized screenshots as the fallback, and the routes that do not work. Use whenever an image was generated in a browser session and the file has to end up on disk unmodified.
---

# Image harvest — pull the real file, never a picture of it

An image that lives in a web page is not a file. The page shows a `blob:` URL, a
viewer, or a scaled preview, and the download button writes to the browser's own
disk, which an agent driving a remote browser cannot read. This skill is the
order of attempts that actually returns bytes at native resolution.

**Measure first, then export.** Read `naturalWidth` and `naturalHeight` of the
image element and keep those two numbers. Every method below is verified against
them at the end. A file whose pixels do not match them is wrong, whatever it
looks like.

## Order of attempts

1. **Canvas export through page evaluation** — best quality, works on any site
   that renders the image, needs no public link and leaves nothing behind.
2. **Share link plus the asset URL inside it** — when evaluation is unavailable.
   Creates a public link, so it is revoked in the same pass.
3. **Viewport-sized screenshot** — last resort, only when the viewport can be
   made at least as large as the image.

## 1. Canvas export (preferred)

With page evaluation available:

```js
const im = [...document.querySelectorAll('img')].find(i => i.naturalWidth > 400);
const c = document.createElement('canvas');
c.width = im.naturalWidth; c.height = im.naturalHeight;
c.getContext('2d').drawImage(im, 0, 0);
window.__d = c.toDataURL('image/png');       // keep it on the page
return window.__d.length;
```

`toDataURL` on a photo runs to millions of characters — 4.19 million for a
941x1672 PNG. It will not come back through a normal tool result. Pull it in
slices, keeping every byte out of the conversation:

```
S=0; STEP=100000; TOTAL=<length from above>
while [ $S -lt $TOTAL ]; do
  E=$((S+STEP)); [ $E -gt $TOTAL ] && E=$TOTAL
  out=$(<evaluate> "return window.__d.slice($S,$E);" | jq -r '.content // ""')
  printf '%s' "$out" >> /tmp/b64.part
  S=$E
done
```

Then strip the `data:image/png;base64,` prefix and decode:

```python
s = open('/tmp/b64.part').read(); b = s[s.find('base64,')+7:]
open('/tmp/out.png','wb').write(__import__('base64').b64decode(b))
```

Verify: open the file, check the format and that its pixel size equals the
`naturalWidth`/`naturalHeight` measured first. 100 KB slices at this rate take
seconds, not minutes.

Use `toDataURL('image/jpeg', 0.95)` only if the PNG is too large to move; say so,
because it is a re-encode and not the original bytes.

## 2. Share link plus asset URL (Google / Gemini)

Verified 2026-12-21 on a Gemini-generated 9:16 frame.

1. On the image: `...` menu → **Share** → the link is created at once
   (`share.gemini.google/<id>`).
2. Fetch the share page and take the single `lh3.googleusercontent.com/gg/...`
   URL out of its HTML. There is exactly one, and the page's own `<img>` is a
   `blob:` URL that is useless outside the tab. The `og:image` meta is a generic
   Gemini thumbnail — ignore it.
3. Fetch that URL **with `=s0` appended**. Plain gives a 288x512 thumbnail;
   `=s0` (or `=d`) gives the native file. For the EP014 frame that was
   **756x1344 JPEG, ~205 KB**.
4. **Revoke immediately** at `gemini.google.com/sharing`, before doing anything
   else with the file, and verify from outside that the page no longer carries an
   asset.

OpenAI has no equivalent: on a ChatGPT image there is no `files.oaiusercontent.com`
URL anywhere in the DOM, only a `blob:` URL, so the share page yields no asset
URL to fetch. Use canvas export there.

## 3. Viewport-sized screenshot (fallback)

A screenshot is viewport pixels. It is only faithful when the viewport is at
least as large as the image and the image is shown at 100%. Set the viewport
first, open the image so it fills the tab, then capture. State the resolution it
came out at and compare it with `naturalWidth`/`naturalHeight`; if they differ,
it is a resized capture and must not be reported as the file.

## What does not work — do not spend a pass on these

- **Reading the browser's clipboard.** `navigator.clipboard.readText()` in a
  remote browser hangs on a permission prompt that never appears, and there is no
  ctrl+V (key press takes named keys only). "Copy link" therefore produces a link
  nobody can read.
- **The browser's download directory.** A site's Download button writes to the
  browser's own disk. No agent-facing action reads that disk back; the only file
  actions are upload (into the browser) and screenshot (out of it).
- **The `src` attribute on the image element.** It is a `blob:` URL in both
  Gemini and ChatGPT.
- **`og:image`.** A generic site thumbnail, not the content.
- **The upload input as a bridge.** Drive's upload input takes files from the
  agent's workspace, not from the browser's disk, so it cannot launder a
  downloaded file into the cloud.

## Rules that come with it

- **A public share link is public.** Create it, pull the file, revoke it in the
  same pass, and verify the revocation from outside. Never leave one behind, and
  never create one without pulling in the same session.
- **Revoking kills the page, not the CDN.** The direct asset URL can keep
  resolving from cache after revocation. Say so rather than claiming the file is
  unreachable.
- **Do not delete a user's chats** to chase a CDN copy unless they ask for it.
- **Record the provenance** next to the file: which site, which model, the native
  size, and whether it is the original bytes or a re-encode.
- **Do not upscale.** If the harvested file is smaller than the delivery needs,
  use it as a reference and build the production asset on the route that
  produces the larger file.

## Which engine, and the identity gate

**Gemini (his account) is the primary image engine**, because it holds her face. ChatGPT is a
fallback only, and a ChatGPT frame is usable only after the identity comparison in
`skills/closa-story-craft/IDENTITY-LOCK.md` passes: a native-pixel side-by-side against
`characters/yusra/yusra-ref-face.jpg`, reviewed by a named reviewer, with the verdict recorded
next to the file. There is no face-match score in this pipeline and none is claimed. A frame
that drifts is rejected, not accepted as close enough.

So the harvest order is: generate in Gemini, harvest it, and stop. Only when Gemini is
unavailable does ChatGPT run, and then the identity check runs before anything is built on
the frame.
