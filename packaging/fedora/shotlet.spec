Name:           shotlet
Version:        0.1.3
Release:        1%{?dist}
Summary:        Screenshot and screen recording toolbar for Wayland

License:        BSD-3-Clause
URL:            https://github.com/prietus/shotlet
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

BuildArch:      noarch
BuildRequires:  python3-devel

Requires:       python3
Requires:       python3-gobject
Requires:       gtk4
# Gtk4LayerShell, loaded with gi and ctypes.
Requires:       gtk4-layer-shell
Requires:       grim
Requires:       wf-recorder
Requires:       wl-clipboard
Recommends:     slurp
Recommends:     swappy
Recommends:     ffmpeg-free
Recommends:     curl
Recommends:     rivermonad

%description
shotlet is a screenshot and screen recording toolbar for Wayland
compositors with wlr-layer-shell, modelled on the one of macOS: the whole
screen, a window (with rivermonad) or a region, recordings, a floating
thumbnail to annotate, copy or upload the result.


%prep
%autosetup -n %{name}-%{version}
%py3_shebang_fix shotlet


%build
# Nothing to build: shotlet is a single Python script.


%install
install -Dpm 0755 shotlet %{buildroot}%{_bindir}/shotlet


%files
%license LICENSE
%doc README.md
%{_bindir}/shotlet


%changelog
* Tue Dec 01 2026 Carlos Prieto Ortiz <prietus@live.com> - 0.1.3-1
- "accent": the colour of the selection, the highlighted window and the
  buttons; style.css can use it as @shotlet_accent

* Mon Nov 23 2026 Carlos Prieto Ortiz <prietus@live.com> - 0.1.2-1
- First Fedora package
