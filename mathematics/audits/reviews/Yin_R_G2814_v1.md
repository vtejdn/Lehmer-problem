---
author: Yin
---

# Moment bounds at small logarithmic budgets

<a id="finding"></a>
## Independent review of the finite estimates

At 2026-12-30T02:19 UTC an isolated agent working for Yin reviewed the complete statement and argument of [C933 v229](../../claims/Yin_C_G0933_v229.md#statement) at SHA-256 `870C2FDDA50E0D6FA761799485E180BAF59ED45A1F826794780D6B4A41CC21C0`.
The reviewer had no part in developing the proof and reported initial findings from the fixed text before consulting the cited inputs and their selected assessments.
No development discussion, author defense or prior review supplied the verdict.
I find (1)–(8) and the two final divisibility specializations proved within their stated ranges.

### The lower bound and the transition

For \(|u|\le1\) and a root \(\beta\) of the polynomial being evaluated, put \(v=\bar u\beta/\max(1,|\beta|)^2\).
The inequality \(|u-\beta|\le\max(1,|\beta|)|1-v|\) follows by squaring, with equality for exterior \(\beta\).
The difference \(e^x|1-e^{-x}v|^2-|1-v|^2=(e^x-1)(1-e^{-x}|v|^2)\) verifies the displacement cost \(x/2\) per factor.
Indeed the Poisson mean of the boundary logarithm contributes \(\log\max(1,|\beta|)+\log|1-e^{-x}v|\), also for a circle zero by logarithmic integrability and the Fourier expansion.
This checks the use of v177 even for \(x=0\) at an interior point and for a reversed polynomial of degree below \(m\).
Reversal at an exterior root contributes exactly \(m\log B_i\).
The integer resultant has modulus at least one, including for constant \(Q\), since a common root would force divisibility by the primitive irreducible \(P\).
Its factor \(q^m\) combines with the reversal terms to give \(m\mu\).
The same Poisson calculation gives \(\mu-U\) for the denominator before raising it to the power \(n\).
The finite mixture \(g\) is a positive probability density bounded above and away from zero.
Thus Jensen's inequality subtracts exactly \(\mathcal H(g)\), and \(pm<\kappa D\) yields (3) since both \(\mu\) and the displacements are nonnegative.

At distance \(y>0\) from a circle root, the scales with \(x_j\ge y\) cost \(O(\sum 1/x_j)\) and the others cost \(O(\sum x_j/y^2)\), each \(O(1/y)\).
Convexity applied to the numbers \(\lambda_j\) with probabilities proportional to \(k_j\) retains the term \(\sum_j\lambda_j\log\lambda_j\) after integration.
The other term in (6) uses \(1-e^{-x_j}\asymp x_j\) with absolute constants.
The kernel maxima are \(O(1/t)\), the sum of expected displacements is at most \(d\), and the combined contribution to \(U\) outside the circle diagonals is at least \(-d\log2\).
The identity \((\kappa-1)j\log2-\log\lambda_j=\log A_\kappa(t)\) gives the leading term in (4) uniformly through \(\kappa=1\), including \(J=0\) and \(s=0\).
At \(p=2\) the last summand bounds the whole geometric sum within a factor two, so replacing \(J\log2\) by \(\log(1/t)\) costs \(O(n)\).

### Integral principal parts and one weight

The ratio of the product of the widths to the covolume at length \(\ell d\) is \(2^v\Delta^{\ell-1/2}q^{\ell-1}e^{\ell\mu}\ge1\).
I checked the derivative product by pairing the ordered root differences and the lattice index \(q\) at each added degree by primitive division.
The single-factor lattice argument in C147 v227 works in degree one and after a sign change of the leading coefficient.
For \(q>1\) its constant is at most \(C_P\).
For \(q=1\) the adjusted widths have unchanged product since \(\prod B_i=e^\mu\).
After tripling the adjusted radii, even the half-sized product of intervals and disks has volume exceeding the covolume.
Two distinct points therefore coincide modulo the lattice and their nonzero difference lies in the full product.
Irreducibility makes every coordinate of that difference nonzero.
The first \(d\) shifts therefore form a real basis by the Vandermonde determinant, including the single vector for \(P=\pm X\).
Nearest-integer rounding costs at most half the sum of the coordinate bounds, and one extra vector fits within \(C_P L_i\).
The correction at order \(\ell\) preserves the higher orders, so the top nonzero list survives and the common numerator has degree below \(nd\).

The arc estimate gives \(\nu(Y_i<x)\le x\), including \(w_i=0\).
Integrating at \(x=u e^{-r}\) for \(r\ge0\) bounds the total logarithmic loss by \(d\kappa u\).
Below the cutoff the remaining factor \((Y_i/u)^{\kappa-p\ell}\) is at most one.
The bound \(Y_i\ge1-|w_i|\) gives the common majorant \(1+\max(Y_i,v_i)^{-\kappa}\) for the weighted inverse powers at every order.
The arc estimate bounds its integral by \(1+I_i\le2I_i\) by comparison with a uniform variable on \([0,1]\).
Taking a maximum before the power and summing only over roots afterward proves (5) even for \(0<p<1\).
The dyadic integral at \(2^{-J}\) costs at most \(2A_\kappa(t)\), and moving the cutoff to \(t/d\) costs at most \((2d)^\kappa\).
Together with \(p\log n\le\kappa\) this gives the upper error independently of \(D\).
Summation for the three fixed regimes gives (2).

### Several factors and scope

After cancellation the surviving order \(l\) satisfies \(n\le\ell_i\le l\le na_i\), giving both the required degree and the allowed loss for (4).
The remaining denominator costs \(O_T(\kappa)\) in the logarithm.
In the reverse direction each summand alone has its specified pole, and \(\sum p\ell_i t/(ha_i)\le\kappa t\).
The bounded number of added scales multiplies the geometric sum by at most \(\exp(O_T(1+\kappa))\).
This yields the maximum in (8), while \(T\nmid Q\) is the union of the conditions \(\operatorname{ord}_{P_i}Q\le a_i-1\), giving the minimum.

The cited source records support the conventions and the strict volume argument has a local proof.
I found no unresolved proof input or source issue in the inspected uses.
At \(n=1,p=2\) the right side of (5) is at least \(5\log d\), whereas the record comparison gives \(\log d\ge Z-O(\log Z)\).
Thus (5) alone does not give \(\log^+\mathcal M^{(2)}_{1,D}(P,t)=o(Z)\) at the critical degree.
I checked the comparison statements without reauditing their full proofs or the original literature.
Strategy and Task references serve only as provenance here.
This review covers the intermediate result and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v229.md#origin) | Fixed-power comparison and origins of the two arguments. |
| [Finding](#finding) | [One factor](../../claims/Yin_C_G0933_v229.md#statement) | Admissibility, uniformity in all four parameters, (1)–(2) and the second moment. |
| [Finding](#finding) | [Finite bounds](../../claims/Yin_C_G0933_v229.md#bounds) | Arbitrary finite laws, constants in (3)–(5) and the limit of the record comparison. |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_G0933_v229.md#evaluation) | Reversal, resultant, Poisson means and weighted logarithms. |
| [Finding](#finding) | [Scales](../../claims/Yin_C_G0933_v229.md#scales) | Entropy (6), diagonal gain and uniform lower bound. |
| [Finding](#finding) | [Principal parts](../../claims/Yin_C_G0933_v229.md#poles) | Both lattice estimates, descending corrections and (7). |
| [Finding](#finding) | [Weight](../../claims/Yin_C_G0933_v229.md#weight) | Loss, all positive exponents, degree and upper error. |
| [Finding](#finding) | [Several factors](../../claims/Yin_C_G0933_v229.md#several) | All prescribed orders in (8), coprimality and the union condition. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Probability normalization, linear factors and circle zeros. |
| [Finding](#finding) | [Resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | Leading coefficient and absolute product. |
| [Finding](#finding) | [Displacement](../../claims/Yin_C_G0933_v177.md#evaluation) | Formula (3) for the original or reversed polynomial. |
| [Finding](#finding) | [Poisson mean](../../claims/Yin_C_G0933_v210.md#determinants) | The opening single-root formula including the nonmonic mean. |
| [Finding](#finding) | [Discriminant](../../claims/Yin_C_G0147_v225.md#discriminant) | Root product, integrality and degree one. |
| [Finding](#finding) | [Simultaneous construction](../../claims/Yin_C_G0147_v227.md#statement) | Construction precedent and normalizations only. |
| [Finding](#finding) | [Lattice](../../claims/Yin_C_G0147_v227.md#lattice) | Covolume (7), rounding (8) and strict volume proof. |
| [Finding](#finding) | [Pole correction](../../claims/Yin_C_G0147_v227.md#proof) | Specialization of (11) to one factor and ordinary poles. |
| [Finding](#finding) | [Volume attribution](../literature/Fuk19/readme.md#edition) | Section 1.3, Theorems 1.3.1–1.3.2, strict case only. |
| [Finding](#finding) | [Second moment](../../claims/Yin_C_G0933_v226.md#statement) | Identical admissibility at the stated specialization and error in (1). |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Definition (9) and the scope of the shrinking sequence. |
| [Finding](#finding) | [Critical ratio](../../claims/Yin_C_G0933_v226.md#records) | Parameters, growth of \(Z\) and the first-power target in (4). |
| [Finding](#finding) | [Integral lifts](../../claims/Yin_C_G0933_v230.md#statement) | Relation between the second moment at power one and the squared lift norm in (1). |
| [Finding](#finding) | [Degree comparison](../../claims/Yin_C_G0933_v230.md#records) | Critical scale, bound (4) and the open minimum over classes. |
