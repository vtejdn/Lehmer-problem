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
where a fixed proper model over the integers away from \(S_0\supseteq S\) and a closed subscheme of generic support \(D\) specify the reduction test.
Each nonexcluded finite place \(w\) of contact counts at most once regardless of multiplicity.
With the height presentations specified on [p. 2](../../../literature/pdf/Ope26m.pdf#page=2), Theorem A computes a proper closed \(K\)-subset \(Z\subset X\) containing \(D\) and an integer \(C>0\) such that, for the indicated points **outside \(Z\)**,
\[
h_{K_X+D}(x)\le d(F)+N^{(1)}_S(D,x)+\varepsilon h_A(x)+C.
\]
If \(\dim X>0\), one may prescribe any integer in place of \(C\) at the expense of changing \(Z\).
In [Appendix A, Theorem A.1, p. 96](../../../literature/pdf/Ope26m.pdf#page=96), the authors give a separate explicit estimate for coprime positive integers \(a_0+b_0=c_0\) and real \(\varepsilon>0\),
\[
c_0\le \max\bigl\{\operatorname{tow}_6(10^{15}N),\ \operatorname{rad}(a_0 b_0 c_0)^{1+\varepsilon}\bigr\},
\qquad
N=1+\lceil 1/\varepsilon\rceil,
\]
where \(\operatorname{tow}_0(y)=y\) and \(\operatorname{tow}_{j+1}(y)=2^{\operatorname{tow}_j(y)}\).
This threshold for the integer application gives no lower bound on the constants needed in the general theorem.

**Direct Lehmer applicability limit.**
Let \(P\) be the minimum of an algebraic unit \(\alpha\), \(F=\mathbb Q(\alpha)\), and \(d=[F:\mathbb Q]\).
On a hypothetical shrinking sequence \(d\to\infty\) and \(h(\alpha)=m(P)/d=o(1/d)\).
Two points limit direct use of the stated bounds.
1. The exceptional set and constant may depend on the degree cap \(r\ge d\) over the rational base.
2. The discriminant contribution in [equation (1.1)](../../../literature/pdf/Ope26m.pdf#page=2) has coefficient one.
   In [Corollary 1.1](../../../literature/pdf/Ope26m.pdf#page=3) on the three-marked line both it and the counting term are multiplied by \(1+\eta\).
   The [Minkowski bound in general signature](../../../claims/Yin_C_G0345_v383.md#subfields), as written out in the [size calculation](../../../claims/Yin_C_G0345_v385.md#sizes), gives
   \[
     d(F)\ge 2\log(d^d/d!)/d+\log(\pi/4)
                = 2+\log(\pi/4)+o(1).
   \]
   Here the number of complex places is at most \(d/2\).
   This positive lower bound already exceeds \(h(\alpha)\) for large \(d\), so the upper bound in Corollary 1.1 with a nonnegative constant gives no restriction at this scale.
The [estimate of C219 v10](../../../claims/Yin_C_G0219_v10.md#bound) concerns \(|\operatorname{disc}P|=[\mathcal O_F:\mathbb Z[\alpha]]^2|\operatorname{disc}F|\), by change of basis of the trace form.
It supplies no asserted growth \(d(F)\asymp\log d\) here.
This application check motivates testing the [rational constructions in S12](../../../strategies/Yin_S_G0012.md#mechanism-and-obstacle).
Other applications with a larger height or a cancellation of discriminants require separate estimates.

### 2. Reusable rational-base mechanisms: single-Witt-variable bucketing and multi-prime local simulation

Two internal mechanisms developed over \(\mathbb Q\) in Section 6 and Appendix A operate without field extensions:
- **Exponent-pattern bucketing into boundedly many Witt variables (Section 6.1, Lemmas 6.2--6.3, printed/PDF pp. 39--43).**
  Instead of assigning a variable to each unknown prime divisor of an integer quantity, factor integers into capped exponent buckets \(x=\prod_{e=1}^E G_{x,e}^e\) (or, for two linear forms on \(\mathbb P^n\), group primes by capped valuation pairs \((a,b)\) into \(G_{a,b}=\prod q\)), compressing arbitrarily many primes of unknown support into \(O(E^2)\) integer factors.
  On length-\(s\) Witt vectors \(W_s(\mathbb F_p)\) with degree weight \(\operatorname{wt}(\Delta_j)=p^j\) and energy weight \(\operatorname{en}(\Delta_j)=j p^j\), Lemma 6.2 constructs a single nonzero auxiliary polynomial of degree \(\le 2m A P\) and energy \(\le B P\) (\(P=p^{s-1}\)) whose pullbacks along high-power maps carry divisible base-slot factors \(G_0^{(e-1)AP-\dots}\), and Lemma 6.3 isolates the ordinary characteristic-zero Taylor ideal from positive-slot Witt carries.
- **Multi-prime \(\ell\)-adic local simulation and lattice transference for a single witness (Section 1.5, printed/PDF pp. 7--8; Appendix A, pp. 96--98).**
  To obtain a contradiction from *one* hypothetical exceptional object rather than an infinite sequence at separated scales, one selects many auxiliary simulation primes \(\ell\) and approximates the integer probe difference \(S_1-S_2\equiv D_\ell\pmod{\ell^b}\) at each \(\ell\) by small-entry matrices \(D_\ell\) evaluated at \(\ell\)-adically nearby digit tuples, using Minkowski/dual-lattice transference so one fixed characteristic-zero probe family remains nondegenerate across all large certificate primes \(p\).

Inspection scope (2026-12-13, for author Yin): direct reading of Theorem A, Corollary 1.1, the Section 1.5 proof outline, the Section 6 Witt-variable bucketing statements (Lemmas 6.2--6.3), and the Appendix A statement and parameter summary of Theorem A.1.
The coordinating agent rechecked the two discriminant coefficients, the exceptional set and the tower recursion against the retained edition, pp. 2–3 and 96, on 2026-12-13 UTC.
The comparison with the Mahler measure above is a project application check.
Full internal proofs across Sections 2--14 and Appendix A were not audited here, and associated Lean files are excluded under default audit scope.
