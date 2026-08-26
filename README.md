# 🎈 Blank app template

A simple Streamlit app template for you to modify!

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://blank-app-template.streamlit.app/)

### How to run it on your own machine

1. Install the requirements

   ```
   $ pip install -r requirements.txt
   ```

2. Run the app

   ```
   $ streamlit run streamlit_app.py
   ```

---

## Picanha da Nove

A static one-page site for Picanha da Nove, a churrascaria in Jundiai/SP, built with the `frontend-design` and `ui-ux-pro-max` Claude Code skills installed in `.claude/skills/`.

Files: `index.html`, `css/style.css`, `js/main.js` — no build step, no dependencies beyond Google Fonts.

Address, phone, hours and menu prices are the real ones and live in `index.html`; update them there when they change.

After editing `css/style.css` or `js/main.js`, run:

```
$ python3 scripts/bump-assets.py
```

It stamps the `?v=` on those links with a hash of their contents. Skipping it
lets a browser pair new markup with a cached stylesheet, which shows up as a
broken layout rather than an obvious cache problem.

To preview locally:

```
$ python3 -m http.server 8000
```

Then open `http://localhost:8000`.
