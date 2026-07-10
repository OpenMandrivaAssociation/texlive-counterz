%global tl_name counterz
%global tl_revision 67335

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.1.1
Release:	%{tl_revision}.1
Summary:	Additional tools for counters
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/counterz
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/counterz.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/counterz.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/counterz.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
BuildRequires:	texlive-tlpkg
%texlive_base_requires
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The package facilitates the use of stealth prefixes for counter names in
order to help distinguish between counters from multiple input files.
The package also provides a means to generate random counters and save
such counter values for future typesetting.

