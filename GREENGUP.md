# GreengUP (Android)

GreengUP Android is a fork of [RikkaHub](https://github.com/rikkahub/rikkahub),
rebranded for the GreengUP project. Application name: GreengUP.
Application ID: `cd.cc.greengup` (debug builds: `cd.cc.greengup.debug`).

## License

This project is licensed under the GNU Affero General Public License v3.0
(AGPL-3.0), the same license as upstream RikkaHub. See [LICENSE](LICENSE)
for the full text. Upstream copyright and license notices are retained.

## Backend

GreengUP web/backend: https://greengup.cc.cd
Model provider API keys (BYOK) are stored only on the device; the server
does not store them.

## Build

Debug APKs are built in GitHub Actions (`.github/workflows/greengup-build.yml`)
with a placeholder `google-services.json` (no real Firebase project).
Launcher icons are generated at build time from `tools/greengup/logo.jpg.b64`
by `tools/greengup/generate_icons.py`.
