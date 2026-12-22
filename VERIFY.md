# Verify the package

Run `python3 -B -m unittest discover -s tests -v` (or `py -3 -B -m unittest discover -s tests -v` on Windows) in the source directory. These tests execute only the Python standard library and the inert instructional reference. They open no network, browser, provider, or agent.

Run `python3 -B tests/validate_package.py` to verify Markdown and HTML links, the self-contained skill frontmatter, the concept map, the original SVGs, and the neutral fixture boundaries. The optional skill uses no repository paths outside its own folder. If you have the official Agent Skills validator, also validate that isolated folder.

The [acceptance checklist](docs/ACCEPTANCE.md) separates source checks from unrun live tests. See [host commands](HOST_COMMAND.txt) and [rollback](ROLLBACK.md).
