Name:           libnetfilter_queue
Version:        1.0.5
Release:        1%{?dist}
Summary:        Library for working with Netfilter packet queues
Summary(ru):    Библиотека для работы с очередями пакетов Netfilter

License:        GPL-2.0-only
URL:            http://www.netfilter.org/projects/libnetfilter_queue/index.html
Source0:        http://www.netfilter.org/projects/%{name}/files/%{name}-%{version}.tar.bz2

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  libmnl-devel
BuildRequires:  libnfnetlink-devel
BuildRequires:  linux-api-headers

%description
libnetfilter_queue provides the API for reading and manipulating packets that
have been queued by the kernel packet filter (netfilter). It allows userspace
applications to intercept packets, inspect and modify them, or decide whether
they should be accepted or dropped.

%description -l ru
libnetfilter_queue предоставляет API для обработки пакетов, помещённых в очередь
netfilter. Позволяет приложениям перехватывать и анализировать сетевые пакеты,
изменять их или отбрасывать до передачи по цепочке обработки. Используется при
создании firewall, IDS/IPS и других сетевых приложений.

%package        devel
Summary:        Development files for libnetfilter_queue
Summary(ru):    Файлы для разработки с libnetfilter_queue
Requires:       %{name} = %{version}-%{release}
Requires:       libmnl-devel
Requires:       libnfnetlink-devel
Requires:       linux-api-headers

%description -n %{name}-devel
This subpackage contains the headers and pkg-config files needed to develop
applications using libnetfilter_queue.

%description -l ru -n %{name}-devel
Этот подпакет содержит заголовочные файлы и данные pkg-config, необходимые для
разработки и сборки приложений, использующих libnetfilter_queue.

%prep
%autosetup -p1

%build
%configure --disable-static
%make_build

%install
%make_install %{?_smp_mflags}

%ldconfig_scriptlets

%files
%license COPYING
%{_libdir}/*.so.*

%files devel
%{_includedir}/*
%{_libdir}/*.so
%{_libdir}/pkgconfig/*.pc

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 1.0.5-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
