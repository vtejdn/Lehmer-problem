---
author: Yin
---

# Independent review of elimination from one balanced return in C933 v105

## Finding

At 2026-12-26T04:52 UTC I found the full [statement](../../claims/Yin_C_G0933_v105.md#statement) and argument through (16) supported under the shrinking strict record hypothesis and (1).
I found no mathematical gap or unresolved source input at this scope.
The exclusion in (5) uses the common forced count \(A\).
With the actual multiplicity \(b\ge A\ge1\), the lower bound in (10) retains the factor \(A/b\).

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the fixed input, objective, requested checks and review scope without proposer discussion or defenses.
I checked the entire working file, lines 1–477, all 28,949 bytes before any assessment append, at SHA-256 `5C8488F13DE84C922D38F3E5E9666741B1971AAC3DB0A0B8D4D912CDB297DBE7`.
I formed my initial findings from that text and the relevant mathematical arguments of its inputs before consulting prior decisions, source inspections or review findings.
I then compared the applicable selections, findings and bindings with the uses below.
This intermediate review makes no Claim or Task decision.

### Records and conditioning

I used natural logarithms and total measure, counting all occurrences.
For nonzero integral \(G=cG_{\rm prim}\) the content contributes \(\log|c|\ge0\), and every integral nonzero quotient has nonnegative measure by the leading coefficient and root formula.
Removing the full power of \(X\) preserves the boundary modulus and gives a nonzero center value for Jensen's formula.
The logarithmic singularities on the circle are integrable, so the circle supremum bound gives \(m(G)\le\log\ell(G)\) even in the presence of these zeros.

In bounded degree the coefficient bounds at multiplicative measure at most two give finiteness, and the constant two is a competitor.
Failure of the gap therefore supplies infinitely many strict decreases to zero.
Below \(\log 2\) the leading coefficient and content have modulus one, a zero root would be removable, and the nonzero constant coefficient has modulus at most \(e^\mu<2\).
A proper factorization would give a lower-degree positive competitor by additivity.
Smyth's strict threshold applies eventually to the monic irreducible minimizer since its roots are neither zero nor one.
For \(K=\mathbb Q(\alpha)\) and \(L'=\mathbb Q(\alpha^h)\), all extensions of an embedding of \(L'\) have equal modulus on \(\alpha\).
Thus \(\gamma=\mathrm N_{K/L'}\alpha\) satisfies \(\mu=[L':\mathbb Q(\gamma)]m(\gamma)\).
If \(L'\subsetneq K\), this gives a lower-degree unit with positive measure at most \(\mu\), contradicting strict decrease even at equality.
Consequently all the powered lists are simple, \(m(F_h)=h\mu\), and two distinct conjugates cannot have torsion quotient.

The law before conditioning is that of two independent uniform binary strings.
Since \(P(1)\ne0\), agreement of their weights and values at \(\alpha\) is equivalent by monic division to \(E\).
For a conjugate of modulus \(\rho\), the centered binary sum lies within radius \(n\max(1,\rho)^{n-1}/2\).
Use half-open real intervals of width one and complex squares of side \(1/\sqrt2\).
Two distinct values in the same product cell would differ by an algebraic integer of absolute norm strictly between zero and one.
Counting cells gives at most \((4n)^d e^{(n-1)\mu}\) values, with at most \(n+1\) possible weights.
The reciprocal support bound for the sum of squared masses proves (6) in the required direction, including the zero word.
Here \(\mu\le10^{-3}\) eventually, \(n\mu\to\infty\), \(\log n=o(n\mu)\) and \(n\mu=o(n)\).
In particular \(2^{-n}/\Pr(E)\to0\).

For a fixed monic integral \(D\) with \(m(D)\ge2\mu\), fixing \(V\) before conditioning leaves the full mask of \(n\) independent bits in \(U\).
I checked the first bound of C933 v62 (1) for this use.
Reversing the difference of two sign polynomials in a residue class transfers each exterior root to its inverse with the same order, so the class gives a single state even for repeated factors.
The positive definite orbit sum in v62 gives the defect parameter \(p_D=1-e^{-2m(D)}\).
The terminal state is zero, so (7) there gives mean squared conditional sign bias at least \(p_D\).
By the entropy chain rule and convexity of \(z\mapsto g(\sqrt z)\), the negative logarithm of the class probability is at least \(n g(\sqrt{p_D})\).
This uses no smallness assumption on \(m(D)\).
Monotonicity and the expansion \(f(2\mu)=2\mu+O(\mu^2)\) give
\[
 \Pr\{R\in D\mathbb Z[X]\mid E\}
 \le \frac{e^{-nf(2\mu)}}{\Pr(E)}
 \le \exp\big(-n\mu+O(n\mu^2)+d\log(4n)+\log(n+1)\big).
\]
This estimate holds uniformly over all such fixed divisors.

### Rational powers and the remaining degree

The class of each \(\alpha_i\) modulo torsion is primitive since \(\alpha_i=\eta z^e\) in the unit group of \(K_i\) with \(\eta\) torsion and \(e>1\) would give \(\mu=e[K_i:\mathbb Q(z)]m(z)\), violating minimality even at degree \(d\).
For (2), put \(t=\operatorname{ord}(\zeta)\) and \(M=\mathbb Q(\beta)\).
The identity \(\beta^{bt}=\alpha_i^{at}\) gives \(K_i\subseteq M\), also for negative \(a\), and both \(\beta\) and its inverse are integral.
Taking the relative norm modulo torsion gives
\[
 b[\mathrm N_{M/K_i}\beta]=a[M:K_i][\alpha_i].
\]
Primitivity and coprimality force \(b\mid[M:K_i]\).
With \([M:K_i]=bl\), absolute height scales by \(|a|/b\), hence \(m(\beta)=|a|l\mu\).

For an occurrence in nonzero \(W\), monic division gives \(dbl<n\) and \(|a|l\mu\le\log n\).
Also \(\zeta\in M\), so \(\varphi(t)<n\).
In \(\varphi(t)^2/t\) each odd prime contributes at least one, the factor at two is at least \(1/2\), and \(t=1\) gives the empty product.
Thus \(t\le2n^2\).
There are at most \(d\) bases, \(2\log(n)/\mu\) nonzero signed exponents, \(\sum_{t\le2n^2}t\) twists and at most \(b\) solutions for each \(b\le n/d\).
Since \(1/\mu=o(n)\) and \(d<n\) eventually, the list is polynomial in \(n\) and independent of the word.
A distinct minimal polynomial \(P_\beta\) forces \(PP_\beta\mid R\) on \(E\), by coprimality over \(\mathbb Q\) and monic division.
A repeated conjugate forces \(P^2\mid R\) by separability and conjugacy.
Both tests cost at least \(2\mu\) in total measure.
The logarithm of the list size is \(o(n\mu)\), so the conditional union bound tends to zero.

Cyclotomic irreducibility and positivity for each nonzero nontorsion root identify the full removed divisor, with multiplicities.
A remaining root of degree one is an integer of modulus at least two.
Voutier's Corollary 2 gives positivity in all higher degrees, including degree two.
For fixed \(x>0\), \(\sum_t e^{-x\varphi(t)}\) converges by the square-root bound, so the geometric product including the factor for \(X\) is finite.
This gives \(\limsup n^{-1}\log N(n)\le x\) for every \(x>0\).
Before conditioning the independent bits of \(R\bmod 2\) are uniform.
A fixed monic divisor of degree \(t\le n\) retains its degree modulo two and leaves exactly \(2^{n-t}\) multiples below degree \(n\).
The two exceptional probabilities are therefore bounded by \(N(n)2^{-\delta n}\) for the removed degree and \(2^{-\lfloor\delta n\rfloor}\) for the missing top coefficients.
After division by the lower bound in (6), both tend to zero for fixed \(\delta>0\).
Taking successive thresholds for \(\delta=1/m\) as in the proof gives a deterministic \(\epsilon=2/m\to0\).
Intersecting with the earlier events proves part 1 under the stated conditional law.

### Determinants, elimination and cost

The quotient by \(X^h-Y\) is free over \(\mathbb Z[Y]\) in the stated basis and identifies with \(\mathbb Z[X]\) under \(Y\mapsto X^h\).
After \(Y=Z^h\) the split evaluation over \(\mathbb C(Z)\) diagonalizes the multiplication.
Each linear factor contributes \((-1)^{h-1}(Z^h-\beta^h)\), including at \(\beta=0\).
The substitution is injective and preserves length, while rotation preserves coefficient moduli.
This proves the sign in (7), the \(h\)-th power of any overall sign change, and the degree, measure and length claims in (8) by counting occurrences and using convolution.
At \(\alpha_i^h\) the fiber consists of \(h\) distinct nonzero points.
Part 1 and distinct powered conjugates leave exactly one vanishing eigenvalue, with one simple root in the product and none in \(H_{[h]}\).

For \(W_0\) the substitution has nonzero derivative at every root.
Divisibility therefore requires the maximum of the orders above each powered value, whereas the determinant uses their sum.
The maxima are invariant under conjugacy and the powered roots are integral, so (9) is monic integral.
Monic division gives the equivalence \(W_0\mid J(X^h)\iff B_h\mid J\) over the integers, including \(J=0\), and \(W_0\mid B_h(X^h)\) gives \(h\deg B_h\ge L_0\).
For full columns divisible by \(W\), multiplication of the quotient columns by \(A_h(W)\) gives the determinant factor \(N_h(W)\).
For the selected classes, multiplying the row \((S_l)_l\) by the substituted adjugate yields \(X^{r_i}(\det M)(X^h)\) in coordinate \(i\).
The power of \(X\) cancels over \(\mathbb Q[X]\) since \(W_0(0)\ne0\), and monicity restores integral division.
This works for a single class and for a zero determinant.
Actual support is necessary for this argument, since with \(h>L\) retaining just the leading coordinate of \(W\) represents a monomial.
Every root of \(B_h\) is nonzero and nontorsion, so division by scalar content or a zero-measure factor leaving an integral polynomial preserves \(B_h\) by the same rational cancellation and monic division.

For \(B_h\) and \(N_h(W)\), a zero at \(\alpha^q\) after substituting \(Y^s\) requires \(\beta^h=\alpha^{qs}\) for a root of \(W\).
Dividing the exponents by \(\gcd(h,qs)\) gives precisely (2) with a torsion twist.
Part 1 forces a conjugate, so \(h\mu=qs\mu\) and \(h=qs\).
Conversely the sole contributing root over \(\alpha_i^{qs}\) is simple and survives in \(W_0\).
Substitution has nonzero derivative at \(\alpha_i^q\), proving the exact multiplicity for both polynomials in part 2.
For an arbitrary \(J\) in (3) at \(h=qs\), applying (3) at \(q\) to \(J(Y^s)\) forces the whole \(B_q\), including for \(J=B_h\).

Counting repeated occurrences gives \(B_q^A\) in every summand, hence in the nonzero sum even after cancellation.
For \(A\ge1\), we have \(b=\operatorname{ord}_F G\ge A\) since \(F\mid B_q\), and \(G=F^b G_1\) with integral \(G_1\ne0\).
Consequently
\[
 \deg G\ge A L_0/q,\qquad
 \log\ell(G)\ge bq\mu+m(G_1)\ge bq\mu .
\]
This accounts for arbitrary integral contents and proves both (5) and (10).
The first crossing gives \(j\to\infty\) and \(q<2/\mu=o(n)\), so \(j=O(\log n)\) and (1) gives \(n\mu/(dj)\to\infty\).
These deductions hold on the single event of part 1 for every subsequent choice, so no additional union bound is needed.
For products of the specified generators and full determinants alone the count is exact.
Extra factors or addition may increase \(b\), and an empty product in any summand gives \(A=0\), outside (5).

For the comparison in C147 v252 the unit satisfies the entire degree hypothesis at two.
With exponent \(a=A\), the product of its two prices is precisely \((\deg G)\log\ell(G)/(d A^2)\).
Its Theorem 1 gives \(3Dh\ge E\log 2\) in that notation with \(E\ge j+1\), allowing extra factors and content.
C147 v229 asks for \(o(j)\) on an infinite subsequence of every shrinking sequence.
The stronger growth from (5) applies to the counted copies in this construction.
The lattice with independently chosen rows in v234 and the translation failure for integer columns in C933 v101 serve only as comparisons.

### Finite primes and the adjugate

The horizontal order of \(N_h(W)\) at \(F_h\) is one and its coefficient valuation is zero at every prime because its leading coefficient is a sign.
Reducing the full monic root list up to that sign retains every occurrence.
For \(h=rp^k\), \(p\nmid r\), and \(y\ne0\), take the unique \(u\) with \(u^{p^k}=y\).
Then \(X^h-y=(X^r-u)^{p^k}\), and separability of \(X^r-u\) gives one local algebra \(\overline{\mathbb F}_p[T]/(T^{p^k})\) at each distinct \(z\) above \(y\).
Multiplication by \(T^{m_z}\) times a unit has kernel dimension \(\min(m_z,p^k)\), including \(m_z=0\) and \(m_z\ge p^k\).
The determinant order sums the untruncated \(m_z\).
This gives (11) also for \(k=0\), and \(X^h=0\) gives the separate pair \(m_0,\min(m_0,h)\) at zero.
In C911 (3) take \(a=rp^{i-1}\).
The coefficient map for powering by \(p\) is the coordinatewise \(p\)-th power modulo \(p\), so differences divisible by \(p^s\) gain a digit for \(s\ge1\).
This proves (12) on the full lists even with repetitions.
For \(h=p^k\) the sign becomes one modulo \(p\), and Frobenius preserves multiplicities of \(\bar W\).
The factor \(p^k\) in the multiplicities of \(\bar W(X^{p^k})\) arises only on pullback.

Equal degree and the unit hypothesis give two orders of full rank in the same field.
C147 v227 (17) gives \(c_h\in\mathbb Z[\alpha]\), and the ratio of the two absolute discriminants is \(I_h^2=|\mathrm N c_h|\) by the power-basis determinant.
The roots of \(D_h\) are the disjoint nontrivial twists of the conjugates.
Differentiating \(PD_h=F_h(X^h)\) gives \(D_h(\alpha)=h\alpha^{h-1}c_h\).
By (7), \(W V_h(W)=N_h(W)(X^h)\) with integral quotient, so generic invertibility identifies the multiplication matrix of \(V_h(W)\) with the adjugate as a polynomial identity.
Rotation and convolution give the displayed degree, measure and length estimates.
Each entry uses a subset of coefficients of \(X^tV_h(W)\) and has degree at most \(\lfloor((h-1)L+h-1)/h\rfloor=\lceil(h-1)L/h\rceil\) when nonzero.

For row \(i\), column \(t\), filtering exponents of \(X^tV_h(W)\) gives the factor \(\alpha^{t-i}\eta^{t-i}/h\) in (13).
Each term with \(\eta\ne1\) contains \(W(\alpha)\).
At \(\eta=1\) the identity \(V_h(P)(\alpha)=\sigma_{h,d}h\alpha^{h-1}c_h\) cancels the denominator \(h\) before any reduction.
The surviving factors are nonzero by part 1, and the power of \(\alpha\) is a unit.
At a fixed place with \(v_p(p)=1\), the entry valuation is therefore \(v_p(c_h)+\sum_{\zeta\in\Omega_h\setminus\{1\}}v_p(H(\zeta\alpha))\).
In the norm, \(V_h(H)\) has rational integer coefficients, so multiplying its values over the conjugates accounts for every root of \(D_h\) exactly once in \(\operatorname{Res}(D_h,H)\).
Thus \(|\mathrm N E_{it}|=I_h^2|\operatorname{Res}(D_h,H)|\).
Using \(P\) in the same product gives \(|\operatorname{Res}(D_h,P)|=h^d I_h^2\).
Bounding \(W\) at the \((h-1)d\) roots of \(D_h\) costs \(L(h-1)\mu\) beyond the length term, proving (15).
At \(h=1\) both auxiliary products are one, \(I_1=c_1=1\), and the adjugate is the one-by-one identity.

For \(h=p^k\), \(k\ge1\), cancellation of \(\bar P\) gives \(\bar D_h=\bar P^{h-1}\).
The full resultant valuation contains \(kd\) in addition to the valuation of the entry norm.
Reducing the polynomial divided difference \((X^h-Z^h)/(X-Z)\) gives \((X-Z)^{h-1}\) even at coinciding residues.
Hence \(\bar c_h=\overline{P'(\alpha)}^{h-1}\), and reduction of the \(h-1\) twists in \(V_h(H)\) gives \(\overline{H(\alpha)}^{h-1}\).
Since \(W'(\alpha)=P'(\alpha)H(\alpha)\), this gives (16) at every conjugate, including at two.
Since \(\bar\alpha_i\ne0\) and \(h\ge2\), simultaneous vanishing of the entries is equivalent to a multiple root of \(\bar W\) there and to nullity at least two by (11).
The discriminant and cofactor resultant are nonzero by separability and the single copy of \(P\).
Avoiding their product gives simple roots at every place above that prime, hence nullity one and unit entries for all \(k\ge1\).
No prescribed prime is guaranteed to qualify.
An increase in multiplicity coming from \(\bar H\) gives no corresponding increase for \(\bar P\) in the restricted orbit comparison of C147 v284.

### Sources and limits of the finding

I found the recorded source evidence adequate at the cited interfaces.
I used the local source units below without reopening originals or independently auditing external proofs.
Den09 supplies the circle mean, Hay59 the centered boundary case despite the electronic display issue, and Smy08 the division by degree for absolute height and the product form of Kronecker's characterization.
JT26 supplies the coefficient length and resultant conventions.
Milne's Lemma 5.9 and Theorem 5.10 apply over the rationals to the individual twist, with no field disjointness assumption.
Voutier's Corollary 2 applies to the degree of the individual remaining root, and Smyth's theorem enters only through the record reduction.

The pre-assessment texts of C933 v35 and C147 v227, v229, v234 and v252 match the corresponding review digests.
For C933 v62, omitting the four later citation lines 494–497 in the byte comparison reproduces R2003's digest.
Its qualification for \(P=X\) concerns (2) there, outside the use of (1).
The current pre-assessment texts of C933 v101 and C147 v284 differ from the digests in R2116 and R2108.
Their decisions describe changes concerning the plane law and kernel attribution, and the wording of the necessity argument, respectively.
I checked the current collision argument and the orbit comparison scope directly and used the earlier findings only for the matching interfaces.

The conclusion leaves open exceptional returns, the use of several words, removal of additional nontorsion factors and any gains in exact multiplicity beyond (10).
It establishes neither alternative of the unrestricted question.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and comparisons](../../claims/Yin_C_G0933_v105.md#origin) | The single-word restriction and the mathematical motivation of the introduction. |
| [Finding](#finding) | [C933 v105 statement](../../claims/Yin_C_G0933_v105.md#statement) | All hypotheses, (1)–(5), joint conditional probability, adaptive choices and the assertion for every good prime and power. |
| [Finding](#finding) | [Conditional exclusion](../../claims/Yin_C_G0933_v105.md#probability) | The denominator in (6), the zero word, uniform atom bound, primitive norm argument and polynomial list for (2). |
| [Finding](#finding) | [Remaining degree](../../claims/Yin_C_G0933_v105.md#degree) | Full multiplicities, geometric product, binary reduction, missing leading positions and deterministic errors. |
| [Finding](#finding) | [Full determinant](../../claims/Yin_C_G0933_v105.md#matrix) | Basis, column orientation, sign, lengths, root lists in (7)–(8), nullity and simple powered roots. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_G0933_v105.md#elimination) | The integral ideal (3), maxima in (9), full and supported columns, cancellation and content removal. |
| [Finding](#finding) | [Forced copies](../../claims/Yin_C_G0933_v105.md#products) | Both directions of the power test, common divisibility in (4), costs (5) and (10), and the dyadic comparisons. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0933_v105.md#reduction) | Horizontal and vertical orders, (11) at all fibers, (12) and multiplicity after substitution. |
| [Finding](#finding) | [Adjugate](../../claims/Yin_C_G0933_v105.md#adjugate) | Order index, entry bounds, Fourier projection, signs, valuation, norm and resultant estimate in (13)–(15). |
| [Finding](#finding) | [Prime powers and limits](../../claims/Yin_C_G0933_v105.md#limits) | The extra resultant term, reduction of divided differences, (16), exceptional primes and the restricted comparison. |
| [Finding](#finding) | [G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original polynomial domain and total logarithmic normalization for scope only. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict decreases in (9), unit and reciprocity conditions, norm descent and complete powered lists. |
| [Finding](#finding) | [C231 v1 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Embedding counts in (17)–(18), including equality of the two measures. |
| [Finding](#finding) | [C933 v101 returns](../../claims/Yin_C_G0933_v101.md#statement) | Full interval, positive measure range, balanced kernel and sign alphabet including zero. |
| [Finding](#finding) | [C933 v101 columns and collisions](../../claims/Yin_C_G0933_v101.md#signs) | The binary pair law and divisibility represented by weight and residue. |
| [Finding](#finding) | [C933 v101 finite bound](../../claims/Yin_C_G0933_v101.md#collision) | Upper bound on collision cost from reciprocal support with the extra weight coordinate. |
| [Finding](#finding) | [C281 v1 grid](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | The constant in (1), real and complex dimensions and the integral norm for nonzero algebraic integer input. |
| [Finding](#finding) | [C933 v101 integer example](../../claims/Yin_C_G0933_v101.md#columns) | Translation can break a column relation, used solely for comparison. |
| [Finding](#finding) | [C933 v62 first bound](../../claims/Yin_C_G0933_v62.md#statement) | The first term of (1) for the full mask and arbitrary monic positive-measure moduli with repetitions. |
| [Finding](#finding) | [C933 v62 sign law](../../claims/Yin_C_G0933_v62.md#law) | Reference probability, filtration and terminal state for one fiber. |
| [Finding](#finding) | [C933 v62 entropy bound](../../claims/Yin_C_G0933_v62.md#cost) | The unrestricted sign estimate (5). |
| [Finding](#finding) | [C933 v62 energy identity](../../claims/Yin_C_G0933_v62.md#proof) | Equation (7), the entropy chain rule and convexity in squared bias. |
| [Finding](#finding) | [C933 v62 residue argument](../../claims/Yin_C_G0933_v62.md#application) | Reversed signs, exterior multiplicities, defect parameter and entropy of conditioning. |
| [Finding](#finding) | [C933 v62 citation qualification](../../claims/Yin_C_G0933_v62.md#scope) | Scope of the zero-root qualification and the four added citation lines. |
| [Finding](#finding) | [C345 v336 twists](../../claims/Yin_C_G0345_v336.md#statement) | Field inclusion, degree and measure in (1) with arbitrary torsion and signed numerator. |
| [Finding](#finding) | [C345 v336 relative norm](../../claims/Yin_C_G0345_v336.md#norm) | Unit hypotheses, divisibility of the relative degree and height normalization. |
| [Finding](#finding) | [C147 v234 lattice](../../claims/Yin_C_G0147_v234.md#statement) | Independently varying rows of multiples subject to degree caps, for comparison only. |
| [Finding](#finding) | [C147 v229 prices](../../claims/Yin_C_G0147_v229.md#statement) | Integral multiples and the exponent in the degree and length prices. |
| [Finding](#finding) | [C147 v229 sufficient condition](../../claims/Yin_C_G0147_v229.md#records) | The product normalization and subsequence quantifiers after (8), allowing extra factors. |
| [Finding](#finding) | [C147 v252 Theorem 1](../../claims/Yin_C_G0147_v252.md#statement) | The hypotheses and inequalities (1)–(2) at two with exponent equal to the forced count. |
| [Finding](#finding) | [C147 v252 depth estimate](../../claims/Yin_C_G0147_v252.md#proof) | The initial depth, iteration and the lower bound by the level plus one. |
| [Finding](#finding) | [C147 v252 preimages](../../claims/Yin_C_G0147_v252.md#branches) | The product bound allowing extra multiplicity, primitive cancellation and residual contents. |
| [Finding](#finding) | [C911 v1 congruence](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) with prime valuation one less than the required precision. |
| [Finding](#finding) | [C904 v244 contraction](../../claims/Yin_C_G0904_v244.md#digits) | Universal coefficient calculation and gain of one digit on full lists. |
| [Finding](#finding) | [C147 v227 conductor](../../claims/Yin_C_G0147_v227.md#conductor) | Equal-degree orders, integral derivative quotient and norm in (17), including circle roots. |
| [Finding](#finding) | [C231 v1 power bases](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Full lists and the discriminant ratio in (1)–(3) for equal degree. |
| [Finding](#finding) | [C147 v284 criterion](../../claims/Yin_C_G0147_v284.md#statement) | The eligible units and the multiplicities of their reduced minima in (1)–(2). |
| [Finding](#finding) | [C147 v284 comparison](../../claims/Yin_C_G0147_v284.md#comparison) | Specified orbits, weights and the source of the multiplicities in (3)–(6). |
| [Finding](#finding) | [C147 v284 limits](../../claims/Yin_C_G0147_v284.md#scope) | The restriction to the stated comparison and its arithmetic inputs. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 of arXiv v1, length and the leading coefficient in the resultant product. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of arXiv v1, pp. 1–2, probability circle mean and root product. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I, §1.2, pp. 1–4, centered corollary (1.2) with boundary zeros. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | ArXiv v2, total measure, absolute height, constants, zero roots and cyclotomic multiplicities. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | Kea Books edition, pp. 83–84, Lemma 5.9 and Theorem 5.10 over the rationals. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | Author manuscript, pp. 1, 3–4, Corollary 2 for nonzero nontorsion roots of degree at least two. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published edition, p. 169, strict threshold for the irreducible record in C933 v35. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded proof scope and the coefficient endpoint qualification. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record reduction and R1890. |
| [Finding](#finding) | [C933 v101 decision](../../claims/Yin_C_G0933_v101.md#decision-balanced-returns-and-zero-law) | Finite collision estimate, example, amendments and R2116. |
| [Finding](#finding) | [C933 v62 decision](../../claims/Yin_C_G0933_v62.md#decision-largest-fiber-through-cubic-order) | First term of (1), scope of the added citations and R2003. |
| [Finding](#finding) | [C345 v336 decision](../../claims/Yin_C_G0345_v336.md#decision-cyclotomic-radical-compression-reviewed) | Selected norm argument and the reviewed degree and measure identities. |
| [Finding](#finding) | [C147 v234 decision](../../claims/Yin_C_G0147_v234.md#decision-determinants-of-residue-rows) | Independent-row setting and R2052 at comparison scope. |
| [Finding](#finding) | [C147 v229 decision](../../claims/Yin_C_G0147_v229.md#decision-one-multiple-and-all-resultants) | Sufficiency of the proposed construction, its open status and R2046. |
| [Finding](#finding) | [C147 v252 decision](../../claims/Yin_C_G0147_v252.md#decision-whole-preimage-tree) | Theorem 1 and its selected review R2072. |
| [Finding](#finding) | [C911 v1 decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | The coefficient argument and R1126 at (3). |
| [Finding](#finding) | [C147 v227 decision](../../claims/Yin_C_G0147_v227.md#decision-integral-principal-parts) | The conductor argument and R2041 at (17). |
| [Finding](#finding) | [C147 v284 decision](../../claims/Yin_C_G0147_v284.md#decision-high-residue-multiplicities) | Comparison scope, wording correction and R2108. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Record minimality, strict threshold, embedding count and degree preservation in v35. |
| [Finding](#finding) | [R2116](Yin_R_G2116_v1.md#finding) | Balanced kernel, reciprocal support bound and failure of translation for the integer example. |
| [Finding](#finding) | [R2003](Yin_R_G2003_v1.md#finding) | Sign conditioning, energy identity, repeated moduli and the separate citation qualification for (2). |
| [Finding](#finding) | [R562 v336](Yin_R_G0562_v336.md#cyclotomic-radical-compression-review) | Relative norm, primitive class and the signed measure ratio. |
| [Finding](#finding) | [R2052](Yin_R_G2052_v1.md#finding) | Scope of the degree-capped row construction and its restriction on existence. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Cost normalization and the sufficient little-o condition on shrinking records. |
| [Finding](#finding) | [R2072](Yin_R_G2072_v1.md#finding) | Depth floor and product estimate in Theorem 1, including content and source limits. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Full-list contraction and the exponent of the prime in (3). |
| [Finding](#finding) | [R2041](Yin_R_G2041_v1.md#finding) | Conductor, equal-degree power bases and the square of the index. |
| [Finding](#finding) | [R2108](Yin_R_G2108_v1.md#finding) | Eligible orbit multiplicities and limits of the criterion, including the scope of the wording issue. |
