# Palo Alto health assessment module

`template.json` is the current version 1.0.0 module used by the local NTK test app.
One vendor file contains both PAN-OS firewall and Panorama product settings.

Edit this file to maintain the checks, expected values and assessment policies.
Test changes in NTK before approving them for distribution. It requires the
NTK assessment engine version 2; this JSON file does not execute on its own.

This folder stores the module source. Uploading it does not publish an app release
or activate an automatic update for existing installations.

The module contains policy definitions only, with no customer data or credentials.
