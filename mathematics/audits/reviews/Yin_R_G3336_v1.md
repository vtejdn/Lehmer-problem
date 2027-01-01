---
author: Yin
---

# Independent review of the signed cyclic matrix products

At 2027-01-01T14:07 UTC a fresh-context agent for Sheng Yin independently reviewed the entire working version of [C1030 v1](../../claims/Yin_C_G1030_v1.md#statement) with SHA-256 `3B2D84A13EAA03469300CA2DA9935BB84DA9F31F8430AC8D08B22CE3B8452586`.
The reviewer had no part in developing the proof and received no development dialogue or defense.
The first findings came from the fixed candidate and the mathematical passages of its cited inputs with assessment histories withheld.
The reviewer then checked the relevant decisions, the selected findings for C147 v6 and C855 v2 and the source evidence at the interfaces used below.

## Finding

I found no mathematical gap in (1)–(14) or in the stated consequences for this family.
The argument determines the valuation attached to each primitive residue and gives a lower bound for the measure of the whole polynomial.
For the factor containing the least positive exterior root the required abundance of those residues remains open.
This finding covers the intermediate claim only and makes no Task decision.

### Coefficients and roots

The trace closes the walk at \(u_0=u_{2h}\), so each column bit selects its own exponent and each adjacent pair contributes its sign once, including the pair across the join.
Complementation changes the adjacency count by \(2h-2\sum u_j\) and preserves the sign product because four signs are negative.
Positive exponents isolate the two constant words with coefficient one, even when other subset sums coincide.
The initial sum \(4hL+L^2\) and tail bound \(3h(2h-L)\) give \(D\le8h^2\).
For \(L=h\), a sum of two selected exponents is at least \(2h\).
In the proposed construction each coefficient from \(h+1\) through \(2h-4\) therefore detects exactly its positive singleton, since the fillers have exponent \(h\) and the negative positions have exponent \(3h\).
There are \(h-4\) available positions and possible values, including the empty choice at \(h=4\).

At one the two blocks give \(2^{h-2}I\) and \(-4I\), hence trace \(-2^{h+1}\).
Continuity from zero and reciprocity give the positive exterior root.
In the punctured inner disk the determinant of each matrix is \(-2t\ne0\) and \(|tw|<1/3\) for \(|w|\le2\).
Each slope therefore has image of modulus strictly below two, in either application of the product.
Trace zero would make the square a nonzero scalar fixing every boundary line.
The constant term handles zero and reciprocity gives the closed outer bound, allowing equality on the two bounding circles.

The first \(2h-4\) matrices pair into nonnegative products with positive upper left entries.
Acting on the first coordinate vector from either side preserves \(p\ge q\ge0\), giving both off-diagonal bounds on \(C\).
The final four indices start at \(2h-3>h\), even at the smallest \(h\).
For \(x^{3h}\ge3/5\) and \(0<x\le1\), the normalized final block has diagonal entries \(st-b\le1/16-3/5\) and \(d_0(sbt-1)<0\).
Its off-diagonal entries \(d_0(bt-s)\) and \(t-sb\) are each at most \(1/4\).
The normalized trace is at most \(-3C_{11}/80\), so the lower bound for \(\log\beta\) is strict even at the cutoff.

### Valuation and allocation to divisors

At one fixed place above two, separability of \(X^v-1\) modulo two preserves all \(v\) distinct roots and their orders for odd \(v=v_i\), including composite \(v\).
The progression lies in the positive block since \(L\le h\le2h-4\).
Direct multiplication gives \(T(A)T(1)T(B)=2T(AB)\).
Each of the \(i-1\) pairs around position \(i\) has exponent sum \(2v\), leaving \(2^{i-1}T(1)\), also for the empty list when \(i=1\).
The next positive position is \(2i\), and cyclicity brings the negative position \(2h\) to the left of the center.
The combined exponent is \(2v-(4h-1-a_{2h})\), strictly between \(v\) and \(2v\) since \(4h-1-a_{2h}\in[h-1,3h-1]\).
Every remaining progression exponent lies in \((v,2v)\) since the last is at most \(6h-1<2v\).
There are no such terms for \(2i=L\) and just one for \(2i=L-1\).
All remaining tail exponents lie below \(v\).
The residual product has \(2h-2i\ge h\) matrices.
Modulo two their rank-one expressions give trace \(\prod(1+t)\ne0\), proving exact valuation \(i\) for every primitive lift.

In the full reduced polynomial only \(1+X^v\) vanishes there, with nonzero derivative.
Reducing the split monic factorization thus leaves exactly one root counted once over that residue.
Its difference from the lift has valuation \(i\) because all other differences are units.
For a monic divisor, the separable gcd counts precisely its share of these residues.
Multiplication over all primitive lifts gives (3) up to the immaterial resultant sign, with \(\nu(2)=1\) and no further residue degree multiplier.
This includes the divisor one and permits repeated factors elsewhere.
A torsion root above this residue would have quotient by the lift of nontrivial two-power order, since the odd part injects on reduction and (10) excludes equality.
For that quotient \(\eta\) of order \(2^k\), the identity \(1-\eta^{2^{k-1}}=2\) shows that \(1-\eta\) divides two.
Thus the allocation survives complete cyclotomic removal for \(i\ge2\), with no such inference at \(i=1\).

### Harmonic bound and uniformity

Every monic rational factor is integral by algebraic integrality of its coefficients, and its constant term divides one.
Each irreducible in \(F\mid P_{\rm nt}\) therefore supplies a nontorsion unit.
At power one the absolute norm of each cyclotomic value is the absolute resultant, a positive integer.
In C147 v6 the Vandermonde bound \(K^{K/2}\) on the circle and polynomial reversal give the exterior exponent \(\sum_{j<K}j(K-j)=K(K^2-1)/6\).
For \(m\le M=6h\le K/2\), at least \(K/(4m)\) multiples of \(m\) up to \(K/2\) each carry weight at least \(K/2\).
Division by \(K^2/8\) gives the coefficients \(4\log K/K\) on degree and \((4/3)(K-1/K)\) on total measure, including \(K=12h\).
Summing with multiplicities and retaining the dyadic parts at distinct \(v_i<6h\) proves (13), with both sides zero for \(F=1\).

For \(L\ge h^{1/4}\) and large \(h\) the rounded interval has \(N\ge L/8\) and starts at least at two.
The step two is invertible modulo each odd prime, so at most \(N/p+1\) indices lose a fraction \(1/p\) from that prime.
The union bound costs at most \(N/2+1+\log(6h)\) by the square tail from three and the harmonic sum.
This leaves at least \(N/4\) for large \(h\), giving \(c_0=(\log 2)/128\) in (14) with \(F=P_{\rm nt}\) and \(m(F)=m(P)\).
Fixing \(A\ge256/c_0\) before taking \(h\) large gives \(\log\lceil AB\rceil\le4\log(2h)\).
The degree term costs at most \(128L^2/A\), and \(K\le2AB\) leaves \(3c_0L^2/(16AB)\) as claimed.
For smaller \(L\) the minimum is at most \(1/(h\log(2h))\), and (2) also covers bounded \(h\) since the minimum never exceeds \(h\).
The annulus gives the upper bound \(8h\log6\).
The two lower terms at the stated threshold are at least \(c^2\sqrt{\log(2h)}\) and \(c^4\).
At \(L=h\) the minimum is \(h\), so the per-root cap \((\log6)/h\) forces order \(h^2\) exterior roots counted with multiplicity.

### Individual factors

C855 v2 A applies at the original degree of every noncyclotomic irreducible factor here.
The unit norm counts both embeddings at a complex place.
In (SC18), with relative degree \(e\) over the power field and index \(f\) of the field generated by the norm inside that power field, the relative norm multiplies the square sum by \(e/f\) and the degree by \(1/(ef)\), preserving the lower bound on return from a smaller degree.
The reciprocal endpoint satisfies (SC15), and at a nonreciprocal endpoint \(\gamma\) Cauchy–Schwarz and Smyth's bound give \(\mathcal M_2(\gamma)\ge2m(\gamma)\ge2\log\theta_0>1/\sqrt{10}\).
Thus even with degree loss under powers, \(1/10\le d\sum u_j^2\le (d\log6/h)\sum |u_j|\).
The product of root moduli is one, so \(\sum |u_j|=2m(Q)\), giving (5) without assuming \(Q\) reciprocal.
The identity on \(\mathbb Q(\beta^r)\) has exactly \([\mathbb Q(\beta):\mathbb Q(\beta^r)]\) extensions by separability, giving distinct conjugates of modulus \(\beta\).
This gives (6) for every \(r\), including \(r=1\), and bounds the supremum of these degrees by \(3hm(Q)/\log(5/3)\).

If \(m(Q)\to0\), (5) forces \(d/h\to\infty\).
With \(U=h+\sqrt{d\log(2h)}\), the choice \(K=\lceil AU\rceil\) in (13) gives the stated bound after division by \(U\), since \(U^2\ge d\log(2h)\) and \(d\le8h^2\).
For each fixed \(A\ge12\) the upper limit is at most \(12/A\) with the factor \(\log2\) retained on the left.
Then \(A\to\infty\) gives (7).
For \(L=h\), eventually \(i\ge2\) and \(i/v_i\ge1/24\) throughout (8), while \(U\ll h\sqrt{\log(2h)}\).
The least positive exterior root belongs to a noncyclotomic irreducible, and (2) forces \(h\to\infty\) along any such small-measure sequence.
For \(L=h\) the proposed lower bound of order \(h\sqrt{\log(2h)}\) along all choices with \(d/h\to\infty\) would contradict (8) for this factor.
Equation (14) allows the other factors to carry the sum.

### Source evidence and limits

The cited local evidence suffices for the stated uses.
Erd14 v1 §1, pp. 2–3 supplies the paired column recursion only, and C985 v1 supplies the disk method as a comparison.
Den09 v1 §1, pp. 1–2 supplies the Haar probability convention.
The one-variable sum follows by removing the monomial at zero and using Hay59, TIFR electronic edition, Part I §1.2, pp. 3–4, (1.2).
The interior corrections cancel the negative root logarithms in the center value, preserving \(\log|c|\), and boundary zeros have integrable logarithms and zero correction.
This use avoids the defective electronic Theorem 1 display and the separate height issue in Den09.

R1255 records the scope of Dubickas §3, p. 283 for the determinant estimate.
The cyclotomic weights were checked directly above.
I relied on the reviewed C855 v2 theorem at the scope of R1086, including the accepted Dim19 capacity identities, the BNZ22 shifted Hankel criterion and Smy08 (15) at the nonreciprocal endpoint.
The FM13 normalization uses the 2013 manuscript and the actual degree, with no operator-norm or unconditional total-measure inference.
I used the local source inspections without a new audit of the originals or a new independent review of the entire antecedent chain.
PowerShell's `ConvertFrom-Markdown` reads the isolated equals sign in the positive-root estimate as a heading underline.
The matrix identity in the source is correct.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1030_v1.md#origin) | The paired recursion and projective method serve as context. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1030_v1.md#statement) | The review covers all parameters, the normalization and (1)–(8). |
| [Finding](#finding) | [Cyclic words](../../claims/Yin_C_G1030_v1.md#words) | The closing edge preserves reciprocity and the singleton coefficients distinguish the subsets. |
| [Finding](#finding) | [Annulus](../../claims/Yin_C_G1030_v1.md#annulus) | Strict disk inclusion and reciprocity give the two radial bounds. |
| [Finding](#finding) | [Positive roots](../../claims/Yin_C_G1030_v1.md#positive) | The two coordinate inequalities give strict negativity through the cutoff. |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_G1030_v1.md#evaluation) | The central pairs and cyclic join give (10)–(11) including both endpoints. |
| [Finding](#finding) | [Primitive residues](../../claims/Yin_C_G1030_v1.md#factors) | Simplicity isolates one root and valuation above one excludes torsion. |
| [Finding](#finding) | [Whole measure](../../claims/Yin_C_G1030_v1.md#harmonic) | The check covers (13)–(14), the totient estimate, both parameter ranges and the root count. |
| [Finding](#finding) | [Individual factors](../../claims/Yin_C_G1030_v1.md#individual) | The check covers (5)–(8), all power fields and the order of limits. |
| [Finding](#finding) | [Least exterior root](../../claims/Yin_C_G1030_v1.md#limits) | The exclusion requires a lower bound for the selected factor. |
| [Finding](#finding) | [Erd14 U001](../literature/Erd14/Yin_U001.md#erd14-u001) | The column action agrees with the paired recursion at the stated v1 pages. |
| [Finding](#finding) | [Erd14 edition](../literature/Erd14/Yin_U001.md#retained-original-check) | The retained source check confirms the attribution at the cited pages. |
| [Finding](#finding) | [C985 v1](../../claims/Yin_C_G0985_v1.md#product) | The projective method applies through a fresh disk calculation. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | The normalization uses natural logarithms and Haar probability. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | The deduction retains the leading coefficient and permits monomial factors. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | The centered formula and boundary argument supply the needed mean. |
| [Finding](#finding) | [C147 v6](../../claims/Yin_C_G0147_v6.md#harmonic) | Equation (1) applies at power one with the stated cutoff and constants. |
| [Finding](#finding) | [Full norms](../../claims/Yin_C_G0147_v6.md#places) | The absolute norm in the original field equals the absolute resultant. |
| [Finding](#finding) | [C147 decision](../../claims/Yin_C_G0147_v6.md#decision-harmonic-cyclotomic-bound) | The decision selects the finite harmonic bound. |
| [Finding](#finding) | [R1255 v1](Yin_R_G1255_v1.md#finding) | The earlier finding covers the determinant bound, norm convention and attribution. |
| [Finding](#finding) | [C855 v2](../../claims/Yin_C_G0855_v2.md#statement) | Part A applies to nontorsion units of arbitrary actual degree. |
| [Finding](#finding) | [Reciprocal endpoint](../../claims/Yin_C_G0855_v2.md#argument) | The check covers the use of (SC9) and the pairing in (SC14)–(SC15) at the reciprocal endpoint. |
| [Finding](#finding) | [Unit descent](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | The check covers (SC17)–(SC20), both endpoint cases and the degree change. |
| [Finding](#finding) | [C855 decision](../../claims/Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) | The decision selects the raw bound with its accepted inputs. |
| [Finding](#finding) | [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole) | The earlier finding covers the unit bound and the retained capacity and Hankel inputs. |
| [Finding](#finding) | [FM13 U001](../literature/FM13/Yin_U001.md#place-space-and-height-normalization) | The comparison concerns the underlying local weights and degree convention. |
| [Finding](#finding) | [Smy08 U002](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | The recorded statement of (15) applies at the nonreciprocal unit endpoint. |
