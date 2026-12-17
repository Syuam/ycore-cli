# ycore-cli

Generate Codex, OpenClaw and Claude Code examples offline for your own HTTPS provider. Python 3.9+, standard library only. Maintained by ycore-api.

Run `python3 ycore.py init --base https://example.org --model your-model`. Review files under ycore-examples before merging. Use --out to choose a directory. Existing examples are renamed with a timestamped .bak suffix. Rename the backup to restore. Configure credentials separately.

Run `python3 ycore.py check --base https://example.org` in a trusted terminal. Confirm the destination before entering a limited key. The command requests only /v1/models, refuses redirects and never writes keys to disk. List access does not prove inference access. Use `py -3` on Windows. Tests run with `python3 -m unittest`.
