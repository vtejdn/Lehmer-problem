---
author: Yin
---

# Independent review of recovery from sampled shifts on a dyadic grid

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T07:27 UTC I found [C0917 v187](../../claims/Yin_C_G0917_v187.md#statement) supported in full at its stated scope.
The common-shift estimate (1) is independent of higher \(abc\) and of any cap on \(j\mu\).
The large-prime and sampling conclusions use the accepted external theorem below.
The final upper test is sufficient for a gap and remains unproved.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, proposer discussion, defense or earlier verdict on this candidate.
I verified the supplied SHA-256 `CABF6D181D687B3DDA6E778FE0956F57A99D8DD0BFEC641B599BC972A999EC54` before reading the working file.
This finding covers all 11,644 bytes through line 207 before any decision append.
I read the assignment, current rules, Task and allocation, then the candidate, mathematical arguments and necessary source statements.
The assignment identified R1812 and v186 refers to R1803.
I formed my first findings before opening prior review findings or the dependency assessment tables.
I then compared the selected decisions, applicable reviews and bindings, and checked the retained source declarations at the scope below.
I found no `mathematics/erratum.md` in the checkout.
This review makes no Claim or Task decision.

### The common-shift estimate

Degree preservation and inversion make each \(F_e\) the monic reciprocal minimal polynomial of \(\alpha^e\) with total logarithmic measure \(e\mu\), where \(P(\alpha)=0\).
The different measures imply coprimality of \(A,B\).
Their roots are nontorsion and the equal phases make \(x\) totally real.
The translate of \(t^n+1\) by one is Eisenstein at two.
The power basis has absolute discriminant \(n^n\), and distinct valuation fractions of the translated basis exclude an index at two.
Thus the field degree is \(n\), the normalized logarithmic discriminant is \(\log n\), and each split root gives a separate prime ideal of norm \(p\).

I checked v184 (II) with \(a_0=j/2,\ n_0=n,\ \ell=0\).
The group on the real subfield is cyclic of order \(n/2\) by successive squaring of five modulo \(2n\).
The unique involution on the real subfield is induced by \(\zeta\mapsto-\zeta\).
A signed equality between \(x\) and its image clears to degree at most \(2d<n\), so the constant terms force the positive sign and coprimality forces \(B(-t)=B(t)\).
That would identify opposite roots on squaring.
A signed inverse under the involution would make the next ratio \(F_{2j}(\zeta^2)/F_j(\zeta^2)\) a sign by the norm identity, impossible by \(d<n/2\) and unequal measures.
The same degree argument excludes \(x=\pm1\).
A relation modulo torsion with \(y=x(\zeta^q)\), in the quotient notation of v186, would force equal absolute exponents by conjugacy and positive height.
For \(q\ne\pm1\) the nontrivial automorphism would preserve the signed values of \(x\) and its inverse, hence so would the involution in its subgroup.
This proves the required independence.
Sch73 Theorem 2 with Sch75's correction applies to the linear polynomial of each nontrivial monomial over the real field.
Its root \(z\) is real with \(z^2\ne1\), and the residual factor from the coprime numerator and denominator ideals is their product norm to the positive power \((1-1/\sqrt5)/2\).
Thus the absolute height floor \(c_0=\tfrac12\log((1+\sqrt5)/2)\) includes fractions.

The fourth power of an element of order \(8n\) has order \(2n\).
Each first point \(a\) generates the group of \(2n\)-th roots, so the possible second grid points are indexed bijectively by odd \(q\bmod 2n\).
The diagonal costs \(W\), while inversion reverses the odd shift, which cannot equal its negative.
In v185 the denominator of \(1+x^{4n}\) is the \(4n\)-th power of that of \(x\).
At a dyadic unit each factor \(x^4-\zeta^k\) has valuation one by squaring modulo the square of the dyadic prime.
The archimedean error per embedding is between zero and \(\log2\).
The odd numerator therefore has log norm within \(n\log2\) of \(4n^2h\), bounding \(W\) from above without the triple inequality.

For each remaining \(q\) the square used in v187 has more than \(2n\) lattice points.
Its collision supplies one nonzero exponent pair for every shift at this \(q\).
Independence gives \(x^{4u}y^{4v}-1\ne0\).
The nonzero reductions make both bases local units, so negative exponents are allowed and equal shifts give \(a^{k(u+qv)}=1\).
For this \(q\) each first point charges a distinct ideal only once.
Inverting the difference and using the product formula bounds the total by
\[
 n\big(8\lceil\sqrt{2n}\rceil h+\log2\big).
\]
Summing over \(n-2\) classes and adding \(4n^2h+n\log2\) gives (1) with an absolute constant, since \(h\ge c_0\).
No moving-field asymptotic enters this estimate.

### Which external inequality applies

I accept Ope26u, family 383, relative Theorem B at revision `0a7d702ba75db81ba09de7600adeefcd637588c1`, at the mathematical scope of [Ope26u-U001](../literature/Ope26u/Yin_U001.md#evidence).
The unit's SHA-256 matches `273A40FB407A29E938EF204F02D458D6818EEF7EC8E797C49192236B3CFB7E99` in R1812.
R1812 checked the external evidence and applied the result to a unit triple.
Its application does not cover the fractional triples or the four terms here.
R1810 and R1814 check numerical implications under assumptions.

I compared the two tuple lengths with the retained declaration and definitions.
For fixed \(r=2\) or \(3\), \(\varepsilon>0\) and ratio-field bound \(b=1\), there exists a nonzero homogeneous rational polynomial in the first \(r\) coordinates.
For every \(u>0\) a constant is then fixed before both fields and the tuple of length \(r+1\).
The entries must be nonzero, sum to zero and avoid the polynomial's zero set on the first \(r\) coordinates.
With the identity extension the ratio field has relative degree one and every relative ramification index is one.
The charge vanishes and the cost is \(D^u(1+\log|\operatorname{disc}E|/D)\), with unrestricted absolute degree \(D\).
The constant can be increased to be nonnegative since the cost is positive.
The local maxima count infinite places with multiplicity.
For integral coordinates the finite product is the reciprocal norm of their generated ideal, giving the negative minimum order in logarithms.
Clearing a common denominator leaves the height unchanged by the product formula and translates all orders equally.
There is one division by \(D\) in height and one in the radical, which counts a finite prime once precisely when the orders differ.
This gives \(h([\mathbf a])\le(1+\varepsilon)\operatorname{rad}_E([\mathbf a])+C D^u(1+\delta_E)\) in exactly the conventions of v185 and v186.

For \(r=2\) the polynomial is one.
This covers both \((x^{4n},1,-1-x^{4n})\) in \(L\) and \((\xi,c-\xi,-c)\) in \(Lk\) in the curve argument.
For \(r=3\) set \(X=x^{4n},\ Y=-y^{8n}\), using the repetition parameter one in v186.
The four entries \(X(1+Y),1+Y,-Y(1+X),-(1+X)\) sum to zero and are nonzero since \(X>0\) and \(y\ne0,\pm1\) is real.
Writing \(a_4=-a_1-a_2-a_3\), the substitution \((a_1/a_2,a_3/a_4)\) gives the quadruple up to the common factor \(-(a_1+a_2)/(a_2a_4)\) on the stated dense open set.
Homogeneity therefore makes the pullback of the exceptional equation a nonzero polynomial.
The conclusion required is nonvanishing at the moving point, which needs the separate exclusion in v186.

For \((r,t)\ne(0,0)\), \(h(X^rY^t)=4n h(x^r y^{2t})\ge4nc_0\), excluding line factors and fixed exceptional coordinate values uniformly.
For a two-dimensional factor the primitive edge coordinates give a nonzero root \(c\) of \(f_0\) and \(f(c,V)\ne0\) by irreducibility.
Removing the maximal power of \(V\), invertible in the Laurent ring, leaves degree at most \(s-1\) and nonzero constant term.
The filtration by \(U-c\) bounds the quotient dimension by \(l(s-1)\), even for a multiple root or \(s=1\).
The excess \(N+s-(s-1)k_1>0\) supplies the auxiliary \(R\) of \(V\)-degree below \(s\).
The positive width of \(f\) preserves primeness after localization, so a cleared Bézout identity in \(V\) excludes a common zero with \(R\) once \(h(\xi)\) exceeds the heights of the finitely many roots of the resulting polynomial in \(U\).

The coefficient maximum in the root equation and the product formula give \(h(\eta)\le m_fh(\xi)+O_f(1)\).
Away from the nonunits of \(x,y,c\) and coefficient denominators, the auxiliary identity charges at least \(l\) numerator orders per prime of the triple radical.
Its bidegree thus gives coefficient \(\rho=(N+(s-1)m_f)/l<1\) on \(h(\xi)\), with the omitted places costing at most \(4h+O_f(1)\).
Products of an integral basis of the fixed field \(k\) with powers of \(\zeta\) contain a basis of \(Lk\) with bounded conjugates.
The determinant bound and index square give normalized log discriminant \(O_k(1+\log n)\) and degree at most \(n[k:\mathbb Q]\).
Taking \(u=1/2\) and \((1+\varepsilon')\rho<1\) in the triple bound would give \(12nh\ll_f h+\sqrt n(1+\log n)\) by the inverse monomials, impossible uniformly.
Taking the maximum over the fixed factors suffices.
Thus the four-term equation is avoided for each fixed tolerance before passing to the limit.
No minimal exceptional set is used.

### Repetitions and large rational primes

At any odd prime ideal with \(v_{\mathfrak p}(1+x^{4n})>0\), the reduction of \(x\) has order \(8n\) since \(4n\) is dyadic.
For the least \(f>0\) with \(p^f\equiv\pm1\bmod 2n\), Frobenius to the power \(f\) fixes the real quotient on reduction, so \(8n\mid p^f-1\).
For \(f>1\) the exponent is even and one of \(p^{f/2}\pm1\) has dyadic order one, forcing the other to be divisible by \(4n\), a contradiction.
Thus \(p\equiv1\bmod 8n\).
Outside the support of \(2A(\zeta)B(\zeta)\) the radical is exactly \(W/n\).
The excluded weight, including any cancellations, is at most \(3j\mu/2+(2d+1)\log(2)/n\) by the root product on the grid.
The triple height is at least \(4nh\).
At \(u=1/2\), the exceptional weight and field error together are \(O_{M_0,\varepsilon}(1+\sqrt n(1+\log n))=o(nh)\).
Taking the lower limit before sending \(\varepsilon\) to zero gives \(W\sim4n^2h\).
For a counted exponent \(e\ge1\), \(2-e\le\mathbf1_{\{e=1\}}\).
Thus \(2W-\log R\) in v185 bounds the simple weight from below even with extra numerator ideals.
The simple weight therefore has the same asymptotic.

In v186 let \(G\) be the normalized sum of the common positive orders of \(1+X,1+Y\), taking the minimum at each prime.
At finite places the minimum coordinate order is the sum of the two pole orders with their negative signs plus that minimum.
At infinity the last pair gives at least the product of the two scalar maxima by positivity of \(X\).
The height is at least \(12nh-G\).
At common units the four orders are \(t,t,s,s\), so the indicator of inequality is at most \(s+t-2\min(s,t)\).
The other primes cost at most \(4h\), giving the radical bound \(12nh-2G+4h+2\log2\).
Consequently \((1+2\varepsilon)G\le12\varepsilon nh+O_\varepsilon(h+\sqrt n(1+\log n))\).
First taking \(n\to\infty\), then decreasing \(\varepsilon\), gives \(G=o(nh)\) uniformly in the relative exponent.
For each ordered pair with relative exponent \(q\ne\pm1\), both \(1+X\) and \(1+Y\) vanish at the first ideal since both quotients have order \(8n\).
It therefore contributes at least \(\log p\) to \(nG\) for this \(q\).
Summing the \(n-2\) bounds counts the \(r_p(r_p-2)\) ordered choices apart from equality and inversion.
Adding \(2W\) proves (4).

For the cutoff \(X_0=Cn^2h\), MV73 applies with interval start one, length \(X_0>8n\) eventually, class one and \(\varphi(8n)=4n\).
The primes up to \(X_0\) in that class lie in the interval and their individual weights are at most \(\log X_0\).
The ratio of logarithms is \(1+\log(8n)/\log(X_0/(8n))=O_C(1)\) since \(h\ge c_0\).
The sum of \(\log p\) over these primes is at most \(2X_0\log X_0/(4n\log(X_0/(8n)))=O_C(nh)\).
By (4) and Cauchy–Schwarz the squared weight of points at these primes is \(O_C(nh)o(n^3h)=o(n^4h^2)\).
The retained weight \(W'\sim4n^2h\) satisfies
\[
 (W')^2\le\left(\sum_{r'_p>0}\log p\right)\sum_p(r'_p)^2\log p .
\]
The second factor is \(o(n^3h)\), giving the claimed divergence for distinct primes.

### Sampling and the recovery threshold

For one draw the weight divided by \(nh\) lies in \([0,4+\log(2)/c_0]\) by the odd numerator of \(x^4-\zeta^k\).
Its mean is \(W'/(n^2h)\to4\).
The normalized average has variance \(O(1/m)\) by independence, so \(\mathbb P(Y<2mnh)=o(1)\) whenever \(m,n\to\infty\).
Repetitions in \(Y_p\) preserve exactly its positive support, so \(Y^2\le Z_mJ\) charges each represented prime only once in \(Z_m\).
For a fixed \(p\), a diagonal term has mean \(\sum_k(s'_{p,k})^2/n\).
For distinct draw indices the product has mean \((r'_p/n)^2\), including equal realized shifts.
By (1) and (4) the \(m\) diagonal and \(m(m-1)\) ordered off-diagonal terms give
\[
 \mathbb E J\le C_1mn^{3/2}h+o(m^2nh)
\]
with \(C_1\) absolute, uniformly even for \(m>n\).

On \(Z_m\le Rnh,\ Y\ge2mnh\) one has \(J\ge4m^2nh/R\).
Bounding this probability by the expectation divided by the threshold gives \(o(1)+RC_1\sqrt n/(4m)\) for the full lower tail at fixed \(R\).
This tends to zero for \(m/\sqrt n\to\infty\).
For \(m=\lceil D\sqrt n\rceil\), any \(D>RC_1/(2\delta)\) leaves room for the error for each fixed \(C,M_0,R,\delta\).
The cutoff and measure cap can affect how large \(n\) must be.

On the success event with \(R>8+\log(2)/c_0\), one actual label \((p,a,k)\) per represented prime has total weight \(Z_m>8nh+n\log2\).
Any competing real \(y\in L\) of height at most \(h\) must be locally integral and satisfy \(y^4\equiv a^k\) at each selected ideal.
Unless \(y=\pm x\), the nonzero difference \(x^4-y^4\) has numerator log norm at most \(n(4h+4h(y)+\log2)\le8nh+n\log2\), which is too small.
This criterion uses the sum over labels and the height cap.
The lower cutoff on each prime alone does not imply the required total weight.
For coprime monic rational pairs of degrees \(d,d\) in this real-ratio class, including the reciprocal candidates of v185, the cleared signed equality has degree at most \(2d<n\).
The minimal polynomial of \(\zeta\) forces this equality to be an identity.
Monicity selects the positive sign and coprimality determines both polynomials.
This uses the full powered pair beyond the deficient linear observations of C0910 v16.
It gives no recovery from an unlabelled prime list or a scalar weight, nor in general of the original polynomial after even powering.

### The upper test and its quantifiers

If the gap failed, take integer polynomials with \(0<m(F)<\log2\) tending to zero and remove powers of the variable.
The scalar content has absolute value one, and any positive-measure irreducible factor has leading and constant coefficients of absolute value one since each modulus is bounded by \(M(F)<2\).
Such a factor supplies a nontorsion unit of no greater positive log measure.
At every degree drop the norm to the power subfield is a unit with smaller degree and positive log measure divided by the index of the field it generates in that subfield, since extensions of each embedding have equal moduli.
Iteration gives all-power degree preservation.
Below Smyth's strict threshold the endpoint has positive reversal symmetry, and inversion has no fixed root, giving even degree.
For bounded degree the coefficient bounds \(\binom d i e^\mu\) would allow only finitely many measures, so \(d\to\infty\).
Maximality gives \(M_0/3<j\mu\le2M_0/3\), so \(j\to\infty\).

I checked the use of v111 (2) with prime two, no corrections and \(b'=j/2\).
The empty selected subset makes the omitted harmonic term vanish and gives the integral Euler list \(2f^{(j)}-D_2 f^{(j)}\).
Every exterior base with negative weight squares to one with positive weight, and the total unsigned depth is \(3j\mu/2\le M_0<(\log2)/8\).
Positive signed depth \(j\mu/2\) leaves a pole inside the disk in the exterior logarithmic derivative, excluding finite Euler support.
If \(m(A-B)/b'\) stayed bounded, at the \(t\)-th occupied index \(N\) the radial and reflection estimates would bound one interpolation cost through \(2N\) by
\[
 O\left(\frac{m(A-B)+(1+M_0)(1+t)^2+M_0}{b'}\right).
\]
One common bound works eventually for each fixed \(t\).
Choose \(t\) above the resulting mass bound of v110 (2), then \(b'\) large enough for the trimmed interval to include \(N\).
Integrality gives mass at least \(t\), a contradiction.
Since \(j/b'=2\), this verifies the scale \(m(A-B)/j\to\infty\) using the reviewed estimates at their original scopes.

The grid mean of the log maximum differs from \(h\) by the normalized log norm of the common ideal, at most \(m(B)+(d/n)\log2\).
The two grid bounds apply by integral nonvanishing, with \(d/n<1/2\).
Thus the circle mean \(H(A,B)\) differs from \(h\) by \(O(1+M_0)\), and \(m(A-B)\le H(A,B)+\log2\).
Equivalently v183 (1) changes the normalized quotient in (8) by at most \(\log2/(4j)\) at \(T=4\).
This gives \(h/j\to\infty\) for every admissible grid choice.

With the same draws and \(C=1\), eventually \(p>n^2h\) implies \(p>n^2j\), so the distinct logarithmic weight \(Z_m^*\) of all qualifying points dominates \(Z_m\).
For \(m=\lceil\sqrt n\rceil\) and fixed \(A_0,R>0\), eventually \(A_0nj<Rnh\).
The upper limit of the probability in the test is at most \(RC_1/4\).
Only then send \(R\) to zero.
This establishes (5) without a rate, a simplicity check or a recovery assertion at this sample size.
An expectation bound \(A_0nj\) gives probability at least \(1/2\) at twice that threshold.

For fixed \(M_0\), the exact negation of the proposed positive-probability subsequence property requires an actual shrinking sequence on which, for every \(A_0>0\),
\[
 \sup_{n>2d,\ n\ {\rm dyadic}}
 \mathbb P\bigl(Z_{\lceil\sqrt n\rceil}^*\le A_0nj\bigr)\longrightarrow0 .
\]
A positive upper limit would allow a fixed smaller positive probability and one grid per term on an infinite subsequence, even without attaining the supremum.
The converse is immediate.
Equation (5) gives this behavior if such a sequence exists, since the grid can be chosen afresh at each term.
Failure of one estimate or one choice of shifts does not exhibit such a sequence.
Neither alternative of G0001 is established.

### Source completeness and review limits

I found the necessary source identifications and applicability sufficient.
I checked the rendered PM26b Lemma 3.2 on p. 13 for attribution of the square argument only, and MV73 pp. 120–121 for the progression convention and Theorem 2 (1.10), including the factor two and strict length condition.
I used the remaining external results at their recorded statement and applicability scopes, without a new audit of the source proofs.
For Ope26u I reused the published comparison evidence as inspected in the source unit and R1812.
The separate issue concerning minimal four-term exceptions does not affect the theorem used here.
I performed no Lean build, replay, independent verification of the external environment or audit of the transitive external proof.

The v185 and v186 texts through lines 294 and 506 respectively reproduce the digests in R1810 and R1814 with LF endings and a final newline.
The corresponding texts of v24, v26, v110 and v111 match the digests in R1543, R1545, R1693 for the selected v110 and R1763 for v111.
I reused the deeper interpolation proofs at their checked scopes.
The earlier-mass qualification in R1693 affects no omitted term here.
I checked the current v183 and v184 passages directly and used R0515 only as self-review alongside the norm calculation.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0917 v187](../../claims/Yin_C_G0917_v187.md) | Entire identified working text, lines 1–207, before any assessment. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v187.md#statement) | Powered pair, grid, shifts, simplicity, (1)–(3), both sampling regimes and labelled recovery. |
| [Finding](#finding) | [Mathematical inputs](../../claims/Yin_C_G0917_v187.md#source) | Both external specializations, quantifiers, normalization, exceptional equation and method attribution. |
| [Finding](#finding) | [Common shifts](../../claims/Yin_C_G0917_v187.md#moment) | Whole proof of (1), ordered pairs, both excluded exponents, short congruence, nonvanishing and absolute constant. |
| [Finding](#finding) | [Large primes](../../claims/Yin_C_G0917_v187.md#large) | Simple weight, (4), progression estimate and both weighted inequalities for every fixed positive cutoff constant. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0917_v187.md#sample) | Repeated draws, support, variance, second moment, two probability conclusions and strict recovery criterion. |
| [Finding](#finding) | [Upper test](../../claims/Yin_C_G0917_v187.md#test) | Full reduction, maximal dyadic choice, (5), distinct prime weights, subsequence and expectation implications and limits. |
| [Finding](#finding) | [Ope26u-U001](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Equal-field input for lengths three and four at the identified working digest. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Relative degree one, arbitrary absolute degree, both polynomial conditions, uniform constant and zero charge. |
| [Finding](#finding) | [Normalization](../literature/Ope26u/Yin_U001.md#normalization) | Projective heights and unequal finite orders with one degree divisor, including fractions. |
| [Finding](#finding) | [Acceptance](../literature/Ope26u/Yin_U001.md#evidence) | Existing primary inspection, outside verification, separate minimality issue and limits of reliance. |
| [Finding](#finding) | [Comparisons](../literature/Ope26u/Yin_U001.md#comparisons) | Distinction from fixed-degree and restricted-parameter comparisons only. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383, fixed revision and distinction between specification and solution. |
| [Finding](#finding) | [Theorem declaration](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 11–24, variable order, first coordinates, nonvanishing and inequality only. |
| [Finding](#finding) | [Relative inequality](../../literature/pdf/Ope26u/HigherAbc-HeightInequality.lean) | Lines 11–30, ratio field, homogeneous polynomial, triple exception rule and all quantifiers. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, cost and relative charge. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, logarithm and absolute degree. |
| [Finding](#finding) | [Tuple and radical](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | Lines 12–22, single division and valuation equality test. |
| [Finding](#finding) | [The26c edition](../literature/The26c/readme.md#edition) | Pinned height definitions at revision d13f23b723b8a846827a245b89c10fc7d3f11612. |
| [Finding](#finding) | [Tuple height](../../literature/pdf/The26c/Basic.lean) | Lines 231–240 and 271–274, product for a nonzero tuple and logarithm. |
| [Finding](#finding) | [Field normalization](../../literature/pdf/The26c/NumberField.lean) | Lines 50–64, 126–133 and 197–201, infinite multiplicities and finite product for integral tuples. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Earlier inspection of Ope26u and external evidence for a unit triple, with the original verification limits. |
| [Finding](#finding) | [PM26b edition](../literature/PM26b/readme.md#edition) | Hexagon 2612.01833v1 and page mapping. |
| [Finding](#finding) | [PM26b Lemma 3.2](../../literature/pdf/PM26b.pdf#page=13) | Title on p. 1 and short relation on p. 13, with the Frobenius restriction distinguished from the local use. |
| [Finding](#finding) | [MV73 edition](../literature/MV73/readme.md#edition) | Published facsimile, pagination and prior statement scope. |
| [Finding](#finding) | [MV73 counting convention](../../literature/pdf/MV73.pdf#page=2) | Printed pp. 119–120, work identification and inclusive upper endpoint. |
| [Finding](#finding) | [MV73 Theorem 2](../../literature/pdf/MV73.pdf#page=3) | Printed p. 121, (1.10), real interval, reduced class, factor two and length exceeding modulus. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Identifiers and editions for the external inputs and method attribution. |
| [Finding](#finding) | [v186 hypotheses](../../claims/Yin_C_G0917_v186.md#hypothesis) | Both numerical assumptions, allowed dependencies of the equation and constants, field and height conventions. |
| [Finding](#finding) | [v186 statement](../../claims/Yin_C_G0917_v186.md#statement) | Full grid definitions, raw reductions, uniformity in the relative exponent and first assertion of (2). |
| [Finding](#finding) | [v186 proof](../../claims/Yin_C_G0917_v186.md#proof) | Argument through the ordered second moment, excluding the later squaring comparison. |
| [Finding](#finding) | [v186 inputs](../../claims/Yin_C_G0917_v186.md#inputs) | Monomial independence and unconditional corrected height floor (3). |
| [Finding](#finding) | [v186 grid mass](../../claims/Yin_C_G0917_v186.md#grid-mass) | Both bounds for (4) and order of limits for fixed measure cap. |
| [Finding](#finding) | [v186 curves](../../claims/Yin_C_G0917_v186.md#curves) | Every fixed nonzero algebraic Laurent polynomial, uniform in the grid inputs without a measure cap. |
| [Finding](#finding) | [v186 coordinates](../../claims/Yin_C_G0917_v186.md#coordinates) | Monomials, collinear factors, edge basis, missing root and coefficient heights in (6)–(8). |
| [Finding](#finding) | [v186 interpolation](../../claims/Yin_C_G0917_v186.md#interpolation) | Fiber dimension, strict saving, localization, actual nonvanishing and bidegree estimates (9)–(12). |
| [Finding](#finding) | [v186 triple](../../claims/Yin_C_G0917_v186.md#triple) | Compositum discriminant, omitted places, divisibility, (13)–(14) and uniform exclusion. |
| [Finding](#finding) | [v186 intersection](../../claims/Yin_C_G0917_v186.md#intersection) | Nonzero zero-sum coordinates, dominant parametrization and evaluation of the fixed exceptional polynomial. |
| [Finding](#finding) | [v186 local estimates](../../claims/Yin_C_G0917_v186.md#local) | Height and radical losses at units and poles, archimedean lower bound and uniform (15)–(17). |
| [Finding](#finding) | [v186 reductions](../../claims/Yin_C_G0917_v186.md#labels) | Split ideals, common positive valuations and uniform maximum at repetition parameter one. |
| [Finding](#finding) | [v186 inverse points](../../claims/Yin_C_G0917_v186.md#signs) | Opposite shifts, ordered pairs and the estimate with \(r_p(r_p-2)\). |
| [Finding](#finding) | [v186 scope](../../claims/Yin_C_G0917_v186.md#scope) | Bounded-degree finiteness, powered pair and limits of the recurrence estimates. |
| [Finding](#finding) | [v186 decision](../../claims/Yin_C_G0917_v186.md#decision-repetitions-at-a-moving-grid) | Selection of the conditional implication and its evidence. |
| [Finding](#finding) | [R1814](Yin_R_G1814_v1.md#finding) | Independent conditional proof through (2), including all fixed curves, without external theorem verification. |
| [Finding](#finding) | [v185 hypothesis](../../claims/Yin_C_G0917_v185.md#hypothesis) | Triple inequality for all nonzero coordinates with no exceptional polynomial restriction. |
| [Finding](#finding) | [v185 statement](../../claims/Yin_C_G0917_v185.md#statement) | Labels, simplicity, odd norm and both inequalities (1)–(2) at \(T=4\). |
| [Finding](#finding) | [v185 proof](../../claims/Yin_C_G0917_v185.md#proof) | Real quotient, dyadic basis, degree, discriminant and split roots. |
| [Finding](#finding) | [v185 valuations](../../claims/Yin_C_G0917_v185.md#valuations) | Factorization, order, cancellation, ideals and simple-weight bound. |
| [Finding](#finding) | [v185 mass](../../claims/Yin_C_G0917_v185.md#mass) | Unconditional norm calculation, including dyadic subtraction and denominator. |
| [Finding](#finding) | [v185 radical](../../claims/Yin_C_G0917_v185.md#radical) | Triple height, exact good support and cost of excluded primes for (1). |
| [Finding](#finding) | [v185 residual](../../claims/Yin_C_G0917_v185.md#residual) | Shrinking-family height comparison and distinction from the full-grid upper test. |
| [Finding](#finding) | [v185 recovery](../../claims/Yin_C_G0917_v185.md#recovery) | Arbitrary labelled subsets, strict (7), local integrality, real ratios, height cap and polynomial identification. |
| [Finding](#finding) | [v185 decision](../../claims/Yin_C_G0917_v185.md#decision-distinct-grid-reductions) | Numerical implication, unconditional portions of the proof and selected review scope. |
| [Finding](#finding) | [R1810](Yin_R_G1810_v1.md#finding) | Conditional grid estimate, simple weight, recovery, reduction and fixed-prime normalization. |
| [Finding](#finding) | [v184 tower](../../claims/Yin_C_G0917_v184.md#statement) | Family (II) with a single prescribed level, exponent \(j/2\) and grid size \(n\). |
| [Finding](#finding) | [v184 norms](../../claims/Yin_C_G0917_v184.md#norms) | Full powered lists, reciprocal phases, both involution exclusions and (6). |
| [Finding](#finding) | [v184 independence](../../claims/Yin_C_G0917_v184.md#independence) | Positive equal heights and same-level independence modulo signs. |
| [Finding](#finding) | [v184 mass](../../claims/Yin_C_G0917_v184.md#mass) | Full product, denominator and archimedean error only. |
| [Finding](#finding) | [v184 recovery](../../claims/Yin_C_G0917_v184.md#recovery) | Pair identification from a signed ratio and ambiguity after even powering. |
| [Finding](#finding) | [v184 decision](../../claims/Yin_C_G0917_v184.md#decision-tower-intersections) | Selection of those passages after the proof heading change. |
| [Finding](#finding) | [R1803](Yin_R_G1803_v1.md#finding) | Conjugates, full product and polynomial recovery only, without using fixed-tower limits. |
| [Finding](#finding) | [v183 statement](../../claims/Yin_C_G0917_v183.md#statement) | Real fractions, odd numerator ideal, splitting and single-shift estimate (1). |
| [Finding](#finding) | [v183 finite places](../../claims/Yin_C_G0917_v183.md#valuations) | Local denominator, dyadic exponent, order and minimal Frobenius exponent. |
| [Finding](#finding) | [v183 height](../../claims/Yin_C_G0917_v183.md#height) | Single-shift normalization and error in both directions. |
| [Finding](#finding) | [v183 coefficient space](../../claims/Yin_C_G0917_v183.md#recovery) | Injectivity of evaluation in degree below \(n\) only. |
| [Finding](#finding) | [v183 pair](../../claims/Yin_C_G0917_v183.md#pair) | Denominator correction, grid estimate (7), maximal dyadic index and simultaneous divergence (8). |
| [Finding](#finding) | [v183 decision](../../claims/Yin_C_G0917_v183.md#decision-reconstruction-at-split-primes) | Adopted arguments and convention clarifications. |
| [Finding](#finding) | [R1801](Yin_R_G1801_v1.md#finding) | Splitting, norm comparison, grid and fixed-prime arguments for the pair test. |
| [Finding](#finding) | [v42 field](../../claims/Yin_C_G0917_v42.md#field) | Dyadic integral basis, discriminant, valuation at two, cyclic real group and involution. |
| [Finding](#finding) | [v42 decision](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Field calculation and attribution only. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Dyadic field proof and Mil20b attribution for the classical field assertions. |
| [Finding](#finding) | [C0147 v202 grid](../../claims/Yin_C_G0147_v202.md#grid) | Nonzero integer grid norms, pencil average and both bounds in (1). |
| [Finding](#finding) | [C0147 v202 interpolation](../../claims/Yin_C_G0147_v202.md#interpolation) | Integrated near and far error, sign and convexity for the reverse comparison. |
| [Finding](#finding) | [C0147 v202 decision](../../claims/Yin_C_G0147_v202.md#decision-single-grid) | Selection of the two-sided grid estimate. |
| [Finding](#finding) | [R1478](Yin_R_G1478_v1.md#finding) | Independent coverage of (1)–(2) with the integer nonvanishing hypothesis. |
| [Finding](#finding) | [C0911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Extraction of a positive-measure unit, norm descent, reciprocity threshold and preservation of the orbit. |
| [Finding](#finding) | [C0911 decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Selected reduction only. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Prior independent reduction from unrestricted polynomials. |
| [Finding](#finding) | [C0231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Norm identity, unit preservation and finite descent in (17)–(19). |
| [Finding](#finding) | [C0231 decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selected existence descent and original review relationship only. |
| [Finding](#finding) | [R0515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the norm step, also checked directly here. |
| [Finding](#finding) | [v111 statement](../../claims/Yin_C_G0917_v111.md#statement) | Condition (1) and first limit in (2) for the uncorrected pair at prime two. |
| [Finding](#finding) | [v111 data](../../claims/Yin_C_G0917_v111.md#data) | First part of (5) with empty selected subset and half-exponent normalization. |
| [Finding](#finding) | [v111 identity](../../claims/Yin_C_G0917_v111.md#identity) | Integral Euler list, exterior powers, signs, depth and pole. |
| [Finding](#finding) | [v111 omitted terms](../../claims/Yin_C_G0917_v111.md#missing) | Zero omitted term for the empty subset. |
| [Finding](#finding) | [v111 radial bound](../../claims/Yin_C_G0917_v111.md#radial) | True occupied count, uniform cost at fixed rank, trimmed interval and contradiction. |
| [Finding](#finding) | [v111 fixed prime](../../claims/Yin_C_G0917_v111.md#prime) | Return to normalization by \(j\) when \(j/b'=2\). |
| [Finding](#finding) | [v111 decision](../../claims/Yin_C_G0917_v111.md#decision-full-prime-normalization) | Adopted difference estimate and qualification on earlier mass. |
| [Finding](#finding) | [R1693](Yin_R_G1693_v1.md#finding) | Fixed-prime argument and selected v110 proof digest, retaining the rank qualification. |
| [Finding](#finding) | [R1763](Yin_R_G1763_v1.md#finding) | Current v111 proof digest and coverage of the fixed-prime specialization with trivial corrections. |
| [Finding](#finding) | [v110 statement](../../claims/Yin_C_G0917_v110.md#statement) | One real even measure, signed list, absolute depth and uniform constants in (2). |
| [Finding](#finding) | [v110 powers](../../claims/Yin_C_G0917_v110.md#powers) | Squaring correspondence, fixed prime budget and endpoint in (2). |
| [Finding](#finding) | [v110 common measure](../../claims/Yin_C_G0917_v110.md#single) | Reused single-measure estimate and order of choices at the occupied ranks. |
| [Finding](#finding) | [v110 decision](../../claims/Yin_C_G0917_v110.md#decision-variable-prime-steps) | Selected single-measure argument only. |
| [Finding](#finding) | [R1692](Yin_R_G1692_v1.md#finding) | Independent proof coverage for (2) without an additional list. |
| [Finding](#finding) | [v24 statement](../../claims/Yin_C_G0917_v24.md#statement) | Integer radial estimate (1) at the actual occupied index. |
| [Finding](#finding) | [v24 decision](../../claims/Yin_C_G0917_v24.md#decision-radial-gaps) | Selected integer estimate only. |
| [Finding](#finding) | [R1543](Yin_R_G1543_v1.md#finding) | Reused uniform integer radial estimate. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Signed reflection and single-measure cost through \(2N\) in (2)–(3). |
| [Finding](#finding) | [v26 decision](../../claims/Yin_C_G0917_v26.md#decision-concentrated-powers) | Reflection estimate only, without a concentration hypothesis. |
| [Finding](#finding) | [R1545](Yin_R_G1545_v1.md#finding) | Reused reflection, scaling and interpolation estimates. |
| [Finding](#finding) | [v22 Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion in a constant-one series. |
| [Finding](#finding) | [v22 decision](../../claims/Yin_C_G0917_v22.md#decision-compatible-changes) | Selection of the formal expansion only. |
| [Finding](#finding) | [R1522](Yin_R_G1522_v1.md#finding) | Earlier coverage of successive factor removal. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | Absolute height on extensions, integer orders, numerator and denominator weights. |
| [Finding](#finding) | [Sch73](../literature/Sch73/Yin_U001.md#theorem-2) | Theorem 2, first case and corrected exponents from Sch75. |
| [Finding](#finding) | [Sch73 linear case](../literature/Sch73/Yin_U001.md#linear-height) | Fractional content and the lower bound for real nonzero elements different from both signs of one. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, absolute height, integrable logarithms and bounded-degree finiteness. |
| [Finding](#finding) | [Smy08 nonreciprocal input](../literature/Smy08/Yin_U002.md#smy08-u002) | Scope of C0911's cited nonreciprocal bound. |
| [Finding](#finding) | [Smy08 threshold](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Survey §5.1 (15), reversal convention and strict threshold. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Original theorem on p. 169 for the nonzero nontorsion endpoint. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic Eisenstein criterion for the translated dyadic polynomial. |
| [Finding](#finding) | [Sut21c](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Lecture 6, Theorem 6.14, factor ideals and residue degrees with the integral power basis. |
| [Finding](#finding) | [C0910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Reversal convention and domain of the comparison. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and rank limitation for rational linear observations only. |
| [Finding](#finding) | [C0910 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Adopted rank comparison only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Scope of the independent check of the rank limitation. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected research objective for context only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted alternatives, without a completion review. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and the scope of the sufficient test. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Adopted common objective only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Full arithmetic observations under the 15 December 2026 allocation. |
| [Finding](#finding) | [S8](../../strategies/Yin_S_G0008.md#signed-frobenius) | Context of the actual powered pair and distinction from the previous upper estimates. |
