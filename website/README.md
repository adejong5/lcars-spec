# Website

The look and the scripts of the documentation website. The words are not here: every page is made from
the Markdown files in this repository, so changing a file changes its page.

## See it on your own computer

It needs Python 3 and nothing else.

```text
python3 tools/website.py
python3 -m http.server --directory _site
```

Then open `http://localhost:8000`. Run the first command again after each change.

## What is here

| File | What it is for |
|---|---|
| `home.html` | The home page |
| `home.json` | The markers on the home page's screen: the rule each one shows, and its place in percent |
| `workbench.html`, `workbench.js` | The workbench. Its limits come from [`tokens/`](../tokens/README.md), apart from those of text and touch size |
| `site.css`, `site.js` | The look of every page, the search and the filters |
| `fonts/` | Antonio and Public Sans, each with its license |

## Colors

Every page uses one palette, set at the top of `site.css`. It is based on the three uniform colors, and each
has the same job everywhere. The values were chosen for this website and are not measured from the shows.

| Color | Used for |
|---|---|
| Sciences blue, a teal | The band at the top of a page, links, and what is selected |
| Operations gold | Markers, the main button, and *should* |
| Command red | *Must*, and a size that fails its rule |

## How it is published

`.github/workflows/website.yml` checks the website on every pull request, and publishes it when a change
reaches `main`. Publishing needs the source in the repository's Pages settings to be "GitHub Actions".

## When you add a page

A new file that is linked from its folder's `README.md` gets a place in the menu. A new chapter in `spec/`
also needs its name in `CHAPTERS` or `MORE`, in `tools/website.py`.
