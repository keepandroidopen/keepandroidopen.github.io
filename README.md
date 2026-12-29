# Keep Android Open

**Keep Android Open** is a [community advocacy website](https://keepandroidopen.org) fighting against Google's 2025 developer verification mandate, which will require all developers to be registered with Google.

## Purpose

Launched in direct response to the Google announcement, the site defends Android's core promise: an open platform where anyone can build, share, and install apps without centralized gatekeeping.
It aims to inform on the impacts on consumers, developers, states and coordinate resistance.

## Contributing

1. Identify [issues](https://github.com/keepandroidopen/keepandroidopen.github.io/issues).  
2. Fork this repository.
3. Make the changes.
4. Create a pull request.

## Running the site locally

This is an Astro site. After checking out your fork locally, install the dependencies and start the development server as described in the [docs](https://docs.astro.build/en/develop-and-build/#start-the-astro-dev-server):

```sh
npm ci
npm run dev
```

The site should run locally and be browsable at [http://localhost:4321/](http://localhost:4321/).

## Writing for Keep Android Open

Follow the [Google developer documentation style guide](https://developers.google.com/style) for site copy. Write for someone who wants to know what happens when they install an app. Give the answer first, explain technical terms when you need them, and link to the source for policy details. Distinguish changes that have taken effect from plans Google has announced. Keep quotations in the author's words.

## Translations

All translatable strings live in YAML files under [`src/i18n/locales/`](https://github.com/keepandroidopen/keepandroidopen.github.io/tree/main/src/i18n/locales/). The English source is [`en.yaml`](https://github.com/keepandroidopen/keepandroidopen.github.io/blob/main/src/i18n/locales/en.yaml).

The rollout banner changes when the announced policy changes. Update `rollout_status` and `banner_close` in the locale files and the [Mongolian embed](src/i18n/banner/mn.yaml). Run `python3 generate_banner.py` with PyYAML installed to refresh the standalone [banner](public/banner.js). CI checks that the generated messages match. The [FAQ layout](src/layouts/Faq.astro) holds the source links and the last review date (`reviewed`, in `YYYY-MM-DD` format). Rollout dates are part of the FAQ answers in the locale files, so update them there and change `reviewed` when you recheck the sources.

### Updating an existing translation

1. Open the locale file (e.g. `src/i18n/locales/fr.yaml`) in a fork.
2. Each commented-out key shows the English value. Uncomment it and replace the English text with your translation.
3. Use markdown for formatting: `**bold**`, `*italic*`, `[link text](url)`. Do not use raw HTML tags.
4. Keep YAML quoting intact: use double quotes for values with special characters, or `>-` for long values.
5. Validate your file at <https://onlineyamltools.com/validate-yaml>.
6. Submit a pull request.

### Adding a new language

1. Add the language code and label to [`src/i18n/config.ts`](https://github.com/keepandroidopen/keepandroidopen.github.io/blob/main/src/i18n/config.ts).
2. Copy an existing locale file (e.g. `de.yaml`) to `src/i18n/locales/{code}.yaml` and translate the values.
3. Submit a pull request.

> [!IMPORTANT]
> Translations MAY be drafted with the assistance of a machine translation tool or LLM, but they MUST be reviewed and submitted by a native speaker of the target language. We do not accept unreviewed machine translations. Fluency, natural phrasing, and cultural accuracy matter.

## License 

[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) – free reuse.
