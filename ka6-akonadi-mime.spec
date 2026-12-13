#
# Conditional build:
%bcond_with	tests		# build with tests
%define		kdeappsver	26.12.0
%define		kframever	6.29.0
%define		qtver		5.15.2
%define		kaname		akonadi-mime
Summary:	Akonadi Mime
Summary(pl.UTF-8):	Akonadi Mime
Name:		ka6-%{kaname}
Version:	26.12.0
Release:	1
License:	GPL v2+/LGPL v2.1+
Group:		X11/Libraries
Source0:	https://download.kde.org/stable/release-service/%{kdeappsver}/src/%{kaname}-%{version}.tar.xz
# Source0-md5:	fc4730e17993d2bd7bcffd6edc648355
URL:		http://www.kde.org/
BuildRequires:	Qt6Core-devel >= %{qtver}
BuildRequires:	Qt6Gui-devel >= 5.11.1
BuildRequires:	Qt6Test-devel
BuildRequires:	Qt6Widgets-devel
BuildRequires:	cmake >= 3.20
BuildRequires:	gettext-devel
BuildRequires:	ka6-akonadi-devel >= %{kdeappsver}
BuildRequires:	kf6-extra-cmake-modules >= %{kframever}
BuildRequires:	kf6-kconfig-devel >= %{kframever}
BuildRequires:	kf6-kdbusaddons-devel >= %{kframever}
BuildRequires:	kf6-ki18n-devel >= %{kframever}
BuildRequires:	kf6-kio-devel >= %{kframever}
BuildRequires:	kf6-kitemmodels-devel >= %{kframever}
BuildRequires:	kf6-kmime-devel >= %{kframever}
BuildRequires:	kf6-kxmlgui-devel >= %{kframever}
BuildRequires:	libxslt-devel
BuildRequires:	libxslt-progs
BuildRequires:	ninja
BuildRequires:	qt6-build >= %{qtver}
BuildRequires:	rpmbuild(macros) >= 1.164
BuildRequires:	shared-mime-info
BuildRequires:	tar >= 1:1.22
BuildRequires:	xz
%requires_eq_to Qt6Core Qt6Core-devel
Obsoletes:	ka5-%{kaname} < %{version}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Akonadi Mime is a library that effectively bridges the type-agnostic
API of the Akonadi client libraries and the domain-specific KMime
library. It provides jobs, models and other helpers to make working
with emails through Akonadi easier.

%description -l pl.UTF-8
Akonadi Mime jest biblioteką, która skutecznie łączy niezależne od
typu API bibliotek klienckich Akonadi z specyficznym dla domeny
API biblioteki KMime. Dostarcza jobs, modele i inne ułatwienia, żeby
pracować z emailami w Akonadi prościej.

%package devel
Summary:	Header files for %{kaname} development
Summary(pl.UTF-8):	Pliki nagłówkowe dla programistów używających %{kaname}
Group:		X11/Development/Libraries
Requires:	%{name} = %{version}-%{release}
Obsoletes:	ka5-%{kaname}-devel < %{version}

%description devel
Header files for %{kaname} development.

%description devel -l pl.UTF-8
Pliki nagłówkowe dla programistów używających %{kaname}.

%prep
%setup -q -n %{kaname}-%{version}

%build
%cmake -B build \
	-G Ninja \
	%{!?with_tests:-DBUILD_TESTING=OFF} \
	-DKDE_INSTALL_DOCBUNDLEDIR=%{_kdedocdir} \
	-DKDE_INSTALL_USE_QT_SYS_PATHS=ON
%ninja_build -C build

%if %{with tests}
ctest --test-dir build
%endif


%install
rm -rf $RPM_BUILD_ROOT
%ninja_install -C build install

# not supported by glibc yet
%{__rm} -r $RPM_BUILD_ROOT%{_localedir}/ie

%find_lang %{kaname} --all-name --with-kde

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files -f %{kaname}.lang
%defattr(644,root,root,755)
%{_libdir}/libKPim6AkonadiMime.so.*.*.*
%ghost %{_libdir}/libKPim6AkonadiMime.so.6.9
%{_libdir}/qt6/plugins/akonadi_serializer_mail.so
%dir %{_libdir}/qt6/qml/org/kde/akonadi/mime
%{_libdir}/qt6/qml/org/kde/akonadi/mime/akonadi_mime_quick_plugin.qmltypes
%{_libdir}/qt6/qml/org/kde/akonadi/mime/kde-qmlmodule.version
%{_libdir}/qt6/qml/org/kde/akonadi/mime/libakonadi_mime_quick_plugin.so
%{_libdir}/qt6/qml/org/kde/akonadi/mime/qmldir
%{_datadir}/akonadi/plugins/serializer/akonadi_serializer_mail.desktop
%{_datadir}/config.kcfg/specialmailcollections.kcfg
%{_datadir}/mime/packages/x-vnd.kde.contactgroup.xml
%{_datadir}/qlogging-categories6/akonadi-mime.categories

%files devel
%defattr(644,root,root,755)
%{_includedir}/KPim6/AkonadiMime
%{_libdir}/cmake/KPim6AkonadiMime
%{_libdir}/libKPim6AkonadiMime.so
