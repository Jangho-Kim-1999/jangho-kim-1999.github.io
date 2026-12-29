# Jangho Kim

Personal website for my robotics research and engineering projects at DGIST. The site includes six project pages, publication references, videos and a public CV.

## Preview

Open `index.html` in a browser or run `python3 -m http.server 8000` in this directory and visit <http://localhost:8000/>.

## Update

- Edit the project descriptions, publication metadata, news and biography in `build.py`, then run `python3 build.py`. It uses the Python standard library and regenerates the seven HTML files.
- Edit the layout and interactions directly in `style.css` and `site.js`. Keep media in `assets/` and the public CV at `Jangho-Kim-CV.pdf`.
- Check the rendered pages locally and commit the updated HTML with the source. No server or build service is required at runtime.

## Publish

The user site repository is `Jangho-Kim-1999/jangho-kim-1999.github.io`. In Settings → Pages, select **Deploy from a branch**, **main** and **/ (root)**. Keep `.nojekyll` and `index.html` in the repository root. The default site address is <https://jangho-kim-1999.github.io/>.
