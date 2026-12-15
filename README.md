# ORC targets

Versioned destination specs for [ORC](https://github.com/layerai/orc): what each placement on each
network, store or channel accepts. The `orc` CLI fetches a pinned version of this repository and
records it in `orc.lock`; plugins can add or override specs for their own destinations.

> Status: early and private. The engine does not read these files yet, and **no spec here is
> verified**. Every file says `verified: false` until someone checks it against the destination's
> current documentation and records the source.

## A spec

One file per target, under `targets/<network>/`:

```yaml
version: orc-targets/v1
id: meta.reels
network: meta
placement: Reels
media: [video]
aspect_ratios: ["9:16"]
size: [1080, 1920]
verified: false
```

| Field | Meaning |
| --- | --- |
| `id` | The target id deliverables use, `network.placement` |
| `media` | `image`, `video`, `audio`, `playable`, `model` |
| `aspect_ratios`, `size` | Accepted shapes and the recommended pixel size |
| `duration` | `{ min, max }` in seconds, for timed media |
| `max_bytes` | File size limit |
| `safe_zone` | Insets, as fractions of the frame, that UI overlays cover |
| `text` | Text fields and their limits: `{ name: { hard, truncates } }` in characters. `hard` is where the destination rejects the text; `truncates` is where it is cut with "See more" |
| `verified` | `true` only with `sources` listing the documentation pages checked and the date |
| `sources` | `[{ url, checked }]` |

## Verifying a spec

1. Open the destination's current spec page.
2. Fill in or correct the fields, and add the page to `sources` with today's date.
3. Set `verified: true`.

Specs change often. A verified spec older than six months should be checked again.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). Every commit needs a DCO sign-off (`git commit -s`), and
everyone follows the [Code of Conduct](CODE_OF_CONDUCT.md). Report security issues privately, as
[SECURITY.md](SECURITY.md) describes.

## License

[Apache License 2.0](LICENSE). Copyright 2026 Layer AI, Inc.
