# MIG Audit & Consulting — website (EN / ES / FR)

Static site, no build tools needed to host it.

    index.html          English
    es/index.html       Español
    fr/index.html       Français
    legal.html, es/legal.html, fr/legal.html
    assets/             css, js, fonts (Tenor Sans + Manrope, self-hosted), images
    content.py          all wording (EN / ES / FR) — edit text here
    build.py            optional: regenerates the 6 HTML files from content.py

## Deploy on GitHub Pages
1. Push this folder to a GitHub repo (keep the structure as-is).
2. Settings → Pages → Deploy from branch → `main` / `(root)`.
3. Custom domain (migaudit.com): add it under Settings → Pages and point your DNS there.

## Forms (contact + newsletter)
Both post through FormSubmit to andrewinfantino@gmail.com. FormSubmit can take
up to ~30 seconds to answer, so the forms show a "sending" message while they wait.
- The very first submission after deploying triggers an activation email from
  FormSubmit to andrewinfantino@gmail.com. Click the link in it once; after that
  every message is delivered. Check spam if it does not arrive.
- Forms only work from the hosted site (https://…), not when opening the HTML file from your computer.

## Editing text
Change the wording in `content.py` (EN/ES/FR blocks), then run `python3 build.py`.
Colours are variables at the top of `assets/css/style.css` (#701c2c maroon, #c6869d rose).
