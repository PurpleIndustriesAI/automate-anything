# Version and release policy

`VERSION` is the proposed source version. Use semantic versioning for published tags after review. A source archive, a release tag, a signed installer, and a verified device installation are separate stages.

For a source release, verify the exact tree, original license and notices, optional skill portability, and all files included in the manifest. Check that no private data, secret patterns, unsafe instructions, deployment paths, or private transfer receipts are present. Run the isolated tests and verify the publication destination. Do not tag or publish simply because a candidate exists.

For native integration, add independent build and signing evidence, OS-specific acceptance, and rollback checks. Automatic GitHub Actions are not part of the project. A Linux source test does not verify macOS, Windows or DeskDive behavior.

See [version notes](../CHANGELOG.md), [verification](../VERIFY.md), and [security](../SECURITY.md).
