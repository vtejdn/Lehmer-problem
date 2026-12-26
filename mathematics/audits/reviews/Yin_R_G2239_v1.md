---
author: Yin
---

# Integral interpolation in the divisible group of conjugates, C904 v297

## Finding

At 2026-12-26T21:24 UTC I completed an independent review for Sheng Yin of the entire [working candidate](../../claims/Yin_C_G0904_v297.md#statement), including all four conclusions, the converses and the limits of the comparison.
The reviewed file had 31,867 bytes and SHA-256 `B7A85DD912012C3AB64643D32F2F8D6187EE71BA1DE6E0D80819BF86F62CFC9C`.
Sheng Yin is the human record author.
I was the Codex reviewer in a fresh isolated context and took no part in developing the proof.

**I found no mathematical gap in (1)–(14) at the stated scopes.**
Under (2) the argument gives a common scalar and one rational exponent per set, with the divisibility and uniform growth bounds on the reduced denominators.
The additional conditions in part 2 suffice for equality of the exponents.
In particular, the argument allows an unbounded denominator in the original presentation and a common factor of arbitrarily large height.

I read the candidate and the relevant mathematical bodies first.
While checking the height convention I also saw the Smy08 U001 source inspection summary during the first pass.
I formed my initial mathematical findings before checking the fixed input selections and their project review findings.
I used no development dialogue, author defense, draft or earlier verdict on v297.

### Strict records, signs and degree

Strict decrease excludes zero roots and proper factorization by additivity and nonnegativity of total logarithmic measure.
The coefficient bound at \(M(P)\le2\) gives \(d\to\infty\), and \(1<M(P)=e^\mu<2\) forces the nonzero constant coefficient to have modulus one.
Smyth's threshold applies eventually to the nontorsion algebraic integer, giving reciprocity and \(P(0)=1\).
For \(K=\mathbb Q(a)\) and \(J=\mathbb Q(a^n)\), \(n>0\), the extensions of any embedding of \(J\) give the same modulus on \(a\).
Thus the positive logarithms add on taking the relative norm, and
\[
  \mu=[J:\mathbb Q(N_{K/J}a)]\,m(N_{K/J}a).
\]
A proper \(J\) contradicts strict decrease even at equality of measures.
Consequently no two distinct roots have torsion quotient, and torsion product identifies inverse partners by applying the quotient test to the inverse.
Every nonzero integral power has degree \(d\), with negative exponents covered by inversion.

Compression therefore leaves degree \(d\) and two roots per label.
The range of C345 v966 includes \(\mu\le1\) eventually because its loss in the exponent is \(o(\log d)\).
As a check on the exponent 36, two representatives on distinct labels of one block are independent, since a dependence would give equal absolute exponents by their common positive height.
Their joint degree is at most \(2d(b-1)\) since the first image fixes the image block.
AV12 with two numbers gives \(b-1\gg d/(\mu^2\log^{36}(3d))\).
In particular \(u\ll\log^{36}(3d)\) and all the spare labels required in the proof exist.

A lift on the roots of a supported label three-cycle has fourth power inducing that cycle with no movement on the fixed labels.
In the even inversion case the three transport signs of this power multiply to one, so even flips at the negative targets give a pure cycle in any prescribed orientation.
Allowing those choices generates the double flips by the conjugation identity in v297, without using a single flip as an automorphism.
In the other case the intrinsic halves of C345 v274 give pure cycles, and \(h(\beta_B)\le b\mu/d\) and \(\deg\beta_B\le2u<d\) force torsion by strict decrease.
The \(u\) disjoint constant vectors account for the full relation space by the rank assertion.
The map \((\mathcal M/\mu_\infty)\otimes_{\mathbb Z}\mathbb Q\to V\) is onto since each element has a power in \(\mathcal M\), and injectivity follows by clearing denominators and testing for torsion.

Double flips away from a specified label kill every other coordinate of a stabilizer invariant in the first case.
In the oriented case the zero-sum representative is unique, and the stabilizer makes its entries equal off the distinguished position within that block and constant on every other block.
This gives precisely the line \(\mathbb Q\cdot[a]\), and the full invariant space is zero.
Cycles avoiding three labels still act transitively on the remainder of each set, including both signs in the first case by the same double flips.
For any nonzero class a nonconstant block has at least \(\binom bj\ge b\) images by moving a level set of multiplicity \(0<j<b\), with parity corrected inside it or its complement.
A nonzero constant block in the free case has at least \(\binom b2\) images by flips.
Every automorphism of the splitting field extends to the algebraic closure, so the degree of an actual representative of that class is at least \(b\).

### The two norm comparisons

In a field containing the data the Lagrange remainder gives \(t_j=\sum_a a^jy_a/P'(a)\) as the coefficients at infinity of \(F_0/P\).
Monicity makes the expansion of \(1/P\) integral at infinity.
Conversely, the polynomial part after multiplication by \(P\) recovers \(F_0\) using only \(0\le j<d\), which proves the moment criterion over that field.
All radicals here and their inverses are integral by monicity applied to powers that are units.
Evaluation embeds the quotient by \(P\) over \(\mathcal O_E\) in \(\prod_{a\in R}E\).
After extension of scalars to the field \(E\) containing both roots and coefficients, evaluation is an isomorphism, so the multiplication determinant is the product of the values.
A unit determinant makes the inverse integral in the power basis by the adjugate.
This justifies division of interpolated unit tuples, coefficient translation and normalization by one \(y_a\).
The normalization takes place before any height bound on an individual value is used.

For a nontorsion \(z\) in (9), put \(A_j=\max(1,|z_j|)\).
For \(i\ne j\) the reflected separation gives
\[
 \log|1-tw_i\overline{w_j}|
 \ge \tfrac12\log t+\log|z_i-z_j|-\log A_i-\log A_j .
\]
The mixed inside and outside case gives equality in the separation before damping, and the other cases use the disk identity after reflection if required.
The ordered sum of the difference logs is the log absolute discriminant of a monic integral minimal polynomial and is nonnegative.
The diagonal costs \(L_t/D\) after normalization.
The absolutely convergent logarithm series therefore bounds the entire weighted sum of squares in v297, with height cost \(2(D-1)h(z)/D\).
Using \(|1-z_j|=A_j|1-w_j|\), damping once more and applying Cauchy–Schwarz with total weight \(L_t\) gives the displayed upper bound on \(\lambda(1-z)\).
Integrality gives its lower bound.

After multiplication by \(u\) the upper bound is at most
\[
 11u\tau+uL_t/\sqrt b+u\sqrt{21\tau L_t}.
\]
For fixed \(c_0\) the middle term tends to zero.
The other terms tend uniformly to zero as \(c_0\downarrow0\) since \(L_t/\log(2u)=O(1+\log(1/c_0))\) for \(u\ge1\).
This gives (9) in the required order of choices.
For \(a/c\) the height is at most \(2\mu/d=o(\tau)\), and \(\lambda(c)=0\).
The uniform \(o(1)\) in C904 v295 also follows here by taking \(1-t=b^{-1/2}\) in the same bound for these quotients.

Monic division by all vanishing factors at once requires no coprimality of the difference ideals.
At an exceptional root the full row has weight \(\lambda(P'(a))=d^{-1}\log|\operatorname{disc}P|\) by transitivity.
Even deleting eleven terms at cost \(11/(1000u)\) leaves a limiting lower bound at least \(2+\log(\pi/4)-11/1000>1+\log2\), contradicting the upper bound for a nonzero difference from one at height at most one.
Normalized log norms are unchanged by extension, including when the coefficient field grows.

Equality in every translated coloring gives an invariant partition into unions of the original sets.
One may choose a different separating translate for each outside set, since its full weight is preserved under simultaneous transport.
The upper bound is \(2u\cdot7/(1000u)\).
For \(l>1\) blocks the ordered cross product in C904 v296 gives row weight
\(\log|\operatorname{disc}J|/l+2\log I/d\), with \(I=[\mathcal O_J[a]:\mathbb Z[a]]\ge1\).
The sign of the index follows from passage to the power sublattice.
Minkowski's bound, counting complex pairs and using \(l^l/l!\ge2^{\lfloor l/2\rfloor}\), gives at least \((2/3)\log2+\log(\pi/4)>14/1000\).
This rules out a second color even when the initial coloring has no Galois invariance.

### Two supports in a common radical field

I tested the construction without assuming any independence of the Kummer extensions.
Fix the same finite normal \(E\) for all the lifts at a given record.
Normality gives surjectivity of restriction to the splitting field.
For the inverse image \(H_5\) of the supported pure \(A_5\) on five labels, both derived groups \(H_5'\) and \(H_5''\) still map onto \(A_5\).
Indeed the indicated commutator of double transpositions gives a three-cycle, its even conjugates exhaust the three-cycles, and these generate \(A_5\).
The action on \(\boldsymbol\mu(E)\) is abelian, so \(H_5'\) fixes it.
At each outside label the map \(s\mapsto s(X_i)/X_i\) is then a character of \(H_5'\) into \(\mu_N\).
Even correlated nontrivial characters are all trivial on \(H_5''\).

Write \(Y_i=X_i^{\pm1}\) according to the seven chosen representatives.
Use the second derived subgroups for labels \(1,2,3,4,5\) and \(1,2,3,6,7\), respectively.
The chosen lift of \((12)(45)\) fixes \(Y_6,Y_7\) and torsion, and that of \((23)(67)\) fixes \(Y_4,Y_5\) and torsion.
Each auxiliary pair generates with torsion a subgroup preserved by both lifts on which one acts trivially.
On \(Y_1Y_2Y_3\) the two multipliers are in \(\mu_N\) and fixed by both lifts.
Hence the commutator fixes all outside radicals and the exact triple product, while inducing the desired cycle up to inversion.
This argument imposes no order-three requirement on the lift in the entire field \(E\).

For a monomial in the \(Y_i\) times torsion, the numerator exponents minus their cyclic transport in \(z/gz\) are supported on the triple.
A vanishing class forces these differences to vanish, since three labels omit a position even in the oriented quotient.
The three exponents are then equal and the fixed product cancels exactly, proving (11).
In particular neither a nonreal \(\beta_B\) nor a choice of its radical leaves a residual multiplier.

For a fixed \(g\) and an input \(a\) off its support, \(z_a=y_a/g(y_a)\) belongs to the subgroup generated by its three radicals and torsion.
Every chosen lift on a disjoint triple fixes that value, even if it moves the input \(a\).
Outside the union of the two supports the tuple \(z/(h_1z)\) is therefore one.
Its heights are at most \(4H\le1\), so the twelve-root comparison makes it identically one.
This gives \(z_{h_1a}=h_1(z_a)=z_a\) off the first support and hence a constant \(z_C\) there in each set.
No commutation of the two field automorphisms on arbitrary coefficients is needed.

For two distinct constants take unmoved \(a,c\) in the two sets.
The quotient \(z_C/z_D=(y_a/y_c)/g(y_a/y_c)\) has height at most \(4H\), so (11) excludes torsion and (9) applies.
Subtracting \(z_D\) from the interpolant of \(z\) gives zeros at all unmoved inputs of \(D\).
Their row weight is therefore at most \(\lambda(z_C-z_D)=\lambda(1-z_C/z_D)\le1/(1000u)\).
Adding back at most six roots gives (10), and the sum over the full second set is invariant on the first by \(G_0\).
The partition argument gives a single \(z_*\).
Dividing by it leaves at most six exceptional entries of height at most \(4H\), proving (12) also at moved inputs.

### Exponents and descent of actual ratios

In \(V\) the translation term in (12) is identical for every set average.
Differences of averages are invariant and vanish.
Subtracting the common average \(v_0\) gives equivariance, so the stabilizer line and transitivity give one \(r_C\) per set.
In \(N(v_a-v_c)\) use two distinct labels with the same orientation and subtract a spare coordinate from the coordinate at \(a\).
This gives \(\pm Nr_C\) integrally and kills the possible block constant, so \(q_C\mid N\).
This proves integrality for \(\mathcal M\) by choosing \(N=1\).

The formula for \(\Gamma\) uses only integral powers in \(E\) and represents \(v_0\).
At an unmoved input \(t_a=y_a/\Gamma\) is fixed by the lift because it is a power of the corresponding radical times torsion.
Thus \(z_*=\Gamma/g(\Gamma)\), giving (13) everywhere.
The torsion value \(t_a^{q_C}a^{-p_C}\) is fixed as a scalar by the lifts and hence constant on \(C\).
At each embedding the logarithms in a set sum to zero by pairing or by \(|\sigma\beta_B|=1\).
Convexity of the positive part before averaging embeddings gives the claimed lower bound on the average of \(h(a/c)\).
Taking powers in (4) gives \(h(y_a/y_c)=|r_C|h(a/c)\) within the set and \(h(t_a)=|r_C|\mu/d\le H\), also for a negative or zero exponent.

For arbitrary \(\sigma\), \(\sigma X(\sigma^{-1}a)/X(a)\in\mu_N\) since the two \(N\)-th powers coincide.
Hence \(l_a=\sigma(t_{\sigma^{-1}a})/t_a\) is a power of \(X(a)\) times torsion and has height at most \(2H\).
For any chosen lift \(g\), \(l/(g l)\) is one off its six moved roots and has heights at most \(4H\).
The integral comparison gives equivariance of \(l\) without having to conjugate \(g\) into the chosen list of lifts.
If \(\sigma C=C\), all the \(l_a\) there are torsion by their class formula, so equivariance makes them equal.
In particular \(l_{\sigma a}=l_{\sigma c}\) gives (14) with the torsion factors included.

The ordered pair stabilizer preserves \(C\), so its fixed field in \(E\) contains \(t_a/t_c\) and equals \(\mathbb Q(a,c)\).
The point stabilizer permutes all \(c\in C\), putting \(\prod_{c\in C}(t_a/t_c)\) in \(\mathbb Q(a)\) with class \(|C|r_C[a]\).
When \(a^{-1}\in C\) the inverse-pair ratio gives \(2r_C[a]\) in that field.
If \(\rho\in\mathbb Q(a)^\times\) has class \(s[a]\) for nonintegral \(s\), dividing it by \(a^{\lfloor s\rfloor}\) leaves positive height \((s-\lfloor s\rfloor)\mu/d\) in degree at most \(d\).
Even a competitor of degree exactly \(d\) contradicts the record minimum.
This proves both divisibilities including the restriction \(q_C\mid2\) in the even inversion case.

### Uniform control and comparison

With \(ep_C+fq_C=1\), cancellation of the same \(\eta_C\) gives the exact equation
\[
  s_j^{q_C}=a_j/a_0,\qquad s_j\in\mathbb Q(a_j,a_0).
\]
Thus large Bézout coefficients cost nothing in the resulting height.
For \(p_C=0\) take \(q_C=1,\ e=0,\ f=1\).
A multiplicative relation up to torsion raised to \(q_C\) has coefficients \(m_j\) on the \(k\) separate labels and \(-\sum_jm_j\) on the base label, with signs adjusted for inverses.
Since \(k+1<b\), a spare coordinate forces every coefficient to vanish even modulo the block constants.
This is absolute multiplicative independence for each tuple, unaffected by changing the containing field.

The common field of the \(k+1\) actual roots has degree at most \(d^{k+1}\) by the tower law and contains the \(s_j\) themselves.
The decreasing lower bound of AV12, Corollary 1.6, applies to the product of their individual absolute logarithmic heights, each at most \(2\mu/(dq_C)\).
Taking the \(k\)-th root of the comparison yields
\[
 q_C\le 2\mu\, d^{1/k}
       \big(1050 k^5\log(3d^{k+1})\big)^{k(k+1)^2}.
\]
The right side is independent of \(C,E,N\).
For each fixed \(k\ge2\) it gives a limsup at most \(1/k\) for the logarithmic exponent of the maximum denominator.
Only then is \(k\) increased, proving (5) without asserting bounded denominators in the oriented case.

For unequal exponents the test against \(D\) uses only \(q_D\).
At \(a\in C\) the test value has nonzero class \(q_D(r_C-r_D)[a]\) and height at most \(2q_D H\le4\tau\), and it is one on all of \(D\).
Monic division and (9) give the required row estimate for the exponent coloring.
The condition \(H\max_C q_C\le2\tau\) follows under (2) when all denominators divide two, including the integer case.
For fixed \(\delta>0\), \(H\le d^{-\delta}\) first implies (2) by the bound on \(u\).
One can then apply (5), which gives \(u^2\log(2u)\max_C q_C=d^{o(1)}\) and hence the comparison condition.
Once the exponent is common, integral tuple operations give (6).

### Real signs and the two tensor tests

For signed products the normalization and \(\Gamma\) stay in the signed group.
A torsion monomial has zero exponent vector in the free case and integer multiples of the whole-block vectors in the oriented case.
With a real root, complex conjugation preserves the half containing that root and hence fixes its product.
That product is a sign, and transitivity gives signs for all halves.
This is the step requiring realness to exclude nonreal block torsion.
The residual interpolated signs must be constant by C904 v296, since the order generated by the real root excludes \(i\).
This gives (7) for all the indicated records, including Salem records.

For a common exponent \(p/q\) and at most eight sets, take \(ep+fq=1\).
Then \(W_a=t_a^e a^f\) satisfies \(W_a^q=\eta_C^e a\) and \((\sigma W)/W=l^e\).
All \(l_a\) are now torsion even when \(\sigma\) exchanges sets, so the preceding equivariance makes every column quotient constant within each set.
Take \(K=\mathbb Q(a_0)\) and expand an interpolant of \(W\) in the power basis and an integral basis of \(\mathcal O_E\), giving the integral coefficient matrix \(A\).
With the two invertible embedding matrices the table is \(T=M_K A M_E^{\mathsf T}\), whose entry at \(a,\sigma\) is \(\sigma(W_{\sigma^{-1}a})\).
The embeddings run independently over \(\mathbb Q\) even though \(K\subseteq E\).
Dividing each row by \(W_a\ne0\) preserves complex rank and gives at most eight distinct rows, so the rational rank of \(A\) is at most eight.
For the norm one uses the **undivided** table.
Every entry in row \(a\) has modulus \(|a|^{1/q}\), giving \(\|W\|^2=d^{-1}\sum_a|a|^{2/q}\le e^{2\mu}\to1\).

Both integral lattices have minimum at least one by the norm of a nonzero algebraic integer.
The projection estimate of C904 v296 gives Gram determinant at least \((3/4)^{r(r-1)/2}\) in each rank-\(r\) factor.
The trace inequality then gives squared length at least \(r(3/4)^{r-1}\), whose minimum on \(2\le r\le8\) is \(2187/2048>1\).
Rank one yields integral factors by taking a basis of the integral column subgroup.
Their product at the identity is a unit, so both factors are units.
The constant row modulus and the norm of the second factor force every conjugate of that factor to have modulus one.
Bounded coefficients for the powers give torsion, so the first factor in \(K\) has class \([a_0]/q\) and strict minimality forces \(q=1\).

The residual tuple \(t_a a^{-p}\) has the same column-quotient property and squared norm one.
The second rank-one calculation gives torsion in both factors by using the column moduli as well.
The first factor belongs to the order \(\mathbb Z[a_0]\), giving (8) after absorption of the second into the scalar.
Any real embedding forces this root of unity to be a sign.
Restoring the original common unit preserves the stated scalar type, with the indicated adjustment if an extra unit outside \(\mathcal D\) was removed.
For the converses, \(-(P(X)-1)/X\) represents \(X^{-1}\) modulo \(P\), and the root of unity in (8) has an integer polynomial representative.
These constructions give interpolation for every integral power, without imposing a height bound on the resulting data.

### Source evidence and limits

I checked the selected proved inputs at the fixed C versions below and compared the relevant prior findings only at their indicated uses.
The mathematical texts of C933 v35, C345 v979 and C904 v271 and v295 through their last sentence with one final newline match the corresponding review digests.
C345 v966 and C904 v296 differ from the digests in R2187–R2188 and R2236–R2237 respectively.
I checked the current passages directly.
In v966 the witness \(C_2\) is fixed first, and in the range \(\mu<1\) the loss in (6) there is only \(C_2\log(2\log(3d))\).
I used the established alternating action at its stated scope.
In v296 I checked the cross product, the volume bound, the sign classification and the lattice calculation.
For the sign cutoff the cross product divides a power of two and strict averaging gives \(|\operatorname{disc}J|=2^e\) with \(e\le2l-1\).
The four lower bounds \(405,821,2130,4355\) for the square root in degrees nine through twelve follow with \(157/200\) in place of \(\pi/4\).
The first two squares exceed \(2^{17},2^{19}\), the next two bounds exceed \(2^{11},2^{12}\), and the successive ratio of the lower estimates for \(|\operatorname{disc}J|/4^l\) thereafter is at least \((157/800)(12/5)^2>1\) using \(2r_2\le l\).
The current Sutherland reference supplies the discriminant attribution queried in both earlier findings.

I found adequate source evidence for the uses below.
I accepted the recorded external statements at their checked edition, hypotheses and normalization, including the product inequality on printed p. 359 of AV12.
I did not re-audit the original source proofs or the entire earlier classification of permutation groups.
The sparse product comparison and periodic construction in v295 and the motivation in S28 supply no premise for the new rigidity argument.

The proof leaves equality of the exponents open for general oriented radicals under (2) alone and does not establish (8) for arbitrary torsion with more than eight sets.
The identity assignment \(y_a=a\) has \(H\le2\mu/d\) and satisfies (1)–(2) eventually along every sequence in the hypotheses.
There is no nonvanishing or energy conclusion for a periodic return and no inference about arbitrary units beyond the common-factor qualification.
This intermediate review makes no Task decision and establishes neither alternative of the unrestricted Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0904_v297.md#origin) | Distinguish motivation and the earlier sparse comparison from proof inputs. |
| [Finding](#finding) | [Common exponent theorem](../../claims/Yin_C_G0904_v297.md#statement) | Whole statement, normalization, hypotheses, uniformity, (1)–(8) and both converses. |
| [Finding](#finding) | [Blocks and exponents](../../claims/Yin_C_G0904_v297.md#inputs) | Actual labels, supported actions, torsion relations and stabilizer invariants. |
| [Finding](#finding) | [Small differences](../../claims/Yin_C_G0904_v297.md#small) | Degree of a radical class, reflected logarithm estimate and uniform choice in (9). |
| [Finding](#finding) | [Invariant partition](../../claims/Yin_C_G0904_v297.md#partition) | Translated color tests, complete outside rows and discriminant comparison (10). |
| [Finding](#finding) | [Integral operations](../../claims/Yin_C_G0904_v297.md#integral) | Moment criterion, unit inversion, coefficient conjugation and twelve exceptions. |
| [Finding](#finding) | [Three-cycle lifts](../../claims/Yin_C_G0904_v297.md#lifts) | Two derived groups, the four auxiliary labels, fixed product and (11). |
| [Finding](#finding) | [Two differences](../../claims/Yin_C_G0904_v297.md#double) | Disjoint supports, exact torsion exclusion, transport of rows and (12). |
| [Finding](#finding) | [Common scalar](../../claims/Yin_C_G0904_v297.md#linear) | Average, integral coordinates, (13), torsion per set and absolute height in (3). |
| [Finding](#finding) | [Pair fields](../../claims/Yin_C_G0904_v297.md#ratios) | Equivariance of the quotient, (14), exact fixed fields and both divisibilities. |
| [Finding](#finding) | [All denominators](../../claims/Yin_C_G0904_v297.md#denominators) | Independent ratios in a varying joint field and the order of limits in (5). |
| [Finding](#finding) | [Different sets](../../claims/Yin_C_G0904_v297.md#common) | One denominator per comparison, the four sufficient conditions and (6). |
| [Finding](#finding) | [Real conjugate](../../claims/Yin_C_G0904_v297.md#real) | Signed scalar, realness of every oriented product, sign classification and converse. |
| [Finding](#finding) | [At most eight sets](../../claims/Yin_C_G0904_v297.md#eight) | Independent embeddings, integral rank one twice, saturation, (8) and converse. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0904_v297.md#scope) | Identity assignment, remaining torsion and radical cases, and periodic limitation. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Minimality through degree \(d\), strict decrease, reciprocity and the relative norm argument for every positive power. |
| [Finding](#finding) | [C345 v966 blocks](../../claims/Yin_C_G0345_v966.md#statement) | Bounded measure in (1), unchanged compression, the minimal blocks and (2)–(3). |
| [Finding](#finding) | [C345 v966 degree count](../../claims/Yin_C_G0345_v966.md#suborbits) | Two-label count and the order of constants for the growth bound. |
| [Finding](#finding) | [C345 v966 alternating factors](../../claims/Yin_C_G0345_v966.md#product) | Unique partition and independent factors on labels. |
| [Finding](#finding) | [C345 v274 alternatives](../../claims/Yin_C_G0345_v274.md#statement) | Dichotomy and rank at a least-degree witness. |
| [Finding](#finding) | [C345 v274 supported cycles](../../claims/Yin_C_G0345_v274.md#cycles) | Sign kernel, intrinsic halves and Galois transport. |
| [Finding](#finding) | [C345 v274 relative product](../../claims/Yin_C_G0345_v274.md#fields) | Degree at most twice the block count, measure comparison and relations. |
| [Finding](#finding) | [C345 v979 powers](../../claims/Yin_C_G0345_v979.md#spectrum) | Exponent arithmetic in a root field, specialized directly by the record minimum. |
| [Finding](#finding) | [C904 v271 reflection](../../claims/Yin_C_G0904_v271.md#phases) | Ordered-pair estimate and the full series before the choice of damping parameter. |
| [Finding](#finding) | [C904 v295 conventions](../../claims/Yin_C_G0904_v295.md#statement) | Definition of the moments, labels and sets. |
| [Finding](#finding) | [C904 v295 interpolation](../../claims/Yin_C_G0904_v295.md#moments) | Formal expansion and monic division in a field containing the data. |
| [Finding](#finding) | [C904 v295 permutations](../../claims/Yin_C_G0904_v295.md#actions) | Root actions for both sign cases and arbitrary representatives where permitted. |
| [Finding](#finding) | [C904 v295 full row](../../claims/Yin_C_G0904_v295.md#norm) | Uniform weights, discriminant lower bound and monic divisibility in (6)–(10). |
| [Finding](#finding) | [C904 v295 sparse products](../../claims/Yin_C_G0904_v295.md#products) | Comparison only, with no bound on label occurrence assumed in v297. |
| [Finding](#finding) | [C904 v295 periodic scope](../../claims/Yin_C_G0904_v295.md#periodic) | Limits of interpolation before descent, used only for the final scope statement. |
| [Finding](#finding) | [C904 v296 signs](../../claims/Yin_C_G0904_v296.md#statement) | Classification with algebraic integer coefficients and exclusion of a nonconstant real case. |
| [Finding](#finding) | [C904 v296 translates](../../claims/Yin_C_G0904_v296.md#products) | Strict averaging and the fact that each cross difference divides two for realizable signs. |
| [Finding](#finding) | [C904 v296 invariant partitions](../../claims/Yin_C_G0904_v296.md#cross) | Identity (4) for arbitrary invariant partitions with the squared index. |
| [Finding](#finding) | [C904 v296 field discriminant](../../claims/Yin_C_G0904_v296.md#degree) | Minkowski bound (6) for arbitrary degrees and the separate cutoff for signs. |
| [Finding](#finding) | [C904 v296 tensor](../../claims/Yin_C_G0904_v296.md#tensor) | Independent embedding table and normalized norm and rank in (7)–(8). |
| [Finding](#finding) | [C904 v296 length](../../claims/Yin_C_G0904_v296.md#lattice) | Integral factorization, projection, Gram estimate (9) and ranks two to eight. |
| [Finding](#finding) | [C904 v296 sign factors](../../claims/Yin_C_G0904_v296.md#rank-one) | Order obstruction in the nonconstant case. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | arXiv v2, pp. 322–327, total natural logarithmic measure and absolute height with extension weights. |
| [Finding](#finding) | [AV12 U002 product](../literature/AV12/Yin_U002.md#product) | Published Corollary 1.6, p. 359, multiplicative independence, absolute degree and exponent in the product bound. |
| [Finding](#finding) | [AV12 U002 source scope](../literature/AV12/Yin_U002.md#argument) | Height convention on pp. 355–356 and recorded extent of proof inspection. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published pp. 169–175, source scope of the record input. |
| [Finding](#finding) | [Smy71 U001 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on p. 169 in C933 v35. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Theorem 1.1, pp. 465–467, strictness in dimension one and bounded tests for the uniform weight in C904 v295. |
| [Finding](#finding) | [Sut18 discriminant](../literature/Sut18/readme.md#discriminant) | Lecture 14, Corollary 14.20, p. 8, complex-pair normalization in C904 v296. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | Record minima and all-power preservation in C933 v35. |
| [Finding](#finding) | [R2187 v1](Yin_R_G2187_v1.md#finding) | Compression, pair count, constants qualification and alternating factors of C345 v966. |
| [Finding](#finding) | [R2188 v1](Yin_R_G2188_v1.md#finding) | Uniform growth, order of constants and product action at the same interface. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | Intrinsic orientations, independent inversions, relative norm and rank in C345 v274. |
| [Finding](#finding) | [R2204 v1](Yin_R_G2204_v1.md#finding) | Saturation of the power subgroup in C345 v979. |
| [Finding](#finding) | [R2205 v1](Yin_R_G2205_v1.md#finding) | Exponent denominator and the strict-record specialization of C345 v979. |
| [Finding](#finding) | [R2177 v1](Yin_R_G2177_v1.md#finding) | Reflected separation, embedding weights and logarithm series in C904 v271. |
| [Finding](#finding) | [R2235 v1](Yin_R_G2235_v1.md#finding) | Moments, supported root actions, full row and torsion block products in C904 v295. |
| [Finding](#finding) | [R2236 v1](Yin_R_G2236_v1.md#finding) | Invariant partition identity, tensor rank, sign obstruction and attribution query in C904 v296. |
| [Finding](#finding) | [R2237 v1](Yin_R_G2237_v1.md#finding) | Cross product, degree cutoff, independent embeddings, lattice constant and attribution query in C904 v296. |
