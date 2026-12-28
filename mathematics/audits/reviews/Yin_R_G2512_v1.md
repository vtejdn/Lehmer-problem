---
author: Yin
---

# Counting polynomials over extensions of a varying number field

<a id="finding"></a>
## Independent review of the bounds and the exact growth law

At 2026-12-28T13:08 UTC an agent outside the proof development independently reviewed for Yin the entire [fixed argument](../../claims/Yin_C_G0345_v1023.md#fields) of C0345 v1023.
The reviewed text had SHA-256 `0F47DD0BA6052B7F2038D86813E3897385BA8CA7225631C24CB9C2F8EF664A95`.
The reviewer formed and reported initial findings from the proof and its mathematical inputs in isolation before checking earlier decisions and review bindings.
The review excluded development discussions, drafts and author explanations.
All six formulas and their stated consequences follow for every number field \(E\), fixed \(B>0\) and fixed \(\ell\ge5\), uniformly over the allowed group classes in the estimates.
The constants in the weighted estimates allow each fixed \(0\le\theta<1\).
The eventual quasi-polynomials concern fixed \(E,B,\mathcal A\).

### Degrees of the matching classes

The class is closed under finite direct products by extension closure.
For a further allowed Galois step over a finite normal stage, the compositum of its conjugates is normal over \(E\).
Its Galois group over the preceding stage embeds into a product of the step groups.
This gives the asserted closure of the tower, including radicals after a cyclotomic step.
For the full class excluding \(A_\ell\), a step of degree below \(\ell\) has normal closure of order at most \((\ell-1)!<\ell!/2\).
Each conjugate of \(K_E\) contains all roots of unity and is closed under radicals.
Their intersection is invariant under rational conjugation and contains the roots of every rational polynomial splitting in \(K_E\), even for nonnormal \(E\).
Removing the support gcd preserves primitivity and total logarithmic measure, since the substituted roots contribute their original total logarithms and the leading coefficient is unchanged.
Irreducibility descends on removal, and the support recovers the substitution exponent uniquely.

The product of a torsion-quotient class of size \(f\) multiplies height by \(f\) and divides degree by \(f\).
After matching embeddings, an automorphism fixing one compressed root fixes the other modulo torsion by their power relation, hence fixes it exactly by separation of compressed conjugates.
This proves equality of degrees and root fields in both directions.
Only finitely many compressed roots occur below any fixed degree threshold by the coefficient bound.
In a finite selection above it, every earlier label field is in the unmatched base for the next root, including ties in compressed degree.
Restriction from the larger base therefore supplies the full product of alternating factors over the earlier fields.
Since \(v_i\ge d_i/2\) and \(u_i\ll_B\log^{212}(3d_i)\), one has \(\log b_i\sim\log d_i\) uniformly as \(d_i\) grows.
The logarithmic increment is at least \(u_i\log(b_i!/2)\gg d_i\log(3d_i)\).

For the upper bound, the primitive order estimate and the factorial bound give \((C\ell)^{n-1}\) by the stated split at \(D\ell\), since \(C_0\ell/(D\ell-1)<1\).
The orbit images of an intransitive group give a faithful product action with total exponent at most \(n-1\).
The block image and the kernel projections of a transitive imprimitive action have total exponent \(r-1+r(s-1)=n-1\).
All these images are sections, and the induction starts at the trivial one-letter group.
The finite Galois extension \(EU/E\) lies in a finite allowed stage and its group acts faithfully on the union of the label sets.
Thus \([U:\mathbb Q]\le R[EU:E]\) costs at most \(\log R+\sum_i v_i\log(C\ell)\) on the logarithmic scale.
For fixed \(\ell\) the second term is absorbed uniformly above a sufficiently large threshold, proving (2) for arbitrary finite selections and hence for all classes.

### Counting within one class

Finiteness in degree \(d\) supplies the minimum \(L\) among compressed representatives.
Separation implies that each nonzero power of \(\alpha\) generates \(K\), so killing the torsion in \(\beta^b=\zeta\alpha^a\) gives \(K\subseteq H\) and then \(\zeta\in H\).
The norm and Bézout calculation produces \(w\in K\subseteq\mathcal K\) of positive measure at most \(gL/b\).
Its compression stays in the same class, so \(g=b\), whence \(b\mid e\) by coprimality.
This justifies \(m(\beta)=|a|(e/b)L\) for nonunits as well.
The binomial Galois group over \(K_c\) acts by exactly \(\mu_s\), giving \(\gamma=\beta^s\in K_c\).
Base extension from \(\mathbb Q(\gamma)\) can only decrease degree, while \(X^s-\gamma\) gives the opposite bound on \([H:\mathbb Q(\gamma)]\).
Equality gives the primitive polynomial identity even with nonunit leading coefficient, and support gcd one forces \(s=1\).

From \(\beta\in K_c\) we get \(D_0\le[K_c:\mathbb Q^{\rm ab}]\le d\), and base extension from \(\mathbb Q(\zeta)\subseteq H\) gives \(D_0\le de/\varphi(q)\).
The rational-base deduction uses a finite abelian field containing \(\mathbb Q(\sqrt5)\) and the coefficients of the minimal polynomial over \(\mathbb Q^{\rm ab}\), preserving \(D_0\) and avoiding the discriminant-one exception.
The rational-base height estimate applies also at \(D_0=1\), since \(\log\log(5D_0)\) is bounded away from zero.
Together these bounds control both \(e\) and \(\varphi(q)\) by \(A\).
The totient second moment gives \(O(A)\) orders by summing \(O(2^{-j}A)\) on the dyadic intervals above \(A\).
There are at most \(A\) twists per order, \(A\) choices of denominator and \(A\) roots per equation.
Including the numerator gives \(O_B(\log^3(3d)A^4)\) possibilities of degree at most \(dA\).
Voutier's two estimates give the numerator bound and \(\Psi(L)\ll\log(3d)\), using \(L\ge\log 2\) in degree one.
The decreasing function \(\Psi\) and the strict slack in \(\theta+Cc_\theta<1\) absorb every logarithmic factor in the contribution of a class.
Summing against (2) proves (1), and at most \(D\) exponents per polynomial suffice through degree \(D\).

### Products and exact growth

The two end conditions pass to every factor, and unique factorization gives one multiset of admissible substitutions per product.
For a maximal-order root of the reduction, the prime-to-\(p\) part of each contributing exponent is forced by the largest root order of that factor before substitution.
For each fixed \(F\) the possible multiplicity fractions then sum to at most \(p/(p-1)\) by a geometric series.
Deleting each possible positive number of copies of a pair is injective for that number and pair.
This verifies the weighted induction, including arbitrary repetitions and the empty multiset.
Here \(\sum z_F\le1/4\) gives \(\sum z_F/(1-z_F)\le1/3\le1-1/p\), proving (3).

At \(\theta=0\), (1) bounds each \(\Psi(m(f))\) by \(O_B(W)\).
For \(u=m(f)^{-1/3}>\sqrt W\) the logarithm in \(u\log(2+u^3)\) dominates a constant times \(\log(2+W)\), and otherwise \(u\le\sqrt W\ll W/\log(2+W)\).
Additivity bounds \(\Omega(P)\), and each factor in (3) weighs at least \(1/(C_{B,0}T)\), yielding (4).
A prime divisor suffices for the stated monic congruences, while choosing between odd and doubled cyclotomic orders gives arbitrarily large classes modulo two if torsion is allowed.
Counting ordered lists of at most the same number of factors from \(O_B(DT)\) possibilities gives (5).
For splitting fields of rational starting polynomials the faithful root actions bound \(R\) by the product of the factorials of their degrees.
With one input and \(D\ge n\to\infty\), (5) is \(O_B(\log^4(3D))=o(\sqrt D)\) for the logarithmic count under the stated restriction on output roots.

The finite list through \(\log 2\) contains \(X-2\), so it realizes the positive minimum.
The relation given by each \(F\) itself has integral length at least two, so the gcd classification makes the allowed exponents periodic with a positive density since \(1\) occurs.
Orbit counting gives the multiset series coefficient by coefficient.
The signed stabilizer sum cancels exactly the lists with repetitions, and different \(F\) cannot collide.
Only identity permutations with total multiplicity \(r\) have \(r\) cycles.
At \(1\) each such cycle contributes \(\eta_F/d_F\) to the simple pole, and summing degrees through \(D\) adds one pole there only.
This yields the factors \(1/k_F!\) from orbit counting and \(1/r!\) from coefficient extraction in (6).
A minimizing \(F\) ensures positivity for \(r\ge1\), and \(r=0\) leaves only \(1\).
All other poles have order at most \(r\), so both counts have the stated eventual degree and common leading coefficient on every residue class.
A Lehmer gap bounds \(r\) uniformly, and conversely every nonzero nontorsion input occurs over its own finite rational splitting field, ruling out arbitrarily small positive measures if \(r\) is bounded for any one fixed \(B>0\).

### Sources and limits

The direct mathematical inputs cover the uses below.
The selected earlier findings were checked for applicability at those interfaces, including the two unchanged passages of v1022 after its decision was recorded.
This review accepts the established external bounds at the statement scope recorded in the source units and does not repeat their original proofs or the full chains behind the earlier Claims.
Ringer's Corollary X.1.4 in version 1, page 187, states the comparison for nontorsion radical inputs over \(\mathbb Q\) with multiplicative bound \(\exp B\) in the present notation.
The comparison requires no conclusion about that preprint's proof or priority.
I found no missing source for the substantive uses inspected.
The review covers the intermediate Claim only and leaves development history, Task completion and any uniform Lehmer gap outside its verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0345_v1023.md#origin) | Mathematical comparison and identification of the two label-action inputs. |
| [Finding](#finding) | [Fields](../../claims/Yin_C_G0345_v1023.md#fields) | Every degree and base, class hypotheses, splitting, substitutions and weighted statement (1). |
| [Finding](#finding) | [Matching classes](../../claims/Yin_C_G0345_v1023.md#directions) | Compression, ordering, both degree estimates, absorption and finiteness in (2). |
| [Finding](#finding) | [One class](../../claims/Yin_C_G0345_v1023.md#templates) | Minimality, norms, abelian descent, twists, nonunits and the sum proving (1). |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0345_v1023.md#field-count) | All primes and reductions subject to the end conditions, unrestricted degree cutoffs, (3)–(5) and starting fields. |
| [Finding](#finding) | [Fixed field](../../claims/Yin_C_G0345_v1023.md#fixed) | Periodicity, both product counts, (6), the empty case and the equivalence with a uniform gap. |
| [Finding](#finding) | [Radical comparison](../../literature/pdf/Rin26--hexagon-v1.pdf#page=187) | Corollary X.1.4, first assertion only, with the normalization on page 186. |
| [Finding](#finding) | [Group closure](../../claims/Yin_C_G0345_v264.md#permutations) | Excluding an alternating simple section under extensions and products. |
| [Finding](#finding) | [Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, multiplicities, leading coefficient, absolute height and positivity. |
| [Finding](#finding) | [Class products](../../claims/Yin_C_G0345_v264.md#labels) | Measure preservation, separation and label fibers of size at most two. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_G0901_v87.md#small) | Equal embedded fields after matching compressed conjugates. |
| [Finding](#finding) | [Block action](../../claims/Yin_C_G0345_v270.md#statement) | Independent alternating factors and uniform block counts at large compressed degree. |
| [Finding](#finding) | [Unmatched base](../../claims/Yin_C_G0901_v87.md#statement) | Persistence over every earlier field including equal compressed degrees at the same bound. |
| [Finding](#finding) | [Primitive order](../literature/Bab18/Yin_U001.md#thickness) | Alternating sections and absolute linear dependence in the primitive order exponent. |
| [Finding](#finding) | [Published base estimate](../literature/LS99/Yin_U001.md#base) | Supporting derivation of the same primitive order bound. |
| [Finding](#finding) | [Norm calculation](../../claims/Yin_C_G0345_v336.md#norm) | Power fields and the norm method, with the new minimality argument checked separately. |
| [Finding](#finding) | [Abelian descent](../../claims/Yin_C_G0345_v336.md#descent) | Binomial group and relative degree argument through the polynomial substitution. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Both height estimates for degree at least two, including nonintegral numbers. |
| [Finding](#finding) | [Cyclotomic degrees](../literature/Bel17/Yin_U001.md#bel17-u001) | Degree of a primitive root of unity and irreducibility for the example. |
| [Finding](#finding) | [Relative height](../literature/AD07/Yin_U001.md#rational-base) | Absolute constant over the maximal rational abelian extension including relative degree one. |
| [Finding](#finding) | [Totients](../../claims/Yin_C_G0147_v23.md#density) | Linear count of orders of totient at most \(A\). |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0345_v1022.md#weights) | Arbitrary exponent sets and repetitions, both end conditions and full weighted induction. |
| [Finding](#finding) | [Cyclotomic obstruction](../../claims/Yin_C_G0345_v1022.md#noncyclotomic) | Final squarefree example modulo two. |
| [Finding](#finding) | [Substitution classification](../../claims/Yin_C_G0345_v390.md#statement) | Dependence on a fixed gcd for each nonzero nontorsion seed, including nonmonic polynomials. |
