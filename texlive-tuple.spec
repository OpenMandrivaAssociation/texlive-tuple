%global tl_name tuple
%global tl_revision 78632

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.2
Release:	%{tl_revision}.1
Summary:	Expandable operations for tuples of numbers
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/generic/tuple
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/tuple.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/tuple.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides expandable operations for tuples of numbers: len,
sum, min, max, mean, med, quantile, standard deviation, get item,
position of item sort, add or set(*) items, filter, operations,
composition(*), split(*), formatting and display All with a concise
syntax that is easy and intuitive to use : object.method1.method2...
(*): unexpandable method
--------------------------------------------------------------- --------
Cette extension met a disposition des operations developpables pour les
tuples de nombres : len, sum, min, max, mean, med, quantile, ecart type,
get item, position d'un element tri, ajout ou modification(*)
d'elements, filtre, operations, composition(*), coupure(*), formattage
et affichage Le tout avec une syntaxe concise et d'un usage facile et
intuitif : object.methode1.methode2... (*) : methode non developpable

