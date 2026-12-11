---
author: Yin
---

# Review of cyclotomic ramification in the discriminant of a power

<a id="finding"></a>
## The simultaneous divisibility and effective discriminant bound hold

At 2026-12-11T13:03 UTC an agent for Yin independently checked the complete statement and proof of G0219 v9, including the equality example.
The reviewer received the fixed candidate and the questions to check, had no role in developing the argument, and consulted neither development discussions, author explanations nor earlier findings on this candidate.

For a partial fibre the affine Galois action fixes the root \(\gamma\) carrying the mean label of the orbit.
The inclusions \(\mathbb Q(y^p)=\mathbb Q(\gamma^p)\subseteq\mathbb Q(\gamma)\subseteq\mathbb Q(y^p)\) give equality, so the conjugates \(g\) index the distinct \(p\)-th powers without repetitions.
Write \(y=\gamma\zeta_p^t\) with \(t\ne0\bmod p\).
Over each embedding of \(F\), the possible restrictions to \(\mathbb Q(\zeta_p)\) form the full coset prescribed by its restriction to \(E\), since the group over \(F\) restricts to the subgroup fixing \(E\).
Multiplication by \(t\) therefore makes the occupied labels disjoint for different embeddings of \(E\).

The monic minimum of \(\gamma\) over \(E\) and its translates partition the rational conjugates of \(\gamma\) into exactly the indicated groups.
The cyclotomic extension is totally ramified, so every translate has the same residue polynomial at the unique prime of \(E\), and differences of corresponding coefficients have valuation at least \(1/j\) with \(v(p)=1\).
Subtracting the group polynomial vanishing at \(g\) gives the bound \(1/j\) for the sum of \(v(g-g')\) over each other group.
Every \(g'\) in that group has the fixed label \(a\) available among its omitted labels.
The corresponding difference contributes \(v(g-g')\), and each of the other \(p-h-1\) omitted labels contributes at least \(\min\{v(g-g'),1/(p-1)\}\).
For nonnegative terms of total at least \(1/j\), truncation at \(1/(p-1)\le1/j\) leaves total at least \(1/(p-1)\).
The total in each other group is therefore at least \(1/j+(p-h-1)/(p-1)=1\).

An omitted root \(u'\) contributing positive valuation for an original root \(u\) is a unit, and \(u^p/(u')^p\) reduces to one while its numerator and denominator are distinct.
If \(u^m=(u')^m\), the ratio would be a nontrivial \((m/p)\)-th root of unity, and the \((m/p)\)-th roots of unity have distinct reductions since \(p\nmid m/p\).
Hence \(u\) and \(u'\) lie in different fibres of the \(m\)-th power map, and \((u')^m\) belongs to the powered orbit because \((u')^p\) belongs to the \(p\)-th power orbit.
Even if distinct \(p\)-th powers merge under further powering, the omitted roots themselves remain distinct for fixed \(u\), so each selected difference occurs in \(I_m\) with its required multiplicity.
All other differences are integral, and divisibility for the different rational primes combines in the nonzero integer \(I_m\).
The exact between-fibre product, the within-fibre contribution across the whole orbit and the lower bound \(H\ge\prod h_p\) give (6) with the negative sign on \(n^{-1}\log|I_m|\).
The common power-fibre size gives the stated measure multiplier, and Hadamard's inequality gives the lower bound on \(\log D_{y^m}\).

The elementary binomial bounds give effective upper and lower constants for \(\pi(v)\) and hence an effective choice of \(Q\).
During clearing, a step with \(h_p=p-1\) removes \(\zeta_p\) from all subsequent fields, so the product of the measure multipliers costs at most \(\exp(O_Q(1/x))\).
For the remaining partial primes \(q_j=j-1/j\) and \(\log j/q_j\) decreases from \(\rho\) at \(j=2\).
The bounds in (7) give \(r_x b_p-a_p\ge(1+4/Y)(\rho q_j-\log j)\).
When the first index is large and the crossing occurs later, this surplus from the first prime exceeds the cost of the last prime, since the indices decrease weakly.
For bounded first index the last cost is bounded, and a first-prime crossing costs at most \(x+\log Q\).
Thus the crossing costs at most \(x+O(1)\), using \(r_x(L+1)=x+O(1)\).
It forces \(\mu_{y^m}\ge1/2\) and gives (1).

In the other case each partial prime contributes at least \(\tfrac32(x-\rho)\), leaving enough degree-preserving primes to take \(k^2\) of them.
The finite determinant for these distinct primes has numerator at least \(2k^2(kx-L-\log(k+k^2))=(2+o(1))k^2L\), and denominator \(O_Q(Yk^4)\).
Since \(L/k^2\to\rho/4\), it gives the required lower bound of order \(Y^{-1}\).
The estimates use effective constants and thresholds, and the explicit bounded-\(D\) gap covers the bounded range of \(L\).
The norm estimate covers nonunits.
On a sequence with \(\mu\to0\), (1) forces \(L=\log D\to\infty\), and division of its logarithmic form by \(\sqrt L\) gives (2).
The coefficient of \(\sqrt L\) is \(1/\sqrt3\) times the preceding shifted-prime coefficient.

In the example, \(\gamma+\gamma^{-1}=\sqrt{-p}\) and \((\gamma-\gamma^{-1})^2=-(p+4)\) give the indicated biquadratic field, since the two negative square classes are independent by their valuations at \(p\).
The four conjugates \(\pm\gamma^{\pm1}\) retain distinct \(p\)-th powers by oddness and nontorsion.
The quadratic Gauss sum is purely imaginary and its squared modulus is \(p\), identifying the common quadratic field.
The two relative degrees over that field are coprime, which gives \(j_p=2\).
Modulo the chosen prime over \(p\), \(g^2=-1\), so only \(-g^{-1}\) among the other conjugates reduces to \(g\).
Their difference has valuation \(1/2\) and their restrictions to the quadratic field differ.
All \(p\)-th roots of unity reduce to one, while each nontrivial difference between two of them has valuation \(1/(p-1)<1/2\).
The same-label difference thus contributes \(1/2\), every one of the other \(p-h_p-1\) omitted labels above this conjugate contributes exactly \(1/(p-1)\), and the other groups of factors contribute zero.
Summation gives \(v_p(I_p)=\deg y\).
This verifies the stated local sharpness, with the size of the remaining prime factors of \(I_p\) left open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Unrestricted bound](../../claims/Yin_C_G0219_v9.md#bound) | Effective absolute constant, comparison of exponents, and the liminf for shrinking logarithmic Mahler measure. |
| [Finding](#finding) | [Partial prime fibre](../../claims/Yin_C_G0219_v9.md#local) | Fixed root, field equalities, label cosets, congruent group polynomials and the valuation sum at each other embedding. |
| [Finding](#finding) | [Simultaneous divisibility](../../claims/Yin_C_G0219_v9.md#joint) | Preservation and multiplicity of positive contributions, squarefree divisibility, discriminant identity, degree and measure estimates. |
| [Finding](#finding) | [Prime selection](../../claims/Yin_C_G0219_v9.md#selection) | Effective primes in the interval, removal of full and maximal partial fibres, ordered crossing and additive cost. |
| [Finding](#finding) | [Degree-preserving primes](../../claims/Yin_C_G0219_v9.md#determinant) | Prime counts, determinant hypotheses and constants, effectivity, the bounded range, and nonunits. |
| [Finding](#finding) | [Exact local valuation](../../claims/Yin_C_G0219_v9.md#sharp) | Biquadratic unit construction, cyclotomic intersection, unique collision and exact valuation at \(p\). |
| [Finding](#finding) | [Affine twist](../../claims/Yin_C_G0219_v7.md#torsion) | Fixed root over the field of the \(p\)-th power and its cyclotomic extension. |
| [Finding](#finding) | [Squarefree discriminants](../../claims/Yin_C_G0219_v6.md#joint) | Coordinate count, exact within-fibre charge, measure and Hadamard bound. |
| [Finding](#finding) | [Complementary product](../../claims/Yin_C_G0219_v2.md#fibres) | Between-fibre identity, integrality, and monotonicity of the discriminant parameter for units. |
| [Finding](#finding) | [Bounded-parameter gap](../../claims/Yin_C_G0219_v2.md#gap) | Explicit uniform lower bound for bounded original discriminant parameter. |
| [Finding](#finding) | [Clearing primes](../../claims/Yin_C_G0219_v8.md#clearing) | Termination, measure cost, and permanent removal of a primitive \(p\)-th root after a maximal partial step. |
| [Finding](#finding) | [Shifted-prime bound](../../claims/Yin_C_G0219_v8.md#bound) | Earlier coefficient of \(\sqrt L\) in the comparison. |
| [Finding](#finding) | [Finite determinant](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) | Arbitrary distinct degree-preserving primes for a nonzero nontorsion algebraic unit and the exact finite inequality. |
