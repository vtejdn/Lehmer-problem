---
author: Yin
---

# Independent review of total expansion for integral moments

<a id="finding"></a>
## The meromorphic estimate and the moment test

At 2026-12-12T13:48 UTC an independent Codex reviewer for Yin found no mathematical gap in the [whole working candidate](../../claims/Yin_C_G0147_v201.md#moments), SHA-256 `F5D8F8E139EBA33C41947451E98E3E1F63E2A7952E025CA84EBD2B532FF4A17C`.
The uniform bound on the length of a cyclotomic multiple of the reduced denominator holds, and the moment gap concerns the **sum** of the positive logarithms under the stated variation bound.
There is one attribution omission in the denominator normalization, identified below.
The result supplies a test for [Lehmer's problem](../../tasks/Yin_T_G0001_v1.md#contract) and leaves the unrestricted problem open.

I took no part in proof development and received the fixed candidate and the intended use without development dialogue, author defenses or previous findings on this candidate.
I checked the argument and its necessary inputs directly, then compared the relevant parts of the independent reviews of [the short relation](Yin_R_G1473_v1.md#finding), [the common-factor descent](Yin_R_G1408_v1.md#finding) and [the character and lattice argument](Yin_R_G0562_v236.md#finding).
Those findings concern earlier inputs only.
In particular I checked here the passage from polynomial pairs to meromorphic germs and the use of the descent for a possibly nonmonic denominator with torsion roots.

### From the radial hypothesis to separation

At each selected radius the pole multiset inside is finite by compactness, excludes zero and is invariant under conjugation by uniqueness of meromorphic continuation of the real Taylor germ.
The Blaschke factors cancel the poles of \(F(rz)\) with their full orders.
The two numerators are holomorphic across the closed disk and have boundary moduli \(|F(rz)|\) and \(1\).
The Poisson extension of the continuous even function \(h_r(z)=\log^+|F(rz)|\) is continuous up to the boundary, including at zeros under the convention \(\log^+0=0\).
Subtracting it from the logarithm of each numerator modulus gives a subharmonic function with nonpositive boundary limits.
Thus both quotients have modulus at most one without requiring boundary continuity of the harmonic conjugate.
The normalized Blaschke product and the analytic Poisson integral with real value at zero are fixed by conjugate reflection, giving real coefficients.
The normalizations give exactly
\[
 -\log B_r(0)=-\log I_r(0)+\int h_r\,d\nu
 =\sum_{|b|<r}\log(r/|b|)+\int h_r\,d\nu\le H
\]
with poles counted by order and \(I_r(0)=1\) if there are none inside.

Parseval on inner circles followed by increase of their radii to one bounds each coefficient square sum by one.
A common diagonal subsequence preserves these bounds on every finite partial sum and hence on the two full lists.
The coefficient bounds also give local uniform convergence by geometric majorization, so the limits \(A,B_0\) are bounded by one and \(B_0(0)\ge c=e^{-H}>0\).
In each degree the product identity uses finitely many Taylor coefficients of \(F\), each multiplied by the corresponding power of \(r\) tending to one.
It follows that \(A=B_0F\) as germs and then meromorphically on the disk.
For any integer polynomials \(X,Y\), the first nonzero coefficient of \(FX+Y\), if present, is an integer of modulus at least one.
All earlier terms vanish, so multiplication by \(B_0\) multiplies that coefficient by \(B_0(0)\).
This proves the required separation even for a germ vanishing to high order at zero with poles elsewhere in the disk.

### Uniform length of the exact relation

I checked the argument of G0147 v199 with the real coefficient pairs of \(A,B_0\) and separation \(c\).
Write \(q=c/4\) and round \(Z/q\) to \(J\), where \(Z\) is a weighted sum of independent digits uniform on \(\{-M,\ldots,M\}\) and \(v\) is the sum of the squared weights.
Terms with an unpaired index have zero expectation by centering and independence, so the second moment is at most \(M^2v\) and the fourth at most \(3M^4v^2\).
A nonzero rounded value requires \(|Z|\ge q/2\), giving both \(J^2\le4Z^2/q^2\) and \(J^2\le16Z^4/q^4\), also at ties.
Comparison with normalized masses proportional to \(e^{-t j^2}\) bounds entropy by \(t\mathbb E J^2+\log\sum_j e^{-t j^2}\).
For \(t=M^{-2}\) the sum is at most \(1+\sqrt\pi M\) by integral comparison, giving \(\log M+C_q\) for \(v\le2\).
For \(v>0\), taking \(t=\log(1+1/v)\) bounds the sum by \(1+2v\) by geometric summation.
Since \(tv\le1\), this gives \((48M^4/q^4+2)v\), also valid for the deterministic output at \(v=0\).
The first bound permits choosing \(M\) large before making the band energy \(\epsilon\) small in v199 (5), since the competing coefficients of \(\log M\) are \(3/2\) and \(2\).

For the Euclidean norms \(w_n\) of the coefficient pairs, \(\sum_n w_n^2\le2\).
The indices with \(w_n\ge t_j\), together with zero, form a set \(\Lambda\) of size at most \(D_j=1+\lceil2/t_j^2\rceil\).
The bound \(|k\Lambda|\le(k+1)^{D_j}\) by multiplicity vectors forces a growth ratio at most \(3/2\) before a fixed \(k\) with \((3/2)^k>(k+1)^{D_j}\).
The preceding sumset \(S\) is nonempty, has size bounded by \(N(D_j)=(k+1)^{D_j}\) and satisfies \(|S+\Lambda|\le3|S|/2\).
This permits fixing \(t_{j+1}\) with \(4MN(D_j)t_{j+1}<c/2\) before inspecting the coefficient positions.
Among more than \(2/\epsilon\) disjoint bands \([t_{j+1},t_j)\) starting at \(t_0=2\), one has energy at most \(\epsilon\).
Truncation at its lower endpoint retains only finitely many pairs and every retained pair outside \(\Lambda\) lies in that band.

Take independent digits on \(S\) for each of two polynomials and use their coefficients to weight the respective shifts of the truncated series.
At an output index the shifts use distinct coefficient indices, so the sum of the squared weights of the digits is at most two.
Summing outside \(S+\Lambda\) costs at most \(|S|\epsilon\) in squared weights, by summing once for each shift.
Entropy subadditivity needs no independence between output coordinates.
The two bounds and v199 (5) give joint rounded entropy strictly below the input entropy \(2|S|\log(2M+1)\), forcing a collision.
For the polynomial differences \(X,Y\), each unscaled truncated coefficient differs by at most \(q\), and restoring both tails costs at most \(4M|S|t_{j+1}<c/2\) per coefficient.
Thus the full coefficient supremum is less than \(c\), forcing \(FX+Y=0\).
The inputs differ and \(F\ne0\), so neither polynomial vanishes identically.
The identity of germs extends meromorphically to the connected disk.
Each length is at most \(2M\max_j N(D_j)\) over the finitely many bands, depending only on \(H\).
This argument establishes rationality itself and uses no prior degree or pole count bound.

### Reduction, torsion and the pole sum

After reduction of \(-Y/X\) over \(\mathbb Q\), regularity at zero forces \(D(0)\ne0\).
With \(D\) primitive integral, the polynomial \(N=DF\) has integer coefficients by the Taylor identity.
Clearing denominators in a rational Bézout identity yields \(UN+VD=d\ne0\) for integral polynomials \(U,V\) and an integer \(d\).
Then \(d/D=UF+V\) is integral as a series.
For \(p\mid d\), the nonzero reduction of \(D\) cannot annihilate a nonzero series over \(\mathbb F_p\).
Division of every coefficient of \(d/D\) by \(p\) therefore gives an integral series for \((d/p)/D\).
Iteration with multiplicity gives \(1/D\) integral, so the constant term of \(D\) is a unit and a joint sign fixes it at one.
Primitivity excludes a common integer content and rational coprimality excludes common roots.

The passage needed from G0147 v154 ends at the specialized residual pair.
A bound on the two starting lengths bounds both the number of different exponents and the integer coefficient choices, hence gives finitely many starting Laurent pairs in independent variables.
At each node the original pair specializes to the same two nonzero polynomials.
Its Laurent gcd and both residuals therefore specialize nontrivially, and the residuals can be scaled jointly to be integral without changing the quotient.
A common geometric hypersurface of the rationally coprime residuals would yield a rational common factor by multiplying distinct Galois conjugates after fixing monomial shifts and leading coefficients.
The product and the quotients by it are Galois invariant.
Thus every component of their common zero set in the torus has codimension at least two.

A common nontorsion root \(\alpha\ne0\) after specialization is algebraic and gives a point \(\alpha^u\) on such a component over \(\overline{\mathbb Q}\).
For rank \(r\ge2\) the bounded character theorem with trivial twists gives a nonzero bounded integral \(b\) with \(\alpha^{b\cdot u}=1\).
Infinite order gives \(b\cdot u=0\), which survives division by the content of \(b\).
The exponent map \(m\mapsto m\cdot u\) then factors through the free quotient \(\mathbb Z^r/\mathbb Z b\).
Restricting **both original members** at the node preserves their full specialization.
Each node has finitely many components and finitely many vectors within their bounds.
One basis suffices for each quotient and the rank decreases.
In rank one a Laurent Bézout identity for the residuals survives substitution even at exponent zero, and rank zero gives constants.
Consequently the terminal multivariate residuals range over a finite list for fixed \(H\).
Specialization only combines coefficients and cannot increase length.

Write \(P,Q\) for a terminal integral Laurent pair with \(P/Q=N/D\).
The identity \(PD=QN\) and coprimality give \(Q=DT,\ P=NT\) for one rational Laurent polynomial \(T\).
At every nonzero point the order of \(T\) is the minimum of the two residual orders, including when \(D\) itself vanishes at a root of unity.
All such common zeros are torsion, so \(T=a z^k C\) with \(a\in\mathbb Q^\times\), \(k\in\mathbb Z\) and \(C\) a monic product of cyclotomic polynomials, possibly empty.
Since \(D(0)=1\) and \(C(0)=\pm1\), the lowest coefficient of \(Q\) is \(\pm a\), making \(a\) a nonzero integer.
Hence \(\ell(DC)\le\ell(Q)\), with no requirement that \(D\) be monic or free of cyclotomic factors.

For \(D(z)=d_s\prod_i(z-b_i)\) one has \(|d_s|\prod_i|b_i|=1\).
Substitution in the total root product gives \(m(D)=\sum_{|b_i|<1}\log(1/|b_i|)\).
Reducedness identifies these roots with precisely the disk poles, with orders, and circle roots contribute zero.
The formula includes \(D=1\).
The nonzero integer polynomial \(CD\) has at most \(\lceil L(H)\rceil\) nonzero terms and \(m(CD)=m(D)\).
Isolation of zero at this fixed support bound proves (3), with no need for an effective constant.

### The moment function and its range of application

For finite \(G\), \(|\alpha_j|\le e^G\) allows absolute summation of the geometric expansions and integration on every closed disk of radius less than \(e^{-G}\), giving the prescribed Taylor coefficients including \(a_0\).
For \(0<R<1\), choose \(1<s<1/R\).
Only finitely many \(|\alpha_j|>s\) are possible, and all other terms on \(|z|\le R\) are dominated by \(|w_j|/(1-Rs)\).
The disk integral is holomorphic there.
Thus at \(1/\alpha_j\) the residue is exactly \(-w_j/\alpha_j\ne0\) because the nodes are distinct and the remaining terms are locally holomorphic.
The list is nonempty, so \(F\ne0\), and countably many pole moduli leave a sequence of admissible radii tending to one.

At such a radius \(r\), the same cutoff with \(R=r\) bounds all but finitely many scaled nodes by \(rs<1\).
The finitely many remaining scaled moduli differ from one, so those below one and the reciprocals of those above one are jointly bounded away from one.
For the latter, \(u=r\alpha_j z\) satisfies \(u^{-1}=(r\alpha_j)^{-1}\bar z\) on the circle, and \(1-(1-u^{-1})^{-1}=(1-u)^{-1}\).
This gives exactly the reflected transform and constant in the proof.
Both measures have variation at most \(B\), and the constant has modulus at most \(B\).
Their support radii may depend on \(r\).

The real and imaginary parts of each measure have variation at most \(B\), so their Jordan decompositions give at most eight nonzero positive pieces, each of mass \(b\le B\).
For every resulting node \(t\) with \(|t|<1\), the kernel has real part \((1-\Re(tz))/|1-tz|^2>0\) on the closed disk.
The transform \(J\) extends across the circle and the argument of its principal square root has modulus at most \(\pi/4\).
The mean value property therefore bounds \(\int |J|^{1/2}\,d\nu\) by \(\sqrt{2b}\), also after circle reflection.
Subadditivity adds at most \(\sqrt B\) for the constant and \(8\sqrt{2B}\) for the pieces.
The pointwise bound \(\log^+ x\le2\log(1+\sqrt x)\) for \(x\ge0\) and concavity now give exactly \(K(B)\).
The pole contribution is \(\sum_{r|\alpha_j|>1}\log(r|\alpha_j|)\le G\).
Thus \(H=G+K(B)\) gives rationality and only finitely many poles.
Since the poles are distinct, the list is finite.
Each \(\alpha_j\) is a zero of the integral monic \(z^{\deg D}D(1/z)\).
The full pole sum is exactly \(G>0\), so for \(G\le1\) the single choice \(H=1+K(B)\) works throughout.
For \(G>1\), including infinity, the claimed minimum with one suffices without any convergence argument.

For the orbit application the interior and circle conjugates join the disk measure with at most their absolute weights added to its variation.
The minimal polynomial is monic and separable, so its positive logarithmic measure is precisely the sum over the remaining nonempty exterior list.
No torsion count enters, whereas ordinary trace weights of one on the whole orbit cost its degree in the given mass budget.
As a check, the \(d\) roots of \(x^d-2\) with weights \(1/d\) and zero disk measure give moments \(2^{n/d}\) when \(d\mid n\) and zero otherwise by summing roots of unity.
Here \(B=1\) and \(G=\log 2\) for every \(d\), while even the largest positive logarithm tends to zero.
This also checks the distinction from the bounded-frequency comparison.
The Salem comparison concerns the bounded ratio needed for the quantitative asymptotic in v184 (5).
Neither comparison is a premise of the proof.

### Source completeness and inspection limits

I checked [Bombieri, Masser and Zannier, Theorem 4.1](../../literature/pdf/BMZ07.pdf#page=20), published pp. 20–21, including the field of definition and dependence of the bound only on the variety.
I also checked [Amoroso, Leroux and Sombra](../../literature/pdf/ALS15--author.pdf#page=11), author edition of March 17, 2014, Theorem 3.1 on p. 11 and Algorithm 4.2 and Theorem 4.3 on pp. 15–16.
Their common-divisor construction explains the restriction method.
The bound for the specialized residuals here follows from the finite list in v154, independently of any algorithmic termination or complexity claim in that source.
I checked [Dobrowolski and Smyth](../../literature/pdf/DS17.pdf#page=2), arXiv:1606.04376v2, equation (3) and Theorem 2 on p. 2 and the proof on p. 5.
The normalization is total logarithmic measure and the theorem allows at most a fixed number of terms in arbitrary degrees.
One may take the support bound at least two.
If \(CD\) has only one term, its constant term \(\pm1\) gives measure zero directly.
I accept the bounded character and fixed-support theorems at statement and applicability depth without an independent audit of their underlying proofs.

[Cantor, pp. 362 and 365](../../literature/pdf/Can63.pdf#page=1) gives the quotient definition of bounded characteristic and Theorem 1 for integral Laurent coefficients.
The limits \(A,B_0\) above verify that definition even under the sequence-of-radii hypothesis.
The citation correctly attributes rationality, while the length estimate depends on the additional argument.

One source correction remains for v201, lines 70–74.
The conclusion about the reduced fraction is **Fatou's lemma for rational series**, as stated in [Berstel and Reutenauer, Chapter 7, Corollary 1.2](../../literature/pdf/BR10.pdf#page=134), April 9, 2010 manuscript, printed p. 122, lines 2502–2504.
I checked the statement directly.
Scaling the reduced fraction over \(\mathbb Q\) to denominator constant one is possible by regularity at zero, and the corollary then asserts integrality of both polynomials.
The candidate should credit this result at that step.
Its prime-by-prime proof establishes the normalization independently, so the omitted attribution leaves no mathematical premise unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Integral moments](../../claims/Yin_C_G0147_v201.md#moments) | Entire statement (1), finite and countable lists, algebraic integrality, orbit application and limits for traces. |
| [Finding](#finding) | [Meromorphic series](../../claims/Yin_C_G0147_v201.md#poles) | Full statement and proof of (2)–(3), including real analytic normalization, short relation, reduced denominator, cyclotomic multiple and uniform gap. |
| [Finding](#finding) | [Moment transform](../../claims/Yin_C_G0147_v201.md#transform) | Argument for (1) from (4), normal convergence, exact pole list, reflected transform, logarithmic mean and uniform choice of parameters. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0147_v199.md#separation) | First nonzero coefficient criterion (3) and the real square-summable pair required for the transfer. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v199.md#entropy) | Both entropy bounds in (4), rounding at ties and order of choices in (5). |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Sumset growth, threshold recursion and intermediate band in (6)–(7). |
| [Finding](#finding) | [Collision](../../claims/Yin_C_G0147_v199.md#collision) | Finite rounded output, tail restoration and uniform lengths with the new separation test. |
| [Finding](#finding) | [Common factors](../../claims/Yin_C_G0147_v154.md#descent) | Descent through the bounded integral Laurent pair with only torsion common zeros before any monicity restriction. |
| [Finding](#finding) | [Character theorem](../../claims/Yin_C_G0345_v236.md#source) | BMZ07 Theorem 4.1 on geometric components with trivial twists and the ALS15 comparison. |
| [Finding](#finding) | [Subtorus restriction](../../claims/Yin_C_G0345_v236.md#descent) | Geometric codimension, primitive quotient lattice, preservation of specialization and finite branching for the pair. |
| [Finding](#finding) | [Fixed-support gap](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2 for the nonzero integer polynomial \(CD\) of uniformly bounded support. |
| [Finding](#finding) | [Measure convention](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, leading coefficient, multiplicities and circle integral. |
| [Finding](#finding) | [Bounded characteristic](../literature/Can63/Yin_U001.md#bounded-characteristic) | Quotient definition for meromorphic functions. |
| [Finding](#finding) | [Rationality](../literature/Can63/Yin_U001.md#cantor-rationality) | Theorem 1 as attribution for the rationality conclusion alone. |
| [Finding](#finding) | [Bounded frequencies](../../claims/Yin_C_G0904_v202.md#statement) | Comparison only with the maximum under a fixed frequency count. |
| [Finding](#finding) | [Salem mass](../../claims/Yin_C_G0147_v184.md#ratio) | Comparison only with the ratio hypothesis for (5). |
