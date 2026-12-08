Summary:	Image reader/writer plugin for VapourSynth
Summary(pl.UTF-8):	Wtyczka VapourSynth odczytująca i zapisują obrazy
Name:		vapoursynth-plugin-fpng
Version:	1.3
Release:	1
License:	LGPL v2.1+
Group:		Libraries
#Source0Download: https://github.com/Mikewando/vsfpng/releases
Source0:	https://github.com/Mikewando/vsfpng/archive/%{version}/vsfpng-%{version}.tar.gz
# Source0-md5:	a427d0b1de74abe97c7440ce3620c59c
URL:		https://github.com/Mikewando/vsfpng
BuildRequires:	libstdc++-devel >= 6:8
BuildRequires:	meson >= 0.64.0
BuildRequires:	ninja >= 1.5
BuildRequires:	pkgconfig
BuildRequires:	python3 >= 1:3.12
BuildRequires:	vapoursynth-devel >= 74
%ifarch %{ix86} %{x8664} x32
# enabled for all x86* in meson.build
Requires:	cpuinfo(sse4_1)
%endif
Requires:	vapoursynth >= 74
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
This is a small plugin which allows fpng to be used with VapourSynth.
The motivation for this plugin was to dump frames of a VapourSynth
script to PNGs faster than was possible with imwri plugin.

%description -l pl.UTF-8
Ten pakiet zawiera małą wtyczkę, pozwalającą na używanie fpng wraz z
Vapoursynth. Motywacją było zrzucanie ramek ze skryptu VapourSynth
szybciej, niż jest to możliwe przy użyciu wtyczki imwri.

%prep
%setup -q -n vsfpng-%{version}

%build
%meson

%meson_build

%install
rm -rf $RPM_BUILD_ROOT

%meson_install

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.md
%{py3_sitedir}/vsfpng.py
%{py3_sitedir}/__pycache__/vsfpng.cpython-*.pyc
%{py3_sitedir}/vapoursynth/plugins/libfpng.so
