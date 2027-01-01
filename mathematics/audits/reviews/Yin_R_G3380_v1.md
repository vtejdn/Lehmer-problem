---
author: Yin
---

# Independent review of the uniform gap for factors of signed cyclic products

## Finding

I found no mathematical gap in (1) or unresolved source dependency affecting its proof.
For each fixed bound \(B_0\), the same positive lower bound applies to every monic noncyclotomic irreducible factor over \(\mathbb Q\) in the stated family.
The tail may be empty or arbitrarily long, with arbitrary order, repetitions and signs among the permitted exponents.
The proof gives existence of a constant and supplies no reduction of unrestricted Lehmer inputs to this family.
This intermediate review makes no Claim assessment or Task decision.

At 2027-01-01T16:51 UTC I reviewed the complete working file [C1030 v5](../../claims/Yin_C_G1030_v5.md#statement) for Sheng Yin under author key Yin.
Its SHA-256 over all file bytes was `9A38716D45767C2F4DFA212D28EC51FFA5349F36178E580F59B6FEB3C65E43A2`.
I was the delegated agent in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed candidate, the mathematical objective and the requested checks without proposer dialogue or defenses.
I first formed findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
References to earlier judgments in those bodies carried no evidentiary weight in that reading.
I then compared the relevant decisions, findings, bindings and local source records with the uses below.

### The original degree and the tail

I use the notation and equation numbers of v5.
Removing a power of \(X\) leaves the circle integral unchanged.
The centered Jensen correction cancels the negative root logarithms in the logarithm of the remaining constant term.
Boundary logarithms are integrable, so this gives the asserted total with multiplicity and \(\log|c|\) for the leading coefficient.
There is no division by the degree.

The cyclic row and column indices give the adjacency sign for any length \(h+m\).
Complementation changes the adjacency count by \(h+m-2\sum u_j\) and multiplies the sign from the delays by \(\prod_j\epsilon_j\).
Positivity of the exponents makes each extreme word unique.
Thus the leading coefficient can have either sign, inversion preserves the full root list, and every root is a unit.
The monic rational factor \(Q\) has integer coefficients since its roots are algebraic integers.
A torsion root would make the irreducible \(Q\) cyclotomic, contrary to its selection.
For \(0<|X|<6^{-1/h}\), the image slopes have modulus at most \((1+2|t_j|)/(1-2|t_j|)<2\).
A trace zero product would square to a nonzero scalar, contradicting strict inclusion of the closed disk.
Inversion of the full list gives the other radius even if \(Q\) itself lacks reciprocal symmetry.

C855 v2 A and (SC17) apply before any assertion about powered degrees.
I checked the descent in (SC18)–(SC20).
For relative degree \(e\) each fiber has common modulus and the norm multiplies its logarithm by \(e\).
With the further field degree \(f=[L:\mathbb Q(\gamma)]\) in that argument, the square sum is multiplied by \(e/f\) and the degree by \(1/(ef)\).
The norm stays a nontorsion unit and the degree strictly decreases whenever a power loses degree.
At the reciprocal endpoint, the modulo-four congruence and the integral coefficients of \(\sqrt{1+4X}\) give the integral square root in (SC9).
Its two full powered orbits are disjoint by their distinct maximum moduli, so simple branch points force nonrationality.
For each radius \(e^{-t}\), the nonzero shifted integer determinants and the contour estimate give the lower bound zero for the logarithmic capacity in (SC9).
Writing \(d_*\) for the endpoint degree, pairing opposite logarithms in (SC14) at \(t=1/d_*\) gives \(d_* E_2\ge1/20\) there.
At a nonreciprocal endpoint the accepted Smyth bound and Cauchy–Schwarz give a raw norm at least \(2\log\theta_0>1/\sqrt{10}\).
Hence \(1/10\le d\sum\log^2|\alpha|\le2d\mu\log(6)/h\) by the unit product formula.
This forces \(\mu>0\) and \(d/h\to\infty\) along the proposed sequence.

An edge selection of size \(r>0\) removes at most \(2r\) empty-selection factors at cost \(r\).
The expressions \(1+t_j\) and \(1-\alpha^{a_j}\) coincide or differ by twice a unit, so failure of (3) would leave the empty selection with strictly least valuation.
At a matching odd exponent the difference from the lifted power factors with unit quotient, giving exactly \(x_\alpha\).
This transfers (3) to a permitted multiple of \(q\) in every tail class, including when some permitted delays are unused.
In a nontail class it gives \(x_\alpha\ge1/2\).

For C147 v6 (1) take \(M=1,\ a=n\le6h\).
The determinant weight at index one is at least \(K^2/8\) and the reversed polynomial has the same circle bound.
Each embedding of the powered field occurs with its full extension multiplicity.
Thus the upper bound after division by \(d\) is \(4\log K/K+8Kh\mu/d\).
Taking the sequence limit first and then \(K\to\infty\) gives a uniform \(o(1)\).
Since \(\nu(R_b)\log2\le\log R_b\), summing over at most \(B_0\) delays counts only \(o(d)\) tail roots.
At every other residue the multiplicity in \(\bar Q\) is bounded by that in the reduced progression product, of degree \(\sum_{j=1}^h(4h+2j-1)=5h^2\).
This proves \(h\to\infty\) and \(d=O(h^2)\) without a bound on \(m\).

For (4) assign a minimizing root in each tail class to a successful \(b=2^e b'\) with \(b'\) odd.
If \(x_\alpha<2^{-e-1}\), the odd power preserves that value and each squaring doubles it while the input valuation is below one.
The resulting value would still be below \(1/2\).
At most \(b'\) residues can be assigned to \(b\), each costing at most \(2^{e+1}\) in \(S\).

### Concentration and dyadic ranges

The roots of \(Q(X^2)\) are simple and a common root with \(Q\) would have a conjugate equal to its square, forcing torsion by iteration.
For their product of degree \(3d\) and measure \(2\mu\), the discriminant estimate gives
\[
  \nu(\operatorname{Res}(Q(X),Q(X^2)))\log 2
     \le (3d/2)\log(3d)+2(3d-1)\mu .
\]
Take the integral closure of \(\mathbb Z_{(2)}\) in a finite Galois extension of \(\mathbb Q\) containing the roots and lifts.
The chosen prime gives a finite separable residue extension.
Tag 09ED supplies a valuation preserving lift \(\tau\) of squaring even at a ramified prime.
Factoring the difference of squares gives \(\nu(\alpha^2-\zeta_\xi^2)\ge x_\alpha\), and \(\tau\zeta_\xi=\zeta_\xi^2\) gives \(\nu(\tau\alpha-\zeta_\xi^2)=x_\alpha\).
These indexed pairs give the first count in (5).
Separately, squaring preserves orders and multiplicities, so each nontail class gives \(m_\xi^2\) ordered pairs of valuation at least \(1/2\).
Adding the two inequalities costs only a constant factor.

The matching positions of a nontail residue have spacing \(q\), and their number equals its multiplicity in \(\bar P\) by oddness.
At the lift, symmetric arguments multiply to one and \(T(a)T(1)T(b)=2T(ab)\).
The radii \(w_j\) keep the blocks disjoint within the progression.
Under \(X=\zeta_\xi+\pi Z\) with \(\nu(\pi)=t\), a block costs at least \(\min(t,w_j)\) in every entry.
Minimum coefficient valuations add in the linear factorization by nonzero reduction after normalization.
At the \(m_\xi\)-th ordered weight every omitted root contributes at most the cutoff and every omitted weight contributes exactly the cutoff.
This proves the assigned sum inequality, allowing repeated roots of \(P\) and a zero cutoff.
At the smallest weight the full inequality forces every root above the class to attain at least that valuation.

With \(H=\lceil\log^2(3h)\rceil\), (5) discards \(O(d\log(3h)/H)=o(d)\) deep roots.
Summing the possible orders up to \(h^{1/3}\) gives \(O(h^{2/3})\) residues, hence \(O(h^{1/3}\sqrt{d\log(3h)})=o(d)\) nontail roots by Cauchy–Schwarz.
These estimates use only the degree information already obtained.
For larger orders a remaining match is within \(H+1\) positions of an end.
Two matches within \(q/20\) of the same end would give a nonzero exponent difference smaller than \(q\) in absolute value and divisible by \(q\).
At opposite ends the combination \(3n_{+,k}-2n_{-,j}=6k+4j-5\) lies strictly between zero and \(q\), giving the same contradiction.
Thus all but one weight are at least \(q/25\) eventually.
Multiplicity at least two costs at least \(m_\xi q/50\), giving \(O(d\log(3h)/h^{1/3})=o(d)\) such roots.
The first positions discard at most \(12h=o(d)\) further simple residues.
This proves the size of \(\mathcal R\).
Any collision at a power of two transports by conjugacy to a partner for every root, since the quotient is a root of unity reducing to one.
Even one simple residue excludes this.

For a range starting at \(r\), the selected roots contribute at least \(rM_r\) to the sum of the distinct resultant valuations.
The two short intervals and their shifts give \(j=O(r)\) rows with exponents at most \(7h\).
Each chosen difference occurs at least \(r\) times, all extra absolute norms are positive integers and the powers of the unit have absolute norm one.
The row bound therefore gives \(r^2M_r\log2\le(dj/2)\log j+7hj(j-1)\mu\).
The summable dyadic tail of \(\log(2r)/r\) absorbs at most \(d/4\) after a fixed cutoff.
Smaller ranges cost \(O(h)\), and \(O(\log H)\) ranges cost \(O(h\mu\log H)\) in the second term.
This gives (8) and improves the repeated class estimate to \(o(h)\).
Below \(\sqrt D\) the positions cost \(O(h\sqrt D)\).
Above it any \(O(\log D)\) ranges cost \(O(d\log(2D)/\sqrt D+h\mu\log D)\).
Both are \(o(d)\) since \(d/h\sim D\to\infty\).

### Why the short endpoint list must be large

C1030 v3 states (C) for its chosen real root under preservation of all power degrees.
I checked the argument giving (9) with only the fourth and eighth powers simple.
Each list is one orbit and their maximum moduli differ since \(\mu>0\).
The lists are disjoint, so \(A_8/A_4\) has simple zeros and its normalized square root is nonrational.
The operation \(B(X^2)+XC(X^2)\mapsto B^2-XC^2\) fixes coefficients modulo two and gains one digit on differences already divisible by two by factoring the differences of squares.
Iteration gives \(A_8\equiv A_4\bmod 8\), and the zero-constant recursion for \(Y+Y^2=(A_8/A_4-1)/4\) gives the integral germ \(1+2Y\).

For each powered residue \(\eta\) both blocks have degree \(m_\eta\) and reduction \((1-\eta X)^{m_\eta}\).
If the least valuation among block difference coefficients were below three, it would still be positive.
Dividing the product difference by a minimizing coefficient and reducing would give zero on the left and only linear terms in the divided differences on the right.
Modulo the full power belonging to \(\eta\), the cofactor is invertible.
The divided difference must vanish there, hence identically on reduction by its degree bound and zero constant term.
Doing this for every block contradicts minimality.
In \(y=X/(1-\zeta_\eta X)\) the common degree clears the substitution and each linear factor uses a difference of valuation at least \(\delta_\eta\).
Products and geometric inverses give the bound \(j\delta_\eta\) at degree \(j\), raised to \(\max(3,j\delta_\eta)\) for positive degrees of the ratio minus one.
The binomial coefficient at order \(k\) loses at most \(2k\) in valuation.
Applying \(\max(3,a)-2\ge a/3\) to each factor justifies the truncation before \(\lceil3t/\delta_\eta\rceil\).
Substitution preserves precision and the highest retained degree bounds both degrees after clearing that pole.
The two inverse Frobenius permutations give total degree at most \(6tS\) for each of numerator and denominator.

For degree bound \(b\), shifted columns from index \(b\) satisfy the denominator recurrence since \(i+j+1>b\).
The constant case has zero shifted rank.
After integral diagonalization of the exact matrix over \(\mathbb Z_2\), the same row and column operations on the approximant preserve agreement modulo \(2^t\) in the extension.
On diagonal indices of valuation below \(t\), dividing those rows by their respective exact diagonal entries gives an identity minor on reduction.
Thus at most \(6tS\) indices have valuation below \(t\).
Summing \((N-6tS)_+\) over positive integers gives \(N^2/(12S)+O(N)\) for fixed input.
The moment argument in v3 also works from the empty determinant.
Given an invertible leading block of size \(n\), the monic orthogonal polynomial \(R\) of degree \(n\) must have a first nonzero moment against \(X^j\) or yield a rational recurrence.
In the basis extended by \(R,\ldots,X^{j-n}R\) the mixed entries vanish and the new block has constant nonzero antidiagonal with all earlier entries zero.
This gives a nonzero determinant of size \(j+1>n\).

The unit disk and all exterior fourth and eighth powers joined radially have simply connected exterior on the sphere by contraction after inversion.
The normalized branch extends there.
The Joukowski image for one slit has interval length \(2+e^v+e^{-v}\), giving capacity \(\cosh^2(v/2)\).
The differences between the disk and individual Green functions are nonnegative and harmonic across infinity.
At every boundary point some individual Green function vanishes with the union Green function, including at the regular slit tips.
The minimum principle bounds the union logarithmic capacity by the sum of the individual costs.
Repeated directions are harmless.
Each cost is at most \(v^2/4\), giving the factor \((4^2+8^2)/4=20\) without reciprocal pairing.

Integration against \(z^j\,dz/(2\pi i)\) extracts coefficient \(j+1\).
Expanding the two Vandermonde determinants gives \(N!\) copies of the shifted determinant, with transfinite diameter exponent \(N(N-1)\) after taking absolute values.
At fixed polynomial and contour the other logarithmic terms are \(o(N^2)\).
The normalized exterior map takes the radius-\(a\) circle to a curve of capacity \(a\operatorname{cap}K\), so the limit in \(N\) precedes \(a\downarrow1\).
The nonzero integer subsequence gives \(\log(2)/(12S)\le20\mu\log(6)/h\), exactly (9).

Classes with \(\rho_\xi>D\) cost at most \(d/D\) in \(S\).
Equation (4) pays for all tail classes and every other term costs at most two.
The small orders, first positions and repeated large orders together cost \(O(h)\).
The minimum weight test puts every remaining residue with \(\rho_\xi\le D\) in the unique position counted by \(\mathcal M\).
Thus \(S\le O(h)+2M\), forcing \(M/h\to\infty\).

### Nonvanishing with several delays

I checked uniformity in the occupied set, including coincidences between distinct representations.
Division by the common power of two preserves any putative zero, and monic divisibility by \(Q\) would force the nonzero reduction to vanish on \(\mathcal R\).
Write \(p=l+2\), \(u=(1,h,\mathbf b)\) and \(R_*=6T_0^l\).
For a collision choose the actual exponent difference \(z\cdot u\ne0\).
Its quotient \(\lambda\) by \(Ah+c\) has absolute value \(O(L)\) and denominator at most \(R_*\).
On each chosen vector \(z\), the error between \(z\cdot u/h\) and \(A\lambda\) is \(\lambda c/h\).
A maximal independent list expresses any further vector by a relation on at most \(p+1\) vectors with integer coefficients \(O(L^p)\) and a nonzero last coefficient, by clearing a maximal minor.
The corresponding combination of the prescribed values has absolute value \(O(L^{p+1}H/h)\) and denominator at most \(R_*^{p+1}\).
The product of these two bounds tends to zero by (8) and \(l\le B_0\).
The combination therefore vanishes exactly, even for repeated vectors.
This proves consistency of \(\theta\).

On these vectors \(\theta(z)=A\lambda\) and \(z\cdot u-h\theta(z)=c\lambda\) are nonzero.
For either functional, greedily selected absolute values separated by factors greater than \(B=2(p+1)(pL)^p\) must come from independent vectors.
In a minimal dependence there are at most \(p+1\) terms, with nonzero integer coefficients bounded by \((pL)^p\) by minors.
The largest selected magnitude would exceed the sum of the remaining weighted magnitudes.
Thus each list lies in at most \(p\) intervals of ratio \(B\).
Taking quotients and allowing both values of \(A\) covers \(|c|\) by at most \(2p^2\) intervals of ratio \(B^2\).
Since \(|c|/3\le k-1\le |c|/2\) for \(k\ge2\), only \(O(\log D)\) dyadic ranges occur.
Their full contribution is \(o(d)\).

For every other \(n\), simultaneous pigeonholing in \(T_0^l\) cubes gives \(1\le t\le T_0^l\), with \(t=1\) for \(l=0\).
Taking \(r=At\) gives the residues \(-tc\) and \(v_i'\) for \(rh\) and \(rb_i\), with \(|v_i'|\le n/T_0\).
For each coset parameter \(\gamma\), the exponents \(ri-tcj+v'\cdot v\) remain distinct by nonexceptionality, and the factors \(\gamma^e\) are nonzero.
A monomial shift bounds the number of zeros by \(O(L(T_0^lH+h/T_0))\).
The odd order group has \(g=\gcd(r,n)\) cosets of the power image and each zero has \(g\) preimages in its own parametrization.
These factors cancel, including for noninvertible power maps.
The sum over the positions is \(O(LH^{4l+2}+Lh/H^3)=o(h)\).
Every matched order divides its position exponent, so proper divisors are covered.
Together these counts contradict vanishing on \(d-o(d)\) distinct residues and prove (11) uniformly.

### The trace at precision \(s=D^3\)

At a selected position \(n\), oddness gives \(\nu(V-1)=x_\alpha\ge k-1\ge1\).
The case \(x_\alpha\ge s\) directly gives the first formula.
For the other case, (8) gives \(2s+1<h\) and \(q/20>4(s+D+1)\) eventually.
The central neighborhood meets the progression only within \(s+D+1\) places of its ends, even when it wraps across a short or empty tail.
No tail argument matches.
Each other matching center has its entire radius-\(s\) block in the remaining progression, and spacing \(q\) makes these blocks disjoint.

At \(X=\zeta_\xi(1+Z)\) each such block has constant matrix \(2^sT(1)\).
Putting \(Z=\Delta\) and dividing by \(\Delta\) leaves integral entries because \(0<\nu(\Delta)<s\).
The constant and all terms of degree at least two vanish on reduction after division, leaving exactly the linear coefficient.
In characteristic two the matrices have equal rows and their row sums multiply as polynomials in \(Z\).
Only the center has zero constant row sum and its linear coefficient is one by oddness.
The linear coefficient matrix therefore has equal rows with nonzero sum.
This normalization removes only nonzero scalars from the trace equation.
The last matrix in \(B=R_0C_1L_0\) has reduced row vector with first entry one.
This vector is multiplied by all preceding row sums in the reduced product.
Hence \(B_{11}\) is a unit.

Both reference vectors in v5 have unit first component by the same calculation.
The determinant of \(R_0\) has valuation \(s\), so the determinant of its reference column with each column of \(B\) vanishes modulo \(2^s\).
This gives the second row congruent to \(w\) times the first.
The row comparison through \(L_0\) gives the second column congruent to \(r\) times the first.
Dividing the trace by \(B_{11}\) now gives \(1+r+Vw(1-r)\equiv0\).
The column ratio evolves by (14) and right multiplication sends an ordinary row ratio \(r'\) to \(t(1-r')/(1+r')\).
Thus the transformed row ratio starts at one and follows (14), also from farthest to nearest.
Each input ratio is one modulo two and every \(1+\bar t\) is nonzero.
The last ordinary row ratio reduces to its last argument, making \(1+r\) a unit.
This verifies the sign and both unit divisions in (15).

### Denominators, support and additive conditions

At \(Y=2\) the formal step equals (14), and \(1-Y\) supplies the minus sign in \(W\).
For each neighbor the constant denominator \(1+t\) at \(Y=0\) divides \(\Lambda\), since progression signs are positive and \(1-X^{2b_i}=(1-X^{b_i})(1+X^{b_i})\).
Every factor of \(\Lambda\) evaluates to a unit at the roots selected for that position.
There are at most \(2s\) progression neighbors, each with exponent \(4h+O(s)\) or \(6h+O(s)\).
Thus \(\Lambda,\Lambda/(1+t),t\Lambda/(1+t)\) have nonnegative actual exponents with representation bounds \(O(s^2),O(s),O(1)\) in (16).
The tail factorization permits repeated use of either sign without increasing these bounds per denominator.

A product of \(k\) positive-order coefficients of total order \(i\) uses at most \(2i-k\) denominator powers under the stated induction.
Padding by \(\Lambda\) preserves the linear bounds and handles sums.
This proves closure under products and geometric inversion of series with constant one.
Inside the step the \(k\) factors of \(z-1\) at total order \(i-1\) cost \(2(i-1)-k\), and the outside inverse and \(k\) ratios cost \(k+1\).
The resulting \(2i-1\) includes the case \(i=1\).
One more power gives (16) uniformly in \(v\), since only positive orders cost anything in a product.
All inversions specialize with unit constant term, so evaluation in the quotient modulo \(2^s\) truncates at order \(s-1\).
This proves (17) for the applicable formula with actual neighboring monomials, including \(v=0\).

For (19) write \(b=At+r\) with \(0\le r<A\), also for negative \(b\).
Replacing \(hb\) by \(hr-ct\) costs \(O(Ds^2)=O(I)\) in the first coordinate.
Choose a representative per residue and add \(un\) for \(0\le u\le s\).
Different residues give disjoint lists and each list has \(s+1\) different integers.
The added coordinates are \(uc,uA\), so the enlarged box has side bounds \(O(I),O(s),O(s)\) in the three groups.
Boundedly many translates of the original coefficient box cover it since \(l\le B_0\).
Each translated image has cardinality \(J\), even with exact relations among delays.
This proves the \(O(J/s)\) bound on possible residues.

For one fixed system the operators \(\mathcal T_i\) are additive on integral polynomials with nonnegative exponents.
Applying (17) monomial by monomial gives (20).
In its sum with weights \(2^t/\lambda^{2t}\), all terms at total index at least \(s\) vanish.
For \(1\le j<s\) the positive-index sum in (21) equals \(F_j-\Lambda^2R_{j-1}/2\).
Consequently the \(F_j\) terms cancel and the negative terms cancel the preceding weighted remainders.
Only \(2^{s-1}R_{s-1}(\alpha)/\lambda^{2s-2}\) survives, zero modulo \(2^s\) by the final parity test.

Inductively the three support bounds at time \(t\) are \(I+Cs^2t,\ s+Cst,\ s+Ct\) modulo \(n\).
Exponent reduction preserves residues, (16) charges \(i\) steps for \(\mathcal T_i\), and \(\Lambda^2\) charges one.
The fixed box of possible remainder coordinates thus fits (19) at every step.
On the subgroup passing the previous tests, coefficientwise halving of an even remainder is integral and additive.
The next parity map has at most \(O(J/s)\) binary coordinates independent of the starting vector.
Multiplication of the \(s\) successive indices costs at most \(2^{O(J)}\) per system.
The quotient by the intersection injects into the product of the quotients, yielding index at most \(2^{O(DJ)}\) for both formulas at all positions.
No independence of the tests or common choice of formula across roots is required.

### The common norm and the evidence boundary

For sufficiently large fixed \(C\), the box with \(\lceil2^{CD}\rceil+1\) choices per coordinate strictly outnumbers the cosets.
Its difference vector gives a nonzero polynomial on the \(J\) distinct integers.
The product bound for \(J\) gives \(\log J=O(\log D)\), so \(\log\|F_0\|_1=O(D)\).
Its degree is at most \(I+(1+3l)hs=O(hs)\) and \(I=D^{12}\le L\).
The nonvanishing test therefore applies.
Keeping the original coefficients, every one of the \(M\) distinct roots contributes at least \(s\) to the valuation and all others contribute nonnegatively.
The absolute norm is a positive integer.
Bounding each complex evaluation by \(\|F_0\|_1\max(1,|\alpha|)^{\deg F_0}\) and comparing both estimates over the original degree gives
\[
  sM\log2\le d\log\|F_0\|_1+\mu\deg F_0 .
\]
Thus \(M/h=O(1/D+\mu)\to0\), contradicting (10).
All estimates allow the delay set, signs, length and factor to change along the sequence.

I checked the cited local source evidence for the normalization, discriminant, residue lift and determinant conventions.
I accept the classical capacity identities at the recorded Dim19 v1 scope and the nonreciprocal threshold at the recorded Smy08 scope.
I used the recorded source inspections and checked the local deductions directly.
I did not newly inspect the external originals or re-audit their foundational proofs.
For C1030 v2 and v3 I hashed the text before the assessment history with one final LF.
The v2 digest matches R3342 and R3343 and the v3 digest matches R3355 and R3358.
Their findings cover their own hypotheses.
The rank comparison used here is proved directly in v3, so I used no verdict from R1497 across the recorded C858 digest discrepancy.
The two v4 references identify provenance for the constant tail.
The argument above checks the generalization independently.
I found no missing source support at the interfaces used and make no claim of formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1030_v5.md#origin) | I distinguished provenance from proof inputs and checked the change in quantifiers. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1030_v5.md#statement) | I checked the full family, total measure convention and uniformity for every factor. |
| [Finding](#finding) | [Degree](../../claims/Yin_C_G1030_v5.md#degree) | I checked the cyclic signs, both radii and the lower bound at the original degree. |
| [Finding](#finding) | [Tail](../../claims/Yin_C_G1030_v5.md#tail) | I checked (3), the first degree bound and (4) for arbitrary tail length. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G1030_v5.md#weights) | I checked (5), truncation to one factor, separation, concentration and preservation of dyadic degrees. |
| [Finding](#finding) | [Ranges](../../claims/Yin_C_G1030_v5.md#ranges) | I checked the determinant costs in (7), the order of the bounds in (8) and the mass of selected ranges. |
| [Finding](#finding) | [Endpoint count](../../claims/Yin_C_G1030_v5.md#necessary) | I checked (9) with only the required power degrees and every exclusion leading to (10). |
| [Finding](#finding) | [Exceptional orders](../../claims/Yin_C_G1030_v5.md#separation) | I checked the minor and denominator bounds, the common functional and the interval count. |
| [Finding](#finding) | [Other orders](../../claims/Yin_C_G1030_v5.md#ordinary) | I checked simultaneous approximation, distinct transformed exponents, fibers and the aggregate zero bound. |
| [Finding](#finding) | [Local trace](../../claims/Yin_C_G1030_v5.md#local) | I checked neighborhood separation, division of all other blocks, the unit pivot and both formulas. |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_G1030_v5.md#digits) | I checked the formal induction, both signs, repeated arguments, uniform support and specialization in (17). |
| [Finding](#finding) | [Residue count](../../claims/Yin_C_G1030_v5.md#support) | I checked the lifts and translated boxes for the image of the actual exponent set. |
| [Finding](#finding) | [Divisibility](../../claims/Yin_C_G1030_v5.md#carry) | I checked (20)–(22), additivity after division, the support induction and both index bounds. |
| [Finding](#finding) | [Norm](../../claims/Yin_C_G1030_v5.md#conclusion) | I checked strict pigeonholing, nonvanishing, all embeddings and the final contradiction. |
| [Finding](#finding) | [C1030 v2 family](../../claims/Yin_C_G1030_v2.md#statement) | I checked the original length and sign restrictions on this earlier factor theorem. |
| [Finding](#finding) | [C1030 v2 annulus](../../claims/Yin_C_G1030_v2.md#roots) | I checked which word and projective estimates persist with a signed leading coefficient. |
| [Finding](#finding) | [C1030 v2 edges](../../claims/Yin_C_G1030_v2.md#alphabet) | I checked the forced bits and the transfer to even delays for an arbitrary cycle length. |
| [Finding](#finding) | [C1030 v2 truncation](../../claims/Yin_C_G1030_v2.md#truncation) | I checked omitted roots and endpoint weights in the single positive progression. |
| [Finding](#finding) | [C1030 v2 (10)](../../claims/Yin_C_G1030_v2.md#scale) | I checked the difference multiplicities and height term for the two short intervals. |
| [Finding](#finding) | [C1030 v2 decision](../../claims/Yin_C_G1030_v2.md#decision-assigned-multiplicities-and-tail-restrictions) | I checked which fixed estimates the earlier decision adopted for length twice the progression length. |
| [Finding](#finding) | [C1030 v3 scope](../../claims/Yin_C_G1030_v3.md#statement) | I compared the real root and full power hypotheses of (C) with the actual requirements of its proof. |
| [Finding](#finding) | [C1030 v3 resultant](../../claims/Yin_C_G1030_v3.md#budget) | I checked the diagonal and class counts separately under the new degree bound. |
| [Finding](#finding) | [C1030 v3 radical](../../claims/Yin_C_G1030_v3.md#radical) | I checked simplicity of the two orbits, disjointness and integrality. |
| [Finding](#finding) | [C1030 v3 residue blocks](../../claims/Yin_C_G1030_v3.md#blocks) | I checked congruence modulo eight, the binomial loss and both approximation degrees. |
| [Finding](#finding) | [C1030 v3 determinants](../../claims/Yin_C_G1030_v3.md#hankel) | I checked the shifted rank over the extension, diagonal valuations and nonzero subsequence. |
| [Finding](#finding) | [C1030 v3 contour](../../claims/Yin_C_G1030_v3.md#complex) | I checked the new endpoints, branch, capacity, shift and constant in (9). |
| [Finding](#finding) | [C1030 v3 decision](../../claims/Yin_C_G1030_v3.md#decision-constant-tail-and-reciprocal-valuations) | I checked the selected scope and the direct verification of the older rank argument. |
| [Finding](#finding) | [C1030 v4 zero count](../../claims/Yin_C_G1030_v4.md#nonvanishing) | I compared the one-delay construction as provenance only. |
| [Finding](#finding) | [C1030 v4 norm](../../claims/Yin_C_G1030_v4.md#norm) | I compared the use of one norm for the selected real root as provenance only. |
| [Finding](#finding) | [C1030 v4 statement](../../claims/Yin_C_G1030_v4.md#statement) | I checked the specified root and the constant tail in the antecedent construction. |
| [Finding](#finding) | [C855 v2 A](../../claims/Yin_C_G0855_v2.md#statement) | I checked the raw bound for every nontorsion unit, including loss of power degree. |
| [Finding](#finding) | [C855 v2 descent](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked (SC17)–(SC20) with all complex embeddings and both endpoint cases. |
| [Finding](#finding) | [C855 v2 argument](../../claims/Yin_C_G0855_v2.md#argument) | I checked (SC1)–(SC7) for the actual endpoints and the reciprocal bound through (SC15). |
| [Finding](#finding) | [C855 v2 sources](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | I checked the accepted Dim19 v1 capacity conventions in Sections 3–4, pages 12–15. |
| [Finding](#finding) | [C855 v2 decision](../../claims/Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) | I checked part A and the adopted geometric comparison at their recorded scopes. |
| [Finding](#finding) | [C147 v6 (1)](../../claims/Yin_C_G0147_v6.md#harmonic) | I checked the first cyclotomic index uniformly through exponent six times the progression length. |
| [Finding](#finding) | [C147 v6 decision](../../claims/Yin_C_G0147_v6.md#decision-harmonic-cyclotomic-bound) | I checked the decision selecting the harmonic estimate and R1255. |
| [Finding](#finding) | [C904 v47 coefficient box](../../claims/Yin_C_G0904_v47.md#auxiliary) | I checked the strict collision argument on distinct integer coordinates only. |
| [Finding](#finding) | [C904 v47 decision](../../claims/Yin_C_G0904_v47.md#decision-positive-rank-sparse-modular-relation) | I checked the coverage of the elementary coefficient argument. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and natural logarithms in arXiv 0905.0604v1, Section 1. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local Jensen deduction including the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR electronic edition evidence for Part I, Section 1.2, (1.2), including boundary zeros. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked arXiv math/0701397v2, Section 9, (33) for the squarefree product of degree three times the original degree. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tag 09ED for a finite Galois extension at two, including ramification and the short proof boundary. |
| [Finding](#finding) | [Smy08 U002](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | I checked Section 5.1, (15) at the nonreciprocal unit endpoint of C855 v2. |
| [Finding](#finding) | [BR10 U002](../literature/BR10/Yin_U002.md#formal-hankel-rank) | I checked the one-letter matrix convention in Chapter 2, Section 1, pages 30–31. |
| [Finding](#finding) | [Hun74 U005](../literature/Hun74/Yin_U005.md#torsion-and-invariants) | I checked the invariant factor convention after IV.6.12 on page 225. |
| [Finding](#finding) | [For19 edition](../literature/For19/readme.md#edition) | I checked the attribution of (1.7) on page 2 and verified the determinant expansion locally. |
| [Finding](#finding) | [R1255](Yin_R_G1255_v1.md#finding) | I checked the original embedding multiplicities and determinant weight for C147 v6. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I checked the evidence for C855 v2 A, the contour comparison and the stated external inspection limits. |
| [Finding](#finding) | [R3342](Yin_R_G3342_v1.md#finding) | I checked the v2 digest and coverage of the edge, truncation and range arguments. |
| [Finding](#finding) | [R3343](Yin_R_G3343_v1.md#finding) | I checked the v2 digest and coverage of the annulus and individual factor estimates. |
| [Finding](#finding) | [R3355](Yin_R_G3355_v1.md#finding) | I checked the v3 digest, repeated blocks, rank comparison and recorded Dim19 and BNZ22 source checks. |
| [Finding](#finding) | [R3358](Yin_R_G3358_v1.md#finding) | I checked the v3 digest, determinant and contour evidence, and limits of the earlier power hypothesis. |
| [Finding](#finding) | [R562 v1671](Yin_R_G0562_v1671.md#finding) | I checked the earlier strict count of vectors and cosets on distinct coordinates. |
