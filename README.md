# Which Browser

When several Chrome profiles have the Claude extension, Claude sees them as "Browser 1", "Browser 2" and an ID.
This Claude Code plugin adds the Chrome profile's name each time Claude lists them, so you can tell which is which.

Install:

    claude plugin marketplace add patgarcia/which-browser
    claude plugin install which-browser@which-browser

Then start a new session.

## What it runs and reads

One Python script, `scripts/browser_names.py`, runs after Claude's `list_connected_browsers` tool and at no other time. It reads:

- the browser IDs in that tool's answer
- Chrome's `Local State` file, for the profile names
- the Claude extension's storage folder in each Chrome profile, only to see which one contains each ID. That folder can also hold the extension's sign-in data. The script looks for the ID and nothing else, and never prints, copies or saves what is in those files

It gives Claude the profile name for each ID, so the names become part of your conversation. It makes no network requests of its own, stores nothing and changes nothing.

## Good to know

- It needs Python 3 (`python3`) and Google Chrome.
- It names only the browsers on the computer where Claude Code runs. Others show as "not found on this computer".
- It relies on where Chrome and the extension keep their files, so an update of either can break it. Then the names are missing and nothing else changes.
- Tested on macOS. The Windows and Linux paths are written but untested.

This is an unofficial plugin for use with Google Chrome™. It is not made, endorsed or sponsored by Anthropic or Google.
Google Chrome is a trademark of Google LLC. MIT license.
