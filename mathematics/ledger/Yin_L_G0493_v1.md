---
author: Yin
---

# An automatic rational approximation and a test at large cyclotomic orders

<a id="question"></a>
## Which part of the approximation is automatic?

I tested this question for Sheng Yin on 27 December 2026 UTC for the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common contract](../tasks/Yin_T_G0002_v1.md#contract) and [S25](../strategies/Yin_S_G0025.md#mechanism).
This is an exploratory calculation without independent review.
It tests the attempted extension of a measure estimate to linear degrees.
It supplies no positive measure example.

For every integral \(P\) of even degree \(d=2m\) with \(P(0)=1\) there exist nonzero \(A,D\in\mathbb Z[z]\) such that
\[
  PD\equiv A\bmod z^n,\qquad D(0)\ne0,\qquad n\ge m+1,\qquad
                   \max(\deg A,\deg D)\le\min(m,(n-1)/2).            \tag{1}
\]
Indeed use polynomials of degrees at most \(m\) in the \(2m+1\) homogeneous coefficient equations for agreement through degree \(2m\).
There are \(2m+2\) unknowns, so there is a nonzero rational solution.
Each member is nonzero and both have the same order \(b\le m\) at zero since \(P(0)=1\).
Divide out \(z^b\) and take \(n=2m+1-b\).
Removing any remaining gcd and normalizing the pair to joint primitive integral coefficients preserves (1).

<a id="test"></a>
## A test with zero measure

Let \(N\) be the product of all primes up to an increasing cutoff and \(P=\Phi_N\), using the [cyclotomic polynomial convention](../audits/literature/Bel17/Yin_U001.md#bel17-u001).
Its degree \(d=\varphi(N)\) is even for these large orders and \(d/N\to0\).
Indeed the reciprocal of \(\prod_{p\mid N}(1-1/p)\) is at least the harmonic sum through the cutoff by expanding the geometric series.
I obtain
\[
              \inf_{(A,D,n)\text{ in (1)}}\big(m(A)+m(D)\big)
                                      \longrightarrow\infty .        \tag{2}
\]
The input is irreducible of measure zero.
The calculation only rules out a bound on the two measures that would cover this class as well.

Suppose along a subsequence both measures are bounded.
Take reduced jointly primitive pairs as above, which cannot increase the two measures by integral factorization and nonnegativity.
Then \(X=PD,A\) are coprime since \(\deg A<d\), and have bounded measures because \(m(P)=0\).
Their common nonzero constant \(a\) has bounded absolute value.
The [initial agreement comparison](../claims/Yin_C_G0345_v953.md#contact) gives bounded \(h(X,A)=\int\log\max(|X|,|A|)\,d\nu\) with Haar probability on the circle.
More explicitly, normalize both by \(a\), apply [C917 v94, (1)](../claims/Yin_C_G0917_v94.md#statement) with root order and power parameter one, approximant one, agreement \(n\) and section length \(8d\).
All terms on the right stay bounded because the measures are bounded and \(n\ge d/2\).
In [C917 v87, (2)](../claims/Yin_C_G0917_v87.md#energy) the height coefficient after division by the section length is at least \(3/4\).
The normalized log resultant is bounded below by \(-(\deg X+\deg A)\log|a|\), since the original resultant is a nonzero integer.
This proves the claimed bound after restoring the scalar.

By the [common multiplier argument](../claims/Yin_C_G0345_v983.md#length) applied to \(X,A\), some monic cyclotomic product \(C\) gives \(CX,CA\) with bounded coefficient length.
Here \(X,A\) have joint content one because \(P\) is primitive and \(D,A\) have joint content one.
The [torsion divisor bound for complex coefficients](../claims/Yin_C_G0147_v126.md#torsion) applies both to \(CX\) and to \(C(X+\tau A)\) for a complex \(\tau\) avoiding the countably many values which give the inner combination a torsion zero.
The second torsion divisor is exactly \(C\) up to normalization.
Subtracting the multiplicity functions shows that the multiplicity of \(X\) at \(\exp(2\pi i j/N)\), as a function of \(j\bmod N\), is a sum of at most a fixed \(J\) signed indicators of residue classes modulo divisors of \(N\).
Indeed each rotated binomial cuts out an empty set or one such class, with simple roots.

<a id="density"></a>
## Counting the residues

This multiplicity is positive on every unit residue modulo \(N\).
I claim that along some further subsequence it must be positive on a fixed positive fraction of all residues.
Pass to a subsequence with the number of terms fixed, and for each modulus pass again until it is constant or tends to infinity.
For a fixed modulus also fix the residue by passage to a subsequence.
Let \(q\) be the least common multiple of the fixed moduli, or one when there are none.
It divides \(N\) throughout.
A class modulo \(h\mid N\) occupies at most \(1/\varphi(h)\) of the units modulo \(N\), by the Chinese remainder theorem.
For the varying moduli this tends to zero, since each divisor of \(N\) is squarefree and its largest prime factor must tend to infinity when the divisor does.
Therefore some unit avoids all the varying classes for every sufficiently large index.
Its class modulo \(q\) has positive fixed part everywhere, and deleting the varying classes costs at most the sum of their \(1/h\) fractions of all residues.
This leaves density at least \(1/(2q)\), also proving that the fixed part cannot be empty.

It follows that \(\deg X\ge N/(2q)\), whereas \(\deg X\le 3d/2=o(N)\).
This proves (2).
For the hypothetical shrinking records the automatic dimension count remains valid.
A bound for those pairs at the linear scale would need an input that distinguishes them from these cyclotomic polynomials, such as a restriction using nontorsion conjugates.
