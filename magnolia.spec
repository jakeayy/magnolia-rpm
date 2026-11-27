# Repackages the official Magnolia .deb as an RPM. Nothing is compiled.
# Build with: rpmbuild -bb --define "upstream_version X.Y.Z" magnolia.spec
# (scripts/build-rpm.sh does this for you)

%global debug_package %{nil}
%global __os_install_post %{nil}
%global _build_id_links none

# The app bundles its own libmpv, ffmpeg, etc. under /opt/magnolia/lib.
# Don't advertise those sonames to the rest of the system, and don't
# auto-require them; the real system dependencies are listed below.
AutoReqProv: no

Name:           magnolia
Version:        %{upstream_version}
Release:        %{?pkg_release}%{!?pkg_release:1}
Summary:        Torrent streaming client (repackaged from the upstream .deb)
License:        GPL-3.0-only
URL:            https://github.com/magnolia-org/magnolia
Source0:        %{url}/releases/download/v%{version}/Magnolia_%{version}_amd64.deb
ExclusiveArch:  x86_64
BuildRequires:  binutils

# System libraries the binary links against, by soname, so dnf picks the
# right package (e.g. openssl3-libs on Fedora 45+, where openssl-libs is
# OpenSSL 4).
Requires:       libwebkit2gtk-4.1.so.0()(64bit)
Requires:       libjavascriptcoregtk-4.1.so.0()(64bit)
Requires:       libgtk-3.so.0()(64bit)
Requires:       libsoup-3.0.so.0()(64bit)
Requires:       libdbus-1.so.3()(64bit)
Requires:       libssl.so.3()(64bit)
Requires:       libcrypto.so.3()(64bit)
Requires:       libbz2.so.1()(64bit)

%description
Magnolia is a torrent streaming client. This package contains the official
upstream Linux build, unpacked from its .deb into /opt/magnolia.

%prep
%setup -q -c -T
ar x %{SOURCE0}
mkdir data
tar -xf data.tar.* -C data

%install
install -d %{buildroot}/opt/magnolia %{buildroot}%{_bindir} %{buildroot}%{_datadir}
cp -a data/usr/bin data/usr/lib %{buildroot}/opt/magnolia/
# Debian names this soname libbz2.so.1.0; Fedora calls it libbz2.so.1
ln -s %{_libdir}/libbz2.so.1 %{buildroot}/opt/magnolia/lib/libbz2.so.1.0
ln -s /opt/magnolia/bin/magnolia-tauri-app %{buildroot}%{_bindir}/magnolia
cp -a data/usr/share/icons data/usr/share/applications %{buildroot}%{_datadir}/
sed -i 's|^Exec=.*|Exec=/opt/magnolia/bin/magnolia-tauri-app|' \
    %{buildroot}%{_datadir}/applications/Magnolia.desktop

%files
/opt/magnolia
%{_bindir}/magnolia
%{_datadir}/applications/Magnolia.desktop
%{_datadir}/icons/hicolor/*/apps/magnolia-tauri-app.png
