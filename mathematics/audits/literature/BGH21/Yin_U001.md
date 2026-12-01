---
author: Yin
---

# Explicit upper bounds for the multiplicity of a prime ideal in a power minus one

<a id="bgh21-u001"></a>
## Source and scope

Yuri Bilu, Sanoli Gun and Haojie Hong state two upper bounds for \(\nu_{\mathfrak p}(\gamma^n-1)\) in Theorems 1.4 and 1.5 on printed p. 3 of arXiv:2108.09857v5.
Yin's source check used printed/PDF pp. 2–4 for these two statements and their normalizations, p. 5 for Theorem 3.1, p. 6 for Lemma 4.2(4.2), p. 9 for the imaginary-quadratic convention, and pp. 11–12 for the auxiliary elements of Proposition 6.1.
The numerical constants, powers, hypotheses and residue-field index in the displayed results were checked in the archived edition.
These statements are accepted as external inputs under the hypotheses specified below.
The underlying logarithmic-form estimates and other external proof dependencies were outside this statement check. [Edition notes](readme.md#bgh21-v5) · [Archived preprint](../../../literature/pdf/BGH21.pdf)

<a id="normalization"></a>
## Valuations, norm and height

Let \(K=\mathbb Q(\gamma)\), let \(\mathfrak p\) be a prime ideal of \(\mathcal O_K\) above the rational prime \(p\), and write \(f=f(\mathfrak p/p)\), \(e=e(\mathfrak p/p)\).
The absolute ideal norm is \(Q=\mathrm N\mathfrak p=\#(\mathcal O_K/\mathfrak p)=p^f\).
The source's \(\nu_{\mathfrak p}(x)\) is the integer exponent of \(\mathfrak p\) in the principal fractional ideal \(x\mathcal O_K\).
Thus \(\nu_{\mathfrak p}(p)=e\); for the local convention \(v(p)=1\) one has \(v(x)=\nu_{\mathfrak p}(x)/e\).
A positive exponent \(b\) of \(\mathfrak p\) contributes \(b\log Q=f b\log p\) to the logarithm of the ideal norm.

Throughout, \(\log^*t=\max(1,\log t)\) and logarithms are natural.
The authors use the absolute logarithmic Weil height \(h(\gamma)=[E:\mathbb Q]^{-1}\sum_{w\in M_E}[E_w:\mathbb Q_{w_0}]\log^+|\gamma|_w\), for any number field \(E\) containing \(\gamma\), where \(w_0\) is the place of \(\mathbb Q\) under \(w\) and the absolute values extend the standard ones on \(\mathbb Q\).
Equivalently, for the primitive integer minimum \(a\prod_i(X-\gamma_i)\) of positive leading coefficient \(a\), the height is \((\log a+\sum_i\log\max(1,|\gamma_i|))/[K:\mathbb Q]\).
The field norm in the quadratic hypothesis below is the rational number \(N_{K/\mathbb Q}(\gamma)\).
The hypotheses allow elements of \(K^\times\) with denominators. [Archived preprint, §2, p. 4](../../../literature/pdf/BGH21.pdf#page=4)

<a id="general-valuation"></a>
## Theorem 1.4 with the absolute prime-ideal norm

Suppose \(\gamma\) is nonzero, of degree \(d=[K:\mathbb Q]\), and is not a root of unity.
For every \(\mathfrak p\) of \(K\) with \(Q\ge\exp\!\big(80000d(\log^*d)^2\big)\), and every integer \(n\ge1\),
\[
 \nu_{\mathfrak p}(\gamma^n-1)
 \ \le\
 Q\exp\!\left(-\frac{0.002}{d}\frac{\log Q}{\log\log Q}\right)
 h(\gamma)\log^* n .
\]
The same absolute ideal norm \(Q\) occurs in both the threshold and the right side.
In degree two it equals \(p\) for split or ramified primes and \(p^2\) for inert primes. [Archived preprint, Theorem 1.4, p. 3](../../../literature/pdf/BGH21.pdf#page=3)

<a id="quadratic-valuation"></a>
## Theorem 1.5 with the underlying rational prime

Suppose \([K:\mathbb Q]=2\), \(\gamma\ne0\) is not a root of unity, and \(N_{K/\mathbb Q}(\gamma)=1\) or \(-1\).
Write \(D_K\) for the discriminant of the number field \(K\).
For every \(\mathfrak p\) above a rational prime
\[
 p\ \ge\ \exp\!\big(\exp(\max\{10^8,\,2|D_K|\})\big)
\]
and every integer \(n\ge1\), the authors' equation (1.1) gives
\[
 \nu_{\mathfrak p}(\gamma^n-1)
 \ \le\
 p\exp\!\left(-0.001\frac{\log p}{\log\log p}\right)
 h(\gamma)\log^* n .
\]
The inequality is per prime ideal of the quadratic field.
At a split rational prime each prime ideal has \(e=f=1\), so Theorem 1.4 at \(d=2\) already gives the same right side once its own absolute threshold is met.
At an inert prime \(e=1,f=2\); Theorem 1.5 uses \(p\) even though \(Q=p^2\), and requires the displayed double-exponential threshold in the underlying prime.
At such a prime an ideal-norm contribution from a positive valuation is \(2\nu_{\mathfrak p}(\gamma^n-1)\log p\).
These theorems bound the multiplicity at each eligible prime ideal; no lower bound for that multiplicity or total prime contribution is asserted. [Archived preprint, Theorem 1.5 and Remark 1.6(2), p. 3](../../../literature/pdf/BGH21.pdf#page=3)

<a id="yu-bound"></a>
## Theorem 3.1 for a product of local units

Let \(K\) be a number field of degree \(d\), let \(\mathfrak p\) be a prime of \(K\) above a rational \(p\ge5\), and put \(Q=\mathrm N\mathfrak p\) and \(\mathbb F_{\mathfrak p}=\mathcal O_K/\mathfrak p\).
Choose a primitive \(2^u\)-th root of unity \(\zeta\in K\) with \(u\) maximal, so that \(K\) contains no primitive \(2^{u+1}\)-th root.
Let \(k\ge1\) and let \(\alpha_1,\ldots,\alpha_k\in K^\times\) be multiplicatively independent with \(\nu_{\mathfrak p}(\alpha_i)=0\) for each \(i\).
Bars denote reduction of these local units, including \(\zeta\), in \(\mathbb F_{\mathfrak p}^\times\).
For the positive choice of the real parameter \(\delta\), the theorem permits
\[
 0<\delta\le
 \begin{cases}
  [\mathbb F_{\mathfrak p}^{\times}:
            \langle\bar\zeta,\bar\alpha_1,\ldots,\bar\alpha_k\rangle],
      & [K(\sqrt{\alpha_1},\ldots,\sqrt{\alpha_k}):K]=2^k,\\[2pt]
  1, &\text{otherwise}.
 \end{cases}
\]
Thus \(\delta=1\) is always available, whereas using a larger residue index requires the full square-root degree for the actual list of inputs.
Define
\[
 \Omega=\max\!\left\{\frac{Q}{\delta}
             \left(\frac{k}{\log Q}\right)^k,\ \exp(k)\log Q\right\}.
\]
For rational integers \(b_1,\ldots,b_k\), not all zero, set \(B=\max_i|b_i|\).
With the absolute height, integer ideal valuation and \(\log^*\) of the [normalization above](#normalization), equation (3.1) is
\[
 \nu_{\mathfrak p}\!\left(\alpha_1^{b_1}\cdots\alpha_k^{b_k}-1\right)
 \ \le\
 10^5 d^{\,k+2}(\log^*d)^3\,30^k k^{5/2}(\log^*k)
 \left(\prod_{i=1}^{k}h(\alpha_i)\right)\Omega\,\log^*B .
\]
Multiplicative independence and the condition on the exponents ensure the argument of the valuation is nonzero.
The authors present this form of Yu's bound as a simplification of Stewart's Lemma 3.1, itself derived from Yu.
The accepted constants here belong to the displayed Bilu–Gun–Hong formulation. [Archived preprint, §3, Theorem 3.1, p. 5](../../../literature/pdf/BGH21.pdf#page=5)

<a id="split-auxiliaries"></a>
## Proposition 6.1 for an imaginary quadratic field

Let \(K\) be imaginary quadratic with field discriminant \(D_K\), and write \(\sigma\) for its nonidentity automorphism.
The set \(S(K)\) on p. 11 consists of rational primes \(\ell\) split in \(K\) with \(\ell\ge\sqrt{|D_K|}\).
For each such \(\ell\), choose one prime ideal \(\mathfrak l\mid\ell\) and an integral ideal \(\mathfrak a\) in its inverse ideal class with \(\mathrm N\mathfrak a<\sqrt{|D_K|}\).
Choose \(\alpha\) generating \(\mathfrak l\mathfrak a\) and put \(\theta_\ell=\alpha/\sigma(\alpha)\).
The small-norm auxiliary ideal permits this construction at split primes even when \(\mathfrak l\) is nonprincipal.

The proposition gives \(N_{K/\mathbb Q}(\theta_\ell)=1\).
In its height formula the authors' \(O_1(C)\) has absolute value at most \(C\), and their convention is \(\eta_K=1\) in the imaginary quadratic case.
Thus item 1 gives
\[
 \left|h(\theta_\ell)-\tfrac12\log\ell\right|
              \le \tfrac14\log|D_K|.
\]
Item 2 gives the further bound \(h(\theta_\ell)\le0.51\log\ell\) when
\(\ell\ge\exp\!\big(100\sqrt{|D_K|}\log|D_K|\big)\). [Conventions, §2, p. 4](../../../literature/pdf/BGH21.pdf#page=4) · [Imaginary-quadratic convention, §5, p. 9](../../../literature/pdf/BGH21.pdf#page=9) · [Proposition 6.1(1)–(2), p. 11](../../../literature/pdf/BGH21.pdf#page=11)

At \(\mathfrak l\) and \(\sigma(\mathfrak l)\) the two integer ideal valuations of \(\theta_\ell\) are respectively \(+1\) and \(-1\) for the displayed choice of \(\alpha\).
Indeed neither \(\mathfrak a\) nor its conjugate has a factor above \(\ell\).
At every prime ideal over any other rational prime in \(S(K)\) the valuation is zero by the same norm bound.
Item 3 also gives disjointness from every other rational prime exceeding \(\sqrt{|D_K|}\); valuations at smaller auxiliary primes are allowed.
In the wording of that item, disjointness from members of \(S(K)\) concerns the members distinct from \(\ell\), as its own valuations and the construction show.

For any distinct \(\ell_1,\dots,\ell_k\in S(K)\), item 4 gives multiplicative independence of \(\theta_{\ell_1},\ldots,\theta_{\ell_k}\) and
\[
       [K(\sqrt{\theta_{\ell_1}},\ldots,\sqrt{\theta_{\ell_k}}):K]=2^k .
\]
The own-prime valuations \(\pm1\) and zero cross-valuations also show directly why each selected \(\theta_{\ell_i}\) can be detected separately in a multiplicative relation or a relation modulo squares.
The square-root degree here applies to the selected auxiliary list; Theorem 3.1 tests the list actually used in the logarithmic form. [Archived preprint, Proposition 6.1(3)–(4) and its continuation, pp. 11–12](../../../literature/pdf/BGH21.pdf#page=11)

<a id="height-lower-bound"></a>
## The quadratic height floor in Lemma 4.2

For an algebraic number \(\gamma\) of degree exactly two which is not a root of unity, equation (4.2) gives
\[
                   2h(\gamma)\ge\log\!\left(\frac{1+\sqrt5}{2}\right).
\]
The input is the ordinary absolute logarithmic height, and the degree-two statement has no hypothesis on \(N_{K/\mathbb Q}(\gamma)\).
The authors attribute the bound to Schinzel. [Archived preprint, Lemma 4.2, p. 6](../../../literature/pdf/BGH21.pdf#page=6)
