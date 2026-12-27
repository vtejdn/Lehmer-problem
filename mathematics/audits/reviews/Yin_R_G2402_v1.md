---
author: Yin
---

# Independent review of the factor gap in two arithmetic directions

## Finding

I found no mathematical gap in (1), the equivalence (2), its linear independence consequence or (3) of [C901 v628](../../claims/Yin_C_G0901_v628.md#statement) at the source scopes below.
The same positive constant can be used throughout for fixed $b,e$, including arbitrary initial phase orders and all positive dimensions in (3).
The partial degree bound is on $P$ before the monomial substitution, and each phase at a position $(i,j)$ is $\zeta_0^i\eta_0^j$.
This finding concerns the intermediate Claim alone and makes no Task or adoption decision.

I completed this review for Sheng Yin (Yin) at 2026-12-27T22:10 UTC as a delegated Codex reviewer in a fresh isolated context with no role in proof development or repair.
I inspected the entire 12,366-byte working file `mathematics/claims/Yin_C_G0901_v628.md` with SHA-256 `481B8E025A1138602EAA223DF5D351B23A089851A54152A8B9EA728AF56C9F04`.
I first read the fixed proof and the mathematical bodies of its necessary inputs with assessment histories excluded.
I formed my initial findings before consulting the fixed decisions, earlier review findings, their bindings and the local source inspections.
I received no proof development discussion or author defense.

### Compression and the two span estimates

The leading and constant coefficients of the primitive minimum have absolute value at most $\exp\mu$ by the root formula, so a sequence with $\mu\to0$ eventually consists of units.
The relevant height is $\mu/[\mathbb Q(\alpha):\mathbb Q]$.
For a power attaining the least degree $D$ over $\mathcal A=\mathbb Q^{\rm ab}$, the relative automorphisms over that power multiply $\alpha$ by a cyclic group of order $\ell$.
It follows that $z_0=\alpha^\ell$ generates the minimizing field over $\mathcal A$ and that $[\mathbb Q(\alpha):\mathbb Q(z_0)]=\ell$ by the power equation and scalar extension.
Thus $[\mathbb Q(z_0):\mathbb Q]h(z_0)=\mu$.
Writing $K_0=\mathbb Q(z_0)\cap\mathcal A$, Galois base change gives $[\mathbb Q(z_0):K_0]=D$.
The rational-base estimate in AD07, with its auxiliary quadratic base, gives $D\to\infty$ and $[K_0:\mathbb Q]\ll(\log D)^4$.
Every further positive power of $z_0$ still generates $\mathbb Q(z_0)$ over $K_0$ by minimality and the degree inequalities after extension to $\mathcal A$.

I checked the lower bound used in v23 through the varying-field argument in C944 v6.
Under a putative span times height of $o(\log D)$, grouping exponents modulo $\ell$ and choosing a minimal dependence over $\mathcal A$ gives a dependence over $K_0$ by the unchanged power basis.
For its width $X$ in $z_0$, the signed minors give coefficient height $h_1=o(\log D)$ and uniqueness makes the differentiated relation nonzero.
Dividing the exponents by their gcd gives a simple root in the same relative field, at primitive width $D\le N\le X=o(D(\log D)^5)$ by AD07.
The power basis discriminant bound gives $\delta_{K_0}=O(\log D)$.
These are the hypotheses for v5, including the relative degree bound $D\gg N/(\log N)^5$.
Its local normalization divides by a largest coefficient at each finite place, with total extra logarithmic cost controlled by $h_1$.
At a good first contact the lifted Eisenstein factor has degree equal to the ramification index after unramified base change, so the tame charge occurs once in the relative different.
The other contacts use the closed-disc estimate of C940 v1, the two complex radii and the excess estimate with parameter $\lceil(\log N)^6\rceil$.
For $C_*=32^{18}$ the cutoff exponent $10(C_*+10)$ exceeds each of $19,7C_*,6C_*+1$ by more than five.
The resulting relative discriminant bound transfers back to the minimum at width $X$ by the integral lattice inequality (4.4).

In v4 the absence of a vanishing subsum forces full rank on the component through the point and connects its monomials by minimal dependences.
The normalized minors of tangent derivatives represent each edge quotient with numerator and denominator supported in a bounded dilate of the factor polytope.
Counting the shifts modulo the factor and adding the edge segment bounds the ratio of widths independently of the coefficients.
The vertex determinant controls splitting on power covers since the lattice index $e_0/c^{r-1}$ is integral for the determinant $e_0$, rank $r\ge2$ and $c$ factors above one geometric component.
This yields the required irreducibility on all further lattices containing the chosen direction.
ND26 Theorem 6.1 then gives one plane for all required covers over the varying field.
Separation on the first coordinate retains the parent coefficient list, and a removed content vanishing at $z_0$ would split the original sum by the second exponent.
Thus the plane size $N_4$ is comparable to $X$, and v2 applies to the squarefree minimum of degree $D$ with nonzero constant term.
I checked the use of one infinite place for both cover averages, the common branch indices before the cover-dependent deletions, and the recovery of the original counts by the Gram bounds and finite Parseval.
The deficit is $o(D\log N_4)$ at fixed cover exponent, giving $D/N_4\to1$.
Then $Xh(z_0)\ll\mu/[K_0:\mathbb Q]\to0$, which contradicts the folded discriminant estimate in v6.
Indeed its averages select one base embedding with small radial error and small angular sums at all the finitely many exponent differences, making the same normalized squared mean tend to both zero and one.
Summing the bounds for consecutive gaps gives $Wh(\alpha)\le(t-1)(h_{\rm pr}(a)+\log t)$ on any minimal zero sum of $t$ terms with coefficient vector $a$.
This gives the required lower bound on projective coefficient height.

For the upper estimates in v7, the original nonzero sums across a largest gap give intersecting spans and a minimal dependence crossing the gap.
For $r$ rows at scale $H_0\gg D^\epsilon$ the signed determinant products are units in fields of degree at most $D^{2r}$ and logarithmic root discriminant $O_r(\log D)$.
The exponent $\epsilon/(4r)$ makes the field cost in C933 v53 negligible.
A two-term zero block has quotient $-1$.
In a larger minimal zero block, move one term to the other side so the remaining summands and their sum are units.
All finite terms in C933 v53 (2) vanish, and the archimedean expression is the projective height by the product formula for the sum.
This bounds every pairwise quotient height by $o(H_0)$.
The last-row cofactors force a block crossing the chosen cut, and a common pair of permutations works for a fixed positive fraction of the conjugates.
Their pairwise quotient heights are $o(h(w))$ for the compressed base $w$ of v7.
Transitivity bounds the number and diameters of the connected components for this distance threshold.
Each component product has bounded relative degree and height at most $\mu$, hence is torsion by AD07.
Taking the product of the quotients from a vertex to its component contradicts the distance bound.
This checks the two subpower estimates for the actual minimal sum, including the conversion to width divided by its exponent gcd.

### Reduction with arbitrary phases

A nonzero specialization with a root excludes two zero exponents.
For rational coefficients the Laurent specialization stays nonzero on dividing the exponents by their gcd, since substitution back is injective.
Its width is at least $D$, so the primitive direction escapes every fixed box.
This excludes either coordinate being zero on the tail and makes the weights distinct on the original box, regardless of signs.
A line support would give a bounded-degree equation over $\mathcal A$ for a nonzero power of $\alpha$ times a phase.
For the selected irreducible factor, another rational relation on its support would give a resultant of degree at most $2b^2$ vanishing at $x_1$ unless the factor divided that relation.
Evaluation annihilates the image of the specialized Sylvester map even at a degree drop.
The degree in each variable forces a scalar quotient.
Hence the kernel is a line and no proper nonempty subsum vanishes.

The phases are in $\mathcal A$ and have modulus one everywhere, so C944 v6 and v7 apply to the actual summands.
The embedding minors and the norms of the sums above successive gaps give $L\asymp_b Wh(\alpha)$ at original width $W$, with $L\gg_b\log D$.
Extending the embedding from the house bound to include both phases gives a top gap $O_b(\mu W)$, with no factor for the degree of the phase field.
A primitive first vector along this gap in the full group of support differences has a bounded choice of completion for fixed $b$.
After division by the gcd $g$ of the actual differences, $j,q$ are coprime, $j/q=O_b(\mu)$ and $q\asymp_b W/g$.
The monomial substitution preserves nonunits and the translated support generates the entire difference lattice in the new coordinates.
The weights of each of the two logarithmic differential operators vary across the support, so neither differentiated coefficient vector lies on the kernel line.
The residue decomposition over $\mathcal A(z_0)$ gives $\ell\mid g$, whence $\beta=\alpha^g$ lies in $\mathbb Q(z_0)$.

For each embedding over $\mathbb Q(\beta)$ the phase ratios give a translate meeting the equation at the point of relative first-coordinate degree $D$.
A bounded-degree resultant over $\mathcal A$ forces a common geometric factor there.
The normalized conjugate factors all have the same support, whose differences contain the differences of the product in their integral span.
Thus each ordered pair of factors determines both ratios uniquely, bounding $[K:\mathbb Q(\beta)]$ by the square of the number of factors.
The cyclotomic intersection is contained in $K_0$, giving $\varphi(T)\ll_b(\log D)^4$ and $T\le2\varphi(T)^2$ for the new phases.
This gives both $T=d^{o(1)}$ and $\log T=o(L)$.
The original phase orders were unrestricted.

The specialized equation for $\beta$ gives $D\le W/g$, and v7 supplies the upper bound $W/g=o(D^{1+\epsilon})$ for each fixed $\epsilon>0$.
Together with $D\le d\ll_b D(\log D)^4$ these give $q=d^{1+o(1)}$, while $L=d^{o(1)}$ follows from the estimate on $Wh(\alpha)$.
The coordinate field has degree at least $D$, so its index in $K$ is $d^{o(1)}$.
In $\mathbb Q(z_0,\zeta,\eta)$ the product basis uses a bounded relative number of powers of a primitive $T$-th root.
Hadamard and the tower formula give $\delta_K\le\log q+O_b(1+\log\log D)+2\mu$.
This calculation uses preservation of total measure at $z_0$ and requires no such equality at $\beta$.

### Lower bound for the scaled inverse

I checked C944 v22 on the resulting primitive equation $H$ with its new fixed degree bound.
For $n=\deg_Y H$ the generic slope values have multiplicity $n/r$ over the roots of $G_0$ by separability and the field tower.
Thus the Gauss valuation difference of the two contents is $r/n$ times the sum of the $n$ valuations of $q-j\kappa_i$.
Distinct weights for large $q$ exclude an identically zero factor.
The resultant size and bounded-degree factor bound give $\log(C_A C_P)=O(L)$.

In v16 repeated logarithmic differentiation and interpolation at the distinct weights force a highly divisible difference when $v_p(q-j\kappa_i)$ is large.
Dividing the exponent difference by its gcd costs at most a bounded integer valuation.
Choosing a primitive pair $(m,l)$ maximizing $v_p(mj+lq)$ then works simultaneously for every root.
At a nearest center, rescaling the character gives transcendental residue since otherwise the reduced coefficient equation would make the Gauss variable algebraic.
The two derivations of v15 at this same valuation and its trace obstruction bound the contact by the clipped distance with coefficient one, plus $l|v_p(\eta_i)|$ and a fixed integer valuation error.
On the rational base the sum of the residues of $g'(X)-c/X$ inside the open unit disk equals $-c$ for a nonzero constant $c$.
The resulting Gauss norm lower bound extends by continuity, and tracing $X\,dg/dX-c$ loses at most the valuation of the local degree, also at small primes.

In v20 the coefficient actions over a fixed generic root occur in each orbit with multiplicity equal to the orbit size divided by $n$.
This gives the same weights on specializing a component through the point.
Averaging all actions after lifting each embedding removes any dependence on the intersection with the coefficient field.
The height comparison of v9 uses rational irreducibility for its first assertion, with fixed boxes taken before limits in both the shifts and the two strips.
Rescaling separately on the two signs of the discrepancy gives the sum of absolute differences.
For a random integral combination the loss for a clipped minimum is at most $1/(p-1)+m_p/\lceil L\rceil$ in expectation.
Its logarithmically weighted sum is $o(L)$, and inclusion and exclusion recover the maximum on the stable list.
Applying the comparison to $Y,Y^{-1}$ and using the actual unit gives the endpoint content bound, so the total root valuation error in v16 is $o(L)$.

Since $j/q\to0$ and $l\ge1$, the bounded list of pairs gives positive $n_p=mj+lq$ eventually and $\sum_p v_p(n_p)\log p=O(L)$ over the chosen primes by grouping equal pairs.
The heights satisfy $n_p h(\beta)=O(L)$.
After transfer, every embedding of the coordinate field has the same number of lifts to $K$.
For the twists $\zeta^m\eta^l$ the added levels in C901 v627 cost at most $\log T=o(L)$.
The all-powers degree bound excludes at most $d^2/D$ ordered pairs with torsion quotient.
For the other pairs the product over their entire Galois-stable set bounds the large levels after telescoping, while prime powers up to $L/\sqrt{\log L}$ cost $o(L)$.
In v626 the fractional-depth estimate uses extraction above $1/(p-1)$ and the derivative of a representative of the remaining torsion factor.
The compositum estimate uses the maximal displacement valuation outside the common stabilizer and the uniformizer bound $1/e_i+1/(p-1)$.
A common residue lift supplies the reciprocal ramification term from the last level.
Consequently Cauchy–Schwarz on the intervals above the two differents gives mean excess $o(L)$.
Using the union of the disjoint prime sets once gives $\log C_P-\log C_A\le r\delta_{\mathcal P}(K)+o(L)$, since the transfer uses the average over $n$ roots.

On the disk avoiding the coefficient zeros, the resultant zeros and the zeros of $A$, the two largest terms constrain each continuous branch log modulus to a union of boundedly many intervals of bounded length.
Cauchy's estimate therefore bounds every logarithmic derivative at the center, giving the factor $(q/2)^r$ against the leading coefficient in the size bound.
The invertible binary change in v22 retains irreducibility and gives extreme coefficients $B^r j^r G_0(X,q/j)$ and $(-J)^r A$.
At $p\mid B$ the latter has a unit coefficient since $C_A\mid J$ and $(J,B)=1$.
Elsewhere the former bounds the content by $C_P$ prime by prime.
At $x$ the inverse is defined because $yH_Y$ and $z$ are nonzero.
Its height is $O(L)$, so v9 cancels the factor $r$ in the discriminant term and leaves $h_{\rm pr}(A)/r$.

For v19 the cleared slope identity survives on each geometric component and under rescaling $Y$.
In the characteristic-zero sequence field the logarithmic variation has no pole on any branch.
At a zero of the normalized leading coefficient the moving-center term vanishes, and at other nonzero finite centers the slope is integral there.
The calculation at infinity needs no moving-center term.
The characteristic polynomial thus has constant coefficients.
The two coefficients normalized to one at distinct levels force both scalar variations to vanish.
Algebraic dependence on the normalized $A$ specializes to bounded-degree root equations along the selected subsequence, giving the uniform component height bound.
The scaling field has degree at most $n$, so the relative norm of the original $\alpha$ has height at most $\mu$ and is eventually torsion.
Taking its power only after this step gives $h(\lambda)\le h(\alpha^{gq}/\lambda)=h(y/\lambda)$ without adjoining $\eta$.
The component product gives $L\ll_b 1+h(x)+h_{\rm pr}(A)$.
Since $h(x)=o(L)$ and $r$ is bounded, the positive saving in (5) follows along every allowed sequence of scales.

### Upper bound and contradiction

In C944 v21 the nonconstant projection on each geometric component gives bounded coordinate degrees over the slope.
In the notation of v21, $[\mathbb Q(z):\mathbb Q]\ge d/(m m_Xm_Y)\to\infty$.
Consequently the lowest nonzero coefficients of the two symmetric products in the pairing argument survive specialization.
The two actual coordinates come from one retained pair of series under a single embedding at the place.
The discriminant orders in v17 bound the required truncations, and the recursion after separation bounds all later coefficients over one bounded-degree field.
The identity $d\log S=Z\,d\log X$ for $S=X^qY^{-j}$ and $Z=w^M$ forces $q\mid\operatorname{ord}_w Y$.
The bounded orders therefore vanish for both coordinates.
If $X/a=1+c w^u+\cdots$ then $S/S(0)-1$ begins with $uc w^{M+u}/(M+u)$, including at a singular center.
The bounds on the normalized powers use integer binomial coefficients at finite places and exponential bounds at infinity.
They give one integer cutoff $N$ of logarithm $O(L)$ without including the possibly large height of $S(0)$.

For each contributing embedding $\tau$ choose the conjugate $\xi$ of $\omega$ whose image under the fixed local embedding equals $\tau\omega$.
The assigned branch satisfies $0<|S(0)/\xi-1|_v<|z_\tau|_v$ since the normalized increment has order strictly larger than $M$.
The divided difference of order $M+u$ kills the constant target and has noncancelling leading term, bounding the number of parameters by $M+u$.
Each assigned parameter on the fixed branch determines one embedding of the coordinate field, which has exactly $m$ extensions to $K$.
For $0<v_p(z_\tau)<1$ only $p\nmid J$ contributes and the sum over $ef$ embeddings is bounded by the local different contribution in $K$.
For the remaining positive terms the auxiliary order $k'$ is at least two by strict proximity, so $k'\le2(k'-1)$.
The orbits over the center field have trivial stabilizers since every $\xi$ generates the same cyclotomic field.
Summing the degrees over representatives therefore costs exactly the center degree times $t$, including $t=1$.
This also accounts for the complex embeddings in the excess identity.

For the center field enlarged by $\omega$ the product basis gives logarithmic root discriminant $O(L+\log t)$.
The height and nonunit prime weight of $S(0)/\xi$ are respectively $O(qL)$ and $O(L)$.
With $C_*=32^{18}$, the integer ceiling of $q^{1/(C_*+1)}/(1+\log t)$ tends to infinity and absorbs the degree term in ND26 (2.1).
After division by $L$ the upper error is bounded by a constant times $d^{-1/(C_*+1)+o(1)}$, which tends to zero.
The choice $J=C_A C_P N$, $B=JN+1$ meets the cutoff, coprimality and size constraints simultaneously.
Both bounds concern $J/(Bz)$ for precisely the same $K$.
Adding $\delta_{\mathcal P}(K)$ to the upper bound costs at most the subtracted contribution at primes dividing $J$.
The result is at most $\log q+o(L)$, contradicting (5) with fixed positive saving.

### Coefficients, collisions and Laurent divisors

Failure of a uniform bound would give a sequence with $\mu\to0$.
Both exponents zero give a constant, so a nonzero specialization cannot vanish there.
Otherwise put $a=\gcd(|a_1|,|a_2|)$ and $s_i=a_i/a$.
The reduced Laurent polynomial over $\mathcal A E$ is nonzero and has width at most $b(|s_1|+|s_2|)$.
Shifting to a polynomial preserves the root $\alpha^a\ne0$, of relative degree at least $D/e$ by the tower law even if the fields intersect.
Hence $\max_i|s_i|\to\infty$, excluding a single zero exponent along such a tail.
The nonzero product over the embeddings of $E$ has rational coefficients by permutation of the factors and partial degrees at most $be$.
Every nonzero kernel vector is an integral multiple of $(s_2,-s_1)$, so eventually even the enlarged box has distinct weights.
After inserting the two unchanged phases every surviving monomial still has nonzero coefficient at its own power.
The identity embedding gives the root, contradicting the rational result at bound $be$.
This avoids any assumption that conjugating coefficients preserves nonvanishing after a specialization with collisions.

For $\mu<\kappa_{b,e}$, (1) forces every relation to have identically zero specialization, exactly the coefficient sums of (2).
Conversely those sums annihilate the Laurent polynomial identically, and (2) excludes any nonzero specialization with a root below the threshold, giving (1).
This includes all collisions and zero exponents.
Taking both phases equal to one and choosing one representative per weight gives independence, preserved under a common shift since $\alpha$ is nonzero.

Cap the constant at $\log 2$ to include nonprimitive divisors and constants.
In one variable an initial monomial has measure zero and removing it gives a nonzero constant coefficient.
For content one, additivity and the root formula select a primitive irreducible factor of positive measure with a nonzero nontorsion root.
Its measure equals $\mu$ there.
The complex Laurent quotient is defined at this root, so the parent vanishes and its monomial multiplier can be cancelled.
This proves the base case even when the quotient has arbitrary complex coefficients.

In higher dimension $M(i-i')=j'-j$ forces equality of the last two exponents once $M$ exceeds both last widths and the other coordinates agree.
The substitution is a ring homomorphism, preserving divisibility and integrality of the divisor, and the parent retains the same polynomial and phases.
For fixed $G$, nonzero coefficient polynomials exclude zero fibres off a null set by logarithmic integrability.
For positive last width $R$, C345 v161 applies with $H=M$, $N=1$ and zero angle.
Its preimage average gives the upper error and its reflected root estimate with the measurable-set inequality gives the lower error uniformly in the fibre coefficients.
The binomial case is exact and width zero follows by Haar invariance under the power map.
The term count and width are bounded by those of $G$, so Fubini gives an error $O_G(\log(2M)/M)$.
Positive measure therefore persists eventually, and the same lower bound in dimension one less passes to the limit.
The error may depend on $G$ while the gap depends only on $b,e$.

### Source evidence and limits

The mathematical prefixes of C944 v21, v22 and v23 through the last text line with one final LF match the SHA-256 values in R2399, R2400 and R2401 respectively.
I checked the selected decisions and their coverage against the invocations above.
The earlier C345 v965 digest in R2186 differs from the present prefix.
I checked the current local formulas directly.
The filtration of the integer lattice gives degree $ef$, interpolation on an integral power basis gives the inverse derivative for its trace dual, and testing every integral base multiple gives the tower product by transitivity.
Division by $\log p$ converts the logarithmic valuation to $v_p(p)=1$.
The later clarification recorded in that decision concerns a construction unused here.

I found the local source identifications and evidence adequate for these applications.
I used Den09 for logarithmic integrability and the root formula, with the degree normalization from Smy08.
I used the house bound at the statement scope of Dimitrov's 2019 v1 Theorem 1.
For the geometric input I used the recorded inspection of Nguyen-Dang, Hexagon 2612.05226v1, Theorem 6.1 and its toric Bertini hypotheses at the scope of R2339.
The varying-field ramification and degree estimates are the project arguments in C944 v5 and v2.
The local proof in C940 supplies the closed-disc step, and the trace calculation and Conrad supply the different independently of the unchecked Serre attribution.

For C933 v53 I accept the arithmetic Jacobian inequality (J) at statement and applicability depth for Ope26u revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
The two fields coincide, the relative charge is zero and the fixed finite list precedes the placewise choices.
The external comparison of the final theorem supplies no separate challenge comparison for (J).
For ND26 Theorem 2.1 I used R2337's direct covering bound and the full factor $R^{C_*}$ on the discriminant term.
The sharper covering attribution is unnecessary here.
The two Witt tests use the same point and valuation sets fixed in advance, with width $27\le32$ and size $R^{32}$.
I rely on R2334 and the Ser26 transcription at `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`, subject to release correspondence, export fidelity, the reported external build and kernel checks and their trusted foundations.
Both intermediate declarations lie outside the direct challenge targets.
The export reference traversal supplies no type check.
I used the cited local evidence without reopening the original publications, independently proving the external theorems, running Lean or repeating the export and kernel checks.
The proof gives a nonexplicit constant and supplies no bounded parent for an arbitrary polynomial of small positive measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C901 v628 Two rows](../../claims/Yin_C_G0901_v628.md#origin) | I checked the comparison with the earlier two-row statement as motivation only. |
| [Finding](#finding) | [C901 v628 Gap and kernel](../../claims/Yin_C_G0901_v628.md#statement) | I checked all three assertions, the equivalence and the common constant with the stated quantifiers. |
| [Finding](#finding) | [C901 v628 Rational case](../../claims/Yin_C_G0901_v628.md#rational) | I checked the hypotheses for v23 and all the field, phase, degree and height bounds in (4). |
| [Finding](#finding) | [C901 v628 Slope comparison](../../claims/Yin_C_G0901_v628.md#comparison) | I checked (5), the common scales, the error exponent and the cancellation of the prime contributions. |
| [Finding](#finding) | [C901 v628 Coefficient fields](../../claims/Yin_C_G0901_v628.md#coefficients) | I checked the primitive direction, the norm with fixed phases and both implications in (2). |
| [Finding](#finding) | [C901 v628 Laurent divisors](../../claims/Yin_C_G0901_v628.md#variables) | I checked the content case, complex divisibility, noncollision, fibre estimates and induction in every dimension. |
| [Finding](#finding) | [C901 v628 Range](../../claims/Yin_C_G0901_v628.md#scope) | I checked the limits on phases, parent support and external verification. |
| [Finding](#finding) | [C345 v1012 Earlier rows](../../claims/Yin_C_G0345_v1012.md#statement) | I identified the two rational rows in (2) as context without using the return theorem. |
| [Finding](#finding) | [Den09 U001 Measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability Haar measure, natural logarithms, the root formula and integrable logarithms on Laurent fibres. |
| [Finding](#finding) | [Den09 U001 Degree correction](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the distinction between total measure and absolute height in this source. |
| [Finding](#finding) | [Smy08 U001 Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive leading coefficient, all place weights, multiplicities and fixed-degree finiteness. |
| [Finding](#finding) | [C944 v23 Plane reduction](../../claims/Yin_C_G0944_v23.md#statement) | I matched (1) to the rational specialization and checked (2), (3) and simplicity with unbounded initial orders. |
| [Finding](#finding) | [C944 v23 Relative degrees](../../claims/Yin_C_G0944_v23.md#powers) | I checked the unit tail and the common abelian field of the compressed powers. |
| [Finding](#finding) | [C944 v23 Rational kernel](../../claims/Yin_C_G0944_v23.md#kernel) | I checked the signed weights, line exclusion and the Sylvester argument with possible degree drops. |
| [Finding](#finding) | [C944 v23 Height and gaps](../../claims/Yin_C_G0944_v23.md#size) | I checked the phase heights, embedding minors, integral subsums and house estimate. |
| [Finding](#finding) | [C944 v23 Lattice coordinates](../../claims/Yin_C_G0944_v23.md#basis) | I checked the fixed degree bound, Laurent irreducibility and derivative nonvanishings. |
| [Finding](#finding) | [C944 v23 Common divisor](../../claims/Yin_C_G0944_v23.md#residues) | I checked divisibility by the compression exponent and the lower bound on primitive width. |
| [Finding](#finding) | [C944 v23 Geometric factors](../../claims/Yin_C_G0944_v23.md#translations) | I checked the common factor and uniqueness of both ratios for each ordered pair. |
| [Finding](#finding) | [C944 v23 New phases](../../claims/Yin_C_G0944_v23.md#orders) | I checked the cyclotomic intersection, totient bound and all subpower estimates. |
| [Finding](#finding) | [C944 v23 Larger field](../../claims/Yin_C_G0944_v23.md#field) | I checked the integral product basis and descent of the discriminant estimate to the field with both phases. |
| [Finding](#finding) | [C944 v23 Reduction inputs](../../claims/Yin_C_G0944_v23.md#limits) | I checked the distinct sources for the upper and lower span bounds. |
| [Finding](#finding) | [C944 v22 Lower estimate](../../claims/Yin_C_G0944_v22.md#statement) | I checked both content and height estimates and the extra hypotheses for a positive multiple of the coefficient height. |
| [Finding](#finding) | [C944 v22 Generic multiplicities](../../claims/Yin_C_G0944_v22.md#images) | I checked the degree ratio, nonzero evaluation and size of both contents. |
| [Finding](#finding) | [C944 v22 Prime selection](../../claims/Yin_C_G0944_v22.md#local) | I checked the Gauss valuation identity, character choice and endpoint error. |
| [Finding](#finding) | [C944 v22 Two averages](../../claims/Yin_C_G0944_v22.md#transfer) | I checked the orbit weights and the use of all embeddings in the specified field. |
| [Finding](#finding) | [C944 v22 Coefficient norm](../../claims/Yin_C_G0944_v22.md#complex) | I checked the uniform disk and the logarithmic derivatives on the simple branches. |
| [Finding](#finding) | [C944 v22 Inverse slope](../../claims/Yin_C_G0944_v22.md#scaled) | I checked the invertible substitution, leading and constant coefficients and the primewise content bound. |
| [Finding](#finding) | [C944 v22 Twisted coordinate](../../claims/Yin_C_G0944_v22.md#power) | I checked the component bound and the torsion norm before taking the large power. |
| [Finding](#finding) | [C944 v22 Lower bound scope](../../claims/Yin_C_G0944_v22.md#limits) | I checked the remaining condition on primes for the matching upper bound. |
| [Finding](#finding) | [C944 v21 Upper estimate](../../claims/Yin_C_G0944_v21.md#statement) | I checked the hypotheses and the quantifiers for the cutoff and prescribed divisor in (1). |
| [Finding](#finding) | [C944 v21 Slope degree](../../claims/Yin_C_G0944_v21.md#projection) | I checked the use of the coordinate field index and survival of the projection equations. |
| [Finding](#finding) | [C944 v21 Local series](../../claims/Yin_C_G0944_v21.md#branches) | I checked simultaneous matching, bounded orders and one cutoff for all places. |
| [Finding](#finding) | [C944 v21 Phase targets](../../claims/Yin_C_G0944_v21.md#phase) | I checked the strict local inequalities and the multiplicity allowed for each parameter. |
| [Finding](#finding) | [C944 v21 First orders](../../claims/Yin_C_G0944_v21.md#different) | I checked the truncation by the numerator and the full-field different at the remaining primes. |
| [Finding](#finding) | [C944 v21 Higher orders](../../claims/Yin_C_G0944_v21.md#orbits) | I checked the orbit count, extension multiplicities and the two terms in the excess identity. |
| [Finding](#finding) | [C944 v21 Field costs](../../claims/Yin_C_G0944_v21.md#height) | I checked the discriminant bound, nonunit prime weight and choice of the integer in (2.1). |
| [Finding](#finding) | [C944 v21 Upper bound scope](../../claims/Yin_C_G0944_v21.md#scope) | I checked the extent of the Witt evidence and the case of trivial character value. |
| [Finding](#finding) | [C944 v6 Least power degree](../../claims/Yin_C_G0944_v6.md#compression) | I checked divergence over the abelian closure, including its direct use before the coefficient norm. |
| [Finding](#finding) | [C944 v6 Lower span input](../../claims/Yin_C_G0944_v6.md#statement) | I checked the lower bound on projective height for the phased summands of v23. |
| [Finding](#finding) | [C944 v6 Angular estimate](../../claims/Yin_C_G0944_v6.md#relative) | I checked the choice of a single base embedding for the finitely many differences. |
| [Finding](#finding) | [C944 v6 Minimal list](../../claims/Yin_C_G0944_v6.md#dependence) | I checked descent of the relation, the derivative and the width after division by the exponent gcd. |
| [Finding](#finding) | [C944 v6 Relative discriminant](../../claims/Yin_C_G0944_v6.md#plane) | I checked the return to the same root field and the hypotheses of the varying-field degree estimate. |
| [Finding](#finding) | [C944 v6 Coefficient bound](../../claims/Yin_C_G0944_v6.md#coefficients) | I checked the product formula across each gap of a minimal sum. |
| [Finding](#finding) | [C944 v7 Upper span input](../../claims/Yin_C_G0944_v7.md#statement) | I checked both uniform little-oh estimates for the actual minimal summands. |
| [Finding](#finding) | [C944 v7 Power reduction](../../claims/Yin_C_G0944_v7.md#powers) | I checked the residue classes, coefficient field and choice of a dependence across a large gap. |
| [Finding](#finding) | [C944 v7 Signed products](../../claims/Yin_C_G0944_v7.md#units) | I checked the absolute degree, discriminant and scale for the use of C933 v53. |
| [Finding](#finding) | [C944 v7 Determinant](../../claims/Yin_C_G0944_v7.md#last) | I checked the fixed rows and selection of a common pair of permutations. |
| [Finding](#finding) | [C944 v7 Conjugate graph](../../claims/Yin_C_G0944_v7.md#graph) | I checked transitivity, bounded diameter and the contradiction using the component product. |
| [Finding](#finding) | [C901 v625 Earlier induction](../../claims/Yin_C_G0901_v625.md#variables) | I compared the specialization and integration argument alone with its present use. |
| [Finding](#finding) | [C345 v161 Fibre estimate](../../claims/Yin_C_G0345_v161.md#statement) | I checked both inequalities of (1) for unit second exponent and zero phase. |
| [Finding](#finding) | [C345 v161 Preimages](../../claims/Yin_C_G0345_v161.md#norm) | I checked the folded root product, uniform averaging and exact binomial case. |
| [Finding](#finding) | [C345 v161 Regularization](../../claims/Yin_C_G0345_v161.md#layers) | I checked the derivative and sublevel bounds independently of fibre coefficients. |
| [Finding](#finding) | [BS13 U001 Measurable sets](../literature/BS13/Yin_U001.md#bs13-u001) | I checked Theorem 2.1 for distinct imaginary frequencies with no frequency size condition. |
| [Finding](#finding) | [C345 v775 Equal measure](../../claims/Yin_C_G0345_v775.md#compression) | I checked the cyclic extension, ordinary degree and unchanged intersection at a minimizing power. |
| [Finding](#finding) | [C345 v775 Cyclotomic fields](../../claims/Yin_C_G0345_v775.md#phases) | I used the Galois intersection identity alone. |
| [Finding](#finding) | [AD07 U001 Relative height](../literature/AD07/Yin_U001.md#rational-base) | I checked the auxiliary discriminant-five base and the dependence on the relative degree. |
| [Finding](#finding) | [Smy08 U001 Original unit](../literature/Smy08/Yin_U001.md#smy08-house) | I checked the exact house bound of Dim19 v1 for the monic noncyclotomic minimum of degree greater than one. |
| [Finding](#finding) | [Hun74 Gauss lemma](../literature/Hun74/readme.md#primitive-products) | I checked content multiplicativity for clearing denominators and passing to primitive factors. |
| [Finding](#finding) | [Mil22 U001 Phase degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the totient formula for the joint order. |
| [Finding](#finding) | [Mil22 Component fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the separability and orbit facts for normalized factors. |
| [Finding](#finding) | [C944 v4 Geometric width](../../claims/Yin_C_G0944_v4.md#statement) | I used the characteristic-zero width inequality (1) without its conditional arithmetic application. |
| [Finding](#finding) | [C944 v4 Tangent derivatives](../../claims/Yin_C_G0944_v4.md#wronskians) | I checked the support bounds and quotient of minors within the function field. |
| [Finding](#finding) | [C944 v4 Width comparison](../../claims/Yin_C_G0944_v4.md#volume) | I checked the two lattice counts and projection along an edge. |
| [Finding](#finding) | [C944 v4 Rank reduction](../../claims/Yin_C_G0944_v4.md#coordinates) | I checked the subsequence and exclusion of rank one by the relative power degrees. |
| [Finding](#finding) | [C944 v4 Pullbacks](../../claims/Yin_C_G0944_v4.md#lattice) | I checked the vertex index and Galois descent for the chosen factor on further covers. |
| [Finding](#finding) | [C944 v4 Common plane](../../claims/Yin_C_G0944_v4.md#plane) | I checked the simultaneous parameters and removal of content without losing the point. |
| [Finding](#finding) | [C944 v5 Varying ground field](../../claims/Yin_C_G0944_v5.md#statement) | I checked the hypotheses for (2) at the primitive width. |
| [Finding](#finding) | [C944 v5 Relative basis](../../claims/Yin_C_G0944_v5.md#discriminants) | I checked the fractional ideal contribution and subtraction of the base discriminant. |
| [Finding](#finding) | [C944 v5 Exceptional orders](../../claims/Yin_C_G0944_v5.md#excess) | I checked the full discriminant factor and the logarithmic cutoff. |
| [Finding](#finding) | [C944 v5 Local scaling](../../claims/Yin_C_G0944_v5.md#places) | I checked the normalization at denominator primes and its total height cost. |
| [Finding](#finding) | [C944 v5 Tame contribution](../../claims/Yin_C_G0944_v5.md#contacts) | I checked the unramified base and the single charge for the chosen embedding and prime. |
| [Finding](#finding) | [C944 v5 Complex estimates](../../claims/Yin_C_G0944_v5.md#infinite) | I checked the grouped losses and the final use of the product formula. |
| [Finding](#finding) | [C944 v1 Embedding determinant](../../claims/Yin_C_G0944_v1.md#fields) | I checked the fractional ideal correction for centers and the integral specialization for compressed powers. |
| [Finding](#finding) | [C944 v1 Implicit function](../../claims/Yin_C_G0944_v1.md#finite) | I checked the low Taylor coefficient and the valuation bound for the critical displacements. |
| [Finding](#finding) | [C944 v1 Simple contacts](../../claims/Yin_C_G0944_v1.md#tame) | I checked the Eisenstein factor and tame relative different. |
| [Finding](#finding) | [C944 v1 First radius](../../claims/Yin_C_G0944_v1.md#radii) | I checked the bounded frequency zero count and its use in bounding the exceptional embeddings. |
| [Finding](#finding) | [C944 v1 Second radius](../../claims/Yin_C_G0944_v1.md#jensen) | I checked the displacement sum with the initial zero removed when necessary. |
| [Finding](#finding) | [C940 v1 Closed discs](../../claims/Yin_C_G0940_v1.md#application) | I checked the logarithmic sum by increasing the discs, including zero local error. |
| [Finding](#finding) | [C944 v2 Degree recovery](../../claims/Yin_C_G0944_v2.md#statement) | I checked the varying-field asymptotic implication with the height of the parent. |
| [Finding](#finding) | [C944 v2 One embedding](../../claims/Yin_C_G0944_v2.md#place) | I checked the two cover averages at a common infinite place. |
| [Finding](#finding) | [C944 v2 Fixed grid](../../claims/Yin_C_G0944_v2.md#grid) | I checked the branch losses and the common indexing of the selected roots. |
| [Finding](#finding) | [C944 v2 Sheet counts](../../claims/Yin_C_G0944_v2.md#gram) | I checked the rank estimate for the original label counts after deletions. |
| [Finding](#finding) | [C944 v2 Cover sums](../../claims/Yin_C_G0944_v2.md#sum) | I checked the frequency ranges, Parseval and the conclusion for the specified divisor. |
| [Finding](#finding) | [C933 v53 Unit sums](../../claims/Yin_C_G0933_v53.md#statement) | I checked (2) for the minimal signed blocks with no escape hypothesis. |
| [Finding](#finding) | [C933 v53 Fixed list](../../claims/Yin_C_G0933_v53.md#jacobian) | I checked finite generation, height control and the order of the place choices. |
| [Finding](#finding) | [C933 v53 Prime penalty](../../claims/Yin_C_G0933_v53.md#relaxation) | I checked how the coefficient of a nonunit logarithmic differential pays the single local step. |
| [Finding](#finding) | [C933 v53 Sublist reduction](../../claims/Yin_C_G0933_v53.md#subsum) | I checked the basis exchanges allowing each summand to enter an independent representation. |
| [Finding](#finding) | [Hen02 U001 Lattice volumes](../literature/Hen02/Yin_U001.md#minima) | I checked the Euclidean specialization for the two lattices in v53. |
| [Finding](#finding) | [LLL82 U001 Basis lengths](../literature/LLL82/Yin_U001.md#reduction) | I checked the product bound from the diagonal instances of (1.7). |
| [Finding](#finding) | [C944 v17 Geometric projection](../../claims/Yin_C_G0944_v17.md#components) | I checked nonconstancy on every component before imposing the character value. |
| [Finding](#finding) | [C944 v17 Character order](../../claims/Yin_C_G0944_v17.md#orders) | I checked the differential identity and its leading term on a parametrized branch. |
| [Finding](#finding) | [C944 v17 Coordinate equations](../../claims/Yin_C_G0944_v17.md#projection) | I checked the nonzero eliminations and bounded degree of the primitive factors. |
| [Finding](#finding) | [C944 v17 Common parameter](../../claims/Yin_C_G0944_v17.md#branches) | I checked the factorial substitution, removal of poles and order bounds. |
| [Finding](#finding) | [C944 v17 Coefficients](../../claims/Yin_C_G0944_v17.md#series) | I checked separation by the discriminant and the recursive bounds at all places. |
| [Finding](#finding) | [C944 v17 Matching pairs](../../claims/Yin_C_G0944_v17.md#pairing) | I checked the lowest coefficient of each separately symmetric product. |
| [Finding](#finding) | [C944 v17 Uniform disks](../../claims/Yin_C_G0944_v17.md#cutoff) | I checked the coefficient bounds on the normalized powers and the strict tail estimates. |
| [Finding](#finding) | [C944 v17 Divided difference](../../claims/Yin_C_G0944_v17.md#count) | I checked the solution count for an arbitrary constant target. |
| [Finding](#finding) | [C944 v17 Excess identity](../../claims/Yin_C_G0944_v17.md#excess) | I checked the multiplicities and complex negative logarithms. |
| [Finding](#finding) | [C944 v15 Gauss derivation](../../claims/Yin_C_G0944_v15.md#orbit) | I checked the smallest-degree maximizer and separation by averaging its close conjugates. |
| [Finding](#finding) | [C944 v15 Trace test](../../claims/Yin_C_G0944_v15.md#residues) | I checked the residue calculation with repeated poles and the local degree loss. |
| [Finding](#finding) | [C944 v15 Change of parameter](../../claims/Yin_C_G0944_v15.md#variables) | I checked the inverse relation between the two logarithmic derivatives. |
| [Finding](#finding) | [C944 v16 Character bound](../../claims/Yin_C_G0944_v16.md#statement) | I checked the common maximizing pair and the coefficient one on the clipped distance. |
| [Finding](#finding) | [C944 v16 Centers](../../claims/Yin_C_G0944_v16.md#characters) | I checked transcendence, degree and height bounds for the Galois-stable lists. |
| [Finding](#finding) | [C944 v16 Second Gauss variable](../../claims/Yin_C_G0944_v16.md#parameter) | I checked attainment at a nearest center and the nonconstant reduction. |
| [Finding](#finding) | [C944 v16 Clipping](../../claims/Yin_C_G0944_v16.md#trace) | I checked the contradiction to the trace estimate if the valuation exceeds the prescribed depth plus the fixed loss. |
| [Finding](#finding) | [C944 v20 Transfer](../../claims/Yin_C_G0944_v20.md#statement) | I checked (1) on the Gauss fibre and (2) and (3) at both endpoints. |
| [Finding](#finding) | [C944 v20 Orbit assignment](../../claims/Yin_C_G0944_v20.md#point) | I checked the equal counts on the component through the actual point. |
| [Finding](#finding) | [C944 v20 Embedding weights](../../claims/Yin_C_G0944_v20.md#lifts) | I checked averaging over coefficient actions with intersecting fields. |
| [Finding](#finding) | [C944 v20 Rescaling](../../claims/Yin_C_G0944_v20.md#weights) | I checked the two sign selections and the uniform errors for a bounded list. |
| [Finding](#finding) | [C944 v20 Clipped maximum](../../claims/Yin_C_G0944_v20.md#extrema) | I checked the residue class probability bound and inclusion and exclusion. |
| [Finding](#finding) | [C944 v20 Endpoint contents](../../claims/Yin_C_G0944_v20.md#ends) | I checked the tests on the unit and its inverse. |
| [Finding](#finding) | [C901 v627 Twisted contacts](../../claims/Yin_C_G0901_v627.md#statement) | I checked (1) in the given field with prime-dependent twists and shared centers. |
| [Finding](#finding) | [C901 v627 Phase orders](../../claims/Yin_C_G0901_v627.md#powers) | I checked extraction on the subgroup of order prime to the residue characteristic and the added levels. |
| [Finding](#finding) | [C901 v627 Cost of levels](../../claims/Yin_C_G0901_v627.md#norm) | I checked the integral product over the Galois-stable pair set and the prime power sum. |
| [Finding](#finding) | [C901 v627 Overlap](../../claims/Yin_C_G0901_v627.md#intersection) | I checked the actual compositum, the unramified residue lift and the real depths. |
| [Finding](#finding) | [C901 v627 Mean excess](../../claims/Yin_C_G0901_v627.md#average) | I checked the omitted pairs and Cauchy–Schwarz with a bounded number of centers. |
| [Finding](#finding) | [C901 v626 Fractional depths](../../claims/Yin_C_G0901_v626.md#fraction) | I checked the derivative argument at odd primes and the separate bound at two. |
| [Finding](#finding) | [C901 v626 Compositum](../../claims/Yin_C_G0901_v626.md#fields) | I checked the displacement sum over the common unramified field. |
| [Finding](#finding) | [C901 v626 Maximal valuation](../../claims/Yin_C_G0901_v626.md#coset) | I checked the coset and the reduction to conjugate uniformizers. |
| [Finding](#finding) | [C901 v626 Uniformizers](../../claims/Yin_C_G0901_v626.md#distance) | I checked the first Taylor coefficient and both inequalities of (5). |
| [Finding](#finding) | [C901 v618 Different exponent](../../claims/Yin_C_G0901_v618.md#basis) | I checked the power basis and lower bound in (3). |
| [Finding](#finding) | [C901 v618 Root of unity](../../claims/Yin_C_G0901_v618.md#derivative) | I checked (4) and the derivative comparison after changing representatives. |
| [Finding](#finding) | [C901 v618 Extraction](../../claims/Yin_C_G0901_v618.md#lifting) | I checked the strict threshold and the integer-depth estimate. |
| [Finding](#finding) | [C345 v965 Local weights](../../claims/Yin_C_G0345_v965.md#normalization) | I checked directly the embedding count and trace convention in the current text. |
| [Finding](#finding) | [C345 v965 Local degree](../../claims/Yin_C_G0345_v965.md#local) | I checked the lattice filtration for finite extensions. |
| [Finding](#finding) | [C345 v965 Towers](../../claims/Yin_C_G0345_v965.md#dual) | I checked the power basis dual and the product of differents in (2) and (3). |
| [Finding](#finding) | [C944 v8 Height upper bound](../../claims/Yin_C_G0944_v8.md#kernel) | I checked the elimination in each fixed box and the order of the limits. |
| [Finding](#finding) | [C944 v9 Height identity](../../claims/Yin_C_G0944_v9.md#statement) | I checked (1) for rationally irreducible equations with varying coefficients. |
| [Finding](#finding) | [C944 v9 Reverse inequality](../../claims/Yin_C_G0944_v9.md#strips) | I checked nonvanishing of both strips and the product formula. |
| [Finding](#finding) | [C944 v11 Simple roots](../../claims/Yin_C_G0944_v11.md#branches) | I checked holomorphic continuation on the selected disks. |
| [Finding](#finding) | [C944 v11 Branch size](../../claims/Yin_C_G0944_v11.md#moduli) | I checked the connected range of log moduli and the derivative bound. |
| [Finding](#finding) | [C944 v14 Formal splitting](../../claims/Yin_C_G0944_v14.md#series) | I checked the characteristic-zero splitting argument used in the variation calculation. |
| [Finding](#finding) | [C944 v19 Normalizations](../../claims/Yin_C_G0944_v19.md#component) | I checked the degree of the field containing the scaling factor. |
| [Finding](#finding) | [C944 v19 Slope identity](../../claims/Yin_C_G0944_v19.md#slope) | I checked divisibility on every component after rescaling. |
| [Finding](#finding) | [C944 v19 Variation](../../claims/Yin_C_G0944_v19.md#input) | I checked regularity at finite points and infinity without reciprocity. |
| [Finding](#finding) | [C944 v19 Two coefficients](../../claims/Yin_C_G0944_v19.md#fixed) | I checked vanishing of the two scalar variations and algebraicity. |
| [Finding](#finding) | [C944 v19 Sequence field](../../claims/Yin_C_G0944_v19.md#sequence) | I checked preservation of the identity and absolute irreducibility. |
| [Finding](#finding) | [C944 v19 Height bound](../../claims/Yin_C_G0944_v19.md#transfer) | I checked specialization of the fixed algebraic relations. |
| [Finding](#finding) | [C944 v19 Scaled value](../../claims/Yin_C_G0944_v19.md#evaluation) | I checked the nonzero fibre and root bound at its actual degree. |
| [Finding](#finding) | [C944 v19 Relative norm](../../claims/Yin_C_G0944_v19.md#norm) | I checked torsion at the original base before raising to the exponent. |
| [Finding](#finding) | [C944 v19 Full equation](../../claims/Yin_C_G0944_v19.md#product) | I checked the heights of the conjugate factors and recovery of the rational height. |
| [Finding](#finding) | [Con26g U001 Norm of the different](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked Theorem 4.8 and the residue degree in each discriminant exponent. |
| [Finding](#finding) | [ND26 Preprint](../literature/ND26/readme.md#edition) | I identified Hexagon 2612.05226v1 and its page numbering. |
| [Finding](#finding) | [ND26 Source inspections](../literature/ND26/readme.md#independent) | I checked the separate reviews of the asymmetric estimate, ramification, discriminants and simultaneous covers. |
| [Finding](#finding) | [ND26 U001 Asymmetric estimate](../literature/ND26/Yin_U001.md#nd26-u001) | I checked the finite zero count, the range of fields and the exponent in Theorem 2.1. |
| [Finding](#finding) | [ND26 U001 Two-step deduction](../literature/ND26/Yin_U001.md#witt) | I checked the common point, the first decay estimates and the second test at one. |
| [Finding](#finding) | [ND26 U001 Uniformity](../literature/ND26/Yin_U001.md#conclusion) | I checked the small and large height regimes and the factor multiplying the discriminant. |
| [Finding](#finding) | [ND26 U002 Local different](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the primewise tame equality using the recorded Conrad argument. |
| [Finding](#finding) | [ND26 U002 Unramified base](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked the unramified field factor under arbitrary intersections. |
| [Finding](#finding) | [ND26 U003 Polynomial discriminant](../literature/ND26/Yin_U003.md#nd26-u003-local) | I checked (4.4) by the index of the integral lattice. |
| [Finding](#finding) | [ND26 U003 Tower comparison](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I checked monotonicity of the logarithmic root discriminant in the tower. |
| [Finding](#finding) | [ND26 U004 Toric Bertini](../literature/ND26/Yin_U004.md#nd26-u004-bertini) | I checked the recursion and the power hypothesis of Theorem 5.1. |
| [Finding](#finding) | [ND26 U004 Theorem 6.1](../literature/ND26/Yin_U004.md#nd26-u004-plane) | I checked the moving field, the fixed exponent margins and the single choice of plane. |
| [Finding](#finding) | [ND26 U004 Cover lattices](../literature/ND26/Yin_U004.md#nd26-u004-covers) | I checked that the enlarged lattice contains the direction and that the extreme coefficients survive. |
| [Finding](#finding) | [ND26 U004 Geometric sources](../literature/ND26/Yin_U004.md#nd26-u004-evidence) | I checked the extent of the recorded inspection of the geometric inputs. |
| [Finding](#finding) | [Ope26u Arithmetic source](../literature/Ope26u/readme.md#edition) | I identified the family 383 revision and the separate declaration. |
| [Finding](#finding) | [Ope26u U001 Jacobian inequality](../literature/Ope26u/Yin_U001.md#jacobian) | I checked the varying absolute degree and the fixed list before the place assignments. |
| [Finding](#finding) | [Ope26u U001 Local costs](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | I checked the equal-field rate and the single weighted prime step. |
| [Finding](#finding) | [Ope26u U001 Verification depth](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | I checked the distinction between the invoked input and the final challenge target. |
| [Finding](#finding) | [Ser26 U001 Formal source](../literature/Ser26/Yin_U001.md#ser26-u001) | I identified the pinned release used for the two-step input. |
| [Finding](#finding) | [Ser26 U001 Threshold](../literature/Ser26/Yin_U001.md#parameters) | I checked the degree, discriminant and numerical range. |
| [Finding](#finding) | [Ser26 U001 Chart bounds](../literature/Ser26/Yin_U001.md#charts) | I checked the width, multipliers and place conditions. |
| [Finding](#finding) | [Ser26 U001 Quantifiers](../literature/Ser26/Yin_U001.md#chain) | I checked the two successive tests and the common valuation sets. |
| [Finding](#finding) | [Ser26 U001 External checks](../literature/Ser26/Yin_U001.md#verification) | I checked the reported build, export and kernel evidence and the limits of the traversal. |
| [Finding](#finding) | [R2399 Upper estimate review](Yin_R_G2399_v1.md#finding) | I matched the v21 prefix and checked the recorded scope of the upper bound. |
| [Finding](#finding) | [R2400 Lower estimate review](Yin_R_G2400_v1.md#finding) | I matched the v22 prefix and checked coverage of the content and final saving. |
| [Finding](#finding) | [R2401 Reduction review](Yin_R_G2401_v1.md#finding) | I matched the v23 prefix and checked the scope for arbitrary initial phase orders. |
| [Finding](#finding) | [R2359 Lower span review](Yin_R_G2359_v1.md#finding) | I matched v6 and checked which varying-field inputs were assumed there. |
| [Finding](#finding) | [R2365 Upper span review](Yin_R_G2365_v1.md#source-evidence-and-scope) | I matched v7 and checked its reliance on the unit specialization. |
| [Finding](#finding) | [R2355 Ramification review](Yin_R_G2355_v1.md#finding) | I checked the scope of the earlier integral argument inherited by v5. |
| [Finding](#finding) | [R2358 Relative estimate review](Yin_R_G2358_v1.md#finding) | I checked the changing coefficient and base field hypotheses. |
| [Finding](#finding) | [R2356 Geometric review](Yin_R_G2356_v1.md#finding) | I checked the scope of the width and plane construction apart from the record application. |
| [Finding](#finding) | [R2353 Degree review](Yin_R_G2353_v1.md#finding) | I checked the scope of the extension to varying fields and sublogarithmic parent height. |
| [Finding](#finding) | [R1994 Fixed sums review](Yin_R_G1994_v1.md#finding) | I checked coverage of C933 v53 (2) and the precise adoption of (J). |
| [Finding](#finding) | [R2398 Twisted power review](Yin_R_G2398_v1.md#finding) | I checked the actual field and the stated qualification concerning C345 v965. |
| [Finding](#finding) | [R2186 Earlier digest](Yin_R_G2186_v1.md#finding) | I compared the recorded digest with the present prefix and checked the needed formulas separately. |
| [Finding](#finding) | [R2379 Divisor review](Yin_R_G2379_v1.md#finding) | I checked its coverage of the induction in C901 v625. |
| [Finding](#finding) | [R562 v161 Fibre review](Yin_R_G0562_v161.md#residue-progression-measure) | I checked coverage of the uniform errors in C345 v161 (1). |
| [Finding](#finding) | [R2334 Witt specialization](Yin_R_G2334_v1.md#finding) | I checked the scope of the release and selected export comparisons. |
| [Finding](#finding) | [R2334 Trust boundary](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I checked which declarations the external comparison and traversal cover. |
| [Finding](#finding) | [R2337 Theorem 2.1 review](Yin_R_G2337_v1.md#finding) | I checked coverage and the matching digests of the two source units and R2334. |
| [Finding](#finding) | [R2337 Covering bound](Yin_R_G2337_v1.md#simultaneous-approximation-and-the-covering-constant) | I checked the direct Euclidean estimate used in the approximation argument. |
| [Finding](#finding) | [R2337 Uniform estimate](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I checked the absolute constants and the reliance on the two-step input. |
| [Finding](#finding) | [R2339 Geometric source review](Yin_R_G2339_v1.md#finding) | I checked the scope and matched the ND26 U004 digest. |
| [Finding](#finding) | [R2339 Simultaneous covers](Yin_R_G2339_v1.md#simultaneous-covers-and-their-use) | I checked the common choice and the degree bounds in the application of Lemma 5.2. |
| [Finding](#finding) | [C944 v23 Selected reduction](../../claims/Yin_C_G0944_v23.md#decision-arbitrary-phases-in-two-directions) | I checked the fixed selection and scope of R2401 for both new characters. |
| [Finding](#finding) | [C944 v22 Selected lower bound](../../claims/Yin_C_G0944_v22.md#decision-lower-on-twisted-powers) | I checked the extra hypotheses for the adopted saving and the scope of R2400. |
| [Finding](#finding) | [C944 v21 Selected upper bound](../../claims/Yin_C_G0944_v21.md#decision-upper-at-torsion-values) | I checked the adopted error term and the scope of R2399. |
| [Finding](#finding) | [C944 v6 Selected compression](../../claims/Yin_C_G0944_v6.md#decision-relations-over-the-abelian-closure) | I checked the selected support for the least power degree and coefficient bounds. |
| [Finding](#finding) | [C345 v161 Selected fibre estimate](../../claims/Yin_C_G0345_v161.md#decision-residue-progression-measure-reviewed) | I checked which finding covers the uniform comparison. |
| [Finding](#finding) | [C901 v625 Selected induction](../../claims/Yin_C_G0901_v625.md#decision-five-term-factor-gap) | I checked coverage of the divisor argument in the earlier setting. |
| [Finding](#finding) | [C345 v965 Digest qualification](../../claims/Yin_C_G0345_v965.md#decision-truncated-differents-in-normal-closures) | I identified the recorded clarification and its scope. |
| [Finding](#finding) | [R2338 Discriminant review](Yin_R_G2338_v1.md#finding) | I checked the scope of the relative inequality (4.4). |
| [Finding](#finding) | [R2340 Ramification source review](Yin_R_G2340_v1.md#finding) | I identified the use of the separate closed-disc argument in the recorded source check. |
