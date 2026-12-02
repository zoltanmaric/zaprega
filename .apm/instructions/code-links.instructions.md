---
description: Link to code in chat.
applyTo: "**"
---

When citing code in chat, link to the same file and line in the chat app’s local editor, on GitHub, and in PyCharm. Use the cited checkout for both editor links and a commit permalink for GitHub. If the cited code has not been pushed, give both editor links and say the GitHub version is unavailable.

Use a PyCharm link when the chat renders it as clickable and the OS can open it. In Codex on macOS, where `pycharm://` renders as plain text, give a copyable `open 'pycharm://open?file=<percent-encoded absolute path>&line=<one-based line>'` command alongside the local editor and GitHub links.
