Name:           perl-Test-Fatal 
Version:        0.017
Release:        1%{?dist}
Summary:        Utilities for testing fatal errors in Perl
Summary(ru):    Утилиты для тестирования фатальных ошибок в Perl
License:        Artistic-1.0-Perl
URL:            https://metacpan.org/pod/Test::Fatal
Source0:        https://cpan.metacpan.org/authors/id/R/RJ/RJBS/Test-Fatal-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  perl(Try::Tiny) >= 0.31

Requires:       perl
Requires:       perl(Try::Tiny) >= 0.31

%description
Test::Fatal provides helpers for writing tests that assert code throws (or does not
throw) fatal exceptions. It makes it easy to capture and inspect thrown errors in
a reliable and concise way.

%description -l ru
Test::Fatal предоставляет утилиты для тестирования фатальных ошибок (исключений) в
коде Perl. Модуль позволяет удобно проверять, генерирует ли код исключение, а также
захватывать и анализировать сообщение об ошибке.

%prep
%setup -q -n Test-Fatal-%{version}

%build
# RU: Оставляем INSTALLDIRS по умолчанию (site), чтобы не менять раскладку установки относительно исходного spec (приоритет 0).
# EN: Keep default INSTALLDIRS (site) to preserve the original installation layout (priority 0).
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%check
%{__make} test

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} %{buildroot}

%files -f %{name}.files
%license LICENSE
%doc Changes

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 0.017-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
