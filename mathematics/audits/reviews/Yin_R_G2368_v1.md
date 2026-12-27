---
author: Yin
---

# Signed torsion translates and angular power sums

## Finding

I found **no mathematical gap** in (1)–(6) or the accompanying reductions and examples in [C945 v1](../../claims/Yin_C_G0945_v1.md#statement) at the stated scope.
The divergence is uniform for each fixed pair of positive constants \(c,C\), including on the larger class of shrinking sequences with the stated hypotheses on \(P\).
The finite reduction preserves the tested range and permits twice the original length budget.
The proposed upper bound on a subsequence of each hypothetical shrinking record sequence remains unproved.
This intermediate review makes no Task decision.

I completed this independent review for Sheng Yin (Yin), the human record author, at 2026-12-27T19:38 UTC.
I worked as a delegated Codex reviewer in a fresh isolated context with no role in proof development or repair.
I checked the entire 29,959-byte working file `mathematics/claims/Yin_C_G0945_v1.md` at SHA-256 `E227ECD3D8D9AF2BA7955E1E67ACDCFA2E6B134A2A3496862FC85646FDB89503`.
I received the fixed input, review questions, human requirements and startup facts.
I formed my initial findings from the candidate and the relevant mathematical bodies of the cited Claims with assessment histories and selectors withheld.
I then compared the fixed input decisions, review findings and local source evidence with the uses below.
I used no development dialogue or author defense.

### Records, phases and positivity

For each bounded degree the coefficient bounds at multiplicative measure at most two give finitely many competitors, including the constant two.
Failure of the gap therefore forces infinitely many strict decreases to zero.
Below \(\log 2\) a minimizer has leading coefficient of modulus one, and strict decrease rules out a zero root and every proper factor of positive measure.
Additivity and nonnegativity give irreducibility after the sign choice.
The absolute constant coefficient lies between one and the multiplicative measure.
Positive measure excludes torsion and Smy71 gives positive reciprocity once \(\exp\mu<\theta_0\), hence \(P(0)=1\).
If \(L=\mathbb Q(\alpha^j)\) were a proper subfield of \(K=\mathbb Q(\alpha)\), all extensions of a given embedding of \(L\) would give the same modulus on \(\alpha\).
Thus the unit \(\gamma=\mathrm N_{K/L}\alpha\) has total measure \(\mu/[L:\mathbb Q(\gamma)]>0\), contradicting strict decrease even at equality with \(\mu\).

The cyclotomic degree in Mil22 accounts for all units modulo the period, with the trivial action at one.
Each embedding extends equally often to any larger number field in use, by separability.
The Chinese remainder theorem gives independent prime components, including when a component has trivial action.
Summing primitive roots by subtracting the preceding prime power sum gives the three values of \(r\) and hence (7).
A common translation has embedded modulus one.
For nonzero \(A_a(n)\), its nonzero integral norm gives \(R_a(n)\ge1\) by averaging the squared moduli.
For coprime periods the product map on positions is injective and the squared averages factor.
The value off the multiples of \(p\) in (8) is \(2-2r(p)=2p/(p-1)\).

### From the boundary to a sparse relation

The integral uses probability Haar measure and the total natural logarithm in Den09.
The finite maxima are one by integrality and the constant terms.
At each embedding Jensen gives nonnegative mean log maximum, and circle zeros give integrable logarithms by the centered formula in Hay59.
This also justifies taking the difference of the two logarithms almost everywhere in (9).
Each translated polynomial has the same measure since \(P\) has rational coefficients and the embedded phase acts by rotation.

For the radial change the pointwise lower bound is \((\log r)/2\).
When \(r\ge1\) the change is nonnegative with mean \(\log r\), and when \(0<r<1\) its negative part has integral at most \(-(\log r)/2\) and its mean is zero.
Reciprocity supplies the factors \(1-\beta z\), and the sum of absolute logarithmic radii is \(2\mu\) by the unit product.
Thus the error for signed multiplicities is at most \(2L(a)\mu\), uniformly in the embedding.

In C147 v225 (16) the second difference has absolute mean at most \(4\pi |u|\) by integrating its positive part and using zero mean.
The fourth power has mass \((2s^3+s)/3\) and unnormalized first absolute moment at most \(s^2/2\) by the split at \(1/(2s)\).
Even averaging gives \(3\pi/(2s)\le3\pi/N\), including \(N=1\).
There are \(dL(a)\) terms counted with absolute multiplicity.
The radial limit in absolute mean gives the coefficient \(-1/(2n)\) of the boundary logarithm at \(n>0\) and zero mean.
The root list is the same at every embedding, so only \(A_a(n)\) is conjugated in \(-Z_n\sigma A_a(n)/(2n)\).
The two signs of the frequency give the factor \(1/2\) in the mean square after applying the bounded multipliers through \(N\).
Cauchy–Schwarz on the product probability space and (9) now give (4).

Failure of uniform divergence would give a subsequence and simultaneous choices with energy bounded by one constant \(E_0\).
Then \(2T\le3C+3\pi/c+\sqrt{E_0/2}\) gives a single height bound \(H_0\) for \(T\).
In C904 v284 the first independent rows are selected over the original field and division at each embedding acts triangularly on them.
The common shifts come from the averaged squared mass and the relation comes from minors over that same field.
Thus (2) there bounds the term count and joint projective height in \(\mathbb Q(\zeta_M)\) independently of both \(M\) and the Fourier cutoff.

Equality of two powered roots would identify two embeddings on a degree \(d\) generator, so distinct translated factors have disjoint zeros.
At \(\alpha/\xi\) for an occupied position, \(U_aY=V_aX\) forces \(X\) to vanish for positive weight and \(Y\) for negative weight.
This handles a family consisting entirely of poles and permits a common zero of \(X,Y\).
The point is nonzero and both Laurent polynomials are nonzero, so the chosen member has at least two distinct terms.
Keeping its coefficients can only decrease the local maxima and substituting \(z/\xi\) preserves every local modulus.
In any common number field \(K\) the normalized finite contribution in C944 v6 at a prime over \(p\) gives \(-\operatorname{ord}_{\mathfrak p}(x)\log\mathrm N\mathfrak p/[K:\mathbb Q]\), as in C904 v284, and complex places count twice.

The resulting relation at \(\alpha\) has ratios in the abelian closure and fits C944 v6 (1) with \(b=1\) and fixed \(s=N(H_0)\), allowing negative exponents and vanishing proper subsums.
Its minimum power degree \(D_{\rm ab}\) over the abelian closure tends to infinity.
Indeed full power degree gives \(\mathbb Q(\alpha^j)=\mathbb Q(\alpha)\) for every \(j\), so \(D_{\rm ab}=[\mathbb Q^{\rm ab}(\alpha):\mathbb Q^{\rm ab}]\) and \(D_{\rm ab}h(\alpha)\le\mu\).
At bounded \(D_{\rm ab}\) the rational-base estimate in AD07 would keep this product away from zero.
Thus \(c_{s,1}\log D_{\rm ab}\) eventually exceeds the fixed coefficient height bound.
This proves (1) with no use of record minimality after the hypotheses on \(P\) have been obtained.

### The finite choice at the original cutoff

At a split the residual length is the sum of the \(m\) positive slice lengths, so it remains at most \(B\) and falls by at least one whenever \(m\ge2\).
Previously selected differences involve disjoint prime coordinates and multiply both the lengths and the squared averages.
For \(p\nmid n\) every off-diagonal entry after averaging the \(p\)-component is zero or \(-1/(p-1)\), even for positions of high prime power order.
Bounding the cross terms by their absolute values costs at most \((m-1)/(p-1)\) times the diagonal sum.
The new conditional mean is \(2p/(m(p-1))\) times that sum, so its ratio bound is \(2p/(m(p-m))\le p/(p-2)\) since \(m(p-m)\ge2(p-2)\).
At \(p\mid n\) the new difference kills the frequency.
The expected length multiplier is \(2/m\), and a single slice merely removes a translation.

For any one choice of nonnegative weights, dividing the energy by \(r_B^s\) after \(s\) splits of size at least two gives the stated conditional inequality along the finite process.
Since \(s\le B-1\) and \((B-1)\log r_B\le 2(B-1)/(2B-1)<1\), the expected energy is at most \(\exp(1)E_N(a)\).
The normalized sum of length and energy selects one path satisfying both bounds.
At zero input energy nonnegativity forces zero energy on every path of positive probability, and one can select by length alone.
Every path stays nonzero by injectivity on coprime components, also for \(B=1\).

Removing a retained prime above \(N\) drops a factor greater than one at every tested frequency.
For different small-prime cosets modulo \(\boldsymbol\mu_D\) some prime exponent of the ratio is at least \(2+\lfloor\log_p N\rfloor\).
Powering by \(n\le N\) leaves at least two, so (7) kills that cross term.
Selecting any occupied coset and translating it into \(\boldsymbol\mu_D\) therefore preserves nonvanishing and weakly decreases both costs, also after restoring the independent differences.
This proves (2), including its exact factor by (8), and gives finitely many choices since the remaining orders, primes and integer coefficients are bounded.
For \(N=2dB\) the resulting length satisfies \(dL(a')\le N\) and \(L(a')\mu\le2B\mu\).
No estimate at a larger cutoff is needed.

### Complete deletion and the first surviving frequency

The positive powers through the number of occupied positions give a Vandermonde matrix multiplied by an invertible diagonal.
This proves existence of \(q\) and establishes (10) on applying the same test to the fibre sums.
Every deleted prime divides the period and avoids \(q\).
The \(b_\omega\) inherit the zero sums since the complementary coordinate stays fixed.
Starting from a nonzero entry, each deleted prime forces two nonempty slices, each retaining the other zero sums, giving at least \(2^h\) entries by induction.

Integral formal expansion allows negative multiplicities since the factors have unit constant term.
The initial logarithmic coefficient equals the initial coefficient after subtracting one, so \(A_a(q)/q\) is integral.
Inversion on the \(J\)-coordinate permutes characters since \((q,J)=1\).
Nonunit frequencies vanish by a fibre sum, and unit frequencies give conjugates fixing the complementary coordinate even when \(q\) meets \(M_0\).
Thus \(Jb_\omega/q\) is integral, and Bézout with the integral \(b_\omega\) gives integrality of \(b_\omega/q\).
Each nonzero entry costs at least \(q\) in length and \(q^2\) in mean square by the integral norm.
Extending the unit average by zeros gives the factor \(J/\varphi(J)=m_H/\varphi(m_H)\) in orthogonality.
For \(J=1\) there is one entry \(A_a(q)\).
The full group at order \(q\) convolved with \(\Delta_H\) attains both bounds by coprimality and the sum \(q\mathbf1_{q\mid n}\).
Under Galois invariance every occupied order \(p^j\) with \(j\ge2\) would give a constant nonzero fibre of size \(p\), impossible by (10).
The remaining coordinate has length \(2(p-1)|v|\), and iteration on the nonzero array of these values \(v\) gives the claimed product.

### Integral quotients and independent differences

For \(F\ne1\) the lowest coefficient \(c_g\) of \(\log F\) equals that of \(U-V\) at its first nonzero index.
Jensen on \((U^\sigma-V^\sigma)/z^g\) bounds \(\log|\sigma c_g|\) by \(\log2\) plus the mean log maximum at that embedding.
The latter mean is nonnegative by \(U^\sigma(0)=1\), so the bound survives taking the positive part before averaging.
In the formal product each successive division preserves integrality and \(u_j=0\) for \(j<g\).
In degree \(gp\) all terms with \(k>p\) vanish for this reason, even if \(p\mid g\).
After multiplication by \(p!\) the term for \(k=p\) is the only one whose multiplier is prime to \(p\).
Vanishing thus puts \(c_g^p\) in \(p\mathcal O_K\), so \(p^{[K:\mathbb Q]}\) divides the absolute norm of \(c_g\) raised to \(p\), including at ramified primes.
Only finitely many primes divide that nonzero norm, and summation followed by (11) gives (6).

For the translated quotient the coefficient is \(-t_n A_a(n)/n\).
As a check on the distinction between \(q\) and \(g\), take \(a=\delta_1\) and \(P(z)=z^3 f(z+z^{-1})\) with \(f(x)=x^3-4x-1\).
The irreducible cubic has one root in each of \((-2,-1),(-1,0),(2,3)\), by signs and the rational root test.
The quadratic over the totally real cubic field has negative discriminant at two embeddings, giving degree six.
The unique root outside the unit circle has no other conjugate of the same modulus, so every power retains degree six.
Here \(t_1=0\) and \(t_2=2\), giving \(q=1\) and \(g=2\).

In the mixed product every index meeting \(m_H\) vanishes in the logarithm.
Every proper divisor of \(g\) is coprime to \(m_H\) and has zero logarithmic coefficient in \(Q\).
Induction on these divisors kills their formal factors, so \(\gamma=-u_g\) for \(Q\) is integral and nonzero even with earlier terms at excluded indices.
Its logarithmic modulus has nonnegative mean by the norm.
The condition \(Q\in\mathbb Q(\zeta_m)(z)\) with \((m,m_H)=1\) gives independence from all \(X_p\), also for a presentation over a larger field by equal extension counts.
For \(Q=F_b\) this condition holds with the period of \(b\), or with \(D\) in (2).
The expanded multiplicities are exactly \(b*\Delta_H\) and disjointness ensures a nonconstant quotient.

The chord product gives mean \((\log p)/(p-1)\).
Reflection and \(4j/p\le2\sin(\pi j/p)\le2\) on the first half bound the fourth moments by an absolute constant using \(\int_0^1|\log x|^4\,dx=24\).
The two stated intervals give separated log values with positive probabilities bounded below for all large primes.
Thus for large \(h\) the centered sum has variance at least a constant times \(h\) and fourth moment \(O(h^2)\) by independence.
Interpolation between the first and fourth moments gives the displayed lower bound on \(\mathbb E Y_+=\mathbb E|Y|/2\).
Conditioning on the \(X_p\) and applying convexity of the positive part replaces \(\log|\sigma\gamma|\) in the lower bound by its nonnegative mean.
Dropping this mean and the positive means of the \(X_p\) leaves \(\mathbb E Y_+\) as a lower bound for \(\mathbb E_\sigma\log^+|\sigma c_g|\).
This proves (5) via (11), with the additive constant covering bounded \(h\), including zero.
Consequently (2) and (4) force \(h=O(1)\) by (5) when the original energy and \(B\mu\) stay bounded at \(N=2dB\).

### Composite zeros and the remaining implication

Combining all terms at one gives a unit mass minus the indicated multiples of full prime groups.
At \(p_iq_i\) the identity \(u_i p_i+v_i q_i=1\) kills the sum, while at a prime the sum is one modulo that prime.
Pairwise coprimality prevents one progression of multiples with modulus at least two from covering two specified zeros.
For \(3,5\) the multiplicity at one is zero, the length is \(2\cdot2+4=8\) and the weight at three is \((1-6)^2=25\).

In C933 v194 take its degree budget parameter equal to one, all weights zero, no prime deletions and any fixed bound \(k\) on the number of further moduli.
Then \(L_*\le1\), \(G\to\infty\), \(\mu L_*=o(G)\) and the lower cutoff eventually permits \(N=d\).
The surviving indices there satisfy \(1\le j<d\), within the present cutoff.
If the moduli cover the zeros, \(R_a(j)\ge1\) there, so the lower bound of order \(G^2\) applies on strict records even for moving covers.
The composite construction only obstructs such a uniform cover.
The proposed simultaneous upper bound in the last section would contradict (1) with \(c=1\) and bounded \(2B\mu\).
The converse reduction from unrestricted orders retains the same budget hypothesis \(B\mu=O(1)\) and the same cutoff.

### Evidence and limits

I matched the mathematical bodies through the final prose newline of C933 v35, C147 v225, C904 v284, C933 v194 and C944 v1, v2, v4, v5 and v6 to the digests in their respective fixed reviews.
I checked the selected decisions and used the earlier coverage only for the indicated inputs.
R2359 checks the synthesis with the relative, geometric and plane estimates as hypotheses.
R2355 and R2358 cover the relative argument and its extension to denominators, R2356 covers the geometric constructions and R2353 covers the degree estimate over varying fields.
In the synthesis the primitive and original powers give the same relative field, so the finite index comparison and tower identity transfer the field estimate with the relative degree multiplying both logarithms.
The coefficient conclusion applies to the actual list by taking a minimal vanishing sublist, which preserves the ratio field bound and can only reduce the projective height.

I checked the source qualifications against the fixed reviews identified for ND26, Hexagon 2612.05226v1.
The local ND26 U003 and Ser26 U001 digests agree with R2338 and R2334 respectively.
The Witt input relies on the mathematical transcription for Ser26 at `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`, the correspondence of the exported declarations with that release and the reported external build and kernel checks.
The export reference traversal establishes no type check.
I used the existing source inspections at statement, normalization and applicability depth.
I did not re-audit the original source proofs, repeat the earlier project proofs in full, compile formal code or run a kernel.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C945 v1 question](../../claims/Yin_C_G0945_v1.md#origin) | I distinguished the stated motivation from the mathematical premises. |
| [Finding](#finding) | [C945 v1 statement](../../claims/Yin_C_G0945_v1.md#statement) | I checked all hypotheses, quantifiers, normalizations and conclusions (1)–(6). |
| [Finding](#finding) | [Embedding averages](../../claims/Yin_C_G0945_v1.md#averages) | I checked extension counts, the prime power means, positivity and coprime products in (7)–(8). |
| [Finding](#finding) | [Angular approximation](../../claims/Yin_C_G0945_v1.md#angular) | I checked (9), boundary singularities, the radial error, finite smoothing and the factor in (4). |
| [Finding](#finding) | [Surviving root](../../claims/Yin_C_G0945_v1.md#relation) | I checked both signs, the field and term bounds, the coefficient height and the uniform contradiction in (1). |
| [Finding](#finding) | [Large primes](../../claims/Yin_C_G0945_v1.md#large) | I checked the conditional estimates, the number of splits and simultaneous selection including zero energy. |
| [Finding](#finding) | [Remaining orders](../../claims/Yin_C_G0945_v1.md#orders) | I checked removal above the cutoff, coset orthogonality, finiteness and the length allowance in (2). |
| [Finding](#finding) | [Complete progressions](../../claims/Yin_C_G0945_v1.md#multiples) | I checked (10), inversion, divisibility, both sharp bounds in (3) and invariant multiplicities. |
| [Finding](#finding) | [First coefficient](../../claims/Yin_C_G0945_v1.md#first) | I checked (11), the norm divisibility in (6) and the distinction between the two initial indices. |
| [Finding](#finding) | [Mixed differences](../../claims/Yin_C_G0945_v1.md#mixed) | I checked (12), coefficient integrality, independence, the moment bounds and the application of (5). |
| [Finding](#finding) | [Composite indices](../../claims/Yin_C_G0945_v1.md#composite) | I checked overlaps, the relatively prime zeros, the obstruction to a bounded cover and the numerical example. |
| [Finding](#finding) | [Remaining upper bound](../../claims/Yin_C_G0945_v1.md#limits) | I checked both implications with the original cutoff and the separate strict-record comparison. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, (9), the strict threshold and relative norm descent over all degree competitors. |
| [Finding](#finding) | [C147 v225](../../claims/Yin_C_G0147_v225.md#smoothing) | I checked (16) for one logarithm with bandwidth equal to the present cutoff. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | I checked (1) and the pair conclusion of (2) over the given cyclotomic field. |
| [Finding](#finding) | [C904 v284 minors](../../claims/Yin_C_G0904_v284.md#rows) | I checked how division at each embedding acts on one set of algebraic minors. |
| [Finding](#finding) | [C904 v284 shifts](../../claims/Yin_C_G0904_v284.md#translates) | I checked the role of the common shifts and the field of the resulting short relation. |
| [Finding](#finding) | [C944 v6](../../claims/Yin_C_G0944_v6.md#statement) | I checked the general coefficient inequality in (1) for relative degree one and a fixed term bound. |
| [Finding](#finding) | [C944 v6 power degree](../../claims/Yin_C_G0944_v6.md#compression) | I checked growth of the least relative degree and preservation of the relative field. |
| [Finding](#finding) | [C944 v6 discriminant transfer](../../claims/Yin_C_G0944_v6.md#plane) | I checked where the common field and the varying-field estimates enter the synthesis. |
| [Finding](#finding) | [C944 v6 coefficient list](../../claims/Yin_C_G0944_v6.md#coefficients) | I checked applicability to relations with proper vanishing subsums. |
| [Finding](#finding) | [C944 v6 selection](../../claims/Yin_C_G0944_v6.md#decision-relations-over-the-abelian-closure) | I checked which fixed reviews supply the hypotheses of the synthesis. |
| [Finding](#finding) | [C933 v194](../../claims/Yin_C_G0933_v194.md#statement) | I checked (2)–(3) with zero weights, an empty prime set and a fixed bound on the number of moduli. |
| [Finding](#finding) | [C933 v194 angular error](../../claims/Yin_C_G0933_v194.md#angular) | I checked the additional smallness condition at the cutoff used in the comparison. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used the total natural logarithm and the root formula in the preprint convention. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the centered formula (1.2) with boundary zeros and the recorded electronic display qualification. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked Lemma 5.9 and Theorem 5.10 for the full set of rational embeddings. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 for the record minimizer. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the coefficient lemma qualification in the record input. |
| [Finding](#finding) | [AD07 U001](../literature/AD07/Yin_U001.md#theorem-1-3) | I checked the positive lower bound at bounded relative degree for an auxiliary quadratic base. |
| [Finding](#finding) | [AD07 base change](../literature/AD07/Yin_U001.md#rational-base) | I used the absolute constant after quadratic base change in the power degree estimate. |
| [Finding](#finding) | [ND26 review scope](../literature/ND26/readme.md#independent) | I distinguished the fixed section reviews from the extensions used in C944 v6. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#verification) | I checked the transcription, release correspondence and reported external verification limits. |
| [Finding](#finding) | [ND26 U003 local index](../literature/ND26/Yin_U003.md#nd26-u003-local) | I checked the direction of (4.4) for the integral minimum in C944 v6. |
| [Finding](#finding) | [ND26 U003 tower](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I checked the coefficient of both logarithmic root discriminants in (7.1). |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I matched the review of the record descent to C933 v35 (9). |
| [Finding](#finding) | [R2033 v1](Yin_R_G2033_v1.md#finding) | I matched the review of the kernel constant to C147 v225 (16). |
| [Finding](#finding) | [R2221 v1](Yin_R_G2221_v1.md#finding) | I used the independent coverage of common shifts, projective minors and the same-field pair of C904 v284. |
| [Finding](#finding) | [R2328 v1](Yin_R_G2328_v1.md#finding) | I matched the excess growth, range and angular qualification to C933 v194. |
| [Finding](#finding) | [R2359 v1](Yin_R_G2359_v1.md#finding) | I checked the scope of the C944 v6 synthesis, including its reliance on separate estimates. |
| [Finding](#finding) | [R2355 v1](Yin_R_G2355_v1.md#finding) | I checked the coverage of the relative orbit argument in C944 v1 used by v5. |
| [Finding](#finding) | [R2358 v1](Yin_R_G2358_v1.md#finding) | I checked the coverage of denominators, arbitrary base fields and the hypotheses of C944 v5 (2). |
| [Finding](#finding) | [R2356 v1](Yin_R_G2356_v1.md#finding) | I checked the geometric scope of C944 v4 for the width, lift and common plane. |
| [Finding](#finding) | [R2353 v1](Yin_R_G2353_v1.md#finding) | I checked that the degree comparison in C944 v2 allows moving fields and sublogarithmic parent height. |
| [Finding](#finding) | [R2334 v1](Yin_R_G2334_v1.md#finding) | I checked the fixed review of the two Witt steps and its external evidence boundary. |
| [Finding](#finding) | [R2337 v1](Yin_R_G2337_v1.md#finding) | I checked the uniform number field scope of ND26 (2.1) and the substitute covering bound. |
| [Finding](#finding) | [R2340 v1](Yin_R_G2340_v1.md#finding) | I checked the scope of the ND26 section 3 argument and its closed-disc qualification. |
| [Finding](#finding) | [R2338 v1](Yin_R_G2338_v1.md#finding) | I checked the independent coverage of ND26 (4.4) and the tower normalization in (7.1). |
| [Finding](#finding) | [R2339 v1](Yin_R_G2339_v1.md#finding) | I checked the scope of the geometric input from ND26 sections 5 and 6. |
| [Finding](#finding) | [R2341 v1](Yin_R_G2341_v1.md#finding) | I identified the fixed-polynomial assembly as context only. |
