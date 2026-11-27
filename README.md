# magnolia-rpm

Unofficial Fedora RPMs of [Magnolia](https://github.com/magnolia-org/magnolia), the torrent streaming client.

Upstream ships only a `.deb` for Linux. Every day, this repo checks for a new upstream release. When it finds one, it repackages the official `.deb` as an RPM, test-installs it on Fedora, and publishes it under [Releases](https://github.com/jakeayy/magnolia-rpm/releases). Nothing is recompiled: you get upstream's own binaries.

## Install

```bash
sudo dnf install https://github.com/jakeayy/magnolia-rpm/releases/latest/download/magnolia.x86_64.rpm
```

Then launch **Magnolia** from your app menu, or run `magnolia`.

## Update

Run the same command again. If a newer version is out, dnf upgrades it; otherwise it says it's already installed.

## Uninstall

```bash
sudo dnf remove magnolia
```

## Details

- The app and its bundled libraries are installed in `/opt/magnolia`, so they don't touch Fedora's own libraries.
- dnf installs the system libraries the app needs (WebKitGTK, GTK 3, OpenSSL 3, …).
- x86_64 only, since that's the only Linux build upstream makes.
- Each release's notes list the SHA-256 of the upstream `.deb` it was built from.

## Building it yourself

```bash
sudo dnf install rpm-build binutils curl
scripts/build-rpm.sh 2.8.4        # creates dist/magnolia-2.8.4-1.x86_64.rpm
```

To build a release manually, go to **Actions → Build and release RPM → Run workflow**. Leave the version blank to build the latest upstream version. To re-release a version with packaging fixes, bump the RPM release number. Release tags look like `v2.8.4-1`.

> GitHub pauses scheduled workflows after 60 days with no commits, and emails a warning first. If that happens, re-enable the workflow in the Actions tab.
