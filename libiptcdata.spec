%define _disable_ld_no_undefined 1
%define _disable_lto 1

%define major	0
%define libname	%mklibname iptcdata %major
%define devname	%mklibname -d iptcdata
# Current automake leaves AMDEP undefined when dependency tracking is disabled.
%define _disable_rebuild_configure 1

Summary:	IPTC tag library
Name:		libiptcdata
Version:	1.0.5
Release:	1
License:	LGPLv2+
Group:		System/Libraries
Url:		https://sourceforge.net/projects/libiptcdata/
Source0:	https://github.com/ianw/libiptcdata/releases/download/release_1_0_5/%{name}-%{version}.tar.gz
BuildRequires:	make
# %configure copies config.guess from /usr/bin. Without it the update loop fails.
BuildRequires:	gnu-config
Obsoletes:	python-iptcdata < %{EVRD}

%description
libiptcdata is a library for parsing, editing, and saving IPTC data.

%package utils
Summary:	IPTC tag library
Group:		System/Libraries

%description utils
libiptcdata is a library for parsing, editing, and saving IPTC data.

%package i18n
Summary:	Translations of the IPTC tag library
Group:		System/Libraries
BuildArch:	noarch

%description i18n
This package contains the translations for %{name}.

%package -n %{libname}
Summary:	IPTC tag library
Group:		System/Libraries
Requires:	%{name}-i18n >= %{version}-%{release}

%description -n %{libname}
libiptcdata is a library for parsing, editing, and saving IPTC data.

%package -n %{devname}
Summary:	The files needed for libiptcdata application development
Group:		Development/C
Requires:	%{libname} = %{version}-%{release}
Provides:	%{name}-devel = %{version}-%{release}

%description -n %{devname}
This package contains the libraries and include files
that you can use to develop libiptcdata applications.

%prep
%setup -q

%build
%configure \
	--disable-python
%make

%install
%makeinstall
%find_lang %{name}
%find_lang iptc

%files utils -f iptc.lang
%doc AUTHORS COPYING ChangeLog NEWS README INSTALL TODO
%{_bindir}/*

%files i18n -f %{name}.lang

%files -n %{libname}
%{_libdir}/libiptcdata.so.%{major}*

%files -n %{devname}
%{_libdir}/lib*.so
%{_libdir}/pkgconfig/*.pc
%{_includedir}/libiptcdata
%{_datadir}/gtk-doc/html/libiptcdata

