# Chrome browser names

When several Chrome profiles have the Claude extension, Claude sees them as "Browser 1", "Browser 2" and an ID.
This Claude Code plugin adds the Chrome profile's name each time Claude lists them.

Install:

    claude plugin marketplace add patgarcia/chrome-browser-names
    claude plugin install chrome-browser-names@chrome-browser-names

Then start a new session.

- It needs Python 3 (`python3`) and Google Chrome.
- It names only the browsers on the computer where Claude Code runs. Others show as "not found on this computer".
- It searches the extension's own files for the ID and reports only the profile name. It changes nothing.
- It relies on where Chrome and the extension keep their files, so an update of either can break it. Then the names are missing and nothing else changes.
- Tested on macOS. The Windows and Linux paths are written but untested.

This is an unofficial plugin, not made by Anthropic. MIT license.
