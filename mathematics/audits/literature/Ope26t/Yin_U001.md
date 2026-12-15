---
author: Yin
---
# OpenAI: arithmetic Bombieri--Stepanov multiplicity and fixed-field Dedekind prime excess

<a id="ope26t-u001"></a>
## Dual-prime Bombieri--Stepanov digit masking and fixed-field explicit-formula scaling

This unit inspects the [December 2026 preprint edition](readme.md#edition), Section 1 Theorem 1.1, Corollary 1.2 and Section 1.2 sketch (printed/PDF pp. 1--6), Section 2.1--2.4 outline over \(\mathbb Q\) (printed/PDF pp. 7--10), and Section 3.1--3.4 Theorem 3.1, Definition 3.2, Lemma 3.3, Proposition 3.4 and Lemma 3.5 (printed/PDF pp. 19--25).

Theorem 1.1 asserts that for every number field \(k\), every zero of the Dedekind zeta function \(\zeta_k(s)\) in \(0<\operatorname{Re} s<1\) satisfies \(\operatorname{Re} s=1/2\), and Corollary 1.2 deduces that all zeros of finite-order Hecke \(L\)-functions and all zeros and poles of Artin \(L\)-functions in \(0<\operatorname{Re} s<1\) lie on \(\operatorname{Re} s=1/2\).

The proof combines two distinct layers:
1. **Fixed-field explicit-formula prime excess (Section 3, proofs of Proposition 3.4 and Lemma 3.5 checked on pp. 21--24).**
   Passing to the Galois closure \(K/\mathbb Q\) of \(k\) with group \(G=\operatorname{Gal}(K/\mathbb Q)\) and degree \(d=[K:\mathbb Q]\) (Proposition 3.4 ensures \(\operatorname{ord}_\rho\zeta_K>0\) at any strip zero \(\rho\) of \(\zeta_k\)), Lemma 3.5 convolves \(\mathbf 1_{[0,b]}\) with a Gaussian of growing variance \(c\ln X\) (\(X\to\infty\)) in the explicit formula for Deuring's class-weighted logarithmic derivative \(D_C(w)\) to isolate a strip zero \(\rho_0\) with \(\operatorname{Re}\rho_0>1/2+10\delta\).
   Fixing a rational prime \(q\) that splits completely in the normal closure of the Hilbert class field of \(K\) (so primes of \(K\) above \(q\) are principal, Definition 3.2), randomized periodic cell lifting produces a trimmed fundamental domain \(L^\circ\subset[m^{-\xi},m^\xi]\) of logarithmic measure \(\le\ln q\) (\(m=q^u\asymp X^{1/2-\delta}\)) and a dilation band \(H\) on which unramified primes with \(\operatorname{Frob}_v=h^{-1}\) exhibit a persistent excess (Lemma 3.3):
   \[
   \sum_{\substack{p\text{ unramified}\\ s p/X\in L^\circ}} \frac{p-1}{p^2}\ln p \sum_{\substack{v\mid p\\ \operatorname{Frob}_v=h^{-1}}}\frac{[K_v:\mathbb Q_p]}{d}
   \ge \frac{\ln q}{d}+m^{-1+\xi}
   \qquad(\forall s\in H).
   \]
2. **Base-\(\mathbb Z\) dual-prime Bombieri--Stepanov placed-tensor multiplicity (Sections 1.2.2 and 2.1--2.4, pp. 2--10).**
   To amplify the small excess \(m^{-1+\xi}\) by multiplicity \(m=q^u\) without inflating the archimedean height bound \((m+A)\ln q\) (\(A=\lfloor\sqrt{\ln m}\rfloor\)) by \(m\), `Ope26t` decouples the varying congruence primes \(p\) (where Fermat/Frobenius congruences create divisibility across \(m\) factors) from the fixed auxiliary digit prime \(q\) via the base-\(q\) masking decomposition (equation (1.14)):
   \[
   y = u + q^m(v-b^m) + (q b)^m
   \qquad(0\le u<q^m,\ 0\le v,b<q,\ b^m\equiv b\pmod q),
   \]
   placing the summands \(w=u+q^m(v-b^m)\) and \(z=(q b)^m\) at separated planar tensor sites so that fixing \(c=(v-b)\bmod q\) preserves all \(q\) choices of the high digit \(v\) (giving rank/functional growth \(\ge c_0 A\) per output at \(q\)) while filtered \(m\)-th powers supply multiplicity \(m\) at every counted prime \(p\).

Applicability boundary for Lehmer's problem: in Layer 1, the Galois closure \(K/\mathbb Q\) of degree \(d=[K:\mathbb Q]\) and the auxiliary prime \(q\) (which must split completely in the Hilbert class field of \(K\), forcing \(q\) and the asymptotic threshold \(X\) in \(O_{K,b,c}(e^{-0.9\ln X})\) to depend uncontrolledly on \([K:\mathbb Q]\) and \(\operatorname{disc} K\)) are fixed *before* letting \(X\to\infty\).
Hence `Ope26t` cannot bound Dedekind-zeta or Frobenius-class prime sums for \(k=\mathbb Q(\alpha)\) at scales polynomial in \(d=[\mathbb Q(\alpha):\mathbb Q]\).
Conversely, Layer 2's dual-prime Bombieri--Stepanov masking \(y=q^m(v-b^m)+(q b)^m\) operates entirely over \(\mathbb Z\) without any number-field discriminant or degree parameter, illustrating how an auxiliary digit prime \(q\) can protect rank growth while filtered \(m\)-th powers accumulate divisibility across a separate prime set.

Inspection scope (2026-12-15, for author Yin): direct reading of Theorem 1.1, Corollary 1.2, Sections 1.2--2.4, Theorem 3.1, Definition 3.2 and Lemma 3.3, and direct proof checks of Proposition 3.4 and Lemma 3.5 (printed/PDF pp. 1--10, 19--25).
The placed-tensor upper and lower bound proofs in Sections 4--20 and Appendix A were not audited here; associated Lean files are excluded under default audit scope.
