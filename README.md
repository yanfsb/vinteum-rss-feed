# Vinteum RSS directory

A small, community-maintained directory of blogs by people at Vinteum. The source of truth is [`blogs.txt`](blogs.txt); GitHub Actions validates it, generates an OPML 2.0 file, and deploys that file to GitHub Pages.

## Subscribe

After GitHub Pages is enabled for this repository, import `https://<OWNER>.github.io/<REPOSITORY>/vinteum.opml` into your RSS reader. The exact address is shown by the deploy workflow. Readers subscribe to each blog directly; this project does not copy or aggregate post content.

## Add a blog

Add one line to `blogs.txt` in this format:

```text
Name|https://blog.example/|https://blog.example/feed.xml
```

Use a verified RSS or Atom feed URL. Commit and push the change to `main`; the workflow runs tests, regenerates the OPML, and deploys the updated file. The generator rejects malformed entries and duplicate feed URLs. It does not make network requests to feeds during deployment, so temporary outages do not block publishing.

## Local development

Requires Python 3; no third-party dependencies are needed.

```sh
python -m unittest discover -s tests -v
python scripts/generate_opml.py
```

The generated file is `site/vinteum.opml` and is intentionally not tracked; Actions builds it from the registry.

## Feed discovery follow-up

These sites were supplied but did not have a feed URL verified during initial discovery: `imchris.me`, `harlock.xyz`, `satsfy.xyz`, and `joaozinho.dev` (uncertain); `edil.com.br` and `victorandre957.github.io/personal_blog` (not found among checked endpoints). Confirm with their owners before adding feeds.
