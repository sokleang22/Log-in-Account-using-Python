# Creator Studio Login / Dashboard

A small browser based creator dashboard preview. It uses fictional profile statistics and does not connect to TikTok.

## Preview locally

With Python installed, run this from the project folder:

```powershell
py -m http.server 8000
```

Then open <http://localhost:8000>. Preview login: `demo` / `python123`.

The login is only a front end demo, so it is not secure authentication and should not be used for real accounts.

## Share online

Upload `index.html` to a static site host (for example, Netlify Drop or GitHub Pages) to get a public link people can open. No Python server is needed for the hosted page.

`app.py` is the original Tkinter desktop version.
