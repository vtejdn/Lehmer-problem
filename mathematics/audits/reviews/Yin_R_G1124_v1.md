---
author: Yin
---

# Angular matching of conjugates and prescribed power sums of cyclotomic products

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Several exponents](../../claims/Yin_C_G0907_v2.md#several-grids) | Complete norm, per-embedding choice, radial mass and concavity. |
| [Finding](#finding) | [Cycles of unequal lengths](../../claims/Yin_C_G0907_v2.md#unequal-cycles) | Iteration on each cycle, degree expense and strict positivity threshold. |
| [Finding](#finding) | [Good primes](../../claims/Yin_C_G0907_v2.md#local-income) | Unramified valuations, residue degrees and coverage of all Frobenius cycles. |
| [Finding](#finding) | [Short Frobenius cycles](../../claims/Yin_C_G0907_v2.md#short-residue-cycles) | Complete norm bound, geometric sum, positive fraction and uniform consequence. |
| [Finding](#finding) | [Folded angular limits](../../claims/Yin_C_G0907_v2.md#several-grid-limits) | Uniform marginal estimate for arbitrary assignments, fixed-dimensional joint limit and consecutive-length examples. |
| [Finding](#finding) | [Finite trace criterion](../../claims/Yin_C_G0910_v1.md#finite-prefix) | Necessity, sufficiency, dependence of constants, simultaneous conclusions and the zero vector. |
| [Finding](#finding) | [Signed blocks](../../claims/Yin_C_G0910_v1.md#signed-blocks) | Ramanujan sums, triangular integral change of basis and number of required blocks. |
| [Finding](#finding) | [Choice of orders](../../claims/Yin_C_G0910_v1.md#incomparable-orders) | Elementary squarefree count, both signs, divisibility, disjoint root sets and degree upper bound. |
| [Finding](#finding) | [Smooth power resultants](../../claims/Yin_C_G0910_v1.md#smooth-resultants) | All powers supported on the prescribed primes, with all diagonal and ordered cross-block multiplicities. |
| [Finding](#finding) | [Degree and separation](../../claims/Yin_C_G0910_v1.md#degree-separation) | Totient count, universal lower degree, inverse-degree separation and positive-degree zero example. |
| [Finding](#finding) | [Two frequencies and cutoff](../../claims/Yin_C_G0910_v1.md#two-frequencies) | Integer trace data, example, truncated sum, full Abel limit, tail and signs in the cutoff identity. |

<a id="finding"></a>
## Independent examination of the two fixed proofs

At 2026-12-10T08:09 UTC, a reviewer for Yin outside the development of both arguments examined the two fixed texts and their cited mathematical inputs.
The reviewer received the scope and fixed inputs without proof-development dialogue, author explanations, or prior review conclusions.
Both proofs establish their stated results at the indicated scopes.

### Norms, Frobenius cycles and angular limits

At an embedding the selected normalized chord is bounded by \(2\sinh(u+v)\), and each additional normalized factor contributes at most \(2\cosh u'\).
Absorbing those factors gives the factor \(2^r\).
The averaged radial mass is \(Sh\) because the unit has \(\sum_i|y_i|=2m\).
The two concavity inequalities have the stated directions, and nontorsion ensures a positive argument for every logarithm.
On a cycle of length \(\ell\), summing the iterated angle bound multiplies the sum of local errors by \(1+p+\cdots+p^{\ell-1}\).
Using the length of each cycle gives the stated \(B\), while the norm charges each distinct exponent once.
Taking \(G\ge0\) gives the claimed strict threshold, including the one-cycle-length case.

At a good prime the lifts of the \(f_\varphi\) conjugate residues of a factor have equal finite depth, since a lift equal to its Teichmüller representative would make the original algebraic unit torsion.
When the residue order divides \(n\), the first binomial term has valuation \(t_\varphi\) for \(q\nmid n\), including \(q=2\).
Factors whose residue order does not divide \(n\) have valuation zero.
Each residue generates its field of size \(q^{f_\varphi}\), so it returns at \(q^\ell-1\) precisely for \(f_\varphi\mid\ell\).
The product of norms counts at least \(d\) units of valuation when all occurring lengths are represented.
With \(x=(q^f-1)h\le1\), the chosen \(L\) gives \(\log L/(L-1)\le x^{1/3}\) and \((L+1)x/3\le x^{1/3}/3+x\).
Summing over \(f\) gives the factor \(1/(1-q^{-1/3})\).
The alternative \(H>1\) and the inequalities \(H\le Am\), \(t_\varphi\ge1\) give the same lower bound for positive short-cycle mass.
Taking \(A=q^t\) for each fixed real \(t\) yields the assertion in probability for a fixed good prime.

For one-dimensional equidistribution a choice of one exponent from each exceptional index would give a sequence of nontorsion powers of height tending to zero.
Its folded distribution functions converge uniformly to \(x/\pi\) by continuity of the limit.
Integrating the lower bound on the mass above each angle threshold loses at most \(\pi\varepsilon_j\sum_n w_{jn}\), which tends to zero even for a growing number of choices.
In fixed dimension \(r\) the character condition ensures strictness, including avoidance of disconnected proper subgroups, and the sum of the \(r\) powered heights controls the tuple height.
Restriction from the original field counts joint orbit points with equal multiplicity.
The folded minimum is continuous on the torus and has Haar survival function \((1-x/\pi)^r\).
For two consecutive lengths the annihilating coefficients must satisfy both \(c_1+pc_2=0\) and \(c_1+c_2=0\).
The three-length relation follows by direct substitution.
These applications use the orbit measure, height and strictness in Bilu's published Theorem 1.1 on page 465, as recorded in the [source unit](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures).
The review accepts that established theorem at its statement and applicability level.

### Prescribed traces and all smooth powers

The formal logarithmic derivative gives \(\sum_{j\mid k}j b_j=u_k\) with integral \(b_j\) for every integer polynomial in the stated monic normalization.
For a block \(\Phi_{Sm}(X^j)\), fiber summation contributes \(j\mu(m)c_S(k/j)\) if \(j\mid k\) and zero otherwise.
Expansion of \(c_S\) gives the claimed triangular matrix with diagonal \(\mu(S)=\pm1\), so the number of signed blocks is \(O_{H,\mathcal P}(U)\).
The squarefree sieve loses at most \(3L/4+\sqrt{2WL+1}\) candidates, which leaves at least \(L/8\) for the stated \(L\).
Multiplying a chosen \(v_i\) by the auxiliary prime reverses the sign of its Möbius value.
Divisibility of the resulting \(m_i,m_l\) would force \(v_i\mid v_l\) inside an interval of ratio less than two, preserving incomparability between distinct indices.
All orders in block \(i\) have precisely \(m_i\) as their prime-to-\(2SH!\) part, giving disjoint root sets and degree \(O_{H,\mathcal P}(U^2)\).

Within a block the \(j\) preimages of each primitive \(M\)-th root contribute the same value of \(\Phi_M(\zeta^n)\).
The primitive powers give each root of order \(M/g\) with multiplicity \(\varphi(M)/\varphi(M/g)\), for \(g=\operatorname{rad}(n)\).
The cyclotomic resultant at indices \(M/g,M\) has absolute value \(p^{\varphi(M/g)}\) if \(g=p\) and one if \(g\) contains two or more primes.
Every ordered cross-block pair of orders remains incomparable after powering the first by any supported \(n\), since their respective prime-to-\(2SH!\) parts are unchanged.
This proves the full simultaneous resultant assertion even for arbitrarily high powers of the specified primes.

Expanding the square of \(a/\varphi(a)\) over squarefree divisors bounds its sum up to \(y\) by a convergent Euler product times \(y\).
Dyadic summation then bounds the number of indices with \(\varphi(a)\le x\) by \(O(x)\).
Since one distinct factor contributes at most \(\sigma(k)\) to the \(k\)-th trace, \(t\gg_H U\) factors require total degree \(\gg t^2\).
The constructed roots have orders \(O_{H,\mathcal P}(U)\), so their distinct powered and unpowered values are separated by at least \(4/\operatorname{lcm}(a,b)\gg_{H,\mathcal P} U^{-2}\).
The degree lower bound converts this to \(c_{H,\mathcal P}/d\).
For the positive-degree zero example the fibers kill the first \(H\) traces and all orders divide one fixed integer, so the same conclusions hold after adjusting the constant.

For the two-frequency specialization only \(k=1\) contributes to the prescribed truncated sum.
In the degree-six example the primitive roots of each of the two orders contribute \(1\) and \(-1\) to the first and second traces, respectively.
Pairwise noncoincidence permits the Abel limit term by term in the finite sum of logarithms over pairs, giving \(d\log2\) and hence the signed tail stated in the claim.
The chord layer identity applies to any finite list without powered collisions and its correction is subtracted from \(J_p+B_d\), giving equality below the certified separation and the displayed lower bound at \(1/d\).
These constructions concern squarefree unions of torsion orbits for a fixed trace prefix.
The cited inputs supply the local valuation, normalized complete norm, Euler product, cyclotomic resultant and analytic identities at their stated uses.
