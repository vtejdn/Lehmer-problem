---
author: Yin
---

# Inversion and integral exponents for simultaneous interpolation of radicals

## Finding

At 2026-12-26T21:54 UTC I completed an independent review for Sheng Yin of the entire [working C904 v300](../../claims/Yin_C_G0904_v300.md#statement), including (1)–(11), the converse, the Salem specialization and the scope discussion.
The full 21,608-byte file had SHA-256 `C1E7ED3A9B94E70895F785B1B7C79C458D47030390B4823AE12AED2887F4DC88`.
**I found no unresolved mathematical gap at the stated scopes.**
Under (1), the common integer exponent and exact agreement of the torsion factors on inverse partners follow with independent even inversions for arbitrary \(E\), or with a real root and totally real or CM \(E\).
The exponent is common to all roots of each sufficiently late interpolation and may depend on the interpolation.
Agreement propagation under (1) and the oddness of the reduced denominator once the exponent is common do not require either additional hypothesis.

Sheng Yin is the human record author.
I was the Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed candidate, review questions, original objective and startup facts from the main agent.
I first read the mathematical bodies with assessment histories cut off and formed my findings before checking the selected decisions of the inputs, the relevant portions of their reviews and the source inspection evidence.
I used no development dialogue, author defense, drafts or other proposed routes.
The Task and strategy links in the introduction supply motivation only.
Neither v298 nor v299 enters this review.

### Records and the normalized tuple

The minimum includes competitors of degree \(d\) itself.
The strict decrease excludes any lower-degree factor of positive measure at most \(\mu\), and bounded-degree finiteness forces \(d\to\infty\).
On the small-measure tail the constant term has absolute value one, and Smyth's strict threshold gives reciprocity.
There are no fixed roots of inversion and \(P(0)=1\).
If \(L=\mathbb Q(a^n)\) were proper in \(K=\mathbb Q(a)\) for \(n>0\), the conjugates of \(a\) over each embedding of \(L\) would have equal modulus.
Thus \(\beta=N_{K/L}a\) would have total logarithmic measure \(\mu/[L:\mathbb Q(\beta)]>0\) in smaller degree, a contradiction.
This excludes torsion quotients of distinct roots and leaves precisely the inverse pairs as labels.

The bounded-measure range of C345 v966 applies since its loss in the exponent of \(\sqrt d\) is \(o(\log d)\).
Thus \(u\ll(\log(3d))^{36}\), \(b=d/(2u)\to\infty\), and the independent alternating factors act on the same minimal blocks as in C345 v274.
In the oriented case each half product has degree at most \(2u<d\) and height at most \(b\mu/d\).
Its total measure is at most \(\mu\), hence it is torsion.
The supported cycles preserve every part of \(\mathcal C\) and act transitively within each, including when a cycle acts in parallel on two halves.
In the other case double flips connect inverse partners in the full parts.

Dividing \(F\) by \(y_{a_0}\) over an extension is integral because the divisor is a unit.
It puts every value in \(\mathcal D\) and leaves \(H\) unchanged.
For C904 v297 the common average of the classes on each part comes from the same translation under each supported lift and the absence of nonzero invariant classes.
Subtracting the average places each resulting vector on the stabilizer line \(\mathbb Q\cdot[a]\).
Take two roots in a part on distinct labels with the same sign relative to the chosen representatives and multiply the difference of their value classes by the radical index \(n\).
Subtracting a spare coordinate from the first label coordinate kills any block constant and gives \(n r_C\in\mathbb Z\).
In particular with \(X(a)^n=a\) the resulting \(t_a\) is a power \(X(a)^{nr_C}\) times torsion.
Restoring \(y_{a_0}\) only changes the common unit \(\Gamma\), which need not be in \(\mathcal D\).
The zero sum of log moduli on each part at every embedding gives \(\operatorname{avg}_{c\in C}h(a/c)\ge h(a)=\mu/d\) by convexity of the positive part.
Thus \(h(t_a)=|r_C|\mu/d\le H\), and v297 (4) makes \(t_a^{q_C}a^{-p_C}\) constant on the part.

### Coefficient conjugation and propagation

For any coefficient field \(D\) the power basis identifies the integral quotient with \(A\otimes_{\mathbb Z}\mathcal O_D\), where \(A=\mathbb Z[a_0]\).
Evaluation at all the distinct roots detects equality after scalar extension.
The multiplication determinant belongs to \(\mathcal O_D\) and equals the product of the values after splitting.
If all values are units, its reciprocal is an algebraic integer in \(D\), so the adjugate gives the inverse already over \(\mathcal O_D\).
This also justifies the negative powers used throughout.

Take a finite normal extension \(M/\mathbb Q\) containing the coefficients, roots, chosen radicals, \(n\)-th roots of unity and torsion factors.
The construction in v297 works inside this field even when the original coefficient field is enlarged.
The second derived subgroup of the preimage of a supported \(A_5\) still maps onto that group and kills the characters on outside radicals, since the first derived subgroup fixes torsion.
The commutator using two disjoint auxiliary pairs fixes the auxiliary radicals and the product on the three selected labels.
This is the lift needed in the two-difference calculation in v297.
For the present argument its fixed outside radicals and fixed torsion are decisive.

For arbitrary \(\sigma\in G=\operatorname{Gal}(M/\mathbb Q)\), coefficient conjugation evaluates at \(a\) as \(\sigma(t_{\sigma^{-1}a})\).
The quotient \(\sigma X(\sigma^{-1}a)/X(a)\) has \(n\)-th power one, so \(l_a\) involves only \(X(a)\) and torsion with class as in (5).
Consequently \(l/(g l)\) is one away from the six moved roots and has heights at most \(4H\le1\).
In the integral comparison, deleting at most eleven weights from the derivative row leaves at least \(2+\log(\pi/4)-o(1)>1+\log 2\).
For an exceptional entry \(v_a\ne1\) this contradicts \(\lambda(v_a-1)\le h(v_a)+\log 2\le1+\log 2\).
This proves equivariance for each chosen \(g\) without any commutation assumption on \(g,\sigma\).

Since Galois action permutes the parts, the test \(r(\sigma^{-1}x)=r(x)\) is constant on each part.
On a part \(D\) passing the test, all \(l_x\) are torsion by their classes, so equivariance and transitivity make them equal to one root of unity \(\eta_D\).
This works even if \(\sigma D\ne D\).
At \(a\) in a part \(C\) of the other color, \(l_a/\eta_D\) is nontorsion in \(\mathcal D\) of height at most \(2H\).
Monic division by all the factors on \(D\) at once gives
\[
  \sum_{x\in D} w(a,x)
  \le \lambda(1-l_a/\eta_D)\le 1/(1000u).
\]
The last step uses v297 (9) within its \(10c_0/(u^2\log(2u))\) height range.
For this estimate put \(z=l_a/\eta_D\).
A nonzero class has at least \(b\) images by translating a nonconstant level set or flipping two entries of a nonzero constant block.
In the reflected log series of v297 the diagonal cost is \(L_t/\deg z\), with \(t=1-\delta\), \(\delta=c_0/(u^2\log(2u))\) and \(L_t=\log(1/\delta)\).
Off the diagonal the discriminant of the integral unit \(z\) and reflected separation give a cost at most \(2h(z)-(\log t)/2\).
After Cauchy–Schwarz and multiplication by \(u\), the degree contribution \(uL_t/\sqrt b\) tends to zero and the remaining bound is \(O(c_0+\sqrt{c_0(1+\log(1/c_0))})\).
Thus the absolute choice in v297 suffices uniformly.

The sum over \(D\) is constant over \(a\in C\), since supported permutations preserve \(D\) and the weights under simultaneous transport.
The reverse row is constant by the same reasoning.
Their totals over \(C\times D\) agree by symmetry, and the two sizes coincide, either \(b\) or \(2b\).
This gives the required bound in both directions.

Refining by all translates of the coloring gives an invariant partition, even if the original coloring is not invariant.
Each outside part has a separating translate, so the outside row costs at most \(2u/(1000u)\).
For \(s>1\) new blocks the cross product and discriminant bound in v296 give at least \((2/3)\log 2+\log(\pi/4)>14/1000\) for this row.
Thus there is only one color.
Applying the test at \(\sigma a\) gives precisely (7).
In particular, fixing just one root gives torsion of every \(l_x\), without requiring \(\sigma\) to preserve every part or to fix \(E\).
The subgroup \(N\) generated by the point stabilizers preserves \(r\) and is normal since the stabilizers are conjugate.
Its fixed field is the intersection of the root fields, the largest normal subfield in any of them.

### The real row and the involution

Let \(K\subset\mathbb R\) through one chosen embedding and let \(D\) be totally real or CM.
Write \(T=\sum_i v_i\otimes e_i\) in a rational basis of \(D\).
For \(B=(\tau(e_i))_{\tau,i}\), the matrix \(B^{\mathsf T}B\) is the nonsingular trace matrix.
The single row of evaluations at the chosen embedding of \(K\), written as a column, is \(B(v_i)_i\).
If this vanishes then every \(v_i=0\) in \(K\).
The row uses **all** embeddings of \(D\) independently, so intersections of the two fields cause no loss of injectivity.

For the canonical \(j\) on \(D\) one has \(\tau j=\overline\tau\) for every \(\tau\).
At that real row \(1\otimes j\) therefore gives the inverse of a torsion tensor.
Row injectivity proves equality in the rational tensor algebra.
At every other embedding \(\sigma\) of \(K\), the same equality gives
\[
  \overline B\big(\sigma(v_i)-\overline{\sigma(v_i)}\big)_i=0
\]
because the evaluated tensor entries are roots of unity.
Thus each coefficient belongs to \(K_{\rm tr}\), the subfield of elements with only real conjugates.
The argument needs a single \(j\) on the second field that works under every embedding.

### Dyadic torsion and the denominator

I checked the sign argument with arbitrary \(D\), including nonnormal \(D\).
Suppose \(U^2=\theta_0\otimes\zeta_0\) as in the induction, whose base is the identity.
Coefficient maps leave the first tensor factor unchanged.
For each embedding \(\tau\), \(U^\tau/U\) has scalar square \(\tau(\zeta_0)/\zeta_0\).
Adjoining a square root of that scalar and dividing by it is integral, since the square root is torsion.
Each resulting sign assignment is realizable in the sense of v296.
The only possible nonconstant assignments are \(\pm(\sigma(i)/i)_\sigma\), and these require \(i\in A\).
Allowing different extensions for different columns introduces no further vector.

Thus the independent embedding table has its columns in the image of a space of dimension at most two under multiplication by the original column.
For a coefficient matrix \(C_0\) in integral bases the table is \(B_K C_0 B_D^{\mathsf T}\) with both embedding matrices invertible.
Its complex rank equals the rational rank of \(C_0\) by minors.
Use the original, unscaled table for the squared norm, averaging over all \(d[D:\mathbb Q]\) pairs.
Both factor lattices have minimum length at least one by the absolute norm, including the possibly nonmaximal order \(A\).
At rank two the Gram determinant bound in v296 gives squared norm at least \(2(3/4)=3/2\).
Indeed each rank-two span lattice has squared covolume at least \(3/4\) by projection along a shortest vector.
The tensor \(U\) has squared norm one, so rank one follows.
A generator of the integral column subgroup and its integer multipliers give a factorization over the original lattices.
The moduli of each factor are constant across its embeddings and the two constants multiply to one.
Neither is less than one by integrality, so both equal one.
The powers have bounded degrees and bounded elementary symmetric coefficients, giving roots of unity and completing the induction.

When \(K\) has a real embedding the first factor is a sign.
Raising an interpolated torsion tuple of order \(2^s m\), \(m\) odd, to \(m\) then yields a constant tuple.
Thus every entry ratio has order dividing \(m\).
This does not require the coefficient extension carrying the tuple to have a real place.

Suppose now that \(r=p/q\) is common in lowest terms and \(q\) is even.
Then \(p\) is odd, including for negative \(p\), so \(W=t^{q/2}x^{(1-p)/2}\) is an integral unit with square \(xU\), \(U=t^q x^{-p}\).
All entries of \(U\) are torsion, so the tuple has finite order by injectivity of evaluation.
Its dyadic and odd components are integral powers by the Chinese remainder theorem.
Choosing \(2j\equiv1\) modulo the odd order removes precisely the odd component, giving \(W'=W U_o^{-j}\) with \((W')^2=xU_2\) even if \(U_o=1\).

Now \(xU_2=(a_0\theta)\otimes\zeta\).
The same scalar-square comparison of columns applies to \(W'\), even though \(a_0\theta\) need not be torsion.
In row \(a\) each entry has squared modulus \(|a|\), so
\[
  \|W'\|^2=d^{-1}\sum_{a\in R}|a|\le e^\mu<3/2
\]
eventually, since each \(\log^+|a|\le\mu\).
This again forces an integral factorization \(\rho\otimes v\).
The product \(\rho v\) is a unit, so both integral factors are units, and the constant modulus of the conjugates of \(v\) must be one.
Thus \(v\) is torsion and \([\rho]=[a_0]/2\).
The positive total measure \([\mathbb Q(\rho):\mathbb Q]\mu/(2d)\le\mu/2\) contradicts the record minimum.
This proves (9) with no bound on the number of parts and no real-place condition.
It concerns a common exponent and does not by itself establish agreement of the exponents.

### Inversion and descent of the actual ratios

With independent even inversions both partners lie in the same part.
The ordered-pair descent in v297 places \(t_a/t_{a^{-1}}\) in \(\mathbb Q(a)\) with class \(2r(a)[a]\).
For the other case assume \(E\) totally real or CM and take the real root \(a_0\) and \(K=\mathbb Q(a_0)\).
The involution \(\iota\) preserves the order since \(a_0^{-1}\in A\).
The normal field \(J=M^N\subseteq K\subset\mathbb R\) is totally real.
The compatibility result of C345 v612 applies since \(\mu<\log((1+\sqrt5)/2)\) eventually.
Indeed for an inversion-stable totally real subfield of degree \(e\) on which inversion acts nontrivially, \(e\ge2\).
The product of the relative minimal polynomial over all embeddings of that subfield counts each original root once, and inversion carries the polynomial to its monic reciprocal.
For a nontorsion constant the norm argument gives at least \((e/2)\operatorname{arsinh}(1/2)\) for \(\mu\).
For a torsion constant \(c\), take the first coefficient \(b\) moved by inversion.
Then \(w=(b-\iota b)/c\) has nonzero integral norm.
At each embedding the two Blaschke products have common value \(e^{-m_\sigma}\) at zero, where \(m_\sigma\) is the embedded polynomial measure.
Their first coefficient difference is \(e^{-m_\sigma}\sigma w\), of modulus at most \(2(1-e^{-2m_\sigma})\).
Hence \(|\sigma w|\le4\sinh m_\sigma\), giving \(\mu\ge e\operatorname{arsinh}(1/4)\) by the norm and concavity of \(\log\sinh\).
Both bounds reach the threshold, and the latter is strictly larger for \(e\ge2\).
Since \(K_{\rm tr}\) is stable by the embedding criterion, \(\iota\) fixes it pointwise and in particular fixes \(J\).
Thus any extension of \(\iota\) to \(M\) lies in \(N\).
Conjugating it by an element taking \(a_0\) to \(a\) gives a member of \(N\) taking \(a\) to \(a^{-1}\).
This proves (10) even across two different oriented parts.

The quotient \(V=F/\iota F\) is an integral unit over \(E\).
In the larger ring it equals \(t/\iota t\) because \(\iota\) fixes scalars.
Coefficient maps commute with the first-factor involution.
For any \(\sigma\) fixing one root, (7) gives torsion of \(l\) over \(M\), and
\[
  Z=(\sigma V)/V=l/(\iota l)
\]
is torsion already over \(D=E\,\sigma(E)\) by the left expression and injectivity under extension.
There is no need to put \(l\) or \(\Gamma\) over \(D\).
Ordinary conjugation preserves both generating fields and restricts to their canonical conjugations.
For every embedding of \(D\) its intertwining identity holds on each generator field and hence on the compositum.
The fixed field is totally real by extension of embeddings.
If conjugation is nontrivial, no embedding of \(D\) is real and the extension of that fixed field is quadratic.
This gives the required totally real or CM field without assuming \(\sigma(E)=E\) or that \(\sigma\) commutes with complex conjugation on \(M\).

The real-row calculation puts \(Z\) in \(K_{\rm tr}\otimes_{\mathbb Q}D\), hence \(\iota Z=Z\).
The ratio expression gives \(\iota Z=Z^{-1}\).
Each sign \(Z(a)=l_a/l_{a^{-1}}\) has odd order by the dyadic calculation over \(M\), so every sign is positive.
Now for each \(a\) and each \(\sigma\) fixing that \(a\), \(\sigma(V(a))=(\sigma V)(a)=V(a)\).
This proves \(V(a)\in\mathbb Q(a)\), and (10) gives its class \(2r(a)[a]\).

In both cases a representative in \(\mathbb Q(a)\) of class \(s[a]\) for nonintegral \(s\) would, after division by \(a^{\lfloor s\rfloor}\), have height \((s-\lfloor s\rfloor)\mu/d\) in degree at most \(d\).
The resulting positive measure is strictly smaller than \(\mu\), even in degree \(d\).
Thus \(2r(a)\) is integral everywhere.
Under (1) this gives \(H\max_C q_C\le2\delta\).
The comparison in v297 uses one denominator \(q_D\) at a time, with height at most \(2q_D H\le4\delta\) at an unequal part.
It gives a common exponent, and (9) makes it an integer \(k\).

Consequently \(\xi_a=t_a a^{-k}\) is a single integrally interpolated torsion assignment after extension and is constant on each part by v297 (4).
This immediately handles inverse partners in the first case.
In the second, \(V(a)a^{-2k}\) is torsion in \(\mathbb Q(a)\), a field with a real embedding, so it is a sign.
It is also \(\xi_a/\xi_{a^{-1}}\), of odd order by the same dyadic argument, so it is one.
This second exclusion of a negative sign is needed even after descent of \(V(a)\).
Taking \(\gamma=\Gamma\) proves (2).

### Real or neutral roots and Salem records

Given (2), a real root, only real or unit-circle roots, and a real embedding of \(E\), put \(B=Fx^{-k}\).
Extend that embedding to \(\tau\) on a common normal field.
The formula \(B^\tau(a)=\tau(B(\tau^{-1}a))\) preserves torsion ratios and equality on inverse pairs because \(\tau\) permutes the entire root set and respects inversion.
It need not fix a chosen real root.
Real coefficients give real values at real roots and also at neutral roots, since there \(\bar a=a^{-1}\).
All ratios are now real roots of unity and hence signs, which remain signs on undoing \(\tau\).
Dividing \(B\) by any one unit value over an extension produces an integral sign assignment.
A real embedding of \(K\) excludes \(i\in A\), so v296 forces constancy.
The unique remainder of degree below \(d\) over \(\mathcal O_E\) is therefore constant and its value is a unit of \(\mathcal O_E\).
This gives (3) without requiring compatible real embeddings.
The real place of \(E\) in this last step is used after (2) is available.

For a Salem record the oriented half containing the exterior root would omit its inverse and otherwise contain only neutral roots.
Its product would have modulus greater than one, contradicting the torsion product established above.
Hence on a shrinking sequence of Salem records under (1), every coefficient field gives (2) eventually, and (3) follows with a real place of \(E\).

The ratio on inverse partners gives uniqueness by nontorsion and height \(2|k|\mu/d\).
Subadditivity bounds every pair by the same number because the scalar cancels and torsion does not affect height.
Thus \(H=2|k|\mu/d\), including \(k=0\).
Conversely (3) supplies integral units, ratios in \(\mathcal D\) and exactly this diameter for positive, zero or negative \(k\).
The bound concerns \(k\) for the given interpolation and places no restriction on the height of the common unit.

### Input evidence and limits

I checked the selected proved inputs at the uses below after the independent mathematical pass.
The body of v297 up to the assessment history with one final newline matches the 31,867-byte input to R2238 and R2239.
The current bodies of v296 and C345 v966 with that convention differ in digest from the working files named in their earlier reviews.
I checked the relevant present text directly.

For v296, averaging translated sign products separates each outside pair half the time, with the identity contributing zero, so the outside row is strictly below \(2\log 2\).
Every cross difference divides two.
The ordered product identity then gives absolute block-field discriminant \(2^e\) with \(e\le 2s-1\) for \(s\) blocks.
I checked the lower bounds \(405,821,2130,4355\) for \((157/200)^{\lfloor s/2\rfloor}s^s/s!\) at \(s=9,10,11,12\) by integer comparison.
Their squares exceed \(2^{2s-1}\), and from twelve the lower estimate for the discriminant divided by \(4^s\) starts above one and increases by a factor at least \((157/800)(12/5)^2>1\).
Thus the sign tensor has rank at most eight, where the minimum of \(r(3/4)^{r-1}\) for \(2\le r\le8\) is \(2187/2048>1\).
Its squared norm one forces an integral pure tensor whose factors have reciprocal rational integral squares by applying the two normalized traces.
This gives the sign classification used above.
For C345 v966 the current text fixes \(C_2\) before \(C_0\), and for \(\mu<1\) the loss \(C_2\log(2\log(3d))\) is \(o(\log d)\).
I used the established alternating action at this bounded-measure scope.

**Source scope.**
I found the recorded evidence adequate for these uses.
Smy08, arXiv:math/0701397v2, pp. 322–327, gives total natural logarithmic measure divided by degree for absolute height.
No resultant estimate is used.
The reciprocity threshold uses the recorded published Smy71 theorem on p. 169 with \(e^\mu<\theta_0\).
The uniform difference estimate in v295 uses Bil97, Theorem 1.1, in dimension one on bounded continuous truncations for nontorsion ratios of height at most \(2\mu/d\).
The integral norm gives the lower bound zero, and taking the truncation limit only after equidistribution gives the matching upper limit by the circle logarithm integral.
Sutherland's 2018 Lecture 14, Corollary 14.20, p. 8, now supplies the discriminant attribution raised in the v296 reviews, with exponent \(2r_2\) on \(\pi/4\) for the absolute discriminant.
The ILR12 comparison identifies the Gram inequality, while the length estimate used here follows from the local lattice proof.
I relied on the indicated local source inspections and checked applicability without re-auditing the original papers or the entire earlier permutation-group theory.

The argument gives no classification of general odd torsion or of the odd denominators that can occur outside the two cases.
It gives no nonvanishing or small centered-energy estimate after a trace.
For example \(F=X\) already meets (1) on every hypothetical shrinking record sequence since \(2\mu/d=o(\delta)\).
This is an intermediate proof review only and makes no Task decision on either alternative of the unrestricted Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and method](../../claims/Yin_C_G0904_v300.md#origin) | Motivation, contrast with the earlier denominator condition and limits of the method. |
| [Finding](#finding) | [Assignments with small pairwise heights](../../claims/Yin_C_G0904_v300.md#statement) | Full hypotheses, natural height normalization, quantifiers, (1)–(3), converse and subsidiary conclusions. |
| [Finding](#finding) | [Agreement at one root](../../claims/Yin_C_G0904_v300.md#propagate) | Normalization, (4)–(7), every coefficient translate, both directions of the weight bound, point stabilizers and fixed field. |
| [Finding](#finding) | [Torsion and a real embedding](../../claims/Yin_C_G0904_v300.md#torsion) | One full row, trace matrix, canonical conjugation and descent to the totally real subfield. |
| [Finding](#finding) | [Dyadic torsion and denominators](../../claims/Yin_C_G0904_v300.md#odd) | Induction in (8), scalar squares, ranks and norms over the original rings, odd ratios and the contradiction proving (9). |
| [Finding](#finding) | [Comparison with the inverse](../../claims/Yin_C_G0904_v300.md#inversion) | Both cases, (10)–(11), action on the compositum, descent, two exclusions of negative signs, agreement and integrality. |
| [Finding](#finding) | [Real or neutral roots](../../claims/Yin_C_G0904_v300.md#real) | Independent choice of real embedding, sign interpolation, remainder, converse, diameter and Salem case. |
| [Finding](#finding) | [Scope for periodic returns](../../claims/Yin_C_G0904_v300.md#scope) | Remaining torsion, denominator and trace limitations. |
| [Finding](#finding) | [C904 v297 theorem](../../claims/Yin_C_G0904_v297.md#statement) | Strict records, normalized integral assignment, (3)–(4) there and common exponent criterion. |
| [Finding](#finding) | [C904 v297 blocks](../../claims/Yin_C_G0904_v297.md#inputs) | Class space, transitivity on each part, fixed subspaces and equal part sizes. |
| [Finding](#finding) | [C904 v297 small norms](../../claims/Yin_C_G0904_v297.md#small) | Absolute constant and nontorsion height range of (9), uniform in the ambient field. |
| [Finding](#finding) | [C904 v297 color test](../../claims/Yin_C_G0904_v297.md#partition) | Arbitrary colorings and the ordered cross-row hypothesis of (10). |
| [Finding](#finding) | [C904 v297 integral operations](../../claims/Yin_C_G0904_v297.md#integral) | Adjugate inverse, conjugation on coefficients and sparse comparison after extension. |
| [Finding](#finding) | [C904 v297 lifts](../../claims/Yin_C_G0904_v297.md#lifts) | Choice inside an enlarged normal field fixing outside radicals and torsion. |
| [Finding](#finding) | [C904 v297 differences](../../claims/Yin_C_G0904_v297.md#double) | Common translation in (12) from two supports. |
| [Finding](#finding) | [C904 v297 scalar](../../claims/Yin_C_G0904_v297.md#linear) | Choice of the scalar, integer radical powers, (13), height and exact residual torsion on each part. |
| [Finding](#finding) | [C904 v297 ratio fields](../../claims/Yin_C_G0904_v297.md#ratios) | Equivariance before (14), inverse-pair descent and the strict minimum for a rational exponent in a root field. |
| [Finding](#finding) | [C904 v297 comparison](../../claims/Yin_C_G0904_v297.md#common) | Single denominator test when the diameter times the maximum denominator is at most twice the threshold. |
| [Finding](#finding) | [C904 v297 finiteness](../../claims/Yin_C_G0904_v297.md#eight) | Bounded coefficients of powers imply torsion for a unit with all conjugates of modulus one. No eight-part hypothesis used. |
| [Finding](#finding) | [C904 v296 signs](../../claims/Yin_C_G0904_v296.md#statement) | All realizable signs under arbitrary coefficient extensions and the real-place exclusion. |
| [Finding](#finding) | [C904 v296 translates](../../claims/Yin_C_G0904_v296.md#products) | Divisibility by opposite-sign products and strict averaging. |
| [Finding](#finding) | [C904 v296 cross product](../../claims/Yin_C_G0904_v296.md#cross) | Invariant block field, ordered differences and direction of the squared index. |
| [Finding](#finding) | [C904 v296 degree cutoff](../../claims/Yin_C_G0904_v296.md#degree) | Discriminant bound, powers of two and the exact cutoff at eight. |
| [Finding](#finding) | [C904 v296 embedding table](../../claims/Yin_C_G0904_v296.md#tensor) | Trace nondegeneracy, normalized tensor norm, integral minima and equality of matrix ranks. |
| [Finding](#finding) | [C904 v296 length estimate](../../claims/Yin_C_G0904_v296.md#lattice) | Integral decomposition and (9) for squared length, particularly the rank-two threshold. |
| [Finding](#finding) | [C904 v296 pure signs](../../claims/Yin_C_G0904_v296.md#rank-one) | Reciprocal rational squares and the single possible nonconstant vector up to sign. |
| [Finding](#finding) | [C345 v274 sign cases](../../claims/Yin_C_G0345_v274.md#statement) | Alternatives on the same inverse-pair blocks and the rank in the strict case. |
| [Finding](#finding) | [C345 v274 supported cycles](../../claims/Yin_C_G0345_v274.md#cycles) | Local even sign changes and intrinsic oriented halves. |
| [Finding](#finding) | [C345 v274 half products](../../claims/Yin_C_G0345_v274.md#fields) | Degree and height descent of the oriented product, including the Salem test. |
| [Finding](#finding) | [C345 v274 coefficient comparison](../../claims/Yin_C_G0345_v274.md#gap) | First differing coefficient with torsion constant used in v612. |
| [Finding](#finding) | [C345 v612 subfields](../../claims/Yin_C_G0345_v612.md#statement) | Reciprocal unit hypotheses and strict golden-ratio threshold. |
| [Finding](#finding) | [C345 v612 norm polynomial](../../claims/Yin_C_G0345_v612.md#field) | Multiplicity and reciprocal conjugate of the relative polynomial. |
| [Finding](#finding) | [C345 v612 lower bounds](../../claims/Yin_C_G0345_v612.md#measure) | Torsion and nontorsion constants at degree at least two. |
| [Finding](#finding) | [C345 v612 compatibility](../../claims/Yin_C_G0345_v612.md#compatibility) | Inversion on every totally real subfield and canonical conjugation on the compositum. |
| [Finding](#finding) | [C904 v295 permutations](../../claims/Yin_C_G0904_v295.md#actions) | Actual roots moved, transitivity and choices of representatives. |
| [Finding](#finding) | [C904 v295 norm comparison](../../claims/Yin_C_G0904_v295.md#norm) | Derivative row, uniform loss on deleting finitely many terms and discriminant margin. |
| [Finding](#finding) | [C904 v295 periodic scope](../../claims/Yin_C_G0904_v295.md#periodic) | Limits of passing from interpolation to a trace, used for scope only. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Same-degree minimum, strict decrease, reciprocity and preservation of degree under powers. |
| [Finding](#finding) | [C345 v966 block estimate](../../claims/Yin_C_G0345_v966.md#statement) | Bounded-measure specialization, uncompressed degree and (1)–(3). |
| [Finding](#finding) | [C345 v966 constants](../../claims/Yin_C_G0345_v966.md#suborbits) | Order of choices in (6)–(7) on the shrinking tail. |
| [Finding](#finding) | [C345 v966 alternating factors](../../claims/Yin_C_G0345_v966.md#product) | Unique minimal partition and separate alternating actions on the labels. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Identification of the canonical minimal blocks at bounded measure. |
| [Finding](#finding) | [C345 v270 support](../../claims/Yin_C_G0345_v270.md#rank) | Whole-block support for class relations. |
| [Finding](#finding) | [C904 v281 lifts](../../claims/Yin_C_G0904_v281.md#action) | Pure cycles on arbitrary representatives in the even inversion case. |
| [Finding](#finding) | [C904 v271 reflected means](../../claims/Yin_C_G0904_v271.md#phases) | Reflected separation and log series before fixing the radial parameter. |
| [Finding](#finding) | [C904 v288 small differences](../../claims/Yin_C_G0904_v288.md#finite) | Bounded truncation in (8) and uniformity for ratios of distinct roots. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-u001) | Edition, inspection boundary and restriction to normalization. |
| [Finding](#finding) | [Smy08 height convention](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural total logarithmic measure, division by degree and invariance under extension. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition and scope of the recorded theorem inspection. |
| [Finding](#finding) | [Smy71 strict threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Multiplicative measure and reciprocity on the record tail. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#bil97-u001) | Published edition and statement-level acceptance of Theorem 1.1. |
| [Finding](#finding) | [Bil97 orbit measures](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Dimension one, full orbit, strictness and bounded continuous tests in the earlier uniform estimate. |
| [Finding](#finding) | [Sutherland, Lecture 14](../literature/Sut18/readme.md#discriminant) | Corollary 14.20 and signature normalization for the locally derived discriminant bound. |
| [Finding](#finding) | [ILR12 tensor comparison](../literature/ILR12/readme.md#tensors) | Attribution of the Gram inequality and distinction between the minima used. |
| [Finding](#finding) | [R2238 v1](Yin_R_G2238_v1.md#finding) | Fixed v297 input, normalization, uniform norms, lift construction, exact ratios and comparison. |
| [Finding](#finding) | [R2239 v1](Yin_R_G2239_v1.md#finding) | Fixed v297 input, exponent transport, denominators dividing two and tensor conventions. |
| [Finding](#finding) | [R2236 v1](Yin_R_G2236_v1.md#finding) | Earlier v296 sign, rank and integral factor checks and discriminant attribution question. |
| [Finding](#finding) | [R2237 v1](Yin_R_G2237_v1.md#finding) | Earlier v296 independent embeddings, lattice and order checks and attribution limits. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | C345 v274 supported actions and strict descent of the oriented half product. |
| [Finding](#finding) | [R562 v749](Yin_R_G0562_v749.md#finding) | C345 v612 compatibility, compositum and both threshold comparisons. |
| [Finding](#finding) | [R2235 v1](Yin_R_G2235_v1.md#finding) | C904 v295 supported actions, logarithmic row and limit of the periodic observation. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | C933 v35 strict records and the degree of powers only. |
| [Finding](#finding) | [R2187 v1](Yin_R_G2187_v1.md#finding) | C345 v966 bounded-measure constants and the independent alternating factors. |
| [Finding](#finding) | [R2188 v1](Yin_R_G2188_v1.md#finding) | C345 v966 uniformity of (6) and the passage to the direct product. |
