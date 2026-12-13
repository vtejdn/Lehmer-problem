---
author: Yin
---
# OpenAI: effective truncated Vojta, exponent bucketing, and local simulation

<a id="ope26m-u001"></a>
## Effective Vojta discriminant barrier versus rational-base Witt bucketing and simulation

This unit inspects the [11 December 2026 preprint edition](readme.md), Section 1 (Theorem A and Corollary 1.1, printed/PDF pp. 2--4; proof outline in Section 1.5, pp. 6--9), Section 6 (Lemmas 6.2 and 6.3, printed/PDF pp. 39--43), and Appendix A (Theorem A.1, printed/PDF pp. 96--98) (`build/main.tex` lines 223--760, 2980--3260, and 7888--8060 at upstream commit `0a7d702ba75db81ba09de7600adeefcd637588c1`).

### 1. Statement of Theorem A and the root-discriminant barrier at the Lehmer scale

Let \(X\) be a smooth, proper, integral variety over a number field \(K\), \(D\subset X\) a reduced geometric normal-crossings divisor, \(A\) a big line bundle, \(S\) a finite set of places of \(K\) containing the archimedean places, \(r\ge 1\) a degree bound, and \(\varepsilon>0\) rational.
For \(x\in(X\setminus D)(\overline K)\) with \(F=K(x)\) and \([F:K]\le r\), write
\[
d(F)=\frac{\ln|\operatorname{disc} F|}{[F:\mathbb Q]},
\qquad
N^{(1)}_S(D,x)=\frac{1}{[F:\mathbb Q]}\sum_{\substack{w\nmid S_0\\ x\bmod w\in\mathcal D}}\ln\#\kappa(w),
\]
where each nonexcluded finite place \(w\) of contact with the model \(\mathcal D\) counts at most once regardless of multiplicity.
Theorem A computes a proper closed \(K\)-subset \(Z\subset X\) containing \(D\) and an integer \(C>0\) such that
\[
h_{K_X+D}(x)\le d(F)+N^{(1)}_S(D,x)+\varepsilon h_A(x)+C.
\]
In Appendix A (Theorem A.1, printed/PDF p. 96), specialization to coprime positive integers \(a_0+b_0=c_0\) over \(K=\mathbb Q\) (\(d(\mathbb Q)=0\)) yields the explicit bound
\[
c_0\le \max\bigl\{\operatorname{tow}_6(10^{15}N),\ \operatorname{rad}(a_0 b_0 c_0)^{1+\varepsilon}\bigr\},
\qquad
N=1+\lceil 1/\varepsilon\rceil,
\]
where \(\operatorname{tow}_6(y)=\exp(\exp(\exp(\exp(\exp(\exp(y))))))\).

**Direct Lehmer applicability limit.**
Theorem A and Corollary 1.1 cannot be applied as a black box to an algebraic unit \(\alpha\) of unbounded degree \(d=[\mathbb Q(\alpha):\mathbb Q]\to\infty\) and small logarithmic Mahler measure \(m(P)=d\,h(\alpha)=O(1)\):
1. The constant \(C\) and exceptional locus \(Z\) depend on the degree cap \(r\ge[F:K]\) (with tower-type dependence \(\operatorname{tow}_6\) even at \(r=1\)).
2. More fundamentally, when \(F=\mathbb Q(\alpha)\) varies with \(d\to\infty\), the root-discriminant term \(d(F)=\frac{1}{d}\ln|\operatorname{disc} F|\) has coefficient \(1\) in equation (1.1) and grows on the order of \(\ln d\) along shrinking-measure candidates (compare [C219v10](../../../claims/Yin_C_G0219_v10.md#bound)), completely swamping \(h(\alpha)\asymp 1/d\).
Consequently, any productive transfer of these methods to Lehmer's problem must stay over the fixed rational base \(K=\mathbb Q\) (\(d(\mathbb Q)=0\)) and keep the number of Witt/tensor variables bounded in terms of \(1/m(P)\) rather than \(d\).

### 2. Reusable rational-base mechanisms: single-Witt-variable bucketing and multi-prime local simulation

Two internal mechanisms developed over \(\mathbb Q\) in Section 6 and Appendix A operate without field extensions:
- **Exponent-pattern bucketing into boundedly many Witt variables (Section 6.1, Lemmas 6.2--6.3, printed/PDF pp. 39--43).**
  Instead of assigning a variable to each unknown prime divisor of an integer quantity, factor integers into capped exponent buckets \(x=\prod_{e=1}^E G_{x,e}^e\) (or, for two linear forms on \(\mathbb P^n\), group primes by capped valuation pairs \((a,b)\) into \(G_{a,b}=\prod q\)), compressing arbitrarily many primes of unknown support into \(O(E^2)\) integer factors.
  On length-\(s\) Witt vectors \(W_s(\mathbb F_p)\) with degree weight \(\operatorname{wt}(\Delta_j)=p^j\) and energy weight \(\operatorname{en}(\Delta_j)=j p^j\), Lemma 6.2 constructs a single nonzero auxiliary polynomial of degree \(\le 2m A P\) and energy \(\le B P\) (\(P=p^{s-1}\)) whose pullbacks along high-power maps carry divisible base-slot factors \(G_0^{(e-1)AP-\dots}\), and Lemma 6.3 isolates the ordinary characteristic-zero Taylor ideal from positive-slot Witt carries.
- **Multi-prime \(\ell\)-adic local simulation and lattice transference for a single witness (Section 1.5, printed/PDF pp. 7--8; Appendix A, pp. 96--98).**
  To obtain a contradiction from *one* hypothetical exceptional object rather than an infinite sequence at separated scales, one selects many auxiliary simulation primes \(\ell\) and approximates the integer probe difference \(S_1-S_2\equiv D_\ell\pmod{\ell^b}\) at each \(\ell\) by small-entry matrices \(D_\ell\) evaluated at \(\ell\)-adically nearby digit tuples, using Minkowski/dual-lattice transference so one fixed characteristic-zero probe family remains nondegenerate across all large certificate primes \(p\).

Inspection scope (2026-12-13, for author Yin): direct reading of Theorem A, Corollary 1.1, the Section 1.5 proof outline, the Section 6 Witt-variable bucketing statements (Lemmas 6.2--6.3), and the Appendix A statement and parameter summary of Theorem A.1.
Full internal proofs across Sections 2--14 and Appendix A were not audited here, and associated Lean files are excluded under default audit scope.
