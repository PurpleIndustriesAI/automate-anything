# Contributing

Useful contributions are small and easy to verify: a clearer question, a synthetic regression, a safer handoff, or a reproducible documentation fix.

1. Explain the user problem and proposed change. State what evidence would show it works.
2. Use fabricated examples and stay inside the [execution contract](docs/EXECUTION_CONTRACT.md). Keep actual user data, account details, logs, keys, Windows profiles, and local paths out of files, fixtures, screenshots and commit metadata.
3. Run [local verification](VERIFY.md), update the [changelog](CHANGELOG.md), and keep the [index](INDEX.html) and [map](wiki/Automate_Anything.canvas) aligned.
4. Document the model used and include implementation notes suitable for Qwen 4 35B when changing model guidance. State independent review and actual test scope separately.
5. Do not add a default workflow that runs code on a remote service. GitHub Actions are out of scope. New runtime integrations, external communications and access changes need separate review.

The maintainer can accept contributions under the [MIT license](LICENSE). Do not include content that you cannot license. For security concerns follow [the reporting guide](SECURITY.md) instead of sharing sensitive examples.
