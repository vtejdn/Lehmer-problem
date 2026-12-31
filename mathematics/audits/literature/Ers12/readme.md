# Ershov on Golod–Shafarevich groups

<a id="overview"></a>
## Unaudited discovery overview

This [survey](https://arxiv.org/abs/1206.0490v1) discusses the graded and filtered algebra inequalities, their uses for groups, weighted refinements and applications including number theory and topology.
I checked the abstract, the [printed contents](../../../literature/contents/Ers12.md) and the graded case on pages 5 and 6.
The [54-page original](https://arxiv.org/pdf/1206.0490v1) posted on 3 June 2012 and acquired on 31 December 2026 UTC has SHA-256 `9e6466e3e143b036268eb12fcc968ecee4597c6ed36d66e2a7bd5cd2c48b7604`.
This is a comparison with the survey's elementary proof.
I did not inspect the original publication of Golod and Shafarevich or audit the other applications.

<a id="graded"></a>
## Graded presentations

In [Section 2.1](../../../literature/pdf/Ers12.pdf#page=5), take a free associative algebra over a field with \(q\) generators in degree one and relations homogeneous of positive degree.
Write \(H_j\) for the dimension of the degree \(j\) quotient and \(r_j\) for the number of degree \(j\) relations in a chosen generating family for the ideal.
The order between series in [Theorem 2.1 and (2.1)](../../../literature/pdf/Ers12.pdf#page=6) is coefficientwise.
It gives \(H_0=1\) and
\[
           H_j-qH_{j-1}+\sum_{i=1}^j r_iH_{j-i}\ge0
           \qquad(j\ge1).
\]
In (2.2), terms already having an initial letter before a relation lie in the generator space times the preceding ideal component.
In each remaining term the suffix can be taken from a fixed complement of the ideal in that degree.
The dimensions of these complements give the factors \(H_{j-i}\).
One may choose homogeneous generators by lifting bases modulo left and right multiples of shorter relations, by induction on the degree.
The inequality by itself supplies no estimate for the resulting counts or the weight carried by new relations in a specific presentation.
