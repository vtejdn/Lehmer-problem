---
author: Yin
---

# Squarefree factors of exact and modular lifts on a dyadic grid

<a id="finding"></a>
## Independent finding on C0917 v218

At 2026-12-15T17:08 UTC I found the [whole statement](../../claims/Yin_C_G0917_v218.md#statement), the formulas (1)–(16) and the concluding limits supported at their stated scopes.
The exact identity estimate (3) is independent of higher \(abc\).
The unrestricted modular estimates use the accepted relative Theorem B of Ope26u at the scope specified below.
I found no blocking mathematical defect or unresolved source requirement.

Sheng Yin is the human record author.
I worked in a separate Codex context outside development and repair, with no collaborator dialogue, proposer discussion, defense or earlier verdict on this candidate.
Before reading the candidate I verified the working file's SHA-256 as `6D0EF8FD6EA142B4F8790B89326381EF06A982FE96A747F5D70ACED5968B572E`.
This finding covers the 23,192 bytes through line 409 before any assessment append.
I read the assignment, current local rules, selected contracts and allocation, then the candidate, mathematical inputs and source evidence.
The candidate itself identifies earlier reviews and states their intended limits.
I formed my first findings from the arguments before opening earlier project findings and the corresponding dependency decisions.
I then compared the actual findings, bindings and selected passages, including the scope of the outside checks for Ope26u.
There was no `mathematics/erratum.md` in this checkout.

### The observation, norms and heights

For the power of two \(n>2d\), the translate of \(X^n+1\) by one is Eisenstein at two.
The derivative gives absolute power-basis discriminant \(n^n\), and the distinct valuation fractions \(i/n\) of \((\zeta-1)^i\) for \(0\le i<n\) exclude a dyadic index.
Thus the grid gives all \(n\) embeddings and the power basis is integral.
Since \(d<n\), reading the coordinates of the original \(P(\zeta)\) is injective on all rational polynomials of degree at most \(d\).
Its rank on the reciprocal perturbations is \(d/2\).
The observation retains the original polynomial separately from the even powers.

Inversion permutes the roots and their product is one, so each \(F_e\) is the monic polynomial of all the powered conjugates.
The full degree assumption makes it irreducible, with measure \(e\mu\) and no torsion root.
Hence \(A,B\) are coprime, have nonzero grid values and share the same reciprocal phase.
Their quotient is totally real and nonzero, making \(1+x^M\) nonzero.
A rational \(x^M\) would give equal squares under all embeddings, hence \(x^2=t\in\mathbb Q\).
Coprimality excludes the identity \(A^2=tB^2\), and \(2d<n\) excludes a zero at \(\zeta\) of the nonzero difference.
Thus \(U/V\) cannot be constant, and all three integral values and their factors are nonzero throughout the grid.

For \(G=a\prod_i(X-\rho_i)\) the absolute grid product is \(|a|^n\prod_i|1+\rho_i^n|\).
This proves (1), with the leading coefficient included and no degree cutoff.
Integral nonvanishing gives \(q_n(G)\ge0\), and the root formula gives \(m(G)\ge0\) for every nonzero integral polynomial.
Both quantities are additive where defined.
The upper comparison for two polynomials follows by averaging the single bound on \(E+yF\) over unit \(y\).
At most one phase gives the zero polynomial, and subtracting the logarithm from a common upper bound permits either order of integration even at boundary zeros.
The circle mean in \(y\) gives the log maximum, so the cost is the maximum degree times \((\log 2)/n\) just once.

For integral grid values the finite part of the projective height is minus the log norm of the generated ideal divided by \(n\), by the minimum valuation at each prime.
The common centering unit has no effect.
For fixed \(P,j\), coprimality gives a positive minimum for the maximum modulus and hence a Lipschitz logarithm, so the arc average differs from the grid mean by \(O_{P,j}(1/n)\).
Clearing a rational polynomial Bézout identity gives a fixed positive integer \(a\) killing the quotient by \((A,B)\).
Monicity of \(A\) bounds its additive generating set by \(d\), and evaluation maps this quotient onto \(\mathcal O_L/\mathfrak g\).
Thus the finite loss is at most \(d\log(a)/n\), proving (7).
For varying inputs it is at most \(q_n(B)\).
The reverse grid comparison integrates the positive interpolation error of a linear factor, of order \(1/n\) by the near logarithmic bound and the far second derivative bound.
Summing and using the nonnegative signed grid means gives \(H-H_n\le 3j\mu/2+O(d/n)\).
Together these bounds give \(|H-h(x)|\ll 1+3j\mu/2\) without assuming a uniform bound for the Bézout integer.

### Exact lifts

Dividing by the common integral gcd preserves (2) and the zero sum, does not increase the degree and leaves a squarefree product dividing the original one.
Both subtracted costs in (8) increase with the degree.
For the reduced triple, each term \(e_f(R/f)f'\) is integral even for nonmonic \(f\), and integer contents drop out.
The three cyclic derivative numerators equal \(U'V-UV'\), nonzero because \(U/V\) is nonconstant in characteristic zero.
Thus \(T_i\) have a common multiplier \(J\) on the three coordinates, with the cyclic signs of vF08.
The reduced polynomial denominator of \(J\) divides all three coordinates over \(\mathbb Q[X]\).
A remaining minimal integer denominator divisible by \(p\) would give a nonzero reduced numerator times a nonzero coordinate in \(\mathbb F_p[X]\) equal to zero.
Collective primitivity suffices to find that coordinate.
This proves integrality and \(m(J)\ge0\).

Each of the first two logarithmic derivative differences costs at most the sum \(S\) of the inverse distances over all roots with multiplicity.
Rotation gives \(\big|e^{it}-|\rho|\big|\ge|\sin t|\), so each inverse square root has integral at most the finite \(K_0\).
With \(s\le3D\), subadditivity gives \(\int\sqrt{1+S}\,d\nu\le1+3DK_0\).
The normalized logarithm inequality then costs \(2\log(1+3DK_0)\), including roots on the circle.
Logarithms of nonzero polynomials are integrable, and the negative part for a maximum is bounded by that for either coordinate.
Integration therefore gives \(m(J)+H(U,V)\le m(R)+2\log(1+3DK_0)\).
Since \(Mh(x)=h([U(\zeta):V(\zeta)])\le H_n(U,V)\), the two-polynomial bound proves (8) without a grid nonvanishing condition on \(J\).

The pair \(A^M,B^M\) is monic and coprime and \(A^M+B^M\) has constant term two and degree \(Md\).
The squarefree product in (9) divides \(AB(A^M+B^M)\), giving (10) by integration with the single additive \(\log 2\).
With \(M=4n\), (7) costs \(O_{P,j}(1)\) after multiplication by \(M\).
The remaining losses in (8) are \(O_C(\log n)\) at \(D\le Cn\).
This proves (3) even at \(C=4d\), with both restrictions, either alone or neither.
The strictly modular example changes the sum to \((1+X^n)(A^M+B^M)\) while keeping the grid values.
Only \(X\) is added to the radical, at zero cost in either measure, and \(D=(4d+1)n\).

### Why the two prime estimates apply

The proof texts of v185 through line 294 and v186 through line 506 reproduce the SHA-256 digests in R1810 and R1814 with LF endings and a final newline.
Those findings check implications under numerical hypotheses.
I checked the following application separately against the source.

In the retained solution for Ope26u, family 383, revision `0a7d702ba75db81ba09de7600adeefcd637588c1`, take \(r=2,3\) and relative bound one.
Each application takes its own field as both base and extension, including \(Lk\) in the curve proof.
Thus the field generated by ratios has relative degree one and every relative ramification summand is zero.
The constant is uniform in the field and the tuple for fixed parameters.
The homogeneous exceptional polynomial precedes \(u\) and is one for triples.
The pinned height definitions count both complex embeddings, with reciprocal ideal norm for the finite product on integral tuples.
Clearing a common denominator cancels by the product formula.
The tuple height and the radical of unequal orders each have exactly one division by the absolute degree.
The field cost at \(u=1/2\) is \(\sqrt{[E:\mathbb Q]}(1+\delta_E)\).

At \(T=4\), if \(1+x^M\) has positive valuation at a prime ideal above an odd \(p\), the reduction of \(x\) has order \(2M=8n\).
For the least \(f>0\) with \(p^f\equiv\pm1\bmod 2n\), Frobenius to that power fixes the real quotient on reduction, so \(8n\mid p^f-1\).
If \(f>1\) it is even, and one of \(p^{f/2}\pm1\) has valuation one at two, forcing the other to be divisible by \(4n\), contrary to minimality.
Hence \(p\equiv1\bmod 8n\).
The distinct linear factors in the integral basis give the \(n\) different ideals of norm \(p\).
Away from \(2A(\zeta)B(\zeta)\) the triple radical consequently contributes precisely \(\mathcal W/n\).
The remaining contribution is at most \(3j\mu/2+(2d+1)\log(2)/n\), including cancellations.
The height is at least \(Mh(x)\).
The denominator ideal of \(1+x^M\) is the \(M\)-th power of that of \(x\), and the archimedean error is at most \(\log 2\) per embedding before dropping the dyadic numerator.

For an odd relative exponent \(q\ne\pm1\bmod 2n\), put \(y=x(\zeta^q)\) in the notation of v186.
Equal positive heights force equal absolute exponents in any nontrivial dependence modulo signs.
The automorphism would then preserve \(\{\pm x,\pm x^{-1}\}\), as would the unique involution in the cyclic two-group that it generates.
This would give either a signed equality or a signed inverse under \(\zeta\mapsto-\zeta\).
The first would force \(B\) even after clearing denominators at degree \(2d<n\), impossible by separation on squaring.
The second would make the next norm ratio a sign, excluded by \(d<n/2\) and the distinct powered measures.
The corrected Schinzel bound therefore applies to every nontrivial monomial in \(x,y\).
In the linear specialization the numerator and denominator norms occur together with exponent \((1-1/\sqrt5)/2>0\).
This gives \(c_0=\tfrac12\log((1+\sqrt5)/2)\) even for nonintegral values.
The v185 error after division by \(M\) is \(O_{M_0,\varepsilon}((1+\log n)/\sqrt n)\).
Division by \(h(x)\ge c_0\) preserves uniform decay, and the lower limit is at least \(1/(1+\varepsilon)\) for each fixed \(\varepsilon>0\).
Taking \(\varepsilon\) down to zero after that limit gives \(\mathcal W\sim nMh(x)\) and eventual positivity.

For the ordered pairs v186 uses \(X=x^M,\ Y=-y^{2M}\), with its integer parameter one.
The substitution in the first three coordinates has projective inverse \((a_1/a_2,a_3/a_4)\) on the stated open set, so the exceptional polynomial has nonzero pullback.
I checked the uniform exclusion of this fixed pullback.
Every nonconstant Laurent monomial in \(X,Y\) with coefficient one has height at least \(Mc_0\), excluding the fixed roots for collinear factors.
For a two-dimensional factor the edge specialization loses a power of the invertible fiber variable.
The filtration therefore costs at most \(l(s-1)\) dimensions even at a multiple root or \(s=1\).
The surplus \(N+s-(s-1)k_1>0\) produces an auxiliary polynomial of fiber degree below \(s\).
Irreducibility after localization and the cleared Bézout identity exclude its vanishing at the moving point by the same height floor.
The divisibility outside the specified nonunit and denominator places then gives coefficient \(\rho=(N+(s-1)m_f)/(N+k_1)<1\) on the monomial height.
The integral basis products spanning \(Lk\) have bounded conjugates, giving \(\delta_{Lk}=O_k(1+\log n)\) by the determinant and index bound.
Choosing \((1+\varepsilon')\rho<1\) in the triple estimate would force \(3Mh(x)\ll_f h(x)+\sqrt n(1+\log n)\), uniformly impossible.

In the four-term estimate, the finite minimum loses the common positive valuation once in height, and positivity of \(X\) at infinity gives the required archimedean lower bound.
At unit places the radical indicator is at most \(s+t-2\min(s,t)\) for the two nonnegative integer orders.
Nonunit places cost at most \(2h(x)+2h(y)\).
Thus the common normalized weight \(G\) in v186 has coefficient \(1+2\varepsilon\) in its upper estimate (16).
Dividing by \(3Mh(x)\) and then decreasing \(\varepsilon\) gives \(G=o(Mh(x))\) uniformly in \(q\).
Each simultaneous reduction costs at least \(\log p\) in \(nG\).
The inverse point is distinct and has the same quotient.
Deleting the two exponents \(\pm1\) leaves \(r_p-2\) qualifying second choices per first point, counted in order.
Summing the uniform bound over \(n-2\) exponents and restoring \(2\mathcal W\) gives \(\eta_n=o(1)+2/n=o(1)\).
This verifies (12) without assuming a rate for the exceptional polynomial or applying a four-term bound to the lifts.

### Integer contents and uniformity over lifts

Every prime with \(r_p>0\) divides the nonzero norm of \(A(\zeta)^M+B(\zeta)^M\).
The \(b_p\) excluded points cost at most \(nq_n(AB)\le n(3j\mu/2)+2d\log 2\) by distinctness of the ideals.
Dividing out the common integer content preserves all three radicals.
Let \(\mathcal S\) consist of the primes in the congruence class \(1\bmod 8n\) that divide the resulting content of \(W\).
The projective scalar is \(V(\zeta)\), which can have positive order.

For \(p\notin\mathcal S\) and a counted point the order of \(W(\zeta)\) is strictly greater than that of \(V(\zeta)\), hence positive.
Since the content is a unit there, at least one primitive factor contributes to \(R_W\).
For \(p\in\mathcal S\), at the \(n-r_p-b_p\) other good points both \(x^M\) and \(1+x^M\) are units.
All three orders are then equal and positive.
At least one of the first two contents is a unit at \(p\), forcing a zero of a primitive factor of \(UV\).
These counts prove (13) with one charge per ideal even if a single factor vanishes at many points.

For fixed \(K>0\), under the premise of (5), Cauchy–Schwarz with weights \(\log p\) gives
\[
  \left(\frac{\mathcal W_{\mathcal S}}{\mathcal W}\right)^2
  \le \eta_n\left(1+\frac{nq_n(AB)}{\mathcal W}
                    +\frac{nq_n(R_{UV})}{\mathcal W}\right)
  \le \eta_n(1+K+o(1)).
\]
Here \(q_n(AB)=O_{M_0}(1)\) while \(Mh(x)\ge4nc_0\).
Thus the first inequality of (13) gives (5) uniformly in every lift parameter.
If \(q_n(R_{UV})>Mh(x)\), divisibility already gives (4).
Otherwise (5) with \(K=1\) and \(R_W\mid R\) gives it, including equality at the cutoff.
No addition of overlapping radicals is needed.

For fixed \(P,j\), \(H\ge j\mu>0\) and (7) changes \(Mh(x)\) by a bounded amount from \(4nH\).
Inequality (1) gives (15) in the entire varying range and costs at most \(3C\log 2\) at \(D\le Cn\).
The explicit examples have radical degree at most \((4n+2)d+1\), hence also give the required upper norm bound at fixed \(d\).
These uniform lower bounds and individual upper witnesses establish both infima in (6) without requiring attainment.
The strictly modular measure assertion uses \(C\ge4d+1\), with no endpoint claim at \(4d\).

### The shrinking sequence and the precise obstruction

Below \(\log 2\), factorization after removing zero roots leaves a positive-measure unit factor whenever the original measure is positive.
Nontrivial content, a nonunit leading coefficient or a nonunit nonzero constant coefficient would already cost at least \(\log 2\).
In a degree drop, the norm to the power subfield remains a unit.
Equal moduli on each embedding fiber give \(m(\alpha)=f\,m(\gamma)\) for the norm \(\gamma\) and the residual field index \(f\) of C0231.
This preserves positivity and lowers degree until all powers preserve it.
Smyth's strict threshold gives positive reversal at the endpoint, and inversion pairs the roots without fixed points.
Bounded degree and bounded measure would bound all integral coefficients, so \(d\to\infty\).

For fixed \(0<M_0<(\log 2)/8\), maximality of the admissible dyadic \(j\) gives \(M_0/3<j\mu\le2M_0/3\), hence \(j\to\infty\).
In v111 take prime two, the empty selected subset, \(b=j/2\) and no correction.
The integral list is \(2f^{(j)}-D_2 f^{(j)}\), with no omitted harmonic term.
The negative exterior labels square to positive ones, the unsigned depth is \(3j\mu/2\le M_0<(\log 2)/8\), and signed depth \(j\mu/2>0\) leaves a pole and hence infinitely many occupied indices.
At a fixed occupied rank \(T\) with index \(N\), a bounded \(m(A-B)/b\) would give a single interpolant through \(2N\) costing
\[
 O\left(\frac{m(A-B)+(1+M_0)(1+T)^2+M_0}{b}\right)
\]
by v24 and v26.
One bound works eventually for each fixed rank.
Taking \(T\) above the corresponding v110 mass bound and then \(b\) large puts \(N\) inside the trimmed interval, contradicting integral mass at least \(T\).
The qualification in R1693 about earlier mass concerns an omitted term identically zero here.
The current v111 proof through line 283 matches the digest in R1763.
I used the existing reviews for the deeper radial and interpolation results at the scopes below.

Since \(j/b=2\), this gives \(m(A-B)/j\to\infty\).
The difference is nonzero and \(m(A-B)\le H+\log 2\).
The bounded comparison for varying inputs thus gives \(H/j\to\infty\) and \(h(x)/H\to1\) for every admissible grid choice.
By (4), \(q_n(R)/(nj)\to\infty\) regardless of degree.
Rearranging (15) on any subsequence with \(m(R)=O(nj)\) gives
\[
 \frac{\deg R}{n^2 h(x)}\log 2
 \ge 4(1-o(1))-\frac{m(R)}{nh(x)}=4-o(1).
\]
This proves (16).
At \(D=O(nd)\), the left side tends to zero since \(\deg R\le3D,\ d<n/2\) and \(h(x)\to\infty\).
Any failure of divergence of \(m(R)/(nj)\) would give such a bounded subsequence.
Dividing (15) by \(4nH\) costs \(O_C(d/(nH))=o(1)\) at \(D\le Cnd\), and (10) has bounded additive excess.
The exact witness satisfies the degree constraint for \(C\ge4\), and the strict witness satisfies it eventually for every \(C>4\) because \(4+1/d\to4\).

This excludes a cost \(O(nj)\) for distinct factors of these lifts of degree \(O(nd)\) along a hypothetical shrinking sequence.
It supplies only a necessary condition at larger degrees, gives no upper estimate on the actual pair height and establishes neither alternative of the unrestricted contract.
There is no Claim or Task decision here.

### Source completeness and limits

I checked vF08, arXiv:0805.1729v1, title page and §2, p. 3, including the proof of Lemma 2.1.
Its identity (2.1) applies to the nonconstant zero-sum point and supplies the cyclic logarithmic derivatives.
The integral multiplier and the circle error are project arguments.
I checked Hun74 III.6.11–14 on printed pp. 162–164 in the retained printing and used III.3 over the field \(\mathbb Q\) for Bézout.
For the other established inputs I used the precise recorded source inspections and checked applicability, including the corrected exponents in Sch75.
Where earlier proof texts differ from current ones, I checked the relevant passages directly and used earlier findings only for matching mathematics.

I compared the Ope26u solution declaration and immediate interfaces with the specification, the pinned height conventions and the retained Sut26 evidence.
The specification with a placeholder and the solution entry are separate.
The two retained challenge copies have the same SHA-256, and the external reports distinguish the successful SharpHigherABC checks from the separate minimal-exception question.
I accept the stated external inequality at that scope.
I did not replay any kernel, independently reconstruct the transitive external proof or formally verify this project argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0917 v218](../../claims/Yin_C_G0917_v218.md) | Complete working file at the verified digest, including introductory claims and limits. |
| [Finding](#finding) | [v218 Origin](../../claims/Yin_C_G0917_v218.md#provenance) | Project attribution as stated, exact and modular inputs, and scope of the comparison. |
| [Finding](#finding) | [v218 Statement](../../claims/Yin_C_G0917_v218.md#statement) | All hypotheses, definitions, contents, common scalar, gcd variants, (1)–(6), uniform quantifiers and strict variants. |
| [Finding](#finding) | [v218 Pair height](../../claims/Yin_C_G0917_v218.md#height) | Nonvanishing, irrationality, finite ideal, (7) for fixed inputs and the separate varying comparison. |
| [Finding](#finding) | [v218 Exact identity](../../claims/Yin_C_G0917_v218.md#proof) | Full (8), removal of both gcds, derivative identity, multiplier and integral denominator argument. |
| [Finding](#finding) | [v218 Circle error](../../claims/Yin_C_G0917_v218.md#integral) | Multiplicity, singularities, square-root estimate, all integrations and passage from projective height. |
| [Finding](#finding) | [v218 Witnesses](../../claims/Yin_C_G0917_v218.md#upper) | Both triples, gcd conditions, degree endpoints, squarefree divisibility, (9)–(10) and the strict substitution. |
| [Finding](#finding) | [v218 Grid primes](../../claims/Yin_C_G0917_v218.md#primes) | Raw residues, finite support, exact orders, split ideals, bad points and (11). |
| [Finding](#finding) | [v218 Prime estimates](../../claims/Yin_C_G0917_v218.md#external) | All three estimates in (12), prior conditional scope, external specialization, exceptions and uniformity. |
| [Finding](#finding) | [v218 Contents](../../claims/Yin_C_G0917_v218.md#content) | Primitive reduction, valuations with arbitrary scalar, (13)–(14), fixed K and the dichotomy giving (4)–(5). |
| [Finding](#finding) | [v218 Comparison](../../claims/Yin_C_G0917_v218.md#comparison) | Norm and measure infima, degree losses, (15) and all strict degree cutoffs. |
| [Finding](#finding) | [v218 Shrinking sequences](../../claims/Yin_C_G0917_v218.md#shrinking) | Extraction, fixed window, arbitrary grids and lifts, divergence, (16), both limiting infima and remaining scope. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active objective and scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive reduction and total logarithmic measure. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial alternatives, including content and multiplicities, for scope comparison. |
| [Finding](#finding) | [Joint selection](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Common contract and participation boundary. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December arithmetic target and full observation requirement only. |
| [Finding](#finding) | [S8](../../strategies/Yin_S_G0008.md#signed-frobenius) | Origin of the distinct reduction test, for context only. |
| [Finding](#finding) | [C0910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank on reciprocal perturbations and reading a value in a rational basis. |
| [Finding](#finding) | [C0917 v42 field](../../claims/Yin_C_G0917_v42.md#field) | Dyadic irreducibility, integral power basis, embeddings, real cyclic group, prime at two and discriminant. |
| [Finding](#finding) | [C0147 v202 grid](../../claims/Yin_C_G0147_v202.md#grid) | Individual product, pencil average and both inequalities of (1) with arbitrary degrees. |
| [Finding](#finding) | [C0147 v202 interpolation](../../claims/Yin_C_G0147_v202.md#interpolation) | Uniform integrated positive error per root and reverse maximum comparison. |
| [Finding](#finding) | [C0917 v183 statement](../../claims/Yin_C_G0917_v183.md#statement) | Real input, denominator, shifted ideal and estimate (1). |
| [Finding](#finding) | [C0917 v183 valuations](../../claims/Yin_C_G0917_v183.md#valuations) | Dyadic valuation, fractions, order and complete splitting. |
| [Finding](#finding) | [C0917 v183 height](../../claims/Yin_C_G0917_v183.md#height) | Single-shift norm error and absolute height convention. |
| [Finding](#finding) | [C0917 v183 pair](../../claims/Yin_C_G0917_v183.md#pair) | Centering, common ideal, bounded height comparison and dyadic application. |
| [Finding](#finding) | [C0917 v184 statement](../../claims/Yin_C_G0917_v184.md#statement) | Family (II) with initial exponent j/2 and initial grid n. |
| [Finding](#finding) | [C0917 v184 norms](../../claims/Yin_C_G0917_v184.md#norms) | Powered minimal polynomials, measures, next norm and both involution exclusions. |
| [Finding](#finding) | [C0917 v184 independence](../../claims/Yin_C_G0917_v184.md#independence) | Same-level independence of different real conjugates modulo signs. |
| [Finding](#finding) | [C0917 v184 mass](../../claims/Yin_C_G0917_v184.md#mass) | Odd numerator, powers of the denominator and error per embedding. |
| [Finding](#finding) | [C0917 v185 hypothesis](../../claims/Yin_C_G0917_v185.md#hypothesis) | Absolute projective normalization, discriminant cost and the numerical triple hypothesis. |
| [Finding](#finding) | [C0917 v185 statement](../../claims/Yin_C_G0917_v185.md#statement) | Distinct raw reductions and both bounds in (1) at T = 4. |
| [Finding](#finding) | [C0917 v185 proof](../../claims/Yin_C_G0917_v185.md#proof) | Field and polynomial inputs for that estimate. |
| [Finding](#finding) | [C0917 v185 valuations](../../claims/Yin_C_G0917_v185.md#valuations) | Positive valuations, dyadic orders, complete splitting, cancellations and labels. |
| [Finding](#finding) | [C0917 v185 mass](../../claims/Yin_C_G0917_v185.md#mass) | Full numerator estimate with its denominator correction. |
| [Finding](#finding) | [C0917 v185 radical](../../claims/Yin_C_G0917_v185.md#radical) | Excluded prime cost, triple height and the separate bounded comparison before the shrinking test. |
| [Finding](#finding) | [C0917 v185 residual](../../claims/Yin_C_G0917_v185.md#residual) | Window choices, height divergence and the remaining subsequence target. |
| [Finding](#finding) | [C0917 v186 hypothesis](../../claims/Yin_C_G0917_v186.md#hypothesis) | Quantifiers, constants, exceptional equation and normalization for the two numerical assumptions. |
| [Finding](#finding) | [C0917 v186 statement](../../claims/Yin_C_G0917_v186.md#statement) | Raw domain, eventual positivity and ordered estimates (1)–(2) at comparison parameter one. |
| [Finding](#finding) | [C0917 v186 proof](../../claims/Yin_C_G0917_v186.md#proof) | Proof chain through (2), excluding the later squaring and comparison applications. |
| [Finding](#finding) | [C0917 v186 inputs](../../claims/Yin_C_G0917_v186.md#inputs) | Conjugates, separation, fractional heights and monomial lower bound (3). |
| [Finding](#finding) | [C0917 v186 grid-mass](../../claims/Yin_C_G0917_v186.md#grid-mass) | Uniform asymptotic (4), fixed tolerances, height floor and order of limits. |
| [Finding](#finding) | [C0917 v186 curves](../../claims/Yin_C_G0917_v186.md#curves) | Fixed Laurent polynomial exclusion at the two moving powers. |
| [Finding](#finding) | [C0917 v186 coordinates](../../claims/Yin_C_G0917_v186.md#coordinates) | Collinear cases, edge substitution, nonzero root, height floor and inverse height bounds. |
| [Finding](#finding) | [C0917 v186 interpolation](../../claims/Yin_C_G0917_v186.md#interpolation) | Filtered quotient, dimension surplus, localization, nonvanishing and strict saving. |
| [Finding](#finding) | [C0917 v186 triple](../../claims/Yin_C_G0917_v186.md#triple) | Compositum, discriminant, Laurent denominators and uniform contradiction using triples. |
| [Finding](#finding) | [C0917 v186 intersection](../../claims/Yin_C_G0917_v186.md#intersection) | Zero sum, nonzero entries, projective inverse, homogeneity and exceptional pullback. |
| [Finding](#finding) | [C0917 v186 local](../../claims/Yin_C_G0917_v186.md#local) | Finite and infinite losses, radical inequality and common positive weight in (15)–(17). |
| [Finding](#finding) | [C0917 v186 labels](../../claims/Yin_C_G0917_v186.md#labels) | Split ideals, simultaneous residues and uniformity over relative exponents. |
| [Finding](#finding) | [C0917 v186 signs](../../claims/Yin_C_G0917_v186.md#signs) | Inverse partners and the ordered count yielding the second moment. |
| [Finding](#finding) | [C0911 v1 digits](../../claims/Yin_C_G0911_v1.md#digits) | Positive unit extraction, descent and reciprocity below both strict thresholds. |
| [Finding](#finding) | [C0231 v1 all-positive-power-existence-descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Degree drop, multiplication over embedding fibers, unit preservation and existence under all powers. |
| [Finding](#finding) | [C0917 v111 statement](../../claims/Yin_C_G0917_v111.md#statement) | Hypothesis (1) and the first assertion of (2) at prime two without corrections. |
| [Finding](#finding) | [C0917 v111 data](../../claims/Yin_C_G0917_v111.md#data) | First part of (5) with empty selected subset and b = j/2. |
| [Finding](#finding) | [C0917 v111 identity](../../claims/Yin_C_G0917_v111.md#identity) | Euler list, trace restriction, powers, depths and infinite support. |
| [Finding](#finding) | [C0917 v111 missing](../../claims/Yin_C_G0917_v111.md#missing) | Zero omitted term for the empty subset. |
| [Finding](#finding) | [C0917 v111 radial](../../claims/Yin_C_G0917_v111.md#radial) | One interpolant at twice a fixed occupied index and the trimmed mass contradiction. |
| [Finding](#finding) | [C0917 v111 prime](../../claims/Yin_C_G0917_v111.md#prime) | Fixed-prime change from half to full normalization. |
| [Finding](#finding) | [C0917 v22 euler](../../claims/Yin_C_G0917_v22.md#euler) | Successive integral binomial expansion for constant-one series. |
| [Finding](#finding) | [C0917 v24 statement](../../claims/Yin_C_G0917_v24.md#statement) | Integer radial bound (1) at the occupied index, reused with its independent review. |
| [Finding](#finding) | [C0917 v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Signed exterior correction and one real even interpolant through twice the cutoff. |
| [Finding](#finding) | [C0917 v95 cutoff](../../claims/Yin_C_G0917_v95.md#cutoff) | First coefficient estimate and fixed-rank qualification in the v111 argument. |
| [Finding](#finding) | [C0917 v110 statement](../../claims/Yin_C_G0917_v110.md#statement) | Single-measure implication (2), depth and uniform constants. |
| [Finding](#finding) | [C0917 v110 powers](../../claims/Yin_C_G0917_v110.md#powers) | Singleton prime set \(\{2\}\), signed occurrences and trimmed range. |
| [Finding](#finding) | [C0917 v110 single](../../claims/Yin_C_G0917_v110.md#single) | Use of the reviewed single-measure estimate in the rank contradiction. |
| [Finding](#finding) | [Smy08 smy08-height-normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Circle probability, root formula, integral logarithms, nontorsion positivity and bounded-degree finiteness. |
| [Finding](#finding) | [BGH21 normalization](../literature/BGH21/Yin_U001.md#normalization) | Section 2, p. 4, absolute logarithmic height, integer ideal orders, norms and extension. |
| [Finding](#finding) | [Hay59 hay59-u001](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2) with boundary zeros for the pencil mean at nonzero center. |
| [Finding](#finding) | [Con26d con26d-u001](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 on the monic translate at two. |
| [Finding](#finding) | [Sut21c sut21c-u001](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Lecture 6, Theorem 6.14, under the integral power-basis hypothesis. |
| [Finding](#finding) | [Hun74 hun74-principal-ideals](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | III.3.2, 3.9 and 3.11 for divisibility and Bézout over the rational polynomial ring. |
| [Finding](#finding) | [Hun74 III.6](../../literature/pdf/Hun74.pdf#page=188) | Printed pp. 162–164, PDF pp. 188–190, content and III.6.11–14 for primitive products and unique factorization. |
| [Finding](#finding) | [vF08 title](../../literature/pdf/vF08--arxiv-v1.pdf#page=1) | Author, title, arXiv:0805.1729v1 and date of 12 May 2008. |
| [Finding](#finding) | [vF08 Lemma 2.1](../../literature/pdf/vF08--arxiv-v1.pdf#page=3) | Section 2, nonconstancy, (2.1) and proof, restricted to the rational-function identity. |
| [Finding](#finding) | [Sch73 theorem-2](../literature/Sch73/Yin_U001.md#theorem-2) | Theorem 2, first case, with the corrected exponents in Sch75, p. 331. |
| [Finding](#finding) | [Sch73 linear-height](../literature/Sch73/Yin_U001.md#linear-height) | Totally real elements different from zero and both signs of one, including fractional content. |
| [Finding](#finding) | [Smy08 smy08-u002](../literature/Smy08/Yin_U002.md#smy08-u002) | Survey edition and scope of the nonreciprocal reduction. |
| [Finding](#finding) | [Smy08 smy08-reciprocal-number](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Section 5.1, (15), strict threshold and exceptional signs. |
| [Finding](#finding) | [Smy71 smy71-statement-and-conventions](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, positive reversal at the nontorsion unit endpoint. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383, fixed revision and distinction between specification and solution. |
| [Finding](#finding) | [Ope26u equal-field](../literature/Ope26u/Yin_U001.md#equal-field) | Theorem B, (1) at r = 2, 3 with equal fields, relative bound one and variable absolute degree. |
| [Finding](#finding) | [Ope26u normalization](../literature/Ope26u/Yin_U001.md#normalization) | Equation (2), projective height and radical weights, including common denominators. |
| [Finding](#finding) | [Ope26u evidence](../literature/Ope26u/Yin_U001.md#evidence) | Scope of external acceptance, reported checks, solution interfaces and exclusions. |
| [Finding](#finding) | [Ope26u SharpHigherAbc-theorem.lean](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 11–25, quantified solution declaration and proof entry. |
| [Finding](#finding) | [Ope26u SharpHigherABC-statement.lean](../../literature/pdf/Ope26u/SharpHigherABC-statement.lean) | Lines 9–64, challenge definitions and specification only. |
| [Finding](#finding) | [Ope26u HigherAbc-HeightInequality.lean](../../literature/pdf/Ope26u/HigherAbc-HeightInequality.lean) | Lines 11–30, field of ratios, parameter order and actual inequality. |
| [Finding](#finding) | [Ope26u ProjectiveRadical.lean](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | Lines 12–22, tuple and finite radical definitions. |
| [Finding](#finding) | [Ope26u FieldTerms.lean](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, base cost and relative charge. |
| [Finding](#finding) | [Ope26u Statements.lean](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, normalized logarithmic discriminant. |
| [Finding](#finding) | [Ope26u HigherAbc-JacobianBound.lean](../../literature/pdf/Ope26u/HigherAbc-JacobianBound.lean) | Lines 18–30, interface from the relative Jacobian bound. |
| [Finding](#finding) | [Ope26u RelativeJacobian.lean](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Lines 10–12, immediate input to the theorem entry. |
| [Finding](#finding) | [Ope26u Transfer-JacobianInequalities.lean](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | Lines 8–33, roles of varying base fields, extension bounds and rate. |
| [Finding](#finding) | [Ope26u lean-toolchain](../../literature/pdf/Ope26u/lean-toolchain) | Lean version in the retained source. |
| [Finding](#finding) | [Ope26u lake-manifest.json](../../literature/pdf/Ope26u/lake-manifest.json) | Mathlib revision pin only. |
| [Finding](#finding) | [The26c edition](../literature/The26c/readme.md#edition) | Pinned Mathlib height revision. |
| [Finding](#finding) | [The26c Basic.lean](../../literature/pdf/The26c/Basic.lean) | Lines 231–240 and 271–274, local maxima and their logarithm. |
| [Finding](#finding) | [The26c NumberField.lean](../../literature/pdf/The26c/NumberField.lean) | Lines 50–64, 126–133 and 197–201, multiplicities and integral ideal norm. |
| [Finding](#finding) | [Sut26 edition](../literature/Sut26/readme.md#edition) | Outside report edition and verification artifacts. |
| [Finding](#finding) | [Sut26 index.html](../../literature/pdf/Sut26/index.html) | Revision, SharpHigherABC entry and limits of the distinct comparison results. |
| [Finding](#finding) | [Sut26 SharpHigherABC.lean](../../literature/pdf/Sut26/SharpHigherABC.lean) | Byte comparison with the retained challenge. |
| [Finding](#finding) | [Sut26 SharpHigherABC.comparator.json](../../literature/pdf/Sut26/SharpHigherABC.comparator.json) | Compared theorem, modules, permitted axioms and external kernels. |
| [Finding](#finding) | [Sut26 SharpHigherABC.judge.log](../../literature/pdf/Sut26/SharpHigherABC.judge.log) | Lines 1–16 and 39–41, reported kernel results. |
| [Finding](#finding) | [Sut26 SharpHigherABC.comparator-v4.34.0.log](../../literature/pdf/Sut26/SharpHigherABC.comparator-v4.34.0.log) | Lines 25–45 and 68–69, challenge warning, separate exports and outcome. |
| [Finding](#finding) | [C0231 v1 decision-complete-retained-proof-adoption](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selection of R0515 for the corresponding scope below. |
| [Finding](#finding) | [C0911 v1 decision-prescribed-window](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Selection of R1126 for the corresponding scope below. |
| [Finding](#finding) | [C0147 v202 decision-single-grid](../../claims/Yin_C_G0147_v202.md#decision-single-grid) | Selection of R1478 for the corresponding scope below. |
| [Finding](#finding) | [C0917 v22 decision-compatible-changes](../../claims/Yin_C_G0917_v22.md#decision-compatible-changes) | Selection of R1522 for the corresponding scope below. |
| [Finding](#finding) | [C0917 v24 decision-radial-gaps](../../claims/Yin_C_G0917_v24.md#decision-radial-gaps) | Selection of R1543 for the corresponding scope below. |
| [Finding](#finding) | [C0917 v26 decision-concentrated-powers](../../claims/Yin_C_G0917_v26.md#decision-concentrated-powers) | Selection of R1545 for the corresponding scope below. |
| [Finding](#finding) | [C0917 v42 decision-relative-logarithms](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Selection of R1565 for the corresponding scope below. |
| [Finding](#finding) | [C0917 v95 decision-additional-exterior-list](../../claims/Yin_C_G0917_v95.md#decision-additional-exterior-list) | Selection of R1648 for the corresponding scope below. |
| [Finding](#finding) | [C0910 v16 decision-rank-at-an-integral-minimum](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection of R1668 for the corresponding scope below. |
| [Finding](#finding) | [C0917 v110 decision-variable-prime-steps](../../claims/Yin_C_G0917_v110.md#decision-variable-prime-steps) | Selection of R1692 for the corresponding scope below. |
| [Finding](#finding) | [C0917 v111 decision-full-prime-normalization](../../claims/Yin_C_G0917_v111.md#decision-full-prime-normalization) | Selection of R1693 for the corresponding scope below. |
| [Finding](#finding) | [C0917 v183 decision-reconstruction-at-split-primes](../../claims/Yin_C_G0917_v183.md#decision-reconstruction-at-split-primes) | Selection of R1801 for the corresponding scope below. |
| [Finding](#finding) | [C0917 v184 decision-tower-intersections](../../claims/Yin_C_G0917_v184.md#decision-tower-intersections) | Selection of R1803 for the corresponding scope below. |
| [Finding](#finding) | [C0917 v185 decision-distinct-grid-reductions](../../claims/Yin_C_G0917_v185.md#decision-distinct-grid-reductions) | Selection of R1810 for the corresponding scope below. |
| [Finding](#finding) | [C0917 v186 decision-repetitions-at-a-moving-grid](../../claims/Yin_C_G0917_v186.md#decision-repetitions-at-a-moving-grid) | Selection of R1814 for the corresponding scope below. |
| [Finding](#finding) | [R0515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | All-power norm descent only, recorded as self-review and checked directly here. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Factor selection, norm descent and threshold for reciprocity. |
| [Finding](#finding) | [R1478](Yin_R_G1478_v1.md#finding) | Two directions of the grid estimate, including common zeros and integrability. |
| [Finding](#finding) | [R1522](Yin_R_G1522_v1.md#finding) | Integral Euler recursion only. |
| [Finding](#finding) | [R1543](Yin_R_G1543_v1.md#finding) | Radial bound (1) with integral difference and arbitrary occupied count. |
| [Finding](#finding) | [R1545](Yin_R_G1545_v1.md#finding) | Reflection and interpolation (2)–(4) only. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Field calculation and Mil20b v3.08, Propositions 3.53 and 6.2, at the registered attribution scope. |
| [Finding](#finding) | [R1626](Yin_R_G1626_v1.md#finding) | Hun74 III.6.11–14 source check only. |
| [Finding](#finding) | [R1648](Yin_R_G1648_v1.md#finding) | First occupied coefficient, normalization and fixed ranks. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Definition of observations and rank on the reciprocal space. |
| [Finding](#finding) | [R1692](Yin_R_G1692_v1.md#finding) | Single-measure estimate, with the separate local-measure qualification excluded from this use. |
| [Finding](#finding) | [R1693](Yin_R_G1693_v1.md#finding) | Fixed-prime difference proof, qualification about earlier mass and selected v110 passage. |
| [Finding](#finding) | [R1763](Yin_R_G1763_v1.md#finding) | Current v111 difference proof at a fixed prime with trivial corrections. |
| [Finding](#finding) | [R1801](Yin_R_G1801_v1.md#finding) | Dyadic splitting, fractional evaluation and common ideal in the pair comparison. |
| [Finding](#finding) | [R1803](Yin_R_G1803_v1.md#finding) | Family (II), powered polynomials, same-level independence and odd numerator. |
| [Finding](#finding) | [R1810](Yin_R_G1810_v1.md#finding) | Conditional triple estimate, comparison and fixed-prime divergence, without accepting the hypothesis on this evidence. |
| [Finding](#finding) | [R1814](Yin_R_G1814_v1.md#finding) | Conditional moving-grid result through the ordered second moment, without validating the external theorem. |
