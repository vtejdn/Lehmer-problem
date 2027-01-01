---
author: Yin
---

# Independent review of integral cofactors on Chebyshev fibers

## Finding

At 2027-01-01T01:53 UTC I found no mathematical gap in the statement or argument of [C1019 v4](../../claims/Yin_C_G1019_v4.md#statement) at its stated scope.
I checked the entire working file with SHA-256 `965A5DC83BAF4EACF38CDEFEE693C389A3C6E70659D9A0FABCCBAB5CDFEF1AE7`.
Sheng Yin is the human author of this record.
I reviewed the proof as a delegated Codex agent in a fresh isolated context with no role in its development.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories withheld.
I then checked the relevant input decisions, review evidence and local source inspections.
I received no proposer discussion or defense.
This review covers the intermediate claim and its use of established inputs.
The signed upper estimate remains open and I make no Task completion finding.

### Hypotheses, representation and measure

I checked the record reduction against all nonzero integer polynomials, including constants, with total natural logarithmic measure.
At multiplicative measure at most two, the coefficient bounds give finiteness in bounded degree, so shrinking positive minima force unbounded degree and strict decreases along a subsequence.
Below \(\log 2\) a minimizer at a strict decrease has unit leading and constant coefficients after exclusion of a removable zero root.
Additivity rules out a proper factorization, and Smyth's strict threshold \(e^\mu<\theta_0\), where \(\theta_0^3-\theta_0-1=0\) and \(\theta_0>1\), gives reciprocity on the tail.
Inversion has no fixed root, and the centered polynomial has a unique integral expansion in \(1,C_1,\ldots,C_N\).
For a root \(\alpha\) and \(L'=\mathbb Q(\alpha^n)\), all extensions of an embedding of \(L'\) give the same modulus of \(\alpha\).
Thus the relative norm \(\gamma\) of \(\alpha\) down to \(L'\) satisfies \(\mu=[L':\mathbb Q(\gamma)]m(\gamma)\).
A proper degree drop gives a lower-degree unit of positive measure at most \(\mu\), contradicting strictness even at equality.

For the stated input, a factorization of \(Q\) lifts, and the \(2N\) conjugate powers are distinct by the degree hypothesis and separability.
Equality of two traces would identify powers up to inversion, so the \(y_i\) are distinct and \(C_n(t)\) generates \(K\).
The multiplication matrix on the power basis gives integral \(M_n\) and its lifted roots give measure \(n\mu\).
In (6) monic division gives two triangular coefficient changes with diagonal one, and the powers through \(N-1\) span the required order.
The factor \(a_i-X\) in the substitution supplies the minus sign in (1).
The basis \(X^j C_n^b\) for \(0\le j<n\) has one monic element per degree.
It recovers integral \(E,D\) from integral \(QT\), and monic division by \(Q\) gives the reverse implication.
Evaluating at the \(y_i\) forces \(r=D(C_n(t))/M_n'(C_n(t))\) and then forces both outer polynomials by interpolation.
For a nonzero equation all these denominator values are nonzero.
The product in (1) gives the degree bound even with cancellation.
The identity \(QW_n=M_n(C_n)\) and invariance of Haar probability under the power map give \(m(W_n^\sharp)=(n-1)\mu\).
Dividing by \(W_n\) gives (2) since monomials have zero measure and the logarithmic zeros and poles are integrable even at coincident points.

### The two bounds

For \(\lvert\operatorname{lc}(QT)\rvert\ge2\) the leading coefficient survives lifting.
In the unit case the three evaluations of the affine expression give (9) with nonzero coefficients since the rotations are distinct.
The factors \(1-\zeta_j\zeta_kz^2\) have torsion zeros and the adjusted entries have constant one.
At \(\alpha_s\) the two other entries survive since \(D_n(y_s)\ne0\) and \(x(\zeta_i\alpha_s)=a_s\) for \(i\ne0\) would force torsion.
Any proportional pair in the full relation would make all three proportional, contradicting this evaluation.
Reversal shows that the normalized common divisor and quotients have algebraic integer coefficients, and uniqueness keeps them in the same field.
The removed divisor has nonnegative measure at every embedding.
The remaining nontorsion zero excludes zero cost in C978 v8 at relative degree one.
The sum at every embedding is bounded above by \(3m((QT)^\sharp)\), giving exactly the first threshold \(\min(\log 2,\epsilon_1/3)\) for \(n\ge3\).

For C933 v245 the denominator \(M_n^\sharp\) is monic, squarefree and integral with constant one and nontorsion roots.
The Laurent numerator is integral and the factor \(\beta^N(1-\beta^{-2})\) cancels against the derivative at each \(\beta=\alpha_i^{\pm n}\).
This factor is nonzero there, and \(D_n(y_i)=r_iM_n'(y_i)\ne0\) proves coprimality and gives residue \(r_i\).
The embedding average over \(\mathbb Q\) is a single logarithm and the two roots per trace give \(2\sum_i\lvert r_i\rvert\).
This gives (3) on \(0<n\mu\le1\), including the subtraction of four.
For real weights of one sign the leading term has modulus \(\sum_i\lvert r_i\rvert\), giving the additional subtraction of \(\log 2\) and divergence as claimed.

### Integral division and common weights

Interpolation of the remainder gives (7), whose matrix becomes unit triangular on reversing columns.
It identifies the trace dual of the order \(\mathcal A\) itself, and the even and odd powers give the asserted \(\Lambda_2\).
Evaluating the partial fractions at \(-X\) gives \((-1)^Nh(-X)\).
At the other two cubic preimages their difference contributes \((v-u)/((u-a_i)(v-a_i))\), giving (8) with its stated sign.
Writing \(M_{10}=h_1A-h_0B\), \(M_{20}=h_2A-h_0C\) and \(M_{21}=h_2B-h_1C\), the three coefficients over \(\mathbb Z[C_3]\) are \(M_{10}-3M_{21},-M_{20},M_{21}\).
This change is invertible modulo every \(b\ge1\).
Consequently coefficientwise division by \(b\) is equivalent to vanishing of every minor modulo \(b\), including all prime powers independently.

The separate conditions on \(1,t\) in (10) avoid division by two.
The Chebyshev product identity gives precisely the remaining central and pair conditions in both directions.
For degrees three and four the centers \(3,9,4,8\) modulo twelve eliminate \(2,10,5,7\) after the multiples vanish.
A center \(12m\) of nonzero residue modulo five loses an entry either at a multiple of five or by pairing with a zero at \(12m\pm3\).
The same pair condition kills the other entry, leaving only pairs about multiples of sixty.
Conversely an allowed neighbor forces the center to be \(0,\pm2\) modulo \(L\), and \(n\mid L\) with \(n\ge3\) excludes the latter two for a multiple of \(n\).
For \(H_L\) the interior offsets \(2\le e\le L-2\) vanish by induction from \(Lm-e=L(m-1)+(L-e)\).
These offsets are absent for \(L=3\).
This proves (11) in both directions.
For another degree \(n\), the residues \(60j\equiv\pm1\bmod n\) put an entry at a multiple of \(n\).
The residues \(\pm2\) put an entry next to such a multiple with the opposite neighbor at \(60j\pm3\), where the moment is zero.
Either constraint kills the pair about \(60j\).
Conversely these exhaust the possible violations, since pairs centered at \(60j\) already sum to zero.
This proves (12) even for coincident residue classes.

Projection to the \(X^{L-1}\) coefficient over \(\mathbb Z[Y]\) maps \(X^iQ\) to \(q_{L-1-i}\) plus terms with larger indices.
Successive elimination gives exactly \(I_L\), and the projection kernel maps onto \(H_L\).
The quotient in (4) is finite by full rank of \(\mathcal B_L\).
The ring class of \(1\) on the right corresponds additively to the class of \(t^{L-1}\) on the left.
Its order \(e_L\) kills the ring and is attained by a character since the value \(1/e_L\) extends across a generator of relative order \(s\) by solving \(sb=\phi(sw)\).
Every relation has coefficient on \(w\) divisible by \(s\), so the extension is well defined.
Rational lifts on the power basis and (7) identify character order with \(d(r)\).

For primitive \(h\) the denominator of \(h(t)/(bQ'(t))\) is exactly \(b\).
Linearity and (6) therefore give common division by \(b\) exactly when this weight lies in \(H_L^\vee\).
Taking \(b\) equal to the common content shows that the content divides \(e_L\).
In the reverse direction take a nonzero weight \(r=h(t)/(e_L Q'(t))\) whose character has order \(e_L\) with \(h\) integral of degree below \(N\).
A prime dividing both the content of \(h\) and \(e_L\) would lower the denominator.
Removing the content therefore retains divisibility by \(e_L\) for all cofactors at once.
This also covers \(e_L=1\).
All prime exponents of the maximum are thus attained simultaneously, and multiples of the character realize every divisor as an order.
For degree three the rational span is the full image of rational \(h\), and its integral points are exactly the image of \(\Lambda_3\) by the representation criterion.

### Reduction at a prime and the degree threshold

On the finite quotient, multiplication by \(p\) is invertible when \(p\nmid e_L\), and otherwise kills the nonzero class of \(e_L/p\).
Thus the reduction \(\mathbb F_p[Y]/(g)\) is nonzero exactly when \(p\mid e_L\).
Monicity keeps at least one reduced coefficient polynomial nonzero.
Modulo \(C_L(X)-b\) the remainder has coefficients \(\overline q_j(b)\) for \(0\le j<L\).
It vanishes exactly when \(b\) is a common root, which proves both directions with full multiplicities.
Indeed in characteristic \(p\) the Laurent identity gives \(C_{p^a h}=C_h^{p^a}\), and division still uses the entire monic polynomial.
Also \(g(C_L)\mid\overline Q\), hence \(L\deg g\le N\).
This residue field test detects prime divisibility, with higher valuations governed by the integral criterion.

If \(p\mid d(r)\), vanishing of the scaled functional on all of \(\mathcal A\) modulo \(p\) would reduce the denominator by \(p\).
Conversely lifting a nonzero annihilating functional to integers on the basis and dividing its representative by \(p\) gives a common weight of exact denominator \(p\).
For \(L=60\) the monic \(C_{59}\) extracts the quotient functional \(\lambda\).
The recurrence starting at \(C_{59}\) and \(C_{119}=C_{60}C_{59}-C_1\) gives \(v_j=-\lambda(S_{j-1})\) for \(j\ge1\).
The divided difference in (13) is polynomial and uses only \(g(Y)=0\), so repeated factors of \(g\) cause no inversion problem.
With \(b=\deg g>0\), the first \(b\) monic \(S_i\) form a basis, making \(\lambda\mapsto H\) injective and hence onto by dimension.
Conversely the recurrence from \(2b\) and \(v_0=0\) leave a numerator supported in positions \(1,\ldots,2b-1\).
The paired coefficients give a symmetric Laurent polynomial after centering, with basis \(1,C_1,\ldots,C_{b-1}\) even in characteristic two.
This reconstructs \(H\) and the unique functional, including for \(b=1\).
Odd extension gives the negative indices, and the finite state includes the index modulo the product of the added degrees.
This proves the exact test including an added degree equal to \(p\).

For each distinct added prime \(\ell\ge7\) different from \(p\), both the Fourier average and inversion of \(60\) modulo \(\ell\) are valid.
The nonzero proper function \(V\) has at least one pole and no pole at zero.
Substitution at \(\xi w\) preserves the local parameter \(1-z/w\) exactly, including when \(p\) divides the highest pole order.
Shifting the four vanishing moments gives powers \(0,1,3,4\).
The first two exclude one or two points, and three distinct points force \(m_2\ne0\) by the Vandermonde determinant.
The cubic recurrence then forces both elementary symmetric sums \(e_1,e_2\) to vanish, making the ratios simultaneously cube and \(\ell\)-th roots of unity.
This contradicts distinctness in every allowed characteristic.
Raising a product relation to the product of the other primes isolates each prime coordinate with an invertible exponent.
In one occupied product coset each occupied coordinate line has at least four points and fixing one coordinate preserves this property for the others.
Induction yields \(4^k\le2b\), since the reduced denominator has degree at most \(2b\).
Together with \(N\ge60b\) this requires \(N\ge60\lceil4^k/2\rceil\), giving \(60,120,480\) for \(k=0,1,2\).
Only distinct prime degrees outside the characteristic contribute to \(k\).
This necessary threshold leaves the sufficiency test to (12)–(13).

### Calibration, finite search and the remaining estimate

The alternating signs on the decreasing cosine grid give \(L-1\) distinct interior roots and monicity gives the remaining root above two.
The ratio \(B/\alpha=(1+\alpha^{-2L})/(1+\alpha^{-2(L-1)})\) is strictly below one, hence \(\alpha>B\ge3\).
A torsion root would force the integer norm of \(C_{L-1}\) at its trace to have modulus below one, hence to vanish, contradicting the backward recurrence.
Gauss's lemma makes the monic rational factors integral, so a factor without the unique exterior root would have zero measure and a torsion root by Kronecker since its constant term is nonzero.
For every power the simple exterior root rules out a field index greater than one by multiplicity in the characteristic polynomial.
Reduction modulo \(B\) through \(C_{L/n}(C_n)\) leaves degree at most \(L-n+1\le L-2\), giving the required integral traces by (7).
Pairing with \(t^{L-1}\) gives \(1/B\).
The two cubic evaluations cancel \(C_L\), and \(L-1\equiv-1\bmod3\) gives the negative sign and lift \(-(z^{2L-2}-1)/(z^2-1)\) of measure zero.

Each Graeffe step squares the leading coefficient and squares every root with its multiplicity, adding multiplicities at collisions.
After \(s\) steps the degree is unchanged and the logarithmic measure is multiplied by \(K_0\).
The circle supremum and the product of the linear factor lengths give the two length inequalities also for constants.
The initial candidate and every improvement for either objective have measure at most \(\log(B_0)/K_0\).
The degree bound \(4N-4\) thus gives the stated finite integer box.
A reciprocal integer polynomial of even degree with nonzero constant term recovers its integral trace uniquely after centering.
The two outer degree tests and the vanishing \(X^2\) coefficient of \(QT\) over \(\mathbb Z[C_3]\) give exactly the nonzero image by the converse already checked.
Both minima are attained, and applying the length inequalities after iteration gives error at most \(4(N-1)\log(2)/K_0\), tending to zero since \(K_0\ge N^2\).
Equation (2) subtracts \(2\mu\) from the cubic cost to give the signed integral.
Consequently the liminf condition is equivalent to the claimed subsequence condition, which would contradict (3) on a shrinking sequence.
The arithmetic conditions for shared weights provide no such upper estimate over the full cubic lattice.

### Evidence and limits

I found the cited local source evidence adequate at the uses identified below.
I accepted the recorded normalization, centered Jensen formula, primitive product property, Kronecker criterion with multiplicities and strict reciprocity theorem at their indicated scopes.
The interpolation and Graeffe calculations are also proved locally, and the monogenic different formula serves only as a comparison.
I made no new inspection of the original source proofs.

I checked the fixed selections and relevant findings for C933 v35, C1019 v1, C978 v8 and C933 v245.
I compared the text before assessment history with one final line feed against the reviewed digests.
C933 v35 matches R1890, C1019 v1 matches both R3113 and R3114, C978 v8 matches R2671 and C933 v245 matches R2921.
R2671 required the later extraction in C978 v7.
The extraction and simultaneous substitutions selected there have the same mathematical text digest in R2670 and R2671, and the v8 decision explicitly resolves that condition.
I used these inputs at the inspected interfaces without repeating the full proofs of the upstream estimates.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1019 v4 context](../../claims/Yin_C_G1019_v4.md#origin) | I distinguished the stated recovery question from its motivating examples. |
| [Finding](#finding) | [C1019 v4 statement](../../claims/Yin_C_G1019_v4.md#statement) | I checked the hypotheses, normalizations, degree restrictions, assertions (1)–(5) and the scope of the tests. |
| [Finding](#finding) | [Outer polynomials](../../claims/Yin_C_G1019_v4.md#representation) | I checked the distinct power images, trace integrality, unique converse and logarithmic identity. |
| [Finding](#finding) | [Trace dual and divided difference](../../claims/Yin_C_G1019_v4.md#cubic) | I checked (7), the quadratic sign, (8) and the three congruences over arbitrary integer moduli. |
| [Finding](#finding) | [Three rotations](../../claims/Yin_C_G1019_v4.md#rotation) | I checked (9), the common divisor, the surviving zero and uniformity over embeddings. |
| [Finding](#finding) | [Absolute residues](../../claims/Yin_C_G1019_v4.md#residues) | I checked the Laurent numerator, both roots over each trace and the one-sign inference. |
| [Finding](#finding) | [Moment conditions](../../claims/Yin_C_G1019_v4.md#progressions) | I checked both directions of (10)–(12), including the two initial values. |
| [Finding](#finding) | [Integral division](../../claims/Yin_C_G1019_v4.md#saturation) | I checked the additive quotient, exact exponent, primitive content, saturation and complete fibers with multiplicities. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G1019_v4.md#recurrence) | I checked the lift of functionals, both directions of (13), the initial conditions and the finite test. |
| [Finding](#finding) | [Independent primes](../../claims/Yin_C_G1019_v4.md#degree) | I checked (14), maximal pole coefficients, the four-point bound and the count in (5). |
| [Finding](#finding) | [Calibration](../../claims/Yin_C_G1019_v4.md#calibration) | I checked irreducibility, degree under every power, the exact denominator and zero cubic cost. |
| [Finding](#finding) | [Cubic minimum](../../claims/Yin_C_G1019_v4.md#finite) | I checked both minima, the integer cutoff, image recognition and (15). |
| [Finding](#finding) | [Signed estimate](../../claims/Yin_C_G1019_v4.md#scope) | I checked the equivalence along shrinking records and the precise missing estimate. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and unrestricted alternatives for context only. |
| [Finding](#finding) | [C345 v952](../../claims/Yin_C_G0345_v952.md#statement) | I checked the monic lift and the normalization of the trace polynomials. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict record definition (9), bounded degree finiteness, reciprocity and the norm descent. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the selection of the strict record reduction and its review. |
| [Finding](#finding) | [C1019 v1 records](../../claims/Yin_C_G1019_v1.md#records) | I checked the integral trace conversion on the reciprocal tail. |
| [Finding](#finding) | [C1019 v1 decision](../../claims/Yin_C_G1019_v1.md#decision-fixed-point-gap) | I checked the selected support for the record conversion. |
| [Finding](#finding) | [C1019 v1 context](../../claims/Yin_C_G1019_v1.md#scope) | I checked the distinction between an equation and divisibility by the prescribed factor. |
| [Finding](#finding) | [C1019 v1 rotations](../../claims/Yin_C_G1019_v1.md#rotation) | I compared the rotation argument as motivation for (9). |
| [Finding](#finding) | [C1019 v2 comparison](../../claims/Yin_C_G1019_v2.md#statement) | I checked the role of the shifted quadratic as context for polynomial recovery. |
| [Finding](#finding) | [C978 v8 gap](../../claims/Yin_C_G0978_v8.md#statement) | I checked the hypotheses and zero alternative of (1) at relative degree one. |
| [Finding](#finding) | [C978 v8 common factors](../../claims/Yin_C_G0978_v8.md#scope) | I checked descent of the normalized gcd and quotients and the torsion conclusion. |
| [Finding](#finding) | [C978 v8 decision](../../claims/Yin_C_G0978_v8.md#decision-gap) | I checked the adopted threshold and the qualification concerning v7. |
| [Finding](#finding) | [C978 v7 extraction](../../claims/Yin_C_G0978_v7.md#statement) | I checked the exact rank increase used in the qualification of R2671. |
| [Finding](#finding) | [C978 v7 substitutions](../../claims/Yin_C_G0978_v7.md#cone) | I checked the scope of the simultaneous substitutions in that qualification. |
| [Finding](#finding) | [C978 v7 decision](../../claims/Yin_C_G0978_v7.md#decision-increase) | I checked selection of the reviewed extraction. |
| [Finding](#finding) | [C933 v245](../../claims/Yin_C_G0933_v245.md#statement) | I checked (1)–(2) for squarefree nontorsion units, the measure interval and the embedding average. |
| [Finding](#finding) | [C933 v245 residue product](../../claims/Yin_C_G0933_v245.md#conclusion) | I checked the product argument for the passage to absolute residues. |
| [Finding](#finding) | [C933 v245 decision](../../claims/Yin_C_G0933_v245.md#decision-all-squarefree-nontorsion) | I checked the selection of the uniform estimate and its review. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability in the v1 preprint, §1, pages 1–2. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the derivation with the leading coefficient and all multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the boundary zeros in Part I, §1.2, pages 3–4. |
| [Finding](#finding) | [Nat26 interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | I checked the distinct complex nodes in DLMF 1.2.8, equations (3.3.1)–(3.3.2). |
| [Finding](#finding) | [Sut19 comparison](../literature/Sut19/readme.md#power-basis) | I checked the integral closure hypothesis in Lecture 12, Proposition 12.23, page 9. |
| [Finding](#finding) | [Hun74 contents](../literature/Hun74/readme.md#primitive-products) | I checked primitivity over the integers in Lemma III.6.11, pages 162–163. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the v2 statement on page 322 with multiplicities and nonzero constant term. |
| [Finding](#finding) | [MV226 U001](../literature/MV226/Yin_U001.md#mv226-graeffe-transform) | I checked the exact transform and coefficient estimates in version 1.0 at 25cfec7, §2(a)–(g). |
| [Finding](#finding) | [Smy71 U001 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict inequality on printed page 169 used in the record reduction. |
| [Finding](#finding) | [Smy71 U001 coverage](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope and endpoint qualification of the inspection of pages 169–175. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the strict minima and norm descent coverage for C933 v35. |
| [Finding](#finding) | [R3113](Yin_R_G3113_v1.md#finding) | I checked the reciprocal record conversion in C1019 v1. |
| [Finding](#finding) | [R3114](Yin_R_G3114_v1.md#finding) | I checked the second review of the same trace conversion. |
| [Finding](#finding) | [R2671](Yin_R_G2671_v1.md#finding) | I checked the gap, the common divisor and the condition on C978 v7. |
| [Finding](#finding) | [R2670](Yin_R_G2670_v1.md#finding) | I checked coverage of that same extraction and simultaneous substitutions. |
| [Finding](#finding) | [R2921](Yin_R_G2921_v1.md#finding) | I checked the uniform range and absolute residue conclusion for C933 v245. |
