# ArrayLab

Run this in a Fedora terminal to start the workstation runner and a temporary Tailscale Serve tunnel.

    ~/Documents/Structured-Programming/ArrayLab/start

Choose a new temporary password when prompted. Use at least 12 printable ASCII characters without spaces. Keep this terminal open. Connect your phone to the same Tailscale network and visit the HTTPS address Tailscale prints. You may need to enable HTTPS in Tailscale or obtain Serve permission. Other authorized devices on that network may reach the password prompt. Keep this tool for personal use. Stop with Ctrl+C.

For Fedora only, run `python3 -I server.py` in this folder and visit http://127.0.0.1:8743. The launcher checks Python and NumPy inside Bubblewrap before accepting code. Each run starts fresh with temporary storage, a 10-second timeout, and limited output. No packages are installed by the launcher.

## Browser edition

Download ArrayLab.html and open the file directly in Chrome. It fetches Pyodide and NumPy from jsDelivr and runs code on the device. First startup needs internet. Some in-app file viewers block scripts or web workers. The example shown before your first run is a preview.

## Practice

Choose Reshape and press Run code. Change reshape(3, 4) to reshape(2, 6) and compare the row averages. Select Slicing and change :2 to 1:3 to take the middle two columns. Use the variable menu to compare arrays. Large arrays show the first 12 entries per axis. Enter one answer per line under Input before using input().

Drafts stay in this browser when storage is available. Save .py downloads a copy. Switching examples replaces the draft. Undo works during the current page session.

After editing page.html or runner.py, run python3 build.py to rebuild ArrayLab.html. PrismJS 1.30.0 is included under Prism-LICENSE.
