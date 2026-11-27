#!/usr/bin/env bash
# Build the Magnolia RPM for one upstream version.
#   scripts/build-rpm.sh 2.8.4            -> dist/magnolia-2.8.4-1.x86_64.rpm
#   PKG_RELEASE=2 scripts/build-rpm.sh 2.8.4
#   DEB_FILE=/path/to.deb scripts/build-rpm.sh 2.8.4   (skip the download)
# Needs: rpm-build, binutils, curl
set -euo pipefail

ver=${1:?usage: build-rpm.sh VERSION}
[[ $ver =~ ^[0-9][0-9A-Za-z.+~_]*$ ]] || { echo "invalid version: $ver" >&2; exit 1; }
rel=${PKG_RELEASE:-1}
root=$(cd "$(dirname "$0")/.." && pwd)
deb="Magnolia_${ver}_amd64.deb"

top=$(mktemp -d); trap 'rm -rf "$top"' EXIT
mkdir -p "$top/SOURCES"

if [[ -n ${DEB_FILE:-} ]]; then
  cp "$DEB_FILE" "$top/SOURCES/$deb"
else
  curl -fsSL --retry 3 -o "$top/SOURCES/$deb" \
    "https://github.com/magnolia-org/magnolia/releases/download/v${ver}/${deb}"
fi

rpmbuild -bb --quiet \
  --define "_topdir $top" \
  --define "upstream_version $ver" \
  --define "pkg_release $rel" \
  "$root/magnolia.spec"

mkdir -p "$root/dist"
find "$top/RPMS" -name '*.rpm' -exec cp {} "$root/dist/" \;
(cd "$top/SOURCES" && sha256sum "$deb") > "$root/dist/upstream-deb.sha256"
ls -1 "$root"/dist/*.rpm
