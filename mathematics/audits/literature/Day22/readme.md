# Alberto Dayan, Weakly separated Bessel systems of model spaces

<a id="overview"></a>
## Unaudited discovery overview

Day22 identifies the [article in *Canadian Mathematical Bulletin* 65(3) (2022), pp. 723–742](https://doi.org/10.4153/S0008439521000850).
The inspected text is the [retained 18-page preprint](../../../literature/pdf/Day22--arxiv-v2.pdf#page=1), [arXiv:2102.03447v2](https://arxiv.org/pdf/2102.03447v2).
On p. 1 the arXiv stamp reads September 24, 2021, and the manuscript date at the foot of the page is September 27, 2021.
All locators below use the preprint’s printed pages, which agree with the PDF page positions.
The journal text was not compared.

Dayan relates interpolation by bounded analytic functions on the disk to the geometry of the Hardy model spaces \(H_\Theta=H^2\ominus\Theta H^2\).
The abstract and introduction describe applications to sequences of matrices and the limits of decomposing Bessel systems into finitely many Riesz systems.
[Theorem 1.3, p. 5](../../../literature/pdf/Day22--arxiv-v2.pdf#page=5) gives a sufficient condition for a [Riesz system](#systems) in terms of pairwise angles and an upper norm bound.
[Theorem 2.1, p. 6](../../../literature/pdf/Day22--arxiv-v2.pdf#page=6) relates the angle of two model spaces to a corona bound for their inner functions.
[Theorem 2.4, p. 7](../../../literature/pdf/Day22--arxiv-v2.pdf#page=7) identifies the distance of the normalized Szegő kernel at \(z\) from \(H_\Theta\) with \(|\Theta(z)|\).
In the proof of Theorem 1.3 on the same page, Dayan omits an index \(n_z\) minimizing this distance.
The angle bound keeps the remaining moduli away from zero, and the Bessel bound controls \(\sum_{j\ne n_z}(1-|\Theta_j(z)|^2)\) uniformly in \(z\).
Together these estimates give the product bound (1.4).

<a id="systems"></a>
## Yin’s comparison of Riesz systems and multiple interpolation

A Codex agent for Sheng Yin inspected the rendered preprint on pp. 1–3 at 2026-12-26T09:25 UTC and pp. 5–7 and 18 at 2026-12-26T09:26 UTC.
The retained PDF has SHA-256 `394aaa464397da900711f34dc00d67808216cd9931bdcc7256701267137f838c`.

[Theorem 1.1, p. 2](../../../literature/pdf/Day22--arxiv-v2.pdf#page=2) concerns a sequence of inner functions \((\Theta_n)_{n\in\mathbb N}\) whose product \(\Theta=\prod_n\Theta_n\) converges uniformly on compact subsets of \(\mathbb D\).
Write \(H_n=H_{\Theta_n}\).
The theorem gives the following equivalent conditions.

1. For every bounded sequence \((\phi_n)\) in \(H^\infty\), some \(\phi\in H^\infty\) satisfies \(\phi-\phi_n\in\Theta_n H^2\) for all \(n\), as in (1.2).
   The paragraph following the theorem explains why \(\Theta_n H^\infty\) gives the same condition.
2. There is a single \(C\ge1\) such that for every choice of unit vectors \(h_n\in H_n\) and every \(a\in\ell^2\), (1.3) gives
   \[
   C^{-2}\sum_n |a_n|^2
   \le \left\|\sum_n a_n h_n\right\|_{H^2}^2
   \le C^2\sum_n |a_n|^2.
   \]
3. Some \(\eta>0\) satisfies \(|\Theta(z)|\ge\eta\inf_n|\Theta_n(z)|\) for every \(z\in\mathbb D\).

The two bounds in (1.3) define a Riesz system, and the upper bound alone defines a Bessel system.
For finite sums, writing a nonzero vector \(v_n\in H_n\) as \(\|v_n\|h_n\) gives the stable direct sum estimate with \(\sum_n\|v_n\|^2\) on the two sides.
Dayan rewrites condition (iii) as the generalized Carleson condition
\[
  \inf_{z\in\mathbb D}\sup_n\prod_{j\ne n}|\Theta_j(z)|>0
  \qquad\text{(1.4)}.
\]
The omitted index may depend on \(z\).
The equivalent strong separation condition (1.5) requires a uniform positive lower bound for the sine of the angle between each \(H_n\) and the closed span of all the others.
[Weak separation, p. 3, (1.6)](../../../literature/pdf/Day22--arxiv-v2.pdf#page=3) requires only \(\inf_{n\ne j}\sin(H_n,H_j)>0\).
Theorem 1.3 states that every weakly separated Bessel system of model spaces in \(H^2\) is a Riesz system, with no uniform bound on the dimensions assumed.
For \(\Theta_n=b_{\lambda_n}^{m_n}\), where \(b_{\lambda_n}\) is the Blaschke factor at \(\lambda_n\), the paragraph after (1.6) interprets (1.2) as simultaneous interpolation of the values and derivatives of \(\phi_n\) through order \(m_n-1\) at \(\lambda_n\).

For a finite family of finite Blaschke products \(B_i\), the grouped zero condition under comparison is
\[
 \prod_{a\in Z(B_i)}\prod_{j\ne i}|B_j(a)|\ge\delta>0
 \qquad\text{for every }i,
\]
where \(Z(B_i)\) counts multiplicities.
Since every factor is at most one, the product over \(j\ne i\) is at least \(\delta\) at each such zero \(a\).
This checks those points only.
Invoking (1.4) requires a bound throughout the disk, while using Theorem 1.3 requires the pairwise angle bound (1.6) and a Bessel bound.
The constant \(C\) in (1.3) is for the given system.
These statements alone supply no common constant for varying finite families from the grouped zero bound.
The direct estimates for angular clusters, including their dependence on the separation and size parameters, remain with the local argument.

Dayan cites [10, Theorem 3.2.14] for Theorem 1.1 and [11, Lecture IX] for the angle formulation.
The [bibliography on p. 18](../../../literature/pdf/Day22--arxiv-v2.pdf#page=18) identifies these as Nikolski’s *Operators, Functions, and Systems*, volume 2, and *Treatise on the Shift Operator*.
Only Dayan’s statements, the indicated proof steps and those reference entries were checked.
The books and the journal edition were not inspected.
This comparison makes no claim of historical priority and supplies no independent proof review or decision to adopt a theorem.
