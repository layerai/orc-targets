# Contributing to ORC targets

This repository follows the [ORC contributing guide](https://github.com/layerai/orc/blob/main/CONTRIBUTING.md):
the same Code of Conduct, pull request process and [DCO](https://developercertificate.org/) sign-off
(`git commit -s`). What is specific here:

## Adding or correcting a spec

- One file per target under `targets/<network>/`, with an `id` of the form `network.placement`.
- Every value must come from the destination's own current documentation. Add each page you
  checked to `sources` with the date, and set `verified: true` only then.
- If documentation disagrees with what a destination actually accepts, record what it accepts and
  say so in a comment, with how you tested it.
- Never guess a limit. Leave a field out rather than fill it with a value you have not checked.

## License

By contributing, you agree that your contributions are licensed under the [Apache License 2.0](LICENSE).
