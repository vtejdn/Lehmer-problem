---
author: Yin
---

# Independent review of the denominator bound for folded periodic points

## Finding

I found the full argument of Yin_C_G0933_v162 valid for the stated folds and the specified circuits.
The bound \(n\Delta J\) is uniform in the number of periods, and the same exceptional set works simultaneously for every finite sum of cyclic translates for fixed \(P\) and \(n\).
The count in (3) requires \(P(1)\ne0\), since otherwise the first alternative holds for every prime.
The result gives no general exclusion for branching networks and makes no decision on the unrestricted Mahler measure problem.

Sheng Yin is the human record author.
I completed this review at 2026-12-27T09:06 UTC as an isolated agent with no role in developing the proof.
I checked the entire working candidate at SHA-256 `106BA370F773949159E0853A2AD8833480B5AC920E7D80EF1781CFE3FDE744DA`.
I formed my initial findings from the candidate and the relevant mathematical arguments in the two cited Claims before consulting their decisions, earlier findings or source inspections.
I received no proof development dialogue or author defense and used no earlier projection argument.
The comparisons with R1890 and R1457 concern only the two interfaces identified below.

### Projection and exact order

The real recurrence matrix \(A\) has rows given by the coefficient lists of \(z^iP\) for \(0\le i<N-d\).
Their distinct last nonzero positions give independence, and their span consists of all ordinary real multiples of \(P\) of degree below \(N\).
Extending any lifts of the first \(d\) entries gives a vector \(v\in\ker A\) reducing to \(u\) because the leading coefficient is one and \(u\) satisfies every interior equation.
Monic division sends integral lists to integral remainders, so changing the lift preserves (1).
Under (1) the remainder \(r\) of \(v\) is integral and \(v-r\) belongs to the row space, making \(v\) the projection of \(r\).
Conversely an integral list and its projection have the same remainder.
The projection matrix \(I-A^{\mathsf T}(AA^{\mathsf T})^{-1}A\) is rational when there are rows.
For \(N=d\) the projection is the identity and (1) forces the zero class.

For nonzero \(u\) of order \(k\), clearing the denominator turns the integral remainder condition into \(P\mid Z\) modulo \(k\).
The forward shift on lists acts by \(z^{-1}\) modulo \(T_N\), so reciprocity gives \(T_N\mid PZ\) and the degree bound gives \(\deg B<d\).
The shift identity following (4) uses \(P^\ast=P\), where \(P^\ast(z)=z^dP(z^{-1})\).
If reciprocity allows \(P^\ast=-P\) as well, the identity needs that minus sign in this case, as for \(P=z-1\).
The sign is a unit and leaves (4) and every subsequent inference unchanged.
For each \(p\mid k\), vanishing of \(B\) modulo \(p\) would force \(Z=0\) modulo \(p\) by (4), making \(k/p\) annihilate \(u\).

### Differentiation and evaluation

In the ordinary polynomial ring modulo \(k\) the differentiated identity gives
\[
 Nz^{N-1}B^2=P'ZB+PZ'B-PZB'.
\]
Each term on the right contains \(P\), using \(P\mid Z\) in the first term.
The constant coefficient of \(P\) is a unit, so \(z\) is invertible modulo \(P\) and (5) follows.
As a check on the extra factor take \(n=3\), \(q=2\), \(N=6\), \(k=9\), \(P=z^2+5z+1\), \(Z=P(z^3-1)\) and \(B=z+1\).
Here \(P^2\equiv(z+1)(z^3+1)\pmod 9\), so (4) holds and the leading coefficient of \(Z\) gives exact order nine.
Before multiplication by \(B\), differentiation gives \(T_6B'\equiv-6z^5B\ne0\) in \((\mathbb Z/9\mathbb Z)[z]/(P)\), since \(z\) is a unit and \(6B\) has nonzero remainder.

By monic division (5) gives \(NB_0^2=PH+kD\) with integral polynomials \(H,D\).
For each root \(\alpha\), the square of \(\sqrt{N/k}\,B_0(\alpha)\) equals \(D(\alpha)\), so substitution of the square in a monic integral equation proves integrality of the evaluation itself.
The adjugate of the evaluation matrix \(V\) has algebraic integer entries.
It follows that \(\det(V)\sqrt{N/k}\,c\) is integral over \(\mathbb Z\) for every coefficient \(c\) of \(B_0\).
Mat96, Lemma 4 on printed page 417 with multiplicities one, gives \(\det(V)^2=\operatorname{disc}P\) without a factorial.
Squaring and taking absolute values gives \(\Delta Nc^2/k\in\mathbb Z\) by rationality.
For each \(p\mid k\) we may choose a coefficient \(c\) prime to that \(p\), obtaining \(v_p(k)\le v_p(N\Delta)\) and hence \(k\mid N\Delta\).

### Uniformity in the number of periods

Evaluation at distinct roots diagonalizes multiplication by \(P'\) over a splitting field, giving absolute determinant \(\Delta\).
Its cokernel modulo \(p\) is \(\mathbb F_p[z]/(P,P')\), of dimension at least \(b_p-1\) by the multiplicity at a geometric root, including the case \(P'=0\bmod p\).
Subtracting integral lifts of row combinations for the dependent rows extracts at least \(b_p-1\) factors of \(p\) from the determinant.
Thus \(e=\lfloor\log_p b_p\rfloor\le b_p-1\le v_p(\Delta)\), which proves finiteness and \(J\mid\Delta\).

For \(p^s\Vert k\), reducing \(Z\) modulo \(p^s\) and \(T_n\) sums exactly the entries in each residue class to give \(Y\).
Substitution of \(T_N=T_nS_q(z^n)\) gives \(PY=T_n C\) as in (6), with \(\deg C<d\) since \(T_n\) is monic and \(\deg(PY)<n+d\).
Folding commutes with the shift and hence sends \(K_N\) into \(K_n\).
In \(R\), multiplication by \(T_n\) kills \(C\).
On the stable image of \(F\), surjectivity implies bijectivity by finiteness.
Each element has the same \(F^a\)-image as a unique element of that stable image, giving the direct sum with \(\ker F^a\).
Both summands are invariant, so projection onto \(R_0\) commutes with \(S_q(1+F)\), giving \(C=S_q(1+F)\operatorname{pr}_{R_0}B\).

The splitting gives \(R_0\cap pR=pR_0\), so \(R_0/pR_0\) injects into \(R/pR\).
After extension to the algebraic closure, a factor at \(\alpha\) of multiplicity \(h\) has \(z^n-1\) either invertible or divisible by \(z-\alpha\).
The nilpotent summand has zero component on every invertible factor, and \(F^h\) kills each remaining factor, even for \(p\mid n\).
Thus \(F^{b_p}R_0\subseteq pR_0\), and iteration gives a gain of \(t=\lfloor(j-1)/b_p\rfloor\) powers of \(p\) for \(F^{j-1}\).

The expansion \(S_q(1+F)=\sum_{j=1}^q\binom qj F^{j-1}\) is a polynomial identity over the integers and requires no division by \(F\).
Since \(j\le b_p(t+1)\le b_p p^t\), one has \(v_p(j)\le t+e\).
The identity \(j\binom qj=q\binom{q-1}{j-1}\) gives a total gain of at least \(\max(0,v_p(q)-e)\) in every term.
After multiplication by \(n\Delta J\) the exponent is at least
\[
 v_p(n\Delta)+e+\max(0,v_p(q)-e)\ge v_p(N\Delta)\ge s.
\]
This covers \(q=1\) and arbitrarily large prime powers dividing \(q\).
The annihilation of \(C\) in \(R\) holds coefficientwise by the degree bound.
Equation (6) then gives the same annihilation of \(Y\) by cancellation of the monic \(P\) over the coefficient ring.
Combining the congruences modulo all \(p^s\Vert k\) proves (2), and addition and cyclic shifts preserve both assertions about the fold.

### Prime exclusion and its range

Since \(J\mid\Delta\), the weaker annihilator \(n\Delta^2\) follows as well.
For prime \(n\), a nonconstant sum differs from its shift by a nonzero element of \(K_n\) with coordinate sum zero.
Multiplying this difference by its order divided by a prime divisor \(p\) retains sum zero and gives exact order \(p\), with \(p\mid n\Delta\).
Its numerator \(Z\) over \(\mathbb F_p\) satisfies \(T_n\mid PZ\) and \(0\le\deg Z<n\).
If \(p=n\), then \(T_n=(z-1)^n\) forces \(P(1)=0\bmod n\).
Otherwise \(p\mid\Delta\) and \(T_n\) has \(n\) distinct roots.
Since \(Z(1)=0\), some other root has nonzero \(Z\) and hence vanishing \(P\).
Its exact order is \(n\), and each fixed \(p\mid\Delta\) supplies at most \(d\) such orders.
This proves the necessary alternatives and (3) without assuming that either alternative suffices.

Den09, Section 1 on pages 1 and 2 of the preprint 0905.0604v1, gives the total natural logarithm with unit circle roots allowed.
The product bound \(|1-\alpha|\le2\max(1,|\alpha|)\) gives the estimate for \(P(1)\).
Smy08, Section 9 of the preprint math/0701397v2, equation (33), uses the polynomial discriminant.
Squaring the product of the Vandermonde row bounds \(\sqrt d\max(1,|\alpha|)^{d-1}\) gives exactly \(d^d\exp((2d-2)m(P))\), also valid for \(d=1\) with \(\Delta=1\).
At bounded measure the logarithms are \(O(d)\) and \(O(d\log(2d))\), respectively.
For \(r\) distinct prime divisors the absolute value is at least \((r+1)!\), whose last half of factors gives a logarithmic lower bound of order \(r\log r\) as \(r\) grows.
Thus both counts are \(O(d)\) and (3) is \(O(d^2)\).

For the strict minima in (9) of G0933 v35, bounded degree and \(M\le2\) give finitely many integral coefficient lists by the elementary symmetric function bounds.
Thus shrinking positive records have \(d\to\infty\).
A removable zero or a proper factor of positive measure would contradict strict decrease, so the monic records are eventually irreducible, separable and nonvanishing at one.
Smy71, published page 169, applies to a root other than zero or one once \(M<\theta_0\) and gives positive reciprocity.
The endpoint qualification in the retained inspection concerns an unused constant case.
For the opening estimate in G0219 v9, each prime contributes a power at most \(2N\) to \(\binom{2N}{N}\ge4^N/(2N+1)\) since each difference of floors in the valuation is zero or one.
This gives the lower bound for \(\pi(v)\) at \(N=\lfloor v/2\rfloor\).
Every prime in \((N,2N]\) divides the same coefficient bounded by \(4^N\).
Summing logarithms over dyadic intervals and separating the primes below \(\sqrt v\) yields the upper bound matching the lower bound in order \(v/\log v\).
Subtracting the upper bound at \(d^3\) from the lower bound at \(Qd^3\) gives \(\gg_Q d^3/\log(2d)\) for fixed sufficiently large \(Q\).
The exceptional proportion is therefore \(O_Q(\log(2d)/d)\).
I checked these source interfaces against the cited local inspections without reauditing the original publications.

### Circuits

For each circuit, shifting the individual projection differences by the accumulated interval lengths and adding preserves ordinary divisibility by \(P\).
The concatenation therefore satisfies (1).
For a fixed shorter starting index, advancing by any fixed offset bijects the positions above that index with the positions above the shifted index on each circuit.
The shorter equation is thus the sum of all the lifted window equations, including on circuits of length greater than \(n\).
The internal equations vanish over the reals.
The offsets \(1,\ldots,d\) occupy distinct residues and span only \(d-1\) steps, so the global gap and distinctness conditions allow at most one join among them.
That join is a single position on one circuit, and subtracting the unique offset determines exactly one crossing window there.
This includes the closing join and \(n=d\), when offset zero and offset \(d\) have the same residue and only the latter counts as a crossing.
The shorter equation forces each remaining crossing equation to vanish separately modulo one, so each concatenation belongs to its own \(K_N\).
Placement then gives precisely a cyclic translate of its fold.
Imposing each crossing equation directly gives the same conclusion for coincident joins.

As a boundary check, take \(P=z+1\), \(n=3\) and three circuits each formed by one interval of length three starting at zero.
Projecting \((1,0,0)\) on each gives \((1,-1,1)/3\).
Their sum is zero modulo one although each closing equation has residual \(2/3\).
This confirms the stated limitation when the joins coincide.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v162.md#origin) | I checked the distinction between folding and the matching of states at a shared endpoint. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v162.md#statement) | I checked the projection equivalence, all quantifiers in (1) through (3) and the scope of the density assertion. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_G0933_v162.md#square) | I checked the exact order, the extra factor, integral evaluation and the adjugate and the squared determinant. |
| [Finding](#finding) | [Finite ring](../../claims/Yin_C_G0933_v162.md#local) | I checked the discriminant divisibility, splitting, reduction, valuation estimate and return to the coefficient group. |
| [Finding](#finding) | [Exceptional primes](../../claims/Yin_C_G0933_v162.md#exception) | I checked the two characteristic cases, the arithmetic counts and the strict record application. |
| [Finding](#finding) | [Circuits](../../claims/Yin_C_G0933_v162.md#circuits) | I checked the ordinary remainder, the uniqueness of a crossing window and the limit at coincident joins. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the polynomial discriminant convention and the bound in Section 9, equation (33). |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the one-variable root product with natural logarithms and no degree normalization. |
| [Finding](#finding) | [Mat96 U001](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked Lemma 4 with all multiplicities one and the row convention on printed pages 416 and 417. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), degree growth, irreducibility, separability, exclusion of a root at one and eventual reciprocity. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold on printed page 169 and the sign of the reciprocal identity for records. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection scope for the published article on pages 169 through 175. |
| [Finding](#finding) | [Smy71 qualification](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked that the constant endpoint qualification leaves the invoked implication intact. |
| [Finding](#finding) | [Prime count](../../claims/Yin_C_G0219_v9.md#selection) | I checked the opening binomial estimates for the count in a fixed multiplicative interval. |
| [Finding](#finding) | [Record review](Yin_R_G1890_v1.md#finding) | I compared the prior finding only on strict minima and eventual reciprocity after my initial checks. |
| [Finding](#finding) | [Prime count review](Yin_R_G1457_v1.md#finding) | I compared the prior finding only on the two elementary prime estimates after my initial checks. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the total measure and unrestricted domain solely to delimit this intermediate result. |
