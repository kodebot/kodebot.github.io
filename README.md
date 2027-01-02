# kodebot learning portal


## Run locally
`hugo server -D`

`-D` includes draft documents as well

## Publish
`hugo --cleanDestinationDir` generates the site into the `docs` folder and removes stale files from it.

Commit the generated `docs` together with the source changes; GitHub Pages serves `docs` from master.
Create a pr to merge into master to publish the changes.

The site needs Hugo 0.146 or later (`brew install hugo`) and is built with 0.162.1.
There is no theme: templates are in `layouts` and styles in `assets/css`.

## How to create new blog post

`hugo new blog\<year>\<blog-title-in-kebab-case>\index.md`

Example:
`hugo new blog\2021\what-is-cardano-and-ada\index.md`

Note: This will ensure each post has its own folder with necessary images, attachments, etc


## How to publish or update a book

Books are self-contained HTML files kept at `static/books/<slug>/index.html`.
The build serves each one at `/books/<slug>/` unchanged, apart from the site's favicon, a "Kodebot / Books" link
at the top of its sidebar, and a button beside the link that hides the sidebar, with another at the top left of the page
to bring it back (see `layouts/books/page.html`). The link goes inside the book's `<div class="masthead">` and
the buttons need its `<aside class="sidebar">`; the build warns about a book that lacks either.
With the sidebar hidden, the text may be wider by the sidebar's width: the script reads the book's own `max-width`
for `main` and `.ch` from its styles and adds `--sidebar` to each, so the right edge of the text stays where it was.
Each book remembers in the browser whether its sidebar was hidden. Below 860px wide the buttons are not shown,
as the book's own Contents button already opens and closes the sidebar there.
The books are unlisted: the site menu, home page and 404 page do not link to them, `/books/` and every book carry
`<meta name="robots" content="noindex, nofollow">` (`layouts/_partials/head.html` for the Books page, `book-head.html` for the books),
and the Books page is left out of the sitemap (`build: list: never` in its front matter). The Books page at `/books/` still lists
them all from the `books` front matter in `content/books/_index.md`, for readers who know the address. The repo is public,
so this hides the books from search and browsing; it does not make them private.

To update *Leading a Java Team: The Yard* (unlisted: served at `/books/java-team-lead/` but deliberately absent from
`content/books/_index.md`, so it appears on neither the Books page nor the home page, and the book template keeps it out
of lists, feeds and the sitemap):

1. In the book repo (`java-team-lead`), run `python3 scripts/check.py`, `bash scripts/build.sh`, render the Mermaid
   diagrams to `dist/svgs.json` (`scripts/render-server.py` plus `scripts/render-diagrams.html?save` in a browser)
   and run `python3 scripts/build-site.py`
2. Copy `dist/index.html` and `dist/cover.svg` to `static/books/java-team-lead/`
3. Run `hugo --cleanDestinationDir` to regenerate `docs`, then commit and push

To update *Java for C# Developers* and its sibling *The Order Service: Java and Spring Boot in depth*
(one build writes both; links between them point at each other's page here, so publish both together):

1. In the book repo (`dotnet2java`), run `python3 build.py`
2. Copy `dist/handbook.html` to `static/books/java-for-csharp-developers/index.html`,
   `dist/in-depth.html` to `static/books/java-spring-boot-in-depth/index.html`, and the files in
   `dist/downloads/` to `static/books/java-spring-boot-in-depth/downloads/` (the team guides' PDF,
   Markdown and Confluence downloads, which the in-depth book links to)
3. Run `hugo --cleanDestinationDir` to regenerate `docs`, then commit and push

To update *One Server, Three Languages*:

1. In the book repo (`rust-book`), run `make verify` and `python3 build.py`, then `python3 tools/cover.py`
2. Copy `dist/handbook.html` to `static/books/c-go-rust/index.html` and `dist/cover.svg` to `static/books/c-go-rust/cover.svg`
3. Run `hugo --cleanDestinationDir` to regenerate `docs`, then commit and push

To update *From Docker to Kubernetes*:

1. In the book repo (`quick-guide-to-docker-kubernetes`), render the Mermaid diagrams to `dist/svgs.json`
   (an array of SVG strings in book order; see `scripts/build-site.py` for how) and run `python3 scripts/build-site.py`
2. Copy `dist/index.html` to `static/books/from-docker-to-kubernetes/index.html`
3. Run `hugo --cleanDestinationDir` to regenerate `docs`, then commit and push

To update *DDD and Microservices: The Atlas*:

1. In the book repo (`dddms`), run `scripts/check.sh` and `scripts/build.sh`, then start `python3 scripts/render-server.py`
   and open `http://localhost:8765/scripts/render-diagrams.html?save` in a browser to write `dist/svgs.json`
2. Run `python3 scripts/build-site.py` and copy `dist/index.html` and `dist/cover.svg` to `static/books/ddd-and-microservices/`
3. Run `hugo --cleanDestinationDir` to regenerate `docs`, then commit and push

To update *System Design: The Depot*:

1. In the book repo (`system-design`), run `scripts/check.sh` and `scripts/build.sh`, then start `python3 scripts/render-server.py`
   and open `http://localhost:8765/scripts/render-diagrams.html?save` in a browser to write `dist/svgs.json`
2. Run `python3 scripts/build-site.py` and copy `dist/index.html` and `dist/cover.svg` to `static/books/system-design/`
3. Run `hugo --cleanDestinationDir` to regenerate `docs`, then commit and push

To update *Software Architecture: The Town Plan*:

1. In the book repo (`software-architecture`), run `scripts/check.sh` and `scripts/build.sh`, then start `python3 scripts/render-server.py`
   and open `http://localhost:8765/scripts/render-diagrams.html?save` in a browser to write `dist/svgs.json`
2. Run `python3 scripts/build-site.py` and copy `dist/index.html` and `dist/cover.svg` to `static/books/software-architecture/`
3. Run `hugo --cleanDestinationDir` to regenerate `docs`, then commit and push

To update *Maintainable Playwright Tests*:

1. In the book repo (`playwright-book`), run `scripts/check.sh`, `scripts/build.sh`, `node scripts/render-diagrams.mjs`
   and `python3 scripts/build-site.py`
2. Copy `dist/index.html` and `dist/cover.svg` to `static/books/maintainable-playwright-tests/`
3. Run `hugo --cleanDestinationDir` to regenerate `docs`, then commit and push

To update *Computer Networks: The Sorting Office*:

1. In the book repo (`network-for-se-devops`), run `scripts/check.sh`, `scripts/build.sh` and `scripts/render.sh`
   (headless Chrome writes `dist/svgs.json`; or start `python3 scripts/render-server.py` and open
   `http://localhost:8765/scripts/render-diagrams.html?save` in a browser)
2. Run `python3 scripts/build-site.py` and copy `dist/index.html` and `dist/cover.svg` to `static/books/computer-networks/`
3. Run `hugo --cleanDestinationDir` to regenerate `docs`, then commit and push

To add another book, put its HTML at `static/books/<slug>/index.html` with a cover image beside it,
and add an entry to `books` in `content/books/_index.md`.


## Videos

The Videos page and the home page's "Latest videos" are read from the kodebot YouTube channel's RSS feeds when the site is built,
so rebuild and publish to pick up new uploads. Feeds are cached for 10 minutes; `hugo --cleanDestinationDir --ignoreCache` forces a refetch.

To show another playlist, add its id to `playlists` in `content/videos/_index.md`; the order there is the order on the page.
Each YouTube feed returns at most 15 videos: the latest uploads for the channel, and the first 15 in playlist order for a playlist,
so a longer playlist shows those plus a "See all on YouTube" link.
If a feed can't be fetched the build still succeeds with a warning, and that playlist is left out.


## How to write consistently
Use `h3` (###) onwards for subtitles 
Always create a folder per post and keep all local files in the folder

Shortcodes available in content:
* `{{% notice warning %}}...{{% /notice %}}` for a callout: `note`, `info`, `tip` or `warning`
* `{{% img "image.png" "caption" height width %}}` for an image in the post folder
* `{{% colorbtn href="https://..." icon="fab fa-youtube" %}}Watch video{{% /colorbtn %}}` for a link button
* `{{< youtube VIDEO_ID >}}` for an embedded video


## Troubleshooting
1. if you have problem with using variable and want to see what is in it use `{{ .VARIABLE | jsonify}}`. This will print the variable and its value as json on the page


## Book digests (unlisted)

`static/book-digest/` (mirrored to `docs/book-digest/`) is generated by `publish_site.py` in the kodebot vault's
`.claude/skills/kodebot-digest/scripts/`, never edited by hand: it is served at `/book-digest/`, carries `noindex`, and is
linked from nowhere on this site. Rerun the script whenever a digest changes, then commit and push. The repo is public,
so the path is unlisted, not private.

## Learning path (unlisted)

`static/learning-path/` (mirrored to `docs/learning-path/`) is generated by `tools/learning-path/build.py`, never edited by hand.
It is served at `/learning-path/`, carries `noindex`, and is linked from nowhere on this site. Each topic page holds a guide
for an AI tutor, so its link can be given to any AI; `plan.txt` beside each page is the same text without HTML.
To change a session, edit its line in `tools/learning-path/<topic>.txt`, run `python3 tools/learning-path/build.py`, commit and push.
The build stops if a linked digest chapter does not exist.
Videos are in `tools/learning-path/videos.txt`, one line each, tied to a session by its name.
