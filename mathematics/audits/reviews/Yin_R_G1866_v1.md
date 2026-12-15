---
author: Yin
---

# Binary trace sums and conditional parity moments in C933 v20

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T12:14 UTC I found the [statement and argument of C933 v20](../../claims/Yin_C_G0933_v20.md#statement) mathematically supported at the stated scope.
This includes (3)–(6), the injectivity criterion, the degree-ten example, the comparison with dissociation and the implication and negation concerning (7).
The individual ideal weight in (11) uses the accepted external triple inequality.
The upper estimates (3), (5), (6) and the implication from (7) do not require (11).
The uniform lower estimate (7) remains open, as do both alternatives of the unrestricted Task.
There is an attribution qualification below.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, development discussion or author defense.
I received the fixed locator, digest and requested checks and verified SHA-256 `3E6A889BD52CF324D4C91497E67A7307085A63111C8FFF73B1911E61750572EE` before opening the candidate.
All v20 bindings refer to those 33,211 working-file bytes, lines 1–548 before any decision append.
I read the applicable rules, Task and allocation, then the candidate, mathematical dependencies and source passages.
I formed my first findings before consulting prior project verdicts and then compared the relevant decisions, findings and bindings with the uses below.
There was no local `mathematics/erratum.md`.
This finding makes no Claim or Task decision.

### Original polynomial and prime labels

The degree hypothesis gives exactly \(d\) distinct conjugates of every power and excludes any coincidence of two powered roots.
Nontorsion follows from irreducibility and \(\mu>0\).
The inverse pairs therefore have size two, and a trace has degree at least \(d/2\) by the quadratic equation for a root over its trace.
The triangular expansion in \(1,C_1,\ldots,C_g\) gives the monic integral \(Q_e\) of degree \(g\), hence its irreducibility.
Distinct powers have distinct measures \(e\mu\) and thus distinct trace minima.
A reciprocal perturbation at the original degree is \(z^g J(z+z^{-1})\) with \(\deg J<g\).
Since \(t_N\) has degree \(D>g\), evaluation has zero kernel on these \(g\) coefficients.
This is C910 v16 (2) with no prefix and one primitive orbit, counting every rational coordinate.
The retained value is \(Q_1(t_N)\).
Neither the character bits nor the norms alone are asserted to recover \(P\).

I checked the following features of the fixed-polynomial transfer in v11.
By class group finiteness and finite generation of units, elements with even valuations outside a fixed finite set occupy only finitely many square classes.
An infinite repetition would give infinitely many unit pairs \(z+1,z-1\) in one extension of degree at most two with distinct products \((\alpha^4)^k\).
The equation with coefficients \(1/2,-1/2\) has no vanishing subsum and the tuple group has finite rank, contradicting ESS02.
At \(k=N/2\) this gives a prime away from two and the derivative divisors with odd valuation in \(1+(\alpha^4)^k\).
The simple lift of the order-\(N\) root and the two unit divided differences give the same valuation for the lifted trace value.
On restriction the integer valuation is multiplied by a positive integer, so oddness survives.

At an odd factor of \(Q_e(t_N)\) for \(e=4,8\), a root of \(P\) in the residue closure has order \(eN\), since its \(e\)-th power has order \(N\) and both indices are dyadic.
The resultant gives this order at a prime of the original field.
In v6 the exceptional ideals over the dyadic orders have total weight bounded by \(\log|\operatorname{disc}F_2|\).
If the congruence modulo the order fails, a power of Frobenius acts by a sign modulo half the order while acting by neither sign modulo the order, forcing a collision after squaring up to inversion.
The divided difference for the order power is a unit, so the derivative accounts for the full valuation.
Thus \(p\equiv\pm1\bmod eN\) eventually.
Since \(\mathcal O_{K_N}=\mathbb Z[t_N]\), reduction of \(t_N\) identifies each degree-one prime over \(p\) with its own trace in \(\mathbb F_p\).
For the fourth-power sequence \(J_N\), an original inverse pair determines the conductor and label, giving the budget \(g\) over all levels at a given \(p\).
Relative norms from the two lifts give \(Q_e(t)Q_e(-t)=(-1)^gQ_{2e}(t^2-2)\).
Residue degrees one make reduction of the norm exponents modulo two exactly the prescribed projection.
A repeated projected label in the separation range forces a discriminant or cross-resultant divisor of logarithm at most \(O_P(1+\sqrt{\log N})\), incompatible with \(p\ge4N-1\) eventually.
In particular \(I_N\) is a squarefree product.
Pairing the primitive roots gives \((\mathrm N J_N)^2\le\prod_{P(\beta)=0}|1+\beta^{2N}|\le 2^d e^{2N\mu}\), with the upper bound in (3) after taking half the logarithm.

### The two signs and the span

For \(N\ge16\) the unit norm down one level is \(-u_{N/2,a}\), and the norm to \(\mathbb Q\) at conductor eight is \(-1\).
Thus the first row of \(S_N\) has odd weight.
The class of \(3\) generates the cyclic group of order \(D\) by successive squaring modulo powers of two.
The row polynomial is a unit in \(\mathbb F_2[T]/((1+T)^D)\), so its shifts give invertibility.

Two squarings lift congruence modulo two to congruence modulo eight, also for the trace coefficients.
The distinct valuation fractions \(j/D\) give \(v_2(Q_e(t_N))\le g/D<1\).
Thus the quotients of the congruent evaluations differ from one by elements of valuation greater than two and are local squares.
The common dyadic bit in v11 cancels in the pair.
At odd primes a unit with square residue lifts to a square, while for a nonsquare residue the norm form has precisely even orders and represents all units by residue counting and simple lifting.
The real symbol is negative exactly on two negative arguments.
The product formula consequently gives \(s_N(I_N)_b=f_0(b/N)+f_1(b/N)\).
Translation by \(\sigma_a\) sends character index \(c\) to \(ca^{-1}\).
Changing \(b\) to \(ab\) in the matrix product gives exactly this change, verifying the direction of translation in (2).

In the unit-circle case each affected inverse pair gives a simple trace zero in \((-2,2)\).
There are no torsion endpoints or dyadic zeros, and distinct irreducible trace polynomials have disjoint zero sets.
Both successive sums \(f_0+f_1\) and \(f_1+f_2\) therefore have genuine jumps.
In the other case a real trace forces the powered root to be real, and conjugation plus degree preservation then forces the original root to be real.
The even powers give real traces above two, with the remaining nonreal factors positive in pairs on the trace interval.
All \(f_j\) are the constant \(g\bmod2\).
The paired signature is zero and the prescribed separate circular-unit sign has two jumps and supplies the rows of \(S_N\).

For the first case, in v12 (3) the bit for \(-1\) equals the sum of the upper signature bits and cancels the constant in the transposed sign identity.
Folding \(b,N/2-b\) therefore projects the actual paired signature to the sum for \(J_{N/2,1}\) and \(J_{N/2,2}\).
The samples of \(f_1+f_2\) are eventually nonzero as a vector because the lower grids meet an open interval where this sum is one.
In cyclic coordinates the reduction modulo \((1+T)^{D/2}\) is nonzero.
The shift ideal thus contains \((1+T^{D/2})\), giving arbitrary values constant on each lift pair.
The selected odd indices are all below \(D\), so no two belong to a common pair.
Restriction is onto in both cases.
Independent fair coefficients on all translates yield a uniform mask by equal kernel cosets.
This gives no uniformity assumption for a sum of exactly \(r\) translates.

### The uniform second moment and the cost of a collision

On a fiber of size \(s\) the conditional mean is the signed sum divided by \(s\), and the fiber probability is \(s/2^n\).
The second moment lies in \([0,1]\) and is one exactly when every fiber has constant parity.
Uniform averaging of the squared sum over masks kills each off-diagonal pair by toggling one differing bit.
Exactly \(s\) diagonal terms remain, giving \(2^{-n}\) per nonempty fiber and (8).
The target cardinality is \(\mathrm N J_N\).
Since \(n=\lambda D/2+O(1)\), the exponent in (3) is \(-n(\log2-8\mu/\lambda)+O_{P,\lambda}(1)\).

Splitting words gives \(A_{k+L}\le A_kA_L\), and division into blocks of fixed length and a bounded remainder gives the limit as the infimum.
The embedding boxes in (9) work for every weight at once, including zero.
For radius \(R\ge1\) at most \(4R+2\le8R\) half-unit intervals suffice on each real axis.
Inside one box the difference has modulus below one also at a complex embedding, since \(\sqrt{2}/2<1\).
Its integer norm forces equality.
Counting both axes of each complex pair supplies the factor \(\exp((L-1)8\mu)\), giving the asserted upper bound for \(h_8\).

Equality at \(\xi\) implies equality at \(\xi^{-1}\) by the reciprocal minimum.
Thus (10) gives equality at \(\tau\), and integral division by the monic \(Q_4\) gives equality modulo \(J_N\).
This direction yields \(|\operatorname{im}Y_N|\le A_n\) without (11).

For the reverse step I checked the individual fourth-power weight.
In v2 and v6 the input at order \(N\) is \(\alpha^4\), with total log measure \(4\mu\) and square of degree \(d\).
The conditions \(q=2,\ b=1,\ \kappa=1,\ N\ge d^2,\ 2d=o(\varphi(N))\) in the label argument hold eventually for fixed \(P\).
The order \(4N\) of the original residue was used for splitting.
The labels here are those of \(F_4\) at order \(N\).

In the dyadic specialization of v2 the only twist is \(x=-(\alpha^4)^{N/2}\).
It is a unit different from one, and \(1-x=\Phi_N(\alpha^4)\).
For the triple \((x,-1,1-x)\) the exceptional polynomial is one, the field of ratios has relative degree one and the relative ramification charge is zero.
The coordinate ideal is the unit ideal and the tuple height dominates \(T=\varphi(N)4\mu/d\).
The radical counts each prime ideal dividing \(1-x\) once, with its log norm divided by \(d\).
The field cost is fixed for fixed rates, so the normalized radical divided by \(T\) has lower limit at least \(1/(1+\varepsilon)\) for every fixed \(\varepsilon>0\).
The normalized principal log norm is at most \(T+\log2\).
Taking \(N\) large first gives both asymptotics since \(T\to\infty\).

The valuation-one squeeze and omission of primes over two cost \(o(T)\) on this scale.
In v6 the residue-field layers of the full ring of integers count a factor of degree \(l\) with exponent \(ef/l\) at ramification index \(e\) and residue degree \(f\).
Deleting ideals dividing \(F_8'(\alpha^8)\) loses at most a fixed discriminant weight.
For surviving simple labels an inverse pair uses two degree-one ideals or one degree-two ideal, contributing \(2\log p\) in either case.
Inversion preserves the order of vanishing in the split case.
This gives \(2W_{4,N}\sim\varphi(N)4\mu\) for the distinct trace labels, each now charged \(\log p\).
Complex inverse pairing gives \(2L_{4,N}\sim\varphi(N)4\mu\) separately.
The inequality \(2W_{4,N}-L_{4,N}\le W^{(1)}_{4,N}\le O_{4,N}\le W_{4,N}\) allows the dyadic contribution to \(L_{4,N}\).
Hence \(\log\mathrm N J_N=O_{4,N}=4D\mu+o_P(D)\), using \(\varphi(N)=2D\).
The additional \(8D\mu+o_P(D)\) from \(J_{N,1}\) enters the cost of \(I_N\) only.

For a collision, evaluation modulo \(p\) at the \(w_p(J_N)\) distinct common roots is onto by interpolation and kills the image of multiplication by \(H\) modulo \(Q_4\).
The resulting corank gives at least that many columns divisible by \(p\) after subtracting lifts of image-basis combinations.
Thus the determinant is divisible by the entire ideal norm even when several labels lie over one \(p\).
If nonzero its log modulus is at most
\[
 g\log(2n)+4(2n-1)\sum_i\log|\beta_i|
 \le 4\lambda D\mu+O_P(\log D).
\]
The strict gap \(4(1-\lambda)\mu>0\) against (11) is uniform over the word pairs at each level.
The determinant must vanish, and irreducibility gives \(H(\tau)=0\).
For \(B=R_x-R_{x'}\) in this fiber, (10) gives \(B(\xi)=-\xi^{-1}B(\xi^{-1})\).
Direct summation bounds the values by \(n\) on and inside the circle, and this identity gives the same bound outside.
The box argument now gives at most \((8n)^d\) distinct \(Z_n\) values per fiber.
This establishes (4), since \(d\log(8n)/n\to0\).

### Injectivity and the degree-ten input

Multiplication by \(\alpha^{8n-4}\) puts the difference coefficients on the two disjoint exponent ranges \(n,\ldots,2n-1\) and \(0,\ldots,n-1\) of \(\xi\).
A nontrivial collision on the tail therefore gives a nonzero ternary multiple of \(F_8\).
Conversely the two supports of any such multiple give a collision at \(\xi\), preserved by zero padding and then by reduction.
One collision at length \(L\) gives \(A_L<2^L\), hence \(h_8<\log2\) by the infimum formula.
In its absence all \(A_L=2^L\).

The coefficients in Leh33 agree with \((X^8(X^3-X-1)-(1-X^2-X^3))/(X-1)\).
The circle comparison in C345 v131 gives at most one exterior root by passage from strict domination, and the real sign change gives that root.
The reciprocal pair lies in one monic unit factor.
The remaining possible cyclotomic orders after removing the simple root at one are \(3,5,12,30\), and eight avoids the excluded residues \(1,2,4,6\), respectively.
Thus C905 v2 applies at \(h=0\).
A collision of powered conjugates would give a second conjugate of the same modulus as the exterior root by Galois transitivity.
I reproduced the exact values at \(1,11/10,59/50\) and the two rational power comparisons.
They give \(11/10<\beta<59/50\), \(\beta^8>2\) and \(\beta^4<2\).
At \(\beta^8>2\) the modulus of the leading term exceeds the sum of the moduli of all lower terms, excluding every nonzero ternary multiple, including a constant.
This proves eventual injectivity and \(B_N(v)=1\) simultaneously for every mask.

The normalized upper cost \(4\log\beta<\log2\) concerns the actual ideals.
In the comparison of v16, separated support leaves dimension at least \(D-o(D)\) for the independent random part, whereas the norm cutoff \(e^{cD}\) and sign choices allow at most \(e^{cD+o(D)}\) candidates.
For \(c<\log2\) the resulting probabilities are summable.
I checked the model threshold and the separate attainment argument at their recorded scope, including the disjoint pools and the second moment for even subsets with labels fixed before sampling.
No such random assignment is used for the polynomial.

### Conditioning and the coupled grids

For a fixed mask, revealing the separate \(Z_L\) values and the unused digits determines \(Z_n\) and thus \(Y_N\).
Within each coarse fiber the square of the weighted mean is bounded by the weighted mean of squares.
The finer fibers are products of separate word fibers with a fixed remainder.
Independence of the uniform word blocks therefore gives the product in (12), with squared remainder sign one.
The arithmetic-geometric mean bound includes zero factors.
This holds pointwise in the mask even though its blocks use the same tuple of translations.

For fixed \(L,r\), the midpoint map partitions each independent uniform coordinate into \(N/2\) equal intervals.
It gives exactly the odd-residue law with replacement, and evenness gives the quotient law.
For a nonzero integer frequency \(\mathbf h\), the character average of the starting phases has ratio \(e(2L\mathbf h\cdot\mathbf t_N)\) in its geometric sum.
Outside a countable union of null hyperplanes all these ratios have limits different from one.
For each fixed frequency the bound \(2/(m|1-e(2L\mathbf h\cdot\mathbf t_N)|)\) thus tends to zero.
The possibly order-one error in \((2kL+1)(\mathbf t_N-\mathbf t)\) for late blocks is never discarded.

The product Fejér kernels have mass one and vanishing mass off each neighborhood of zero in fixed dimension.
Thus convergence holds for continuous tests, including the cutoffs for each fixed good \(\mathbf t\).
The finite union of translated jump hyperplanes has a \(\rho\)-neighborhood of measure \(O_{f,L,r}(\rho)\), and a continuous majorant supported in the doubled neighborhood gives the same upper bound on the limiting proportions.
Away from it only the offsets \(2j\mathbf t_N\) are replaced, with error at most \(2L/N\).
The fixed integrand with the neighborhood removed by a cutoff is continuous.
This proves (13) on taking \(N\to\infty\) before \(\rho\downarrow0\).
The tail unions of \(\{U_{N,L,r}>u\}\) decrease to an event contained almost surely in \(\{M_{L,r}\ge u\}\).
Their probabilities dominate the limit superior, proving (15) even at an atom.

For each nonempty \(A\), distinct translated jumps can coincide across indices only at finitely many slopes \(t\).
At every other slope the parity has a jump and takes both values on positive-length intervals, also for a singleton.
Thus \(|d_A(t)|<1\) almost everywhere and \(\rho_A<1\).
Integration over the independent phase coordinates factors the Walsh coefficient at fixed slopes.
Taking absolute values and then averaging over the independent slopes gives the finite sum of \(\rho_A^r\) in (14) for fixed \(L\).
The constant coefficient is \(b_L=2^{-L}A_L\) by (8).
There is no independence assumption on successive blocks or any assertion of mixing uniform in \(L\).

### Exponential loss, order of limits and the proposed criterion

Write \(a=\log2-h_8\ge0\).
For \(\varepsilon\ge a\) the strict event in (5) is empty.
Otherwise the limit for \(A_L\) permits a single \(L\) with \(b_L\le e^{-L(a-\varepsilon/4)}<u=e^{-L(a-\varepsilon/2)}<1\).
Since \(mL/n\to1\), eventually \(u^m\le e^{-n(a-\varepsilon)}\).
At each fixed \(r\), (12) and (15) bound the inner limit superior by \(\Pr(M_{L,r}\ge u)\).
On this event \(|M_{L,r}-b_L|\ge u-b_L>0\), so (14) makes the bound tend to zero as \(r\to\infty\).
Replacing \(h_8\) by \(8\mu\) can only raise the threshold.
Here \(P,\lambda,\varepsilon\) are fixed before \(L\), and the conductor tends to infinity at fixed \(L,r\).
There is no simultaneous limit or uniform rate for varying polynomials.

If \(h_8<\log2\), take a fixed colliding pair for \(Z_L\) and its nonempty difference set \(A\).
For fixed \(r\ge1\) the conditional probability over phases that the two parities differ is \((1-\prod_i d_A(t_i))/2>0\) for almost every tuple of slopes.
The common word fiber has positive mass, so the block moment is strictly below one on this event.
Hence \(M_{L,r}<1\) almost surely.
For each \(0<u<1\), the inequality \(0<\kappa<-\log(u)/L\) makes \(u^m\le e^{-\kappa n}\) eventually.
Taking the conductor limit superior, then \(\kappa\downarrow0\), then \(u\uparrow1\) proves (6).
This does not yield one exponent for all allowed exceptional fractions.

In (7), \(h_8<\delta\) would allow \(0<\varepsilon<\delta-h_8\).
For \(n>0\) its weak event would then lie inside the strict event of (5).
Thus the same \(\delta\) for every \(P\) forces \(8\mu\ge h_8\ge\delta\).
The positive probability may depend on \(P\), but must stay bounded away from zero along an unbounded subsequence of \(r\) for that \(P\).
The degree-ten example meets this test for every allowed \(\delta\).
Using only the paired test restricts the conclusion to the unit-circle case.
Elsewhere that pair gives \(B_N(0)=1\) and the separate unit sign is essential to the stated decay argument.

For the unrestricted implication, multiplicativity counts content and irreducible factors with multiplicity.
For \(0<m(F)<\min\{\log2,\log\theta_0\}\), removing zero roots leaves a monic unit factor of positive log measure up to sign, since the scalar content and both endpoint coefficients of each remaining factor are bounded in modulus by \(M(F)<2\).
Nonzero constants of positive log measure already cost at least \(\log2\).
In C231 v1, all extensions of a fixed embedding of a proper power subfield of index \(e\) give the same root modulus.
The norm \(\gamma\) remains a unit of degree \(d/(ef)\) and log measure divided by \(f\), where \(f\) is the degree of that subfield over \(\mathbb Q(\gamma)\).
Each replacement lowers degree and preserves positivity.
At termination the strict threshold \(\log\theta_0\) permits Smy71, giving reciprocity and even degree by inversion without fixed points.
This proves the conditional bound \(\min\{\log2,\log\theta_0,\delta/8\}\) on the full domain.
For the comparison in C345 v570 the minimum is \(F_8\), the multiplicity is one and evaluation at \(\xi\) identifies the quotient.
A dissociated set of size \(k\) gives \(2^k\) distinct sums.
Taking natural logarithms and using the density limit gives \((\log2)D_1(F_8)\le h_8\).
The lower bound \(c(\log2)\min\{1,8\mu\}\) for the left side uses the positive qualitative constant in v570.
Its scale argument applies to the nonempty contracting set of this unit, and the dyadic transfer has relative degree one at each power by hypothesis.
They give no lower estimate on the restricted mask law.

For fixed \(\lambda\), failure of (7) means that for every \(0<\delta<\log2\) some fixed eligible \(P=P_\delta\) has inner limit superiors tending to zero as \(r\to\infty\).
Nonnegativity turns the vanishing outer limit superior into a limit.
The prescribed sign choice stays fixed for that polynomial.
For each positive cost threshold, failure of v11 (6) requires one choice of fixed data and an admissible sequence eventually below that threshold.
Using half the requested threshold handles the strict upper-limit inequality.
Neither negation alone supplies positive total logarithmic measures tending to zero.

### Source completeness and prior evidence

I accept Ope26u relative Theorem B at revision `0a7d702ba75db81ba09de7600adeefcd637588c1` for the equal-field triple only.
I compared the declaration and definitions with the source unit and reused its normalization and external comparison evidence at the scope checked in R1812.
I did not replay kernels, build Lean or audit the transitive proof.
The other external theorems enter at statement and applicability depth without a new audit of their proofs.
I checked the local pages of KS21 for the sign convention and GR07 for the attribution to Weyl's criterion and fixed rotations.
The uniform approximation across a jump on GR07 p. 4 is impossible as stated.
The moving-array proof uses its own continuous cutoffs and is unaffected.

The following attributions are missing from the fixed text and can be recorded with the assessment.
DGB16, Lemma 2.2, p. 620, gives the subadditive limit for the additive group of \(\mathbb Z[\xi]\), multiplication by \(\xi\) and the set \(\{0,1\}\).
BV19b, Theorem 1, p. 1, already gives the qualitative binary support-growth comparison at \(\xi\), since \(A_L=|S_{L-1}(\xi)|\) and \((L-1)/L\to1\).
Only the qualitative constant is relevant, and the dissociated-set comparison is a separate step.
The probability bound using (15) in the proof of (5) is Markov's inequality for \(|M_{L,r}-b_L|\) at \(u-b_L\), as in Tao11, preliminary edition, p. 235.
These are attribution issues only.
The local arguments and the checked comparison establish the mathematical steps independently of those citations.

The mathematical prefixes of C933 v2, v6, v8, v9, v11, v12, v15 and v16 match the digests in R1812, R1817, R1822, R1848, R1855, R1858, R1859 and R1861 respectively.
The Ope26u unit matches R1812, and the prefixes of C910 v16, C917 v42 and v49 and C147 v215 match R1668, R1571, R1573 and R1816 respectively.
R515 is self-review of C231.
I checked the norm descent directly and compared the independent application in R1126.
The bindings distinguish the earlier checks and contextual comparisons from the present review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Residue sums](../../claims/Yin_C_G0933_v20.md#statement) | Full hypotheses, fixed polynomial, degree, fields, rank, ideals, length, word law and (1). |
| [Finding](#finding) | [Two sign tests](../../claims/Yin_C_G0933_v20.md#masks) | Characters, paired versus separate sign, common tuple and the sampling law (2). |
| [Finding](#finding) | [Second moments](../../claims/Yin_C_G0933_v20.md#results) | All assertions (3)–(6), bounds on the growth rate, equivalence and example. |
| [Finding](#finding) | [Uniform lower estimate](../../claims/Yin_C_G0933_v20.md#criterion) | Exact quantifiers in (7), conditional conclusions and restricted class. |
| [Finding](#finding) | [Signs from ideals](../../claims/Yin_C_G0933_v20.md#proof) | Reciprocity, translation direction, roots, disjoint jumps and the zero case. |
| [Finding](#finding) | [Restricted translates](../../claims/Yin_C_G0933_v20.md#span) | Projection, shift ideal, pair representatives and uniform mask. |
| [Finding](#finding) | [Averaging](../../claims/Yin_C_G0933_v20.md#moment) | Walsh normalization (8), (3), infimum formula and all-weight box count (9). |
| [Finding](#finding) | [Forward implication](../../claims/Yin_C_G0933_v20.md#labels) | Identity (10), inverse root, monic division and the upper image bound. |
| [Finding](#finding) | [Individual weight](../../claims/Yin_C_G0933_v20.md#weight) | Fourth-power labels, normalization, (11), separate eighth-power contribution and external reliance. |
| [Finding](#finding) | [Reverse implication](../../claims/Yin_C_G0933_v20.md#resultant) | Corank per prime, determinant size, uniformity in words, bounded fiber and (4). |
| [Finding](#finding) | [Injectivity](../../claims/Yin_C_G0933_v20.md#lehmer) | Both implications, support growth, exact rational tests and all masks for the degree-ten polynomial. |
| [Finding](#finding) | [Conditioning](../../claims/Yin_C_G0933_v20.md#blocks) | Refinement, product law of words, remainder, pointwise inequality and mean in (12). |
| [Finding](#finding) | [Coupling](../../claims/Yin_C_G0933_v20.md#sampling) | Midpoints, varying starting phases, continuous approximation, jumps and (13). |
| [Finding](#finding) | [Block parities](../../claims/Yin_C_G0933_v20.md#mixing) | Finite slope exceptions, Walsh products, fixed-length convergence (14) and the weak event in (15). |
| [Finding](#finding) | [Exponents](../../claims/Yin_C_G0933_v20.md#limits) | Strict events, floor errors, both orders of limits, fixed-word collision and dependence of constants. |
| [Finding](#finding) | [Conditional gap](../../claims/Yin_C_G0933_v20.md#implication) | Threshold comparison, both sign cases, full factor and norm descent and density comparison. |
| [Finding](#finding) | [Logical limits](../../claims/Yin_C_G0933_v20.md#scope) | Exact negation, fixed witnesses, zero signature and distinction from the tower condition and G0001. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selection of the unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, scalar content and completion alternatives only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure, unrestricted domain, multiplicities and both alternatives for comparison. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 observation requirement and order of choices as context only. |
| [Finding](#finding) | [Signature question](../../strategies/Yin_S_G0020.md#independence) | Context for the distinction between actual and independently assigned characters. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rank on the free coefficient space with all rational coordinates. |
| [Finding](#finding) | [C910 v16 (2)](../../claims/Yin_C_G0910_v16.md#rank) | Triangular trace basis, no prefix, one primitive orbit and full rank. |
| [Finding](#finding) | [C933 v8 power traces](../../claims/Yin_C_G0933_v8.md#powers) | First paragraph on conjugates, total measure, integrality, irreducibility and distinctness without a size restriction. |
| [Finding](#finding) | [C933 v11 notation](../../claims/Yin_C_G0933_v11.md#statement) | Angular order, ideal parity, projection, residue degree and characters. |
| [Finding](#finding) | [C933 v11 lifts](../../claims/Yin_C_G0933_v11.md#signs) | Dyadic bit, real recursion and trace powers. |
| [Finding](#finding) | [C933 v11 transfer](../../claims/Yin_C_G0933_v11.md#chains) | Admissibility, common tail, (3)–(5) and the uniform upper cost for a fixed input. |
| [Finding](#finding) | [C933 v11 condition](../../claims/Yin_C_G0933_v11.md#criterion) | Quantifiers of the proposed tower lower bound (6) only. |
| [Finding](#finding) | [C933 v11 unit equation](../../claims/Yin_C_G0933_v11.md#unit-equation) | Finite square classes, fixed extension and nondegenerate unit pairs. |
| [Finding](#finding) | [C933 v11 odd support](../../claims/Yin_C_G0933_v11.md#support) | Simple root lift and oddness under restriction. |
| [Finding](#finding) | [C933 v11 budget](../../claims/Yin_C_G0933_v11.md#prime-budget) | Original orders, prime progression, inverse-pair count and norm upper bound. |
| [Finding](#finding) | [C933 v11 relative norm](../../claims/Yin_C_G0933_v11.md#norm) | Two-lift product, composition and (5) for projected ideals. |
| [Finding](#finding) | [C933 v11 separation](../../claims/Yin_C_G0933_v11.md#separation) | Both collision alternatives and distinctness including layers zero and one. |
| [Finding](#finding) | [C933 v11 dyadic places](../../claims/Yin_C_G0933_v11.md#dyadic) | Modulo-eight congruences, unique minimum and square test. |
| [Finding](#finding) | [C933 v11 (4)](../../claims/Yin_C_G0933_v11.md#reciprocity) | Product formula, sign matrix and common dyadic contribution. |
| [Finding](#finding) | [C933 v11 consequences](../../claims/Yin_C_G0933_v11.md#implications) | Cancellation in the pair, separation and tail formulation of the negation. |
| [Finding](#finding) | [C933 v11 limits](../../claims/Yin_C_G0933_v11.md#scope) | Source and full-observation scope independent of the weight asymptotic. |
| [Finding](#finding) | [C933 v11 decision](../../claims/Yin_C_G0933_v11.md#decision-compatible-ideal-towers) | Selected tower proof, exclusions and review. |
| [Finding](#finding) | [C933 v12 (3)](../../claims/Yin_C_G0933_v12.md#transform) | Pair map, ideal hypotheses and equation for projected signatures only. |
| [Finding](#finding) | [C933 v12 projection proof](../../claims/Yin_C_G0933_v12.md#projection) | Relative unit sign, transposed matrix cancellation, parity composition and (3). |
| [Finding](#finding) | [C933 v9 fields](../../claims/Yin_C_G0933_v9.md#statement) | Definitions of the matrix, characters and prime weights. |
| [Finding](#finding) | [C933 v9 transfer](../../claims/Yin_C_G0933_v9.md#transfer) | Powers four and eight, original input, quotient and split support. |
| [Finding](#finding) | [C933 v9 trace primes](../../claims/Yin_C_G0933_v9.md#proof) | Integer ring, trace labels, dyadic valuation, cyclic indexing and matrix inverse. |
| [Finding](#finding) | [C933 v9 (7)](../../claims/Yin_C_G0933_v9.md#support) | Powered order, original resultant, congruences and disjoint ideal factors. |
| [Finding](#finding) | [C933 v9 (8)](../../claims/Yin_C_G0933_v9.md#weights) | Individual principal, distinct, simple and odd weights before addition. |
| [Finding](#finding) | [C933 v9 square](../../claims/Yin_C_G0933_v9.md#dyadic) | Strict valuation inequality for the quotient. |
| [Finding](#finding) | [C933 v9 symbols](../../claims/Yin_C_G0933_v9.md#symbols) | Odd-place norm calculation and all-place sign convention. |
| [Finding](#finding) | [C933 v9 reduction](../../claims/Yin_C_G0933_v9.md#gap) | Scalar and zero roots, positive unit factor and endpoint reciprocity. |
| [Finding](#finding) | [C933 v9 translation](../../claims/Yin_C_G0933_v9.md#fibers) | Reduction of a unit at a translated prime, including the inverse exponent. |
| [Finding](#finding) | [C933 v9 decision](../../claims/Yin_C_G0933_v9.md#decision-dyadic-signatures) | Selection of the individual weight proof and the external input. |
| [Finding](#finding) | [C933 v2 (1)–(2)](../../claims/Yin_C_G0933_v2.md#statement) | Original-field weights and primitive average for the fixed fourth and eighth powers. |
| [Finding](#finding) | [C933 v2 (3)](../../claims/Yin_C_G0933_v2.md#inputs) | Equal-field triple inequality for a unit twist. |
| [Finding](#finding) | [C933 v2 size](../../claims/Yin_C_G0933_v2.md#size) | Diverging height scale and upper norm estimate at fixed degree and dyadic order. |
| [Finding](#finding) | [C933 v2 twists](../../claims/Yin_C_G0933_v2.md#twists) | Single twist with auxiliary divisor two and unchanged field. |
| [Finding](#finding) | [C933 v2 transfer](../../claims/Yin_C_G0933_v2.md#transfer) | Fixed-rate limit before decreasing the error and the trivial dyadic quotient. |
| [Finding](#finding) | [C933 v2 simple factors](../../claims/Yin_C_G0933_v2.md#simple) | Squeeze, exact order away from two and absolute norm identity. |
| [Finding](#finding) | [C933 v2 decision](../../claims/Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | Selected estimates and external premise. |
| [Finding](#finding) | [C933 v6 (1)–(2)](../../claims/Yin_C_G0933_v6.md#statement) | Total exceptional weight for the original unit with \(q=2,\ b=1\). |
| [Finding](#finding) | [C933 v6 (3)–(4)](../../claims/Yin_C_G0933_v6.md#labels) | Distinct rational labels at order \(N\) for the powered unit, including the factor two. |
| [Finding](#finding) | [C933 v6 inputs](../../claims/Yin_C_G0933_v6.md#inputs) | Separate dependencies of the finite and asymptotic statements. |
| [Finding](#finding) | [C933 v6 exceptions](../../claims/Yin_C_G0933_v6.md#collision) | Dyadic Frobenius, derivative valuation and disjoint orders. |
| [Finding](#finding) | [C933 v6 count](../../claims/Yin_C_G0933_v6.md#count) | Residue layers, simple split and quadratic pairs, derivative loss and (10). |
| [Finding](#finding) | [C933 v6 decision](../../claims/Yin_C_G0933_v6.md#decision-one-order-trace-reconstruction) | Selection of the finite and asymptotic inputs for these uses. |
| [Finding](#finding) | [C917 v42 field](../../claims/Yin_C_G0917_v42.md#field) | Cyclotomic degree, power basis and ramification for half-conductor \(N/2\). |
| [Finding](#finding) | [C917 v49 field](../../claims/Yin_C_G0917_v49.md#field) | Integer ring of the real subfield by conjugation only. |
| [Finding](#finding) | [C147 v215 full products](../../claims/Yin_C_G0147_v215.md#statement) | Product over two preimages with multiplicities, independent of conditional recovery. |
| [Finding](#finding) | [C904 v244 contraction](../../claims/Yin_C_G0904_v244.md#digits) | Extra binary digit under full squaring. |
| [Finding](#finding) | [C911 v1 (3)](../../claims/Yin_C_G0911_v1.md#digits) | Consecutive powers modulo eight and reduction to units. |
| [Finding](#finding) | [C933 v16 comparison](../../claims/Yin_C_G0933_v16.md#statement) | Cost normalized by \(D\) and role of the two assignments. |
| [Finding](#finding) | [C933 v16 model](../../claims/Yin_C_G0933_v16.md#model) | Prime-wise independence, prescribed parity and projections. |
| [Finding](#finding) | [C933 v16 threshold](../../claims/Yin_C_G0933_v16.md#threshold) | Independent threshold and actual degree-ten exception as comparison. |
| [Finding](#finding) | [C933 v16 projections](../../claims/Yin_C_G0933_v16.md#projection) | Uniform parity class at a single level and summability across levels. |
| [Finding](#finding) | [C933 v16 dimension](../../claims/Yin_C_G0933_v16.md#rank) | Separated support and remaining random dimension. |
| [Finding](#finding) | [C933 v16 counts](../../claims/Yin_C_G0933_v16.md#entropy) | Norm cutoff and admissible sign count for the almost sure lower threshold. |
| [Finding](#finding) | [C933 v16 attainment](../../claims/Yin_C_G0933_v16.md#attainment) | Even subset variance, projected zero signs and limiting cost in the comparison model only. |
| [Finding](#finding) | [C933 v16 example](../../claims/Yin_C_G0933_v16.md#arithmetic) | Exact root interval, degree preservation and actual cost for \(g=5\). |
| [Finding](#finding) | [C933 v16 decision](../../claims/Yin_C_G0933_v16.md#decision-independent-threshold-and-exception) | Comparison scope, probability attribution and selection of the arithmetic example. |
| [Finding](#finding) | [C933 v15 pools](../../claims/Yin_C_G0933_v15.md#statement) | One prescribed label per prime and the intervals for the model comparison only. |
| [Finding](#finding) | [C933 v15 progression](../../claims/Yin_C_G0933_v15.md#primes) | No exceptional character zero and prime supply at \(x=\exp((\log N)^2)\). |
| [Finding](#finding) | [C933 v15 projections](../../claims/Yin_C_G0933_v15.md#levels) | Distinct pools and zero data for even supports. |
| [Finding](#finding) | [C905 v2 family](../../claims/Yin_C_G0905_v2.md#statement) | Only \(h=0,\ n=8\), degree, irreducibility, reciprocity, exterior root and total measure. |
| [Finding](#finding) | [C905 v2 proof](../../claims/Yin_C_G0905_v2.md#family) | Exact quotient and applicability of the negative completion. |
| [Finding](#finding) | [C345 v131 root count](../../claims/Yin_C_G0345_v131.md#minus) | Circle domination, limiting root count and degree-ten quotient. |
| [Finding](#finding) | [C345 v131 exclusions](../../claims/Yin_C_G0345_v131.md#torsion) | Possible orders and residue exclusions for exponent eight. |
| [Finding](#finding) | [C345 v560 input](../../claims/Yin_C_G0345_v560.md#statement) | Fixed-weight scope of the earlier estimate. |
| [Finding](#finding) | [C345 v560 boxes](../../claims/Yin_C_G0345_v560.md#count) | Multiplicity one, half-unit coordinates and integer norm, extended locally to all words. |
| [Finding](#finding) | [C147 v11 (2)](../../claims/Yin_C_G0147_v11.md#sampling) | Only product Fejér approximation, with the convergence for varying arrays checked in v20. |
| [Finding](#finding) | [C231 v1 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), degree, preservation of units and positive total measure, existence scope. |
| [Finding](#finding) | [C345 v570 comparison](../../claims/Yin_C_G0345_v570.md#statement) | Density limit and absolute lower bound at \(k=1\) for \(F_8\). |
| [Finding](#finding) | [C345 v570 scales](../../claims/Yin_C_G0345_v570.md#matrix) | Contracting conjugates, scale order and positive qualitative constant for binary digits. |
| [Finding](#finding) | [C345 v570 dissociation](../../claims/Yin_C_G0345_v570.md#shattering) | Minimal representatives, shattered sets and uniform density above the measure threshold. |
| [Finding](#finding) | [C345 v570 power transfer](../../claims/Yin_C_G0345_v570.md#powers) | First dyadic crossing, multiplicity one and full power degree for \(\xi\). |
| [Finding](#finding) | [C345 v567 splitting](../../claims/Yin_C_G0345_v567.md#period) | Field basis and copied exponents in the multiplicity-one case. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Selected family 383 revision and solution identity. |
| [Finding](#finding) | [Ope26u relative Theorem B](../literature/Ope26u/Yin_U001.md#equal-field) | Equal fields, triple, relative degree one, exceptional polynomial one and order of quantifiers. |
| [Finding](#finding) | [Ope26u normalization](../literature/Ope26u/Yin_U001.md#normalization) | One division by absolute degree, height and radical of the power triple. |
| [Finding](#finding) | [Ope26u acceptance](../literature/Ope26u/Yin_U001.md#evidence) | Recorded external verification and exclusions, with no local kernel replay. |
| [Finding](#finding) | [Ope26u solution](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 11–25, declaration and presence of the proof term only. |
| [Finding](#finding) | [Ope26u inequality](../../literature/pdf/Ope26u/HigherAbc-HeightInequality.lean) | Lines 11–30, field of ratios and quantified conclusion. |
| [Finding](#finding) | [Ope26u radical](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | Lines 12–22, tuple height and valuation test. |
| [Finding](#finding) | [Ope26u field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, base cost and relative charge. |
| [Finding](#finding) | [Ope26u discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, degree normalization. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height versus total measure and Kronecker's identification of irreducible measure-one factors. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | Tags 09EC, 09ED and 09E8 on Frobenius lifts and residue degrees. |
| [Finding](#finding) | [Sut21c Theorem 6.14](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Monogenic factorization in the trace field. |
| [Finding](#finding) | [Sut21c p. 4](../../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6–6.7 on principal norms and multiplicativity. |
| [Finding](#finding) | [Sut21c Theorem 6.10](../../literature/pdf/Sut21c.pdf#page=5) | Residue degree in ideal projection. |
| [Finding](#finding) | [Con26](../literature/Con26/Yin_U002.md#con26-u002) | Dirichlet's theorem in the maximal orders of the two fixed fields. |
| [Finding](#finding) | [Mil96 class group](../literature/Mil96/Yin_U003.md#mil96-u003) | Modulus one specialization of the ray class field statement. |
| [Finding](#finding) | [ESS02 Theorem 1.1](../literature/ESS02/Yin_U001.md#ess-exact-counting-bound) | Two-variable nondegenerate equation in the finite-rank tuple group. |
| [Finding](#finding) | [Con26e Theorem 9.1](../literature/Con26e/Yin_U001.md#con26e-u001) | Simple lifting and strict square criterion in the completions. |
| [Finding](#finding) | [Mil96 reciprocity](../literature/Mil96/Yin_U002.md#mil96-u002) | Norm test, real sign and global product for quadratic symbols. |
| [Finding](#finding) | [Leh33 edition](../literature/Leh33/readme.md#yin) | Printed and PDF page correspondence for the historical example. |
| [Finding](#finding) | [Leh33 p. 477](../../literature/pdf/Leh33.pdf#page=17) | Section 13, coefficients of the degree-ten polynomial only. |
| [Finding](#finding) | [Smy71 statement](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Algebraic integer exclusions, multiplicative measure and strict threshold. |
| [Finding](#finding) | [Smy71 p. 169](../../literature/pdf/Smy71.pdf#page=1) | Theorem giving reciprocal equality at the descended endpoint. |
| [Finding](#finding) | [KS21 arXiv v1](../../literature/pdf/KS21--arxiv-v1.pdf#page=2) | Section 1, p. 2, Walsh signs in the Hamming-sphere sum, convention only. |
| [Finding](#finding) | [GR07 author p. 4](../../literature/pdf/GR07--author.pdf#page=4) | Invalid uniform approximation at interval endpoints, excluded from reliance. |
| [Finding](#finding) | [GR07 author p. 5](../../literature/pdf/GR07--author.pdf#page=5) | Formula (5), fixed-sequence multidimensional criterion for attribution. |
| [Finding](#finding) | [GR07 author p. 6](../../literature/pdf/GR07--author.pdf#page=6) | Fixed rotation and rational independence, distinct from (13). |
| [Finding](#finding) | [TZ24 Theorem 1.1](../../literature/pdf/TZ24--arxiv-v2.pdf#page=1) | Character exception and interval estimate for v16 model attainment only. |
| [Finding](#finding) | [BV20 Lemma 9](../literature/BV20/Yin_U001.md#bv20-gaussian-scale-entropy) | Nonsingular Gaussian scale comparisons in the density argument. |
| [Finding](#finding) | [BV20 qualitative bound](../literature/BV20/Yin_U001.md#bv20-u001) | Proposition 13, Lemma 14 and positivity for fair digits without a numerical constant. |
| [Finding](#finding) | [DGB16 trajectories](../literature/DGB16/Yin_U001.md#entropy-trajectory) | Addition of finite trajectories and the subadditive limit for attribution. |
| [Finding](#finding) | [DGB16 p. 620](../../literature/pdf/DGB16.pdf#page=9) | Lemma 2.2, the growth rate as the infimum. |
| [Finding](#finding) | [BV19b growth](../literature/BV19b/Yin_U001.md#bv19b-polynomial-families) | Distinct values, length shift and qualitative comparison. |
| [Finding](#finding) | [BV19b limitations](../literature/BV19b/Yin_U001.md#bv19b-lehmer-domain) | Nonzero domain and excluded numerical strengthening. |
| [Finding](#finding) | [BV19b arXiv v2 p. 1](../../literature/pdf/BV19b.pdf#page=1) | Theorem 1 for the binary support of an algebraic unit. |
| [Finding](#finding) | [BV19b arXiv v2 p. 2](../../literature/pdf/BV19b.pdf#page=2) | Existence and comparison with Corollary 2 at nonzero inputs only. |
| [Finding](#finding) | [Tao11 preliminary p. 235](../../literature/pdf/Tao11--author-preliminary.pdf#page=251) | Markov's inequality, Exercise 1.4.36(vi), for the probability bound in (5). |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Keys and edition information for the cited and supplementary attributions. |
| [Finding](#finding) | [C933 v8 decision](../../claims/Yin_C_G0933_v8.md#decision-selection-on-trace-labels) | Identification of the powered-trace proof and review. |
| [Finding](#finding) | [C933 v12 decision](../../claims/Yin_C_G0933_v12.md#decision-binary-signature-transform) | Selection of the sign projection only. |
| [Finding](#finding) | [C933 v15 decision](../../claims/Yin_C_G0933_v15.md#decision-prescribed-zero-signature-cost) | Selection of pool and projection proofs for the comparison. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Review selection for the rank formula. |
| [Finding](#finding) | [C345 v560 decision](../../claims/Yin_C_G0345_v560.md#decision-masked-ternary-reviewed) | Selection of the fixed-weight count. |
| [Finding](#finding) | [C345 v567 decision](../../claims/Yin_C_G0345_v567.md#decision-ternary-mask-density-reviewed) | Review selection for powered-field splitting. |
| [Finding](#finding) | [C345 v570 decision](../../claims/Yin_C_G0345_v570.md#decision-unrestricted-density-reviewed) | Selection of both density bounds for the comparison. |
| [Finding](#finding) | [C905 v2 decision](../../claims/Yin_C_G0905_v2.md#decision-primitive-profile) | Review selection for the family at zero. |
| [Finding](#finding) | [C345 v131 decision](../../claims/Yin_C_G0345_v131.md#decision-quadratic-chains-to-lehmer-reviewed) | Review selection for the negative completion. |
| [Finding](#finding) | [C147 v11 decision](../../claims/Yin_C_G0147_v11.md#decision-moving-sparse-conductors) | Identification of the sampling review. |
| [Finding](#finding) | [C147 v215 decision](../../claims/Yin_C_G0147_v215.md#decision-compatible-cyclic-units) | Identification of the full-product review. |
| [Finding](#finding) | [C231 v1 decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Identification of the norm proof and its self-review. |
| [Finding](#finding) | [C904 v244 decision](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Identification of the contraction review. |
| [Finding](#finding) | [C911 v1 decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Selection of the digits and factor-reduction argument. |
| [Finding](#finding) | [C917 v42 decision](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Earlier candidate selection and declared clarification, compared with later field checks. |
| [Finding](#finding) | [C917 v49 decision](../../claims/Yin_C_G0917_v49.md#decision-simultaneous-small-finite-divisors) | Review selection for the real integer ring. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Independent v2 weight proof, normalization, external comparison evidence and its limits. |
| [Finding](#finding) | [R1817](Yin_R_G1817_v1.md#finding) | Independent v6 checks of exceptions, residue layers, ideal pairing and asymptotic label weights. |
| [Finding](#finding) | [R1822](Yin_R_G1822_v1.md#finding) | Independent v8 check of powered conjugates and distinct trace polynomials. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | Independent v9 field, sign, individual weights, translation and descent checks. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | Independent v11 tower, separation, sign and reduction checks without the weight asymptotic. |
| [Finding](#finding) | [R1858](Yin_R_G1858_v1.md#finding) | Independent v12 check of (3) and sign projection only, excluding the computation. |
| [Finding](#finding) | [R1859](Yin_R_G1859_v1.md#finding) | Independent v15 prime pool and projection checks for the model comparison. |
| [Finding](#finding) | [R1861](Yin_R_G1861_v1.md#finding) | Independent v16 threshold, attainment and actual degree-ten exception, with assignment limits. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent check of rank on the original free coefficients. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Earlier 11,659-byte C917 v42 candidate for comparison only. |
| [Finding](#finding) | [R1571](Yin_R_G1571_v1.md#finding) | Identification of the 12,017-byte v42 prefix and field binding. |
| [Finding](#finding) | [R1573](Yin_R_G1573_v1.md#finding) | Independent v42 and v49 field and integral basis checks. |
| [Finding](#finding) | [R1816](Yin_R_G1816_v1.md#finding) | C147 v215 full-power statement and prefix only. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Independent coefficient contraction with repeated roots. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent use of the norm descent and coefficient contraction in C911 v1. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | C231 self-review of the degree and measure changes only. |
| [Finding](#finding) | [R1123](Yin_R_G1123_v1.md#finding) | Independent C905 v2 family check including exponent eight. |
| [Finding](#finding) | [R562 v131](Yin_R_G0562_v131.md#quadratic-chains-to-lehmer) | Independent check of the negative completion, eliminants and residue exclusions. |
| [Finding](#finding) | [R562 v697](Yin_R_G0562_v697.md#finding) | Independent C345 v560 box count, including complex pairs. |
| [Finding](#finding) | [R562 v704](Yin_R_G0562_v704.md#finding) | Independent C345 v567 field-basis and periodic-mask check. |
| [Finding](#finding) | [R562 v707](Yin_R_G0562_v707.md#finding) | Independent C345 v570 scale entropy, shattering and power-transfer checks. |
| [Finding](#finding) | [R1263](Yin_R_G1263_v1.md#finding) | Independent C147 v11 product Fejér estimate only. |
