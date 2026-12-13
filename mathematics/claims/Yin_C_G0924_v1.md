---
author: Yin
---

# Simultaneous unit coefficients in random companion relations

<a id="rate"></a>
## The part of a random determinant visible in every column

Let \(P\) be the monic minimum of a nontorsion algebraic unit of degree \(d\) preserving its degree under every positive power.
Let \(C\) be multiplication by \(z\) on \(\mathbb Z[z]/(P)\) in the power basis and \(v_j=C^j e_1\), where \(e_1\) represents one.
Choose \(j_1,\ldots,j_d\) independently and uniformly from \(0,\ldots,N-1\).
Put \(W=[v_{j_1},\ldots,v_{j_d}]\) and \(D=\det W\).
When \(D\ne0\) let \(q\) be the largest positive integer admitting
\[
             Wc\equiv0\pmod q,\qquad \gcd(c_i,q)=1\quad(1\le i\le d)       \tag{1}
\]
for one vector \(c\in\mathbb Z^d\).
Modulus one is allowed and every admissible modulus divides \(|D|\) by the adjugate identity.
Set \(q=1\) when \(D=0\).

For every deterministic sequence of positive integers \(M_N\) with \(\log M_N=O_P(N)\),
\[
 \begin{split}
        \mathbb E\log\gcd(|D|,M_N)&=o_P(N),\\
        \mathbb E\log\frac{\max(1,|D|)}q&=o_P(N),\\
        \lim_{N\to\infty}\frac1N\mathbb E\log\frac q{\gcd(q,M_N)}
            &=\frac{1}{2(d+1)}\sum_{a<b}|\lambda_a-\lambda_b|,           \tag{2}
 \end{split}
\]
where \(\lambda_a=\log|\alpha_a|\) for the conjugates of the unit and \(\gcd(0,M_N)=M_N\).
The first estimate is uniform for a fixed implied constant in the budget.
One can thus require all coefficients in the same relation to be units and discard the overlap with a preassigned integer of at most exponential size without losing the exponential rate in expectation.
Discarding this overlap does not discard all higher powers of primes dividing \(M_N\).

The rate lies in \([d\,m(P)/(2(d+1)),(d-1)m(P)/(d+1)]\).
Indeed \(\sum\lambda_a=0\), and the cross differences between nonnegative and negative entries alone sum to \(d\,m(P)\); the triangle inequality gives the other endpoint.
Thus a uniform positive lower bound on the rates over these inputs is equivalent to the [unrestricted positive Mahler gap](Yin_C_G0911_v1.md#digits).
All limits here fix \(P\) first.
The question of a uniform lower bound is not answered by the existence of the rates.

The random modulus and the preassigned-divisor test were proposed in delegated exploration of the [companion minor problem](../strategies/Yin_S_G0006.md#integral-minor-proliferation-2026-11-05).
The proof below controls the full prime powers lost at the exceptional primes, not just the common content of the cofactors.

<a id="congruences"></a>
## Linear forms on an interval of the orbit

There is a constant \(K_P\) such that at most \(K_P\) distinct nonnegative indices can lie in any fixed rational hyperplane through zero, meaning that their \(v_j\) belong to it.
This is the unit recurrence case of [van der Poorten and Schlickewei, Theorem 1, p. 216](../literature/pdf/PS91.pdf#page=2).
We prove it directly, including the local zero count of [Strassmann, as stated in their Lemma 1](../audits/literature/PS91/Yin_U001.md#ps91-u001).
Choose a positive \(h\) with \(C^h\equiv I\pmod3\), possible by unimodularity.
For each \(0\le a<h\) and primitive integral row \(w\), interpolate \(w v_{a+hn}\) at \(n\in\mathbb Z_{\ge0}\) by
\[
              w C^a\sum_{k\ge0}\binom{x}{k}(C^h-I)^k e_1.
\]
The coefficients of the \(k\)-th polynomial in \(x\) have 3-adic valuations at least \(k-v_3(k!)\ge k/2\), so the series defines a power series on \(\mathbb Z_3\) with coefficient valuations at degree \(l\) at least \(l/2\).
At least one of its values at \(0,\ldots,d-1\) has valuation at most \(b_a=v_3(\det[v_a,v_{a+h},\ldots,v_{a+(d-1)h}])\).
Indeed this determinant is nonzero by the degree of the \(h\)-th power, and the adjugate and primitivity give the bound.
Thus the last index of a coefficient of maximal 3-adic modulus is at most \(2b_a\).
If the series vanishes at \(u\in\mathbb Z_3\), division by \(x-u\) decreases that last index by one: for original coefficients \(c_l\) the quotient coefficients are \(\sum_{j>l}c_j u^{j-l-1}\), and the last maximal term dominates at the index just before it.
An index of zero admits no root, by strict dominance of the constant.
This bounds the number of distinct zeros in each residue class independently of \(w\), proving the hyperplane assertion.

For \(Q\ge2\) and a primitive row \(w\), uniformly in both,
\[
  \mathbb P_j\{Q\mid wv_j\}\ll_P \frac1{\log Q}+\frac1N.                \tag{3}
\]
In any interval of \(L\) indices, more than \(K_P\) hits would give \(d\) independent columns.
Their determinant would be divisible by \(Q\), by the adjugate and primitivity.
After subtracting the first index of the interval from all exponents, the determinant changes only by a sign, and its modulus is at most \(\exp(c_P L)\) for a fixed \(c_P>0\), by the matrix power bound and Hadamard's inequality.
For large \(Q\) take \(L=\lfloor\log Q/(2c_P)\rfloor\) and partition the sample interval, giving (3); increase the constant for smaller \(Q\).
Successively conditioning on previous columns, a first dependence has conditional probability at most \(K_P/N\), using a rational hyperplane containing their span.
In particular \(\mathbb P(D=0)=O_P(1/N)\).

<a id="fixed"></a>
## Preassigned divisors

For each independent prefix of \(k\) columns, let \(g_k\) be the positive gcd of its maximal minors, with \(g_0=1\).
For a fixed independent prefix of length \(k-1<d\), choose a primitive row \(w\) vanishing on it.
When the next column preserves independence, \(g_k/g_{k-1}\) is an integer dividing \(wv_{j_k}\).
Indeed a unimodular row transformation puts the preceding columns in the first \(k-1\) coordinates with top determinant of modulus \(g_{k-1}\), by extending a basis of their saturation.
The new factor is the gcd of the remaining coordinates of the next column, and the transformed row vanishes on the top coordinates.

On \(D\ne0\), bound \(\log\gcd(|D|,M_N)\) by the sum of the corresponding logarithms for the successive factors.
For any fixed \(T>1\), prime powers \(p^b\mid M_N\) up to \(T\) contribute \(O_{P,T}(1)\) in total, each with weight \(\log p\).
Above \(T\) the expected contribution is \(O_P((1/\log T+1/N)\log M_N)\) by (3), conditioning only on the previous columns and dropping any further restriction on the sampled index.
The case \(D=0\) contributes \(O_P(\log M_N/N)\).
Divide by \(N\), let \(N\) tend to infinity and then \(T\) tend to infinity to prove the first estimate in (2).

<a id="minors"></a>
## No common divisor of the proper minors on the parameter torus

For each \(i\) let \(G_i\) be the positive gcd of the maximal minors after deleting column \(i\), taking \(G_i=1\) if the remaining columns are dependent.
We show
\[
                            \mathbb E\log G_i=o_P(N).                  \tag{4}
\]
For \(d=2\) this holds by primitivity of every column.
Suppose \(d\ge3\).
In the splitting field write
\[
            \alpha_l/\alpha_1=\omega_l u^{e_l}\quad(1\le l\le d),
\]
where the \(u_1,\ldots,u_r\) lift a basis modulo torsion of the group generated by these ratios, \(e_l\in\mathbb Z^r\), and the \(\omega_l\) are roots of unity of common period \(b\).
All bases are algebraic units; \(e_1=0\) here denotes the zero exponent vector.
The exponent vectors are distinct by degree preservation and span rank \(r\ge2\).
Indeed in the real vector space of the group generated by all conjugates modulo torsion, Galois averaging puts the conjugates on a sphere for an invariant inner product, and no three distinct points are collinear, as in the [triple argument](Yin_C_G0345_v368.md#overlap).

For each fixed list of residues modulo \(b\) use one independent torus variable \(x\in\mathbb G_m^r\) per column and let its entries be \((\omega_l^a x^{e_l})_l\) at residue \(a\).
Each column image spans the whole ambient vector space by distinctness of the monomials.
At every point its tangent directions together with the column itself span dimension \(r+1\), by taking logarithmic derivatives and using the affine span of the \(e_l\).

For every \(1\le k<d\) the locus of dependence of \(k\) such columns has codimension at least two or is empty.
Work over an algebraic closure and induct on \(k\), starting with a single nowhere-zero column.
Suppose an irreducible divisor of dependence exists.
It projects dominantly on every set of \(k-1\) factors.
Otherwise the closure of that projection has codimension one by dimension, and the divisor is the product of this closure with the omitted torus.
The retained columns are generically independent there by induction, whereas the omitted column cannot always lie in their span.

Consequently at a general smooth point of the divisor the rank is \(k-1\) and the unique dependence up to scalar has all coefficients nonzero.
Locally along the divisor these coefficients can be chosen regular using a nonzero minor.
Differentiate the relation modulo the span of the columns.
The map on the ambient tangent space sending the column variations to their weighted sum modulo this span kills the tangent hyperplane of the divisor, so its rank is at most one.
But the first column and two of its tangent vectors are independent, and they stay independent together with the next \(k-2\) columns for general choices of the first \(k-1\) points, since \(k+1\le d\) and each successive image spans the ambient space.
Dominance makes this true at the chosen general point; the last column adds nothing to the column span.
Varying the first point alone thus gives rank at least two, a contradiction.

<a id="gcd"></a>
## Specialization at the independent random indices

Take \(k=d-1\).
The preceding maximal minors have no common nonunit Laurent factor.
Clear negative exponents separately and remove monomial factors to get ordinary polynomials with no common nonconstant factor.
Choose one nonzero polynomial and an integral linear combination of the list avoiding every irreducible factor of the first, which is possible by avoiding finitely many proper linear subspaces.
This yields coprime polynomials \(f,g\) with algebraic integer coefficients; a nonzero constant among them suffices by itself for a bounded common valuation sum.

Specialize each block to \((u_1^j,\ldots,u_r^j)\) for its own sampled index \(j\equiv a\pmod b\).
The evaluated column is the original power-basis column multiplied by the fixed root-evaluation matrix \((\alpha_l^{s})_{l,\,0\le s<d}\) and divided by \(\alpha_1^j\).
The matrix entries are algebraic integers and all removed monomials evaluate to units.
By Cauchy–Binet, when the original columns are independent, \(G_i\) divides both values in the ring of algebraic integers.
For the archimedean place set \(S\), [Xiao's Theorem 3.3](../audits/literature/Xia24/Yin_U001.md#almost) therefore bounds \(\log G_i\) outside a proper Zariski closed subset by \(O_P(\sqrt\delta N)\) for any fixed \(0<\delta<1\).
Indeed the evaluation point is a tuple of units with sum of heights \(O_P(N)\), and the normalized sum of all finite common valuations dominates the logarithm of the positive rational integer divisor.
The polynomial pair is fixed for each residue list.

Each fixed proper closed exceptional set is hit with probability tending to zero, also conditional on the residues.
To see this, take a nonzero Laurent polynomial vanishing on it.
In one block its monomials give exponential sequences with distinct bases whose pairwise quotients have infinite order, also on the chosen progression.
For any fixed such bases, a nonzero linear combination vanishes on a proportion tending uniformly to zero over the coefficients.
Indeed if the proportion were at least \(\eta>0\), partition into blocks of length \(L>4/\eta\).
At least a positive proportion of the indices would start pairs of zeros at some common distance \(1\le h<L\), by counting neighboring zeros within blocks and taking a most frequent distance.
Subtracting the original sum multiplied by one active base to power \(h\) from the shifted sum kills precisely that term and preserves these zeros, contradicting induction on the number of terms, with only finitely many distances to consider.
For several blocks, first apply induction to a nonzero coefficient polynomial in the other blocks: its probability of vanishing tends to zero.
Conditional on any choice where it does not vanish, the uniform one-block estimate applies.
This proves the assertion.
Since always \(\log G_i=O_P(N)\) by the matrix power bound, first passing to the limit superior and then letting \(\delta\downarrow0\) proves (4).

<a id="units"></a>
## The entire cost of the excluded prime powers

On \(D\ne0\), retain every full prime power \(p^{v_p(D)}\) with \(p>d\) and \(p\nmid\prod_i G_i\).
For such a prime every row of \(\operatorname{adj} W\) is nonzero modulo \(p\).
The union of the \(d\) row kernels cannot cover \(\mathbb F_p^d\), so for some integral vector \(x\) all coordinates of \(\operatorname{adj}(W)x\) are units at \(p\).
This gives (1) at the full prime power, and the Chinese remainder theorem combines all these witnesses.

The lost prime powers may be larger than their parts in \(\prod_i G_i\).
For each \(i\), condition on all columns except \(i\), ignoring dependent choices since then \(D=0\).
Writing the cofactor row as \(G_i w\) gives \(D=G_i wv_{j_i}\) with \(w\) primitive.
For every prime \(p\), by (3) and the bound \(\log|D|\ll_P N\) when \(D\ne0\),
\[
   \mathbb E_{j_i}\big[\mathbf1_{D\ne0}\,v_p(wv_{j_i})\log p\big]
      \ll_P \sum_{1\le l\le c'_P N/\log p}
               \left(\frac1l+\frac{\log p}N\right)\ll_P\log(2N),        \tag{5}
\]
with the integrand defined as zero at \(D=0\).
For the primes dividing \(G_i\) and the primes at most \(d\), the conditional total loss is thus at most
\[
             \log G_i+O_P((1+\omega(G_i))\log(2N)),
\]
where \(\omega\) counts distinct prime factors.
The expectation is \(o_P(N)\): for primes up to \(\sqrt N\) use the trivial count, and above it use \(\omega_{>\sqrt N}(G_i)\log N\le2\log G_i\) and (4).
Summing over the fixed \(d\) choices proves the second estimate of (2).

<a id="infinite"></a>
## The real growth rate and ties among the moduli

Order the \(\lambda_a\) and the sampled indices \(j_{(a)}\) increasingly and put \(T=\sum_a\lambda_a j_{(a)}\).
We claim
\[
                   \mathbb E\big|\log\max(1,|D|)-T\big|=o_P(N).       \tag{6}
\]
By root evaluation, up to sign and the fixed nonzero Vandermonde factor the determinant is \(\det(\alpha_a^{j_{(l)}})_{a,l}\).
The largest exponential weight is \(e^T\) by rearrangement.
With probability tending to one every two indices are separated by at least \(\sqrt N\), by the union bound.
On this event every permutation mixing unequal log moduli loses a factor at most \(e^{-c\sqrt N}\) for a fixed \(c>0\), by interchanging an inverted pair at distinct levels.
After division by \(e^T\) the sum of maximal-weight terms is the product of the determinants of the phase matrices on the consecutive blocks of equal log modulus.

For any one such block and any matching-size subset of the original unsorted columns, its phase determinant has probability tending to zero of having modulus below \(1/N\).
Indeed, for the unit phases \(\xi_a=\alpha_a/|\alpha_a|\) in the block, the independent column vectors \((\xi_a^j)_a\) converge in law to independent Haar points of the closed subgroup generated by \((\xi_a)_a\), by averaging each character along the powers.
For the character test and the periodic and connected parts of a linear orbit see [Tao, Section 1, Proposition 1, Exercise 5 and Proposition 3](../audits/literature/Tao10/readme.md#edition).
This subgroup is a torus times a finite group, by the lattice description of closed subgroups of a finite torus (diagonalize its annihilator by integer row and column operations).
On every connected component the coordinate characters restrict to distinct characters up to nonzero constants, since their pairwise ratios have infinite order on the generator by degree preservation and equal moduli.
The determinant is therefore a nonzero Laurent polynomial on each tuple of components: its permutation terms have distinct character tuples.
Its zero set has Haar measure zero by successive one-variable integration, so the probability assertion follows by first taking a fixed closed neighborhood of zero and then shrinking it.
There are only finitely many choices of blocks and column subsets.
With probability tending to one the product of the leading determinants thus has modulus at least \(N^{-d}\), exceeding twice the total discarded error for large \(N\).
This proves (6) by the \(O_P(\log N)\) error on that event and the uniform \(O_P(N)\) bound elsewhere.

Finally \(\mathbb E j_{(a)}=Na/(d+1)+O(1)\), by flooring independent uniforms on \([0,N)\) and using symmetry of their \(d+1\) continuous spacings.
Since \(\sum_a\lambda_a=0\), \(2\sum_a a\lambda_a=\sum_{a<b}|\lambda_a-\lambda_b|\).
Combining (6) and the first two estimates of (2), and using \(\gcd(q,M_N)\mid\gcd(|D|,M_N)\), gives the last limit.

## Assessment history

### Decision simultaneous-rate

| Field | Value |
| --- | --- |
| date | 2026-12-12T13:27 |
| status | proved |
| reason | The cofactor estimate and conditional valuation sum pay for the entire excluded prime powers, and the phase calculation gives the rate for fixed input even at tied moduli. No uniform positive lower bound is inferred. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Simultaneous relation](#rate) | Both negligible losses, uniformity for a fixed deterministic budget, the limiting rate, its two bounds and the equivalence with a uniform gap. |
| argument | [Simultaneous relation](#rate) | Admissibility, comparison with total measure and uniform quantifiers. |
| argument | [Congruences](#congruences) | Uniform hyperplane count for a fixed orbit and short-interval divisibility. |
| argument | [Preassigned divisors](#fixed) | Saturation of the successive column spans and truncation at each valuation level. |
| argument | [Proper minors](#minors) | Exclusion of a common divisor on the parameter torus. |
| argument | [Specialization](#gcd) | Outside-place common divisor estimate and avoidance of fixed exceptional sets. |
| argument | [Prime powers](#units) | Simultaneous local choices, Chinese remaindering and conditional losses including excess powers. |
| argument | [Real growth](#infinite) | Leading phase determinants on every component and averaging the order statistics. |
| dependency | [Power reduction](Yin_C_G0911_v1.md#digits) | Reduction to nontorsion units with degree preserved by all powers. |
| dependency | [Conjugate triples](Yin_C_G0345_v368.md#overlap) | Noncollinearity modulo torsion under the invariant inner product. |
| dependency | [Xiao, Theorem 3.3](../audits/literature/Xia24/Yin_U001.md#almost) | Outside-place estimate for the fixed coprime pair evaluated at units. |
| dependency | [Linear torus orbits](../audits/literature/Tao10/readme.md#edition) | Character averaging and the connected components of the phase group. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_G1475_v1.md#finding) | Statements, proof, normalization, source checks and limits of the equivalence. |

## Current assessment

[Selected decision](#decision-simultaneous-rate)
