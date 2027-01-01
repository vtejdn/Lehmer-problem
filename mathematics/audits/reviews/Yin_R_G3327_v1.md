---
author: Yin
---

# Independent review of the pole coefficient and signed integral bounds in C1028 v12

## Finding

At 2027-01-01T13:30 UTC I found **no mathematical gap in (4) or (5)** under the stated hypotheses and the source limits below.
Sheng Yin is the human author of this record.
I reviewed the entire working [candidate](../../claims/Yin_C_G1028_v12.md#statement) as a delegated Codex reviewer in a fresh isolated context with no role in developing the proof.
The SHA-256 of the full file as supplied, including its header and final newline, is `04D764DFA22CE9999E9B4AAF2D5296B5D68CB1A0658920CF2E9D78CF292AD81F`.
I formed my initial findings from the candidate and the relevant mathematical bodies of its dependencies with assessment histories withheld.
Those bodies include citations and qualifications on the source evidence.
I then checked the fixed input decisions, relevant earlier findings and local source inspections.
This finding covers the intermediate proof and its application to strict records.
The construction of corrections with small mean cost and any Task verdict lie outside this finding.

### The scales and the rational relation

The failure sequence for fixed $\delta,A_0$ gives $k^2=e^{8H}=o(\log x)$, since $\log\log\log d=\log\log x$.
The product formula applied to a leading coefficient gives nonnegativity of the absolute polynomial height.
Factoring out $G$ at every place then gives $H\ge0$, also for a presentation with common factors.
For the second alternative of (3), the order in v8 (1) is $-1$ and the coefficient is the same $\pm1/M$ throughout the orbit.
Its (2) bounds $\log(2+\log M)$ by $O(\log(2+x)+\exp(O(k)))=x^{o(1)}$, eventually below $x^{\delta/3}$ for each fixed $\delta>0$.
The first alternative supplies (6) directly.
The roots are nontorsion units of height $\mu/d$, so Voutier gives $\mu>2/\log^3(3d)$.

The common box uses the averaged squared Taylor coefficients of two bounded functions, of total mass at most two.
The full-rank determinant bound in C904 v309 contradicts its product formula lower bound with an absolute choice of the shift constant, including at $H=0$.
The resulting joint minors give (7) over the given field.
Since every pole on the orbit forces a zero of $V$, monic division gives $P\mid V$ even when $P$ splits over that field.
The conjugates of the denominator row retain this divisibility.
For rank $p\le s$ their pivot normalization is rational by uniqueness on the pivot columns.
The maximal minors have projective height at most $2psH+\log(p!)$, so a nonzero primitive row has log length at most $J_0$.
No factor equal to the degree of the normal closure enters this bound.

In a minimal vanishing subsum the shifted suffix at each gap $b$ has nonzero integral norm bounded by $\exp(dJ_0-b\mu)$.
This gives span at most $dW_0$ before selecting a minimal rational dependence within that support.
Shifting this second selection to start at zero preserves dependence and leaves its original positions available for the lift.
For $h$ selected terms the conjugate evaluation matrix has rank $h-1$ by evaluation of the rational remainders modulo $P$.
Signed minors on independent rows are the primitive relation times a nonzero algebraic integer by Bézout's identity.
Averaging their logarithmic maximum over the splitting field gives $\log\ell(L)\le\log(h!)+(h-1)W_0\mu\le J_1$.
Rational minimality excludes vanishing of every nonzero rational combination on a proper subset, including $XL'$.
Thus $P$ occurs exactly once and the product bound for each proper subsum follows from $\deg L\le dW_0$ and $J_1+W_0\mu=J_2$.

### The full derivative

Here $s,J_0,J_1,J_2=x^{o(1)}$ and $1\le W_0\ll x^{3+o(1)}$, with the lower bound following from $P\mid L$.
Thus $B\ge2$ eventually and $W_0B^{s-1}\le W_0\sqrt M<M$.
The half-open cube argument for the nonconstant exponents gives $1\le j\le B^{s-1}$ and residuals of modulus at most $M/B$.
If all simultaneous residues vanished, $M/\gcd(j,M)>W_0$ would divide every exponent, giving an equation of degree less than $d$ for the corresponding power of $\alpha$.
The zero residue of the constant term and at least one nonzero residue now give $L_1(\alpha)\ne0$ by rational minimality.
In the ring modulo $(M,P)$, $(L_1)\subseteq(L')$ even for nonunit $j$.
The integer cokernel for $L_1$ surjects onto its reduction and its order is the absolute product of the evaluations.
The length bound $\ell(L_1)\le(M/B)\ell(L)$ therefore gives $l_M(L')\le d(\log M-\log B+J_2)$.
The rounding loss and $J_2$ together are $o(\log M/s)$, yielding (9) for the actual derivative with all its content.

### Projection and multiplicities

The product of the three lifts has diameter at most $6\sqrt n R$ and nonzero image.
Its logarithmic length parameter in v9 can be bounded by $4sH+2\log s+J_1+1$ using the two subvectors and primitive $L$.
Hence (A) applies with $\log(2+J)=O(k^2)$ and $\log(2+Z)=O(n\log x)=o((\log x)^{3/2})$.

Fix one excess irreducible $A$.
At a root of $A_w$ of multiplicity $j$, a second distinct factor through the root leaves at least $j$ copies after removing one copy from the image of the radical.
Without a second factor the pole order is exactly $j\operatorname{ord}_A D_0>j\operatorname{ord}_A Q$.
On $\Omega$ this contradicts the two simple orders.
Off $\Omega$ the pole contributes at least $j h(\beta)$, with torsion contributing zero.
The one-variable height equals the sum of absolute root heights for this single image even over a nonnormal coefficient field, by splitting and averaging each linear factor.
Each of the two comparisons in (A) costs at most $\eta$, so adding the allowance in (2) gives (11).
Its product with $\log(2+Z)$ tends to zero, contradicting the rank at least two bound even for a fixed positive $A_0$.
The bounded functional has positive integral width at most $Z$, and the prime interval above $\lceil2\log(2+Z)\rceil$ gives the stated constant via C955 v1.

In rank one geometric irreducibility gives a linear factor in a primitive character.
For each direction the whole product with excess multiplicities divides $\widehat V$.
Multiplication preserves the cosets of the direction, so the component containing one fixed exponent is divisible by the entire product.
After shifting, its nonzero end coefficients give ordinary polynomial divisibility and permit reversal.
It has at least two terms, and each other position paired with the fixed one determines at most one direction up to sign.
The separating integral functional bounds the largest line exponent by $Z$, proving (12)–(13) also when the set of directions is empty.

### Moving the supports and the leading terms

The integer construction in C147 v311 preserves signed values up to the cutoff and excludes all other values in that interval.
The consistent linear equations permit integral pivots after fixing free residues modulo a nonzero minor.
The finite hyperplane count handles positive free dimension, and in full rank the original solution already satisfies the exclusions.
Thus the short kernel is unchanged, $w'$ descends to $\Gamma$, and all occupied positions remain distinct.
The logarithm of $N/d$ is at most $\log(1+\log M_0)+O(\log x+n\log(2nR_*))$, giving (14).
All pair differences of the lifted relation are preserved since $dW_0<T_0$.
Hence $Q_{w'}$ is a translate of $L$, and a surviving pair on each line gives $1\le T_i\le N$ after orientation.

The connected components keep every internal signed difference along paths, including edges of length exactly $T_0$.
For either map, gaps between components exceed $T_0$ even if their order changes.
At a fixed root the Vandermonde bound gives $1\le l\le s-1$ and the simple pole gives numerator order $l-1$.
In the exponential coordinate the ratio of leading terms is $l\theta^{l-1}U(\gamma)/\theta^l V(\gamma)$, giving (15) with its stated sign.

For a row vanishing at $\gamma$ with a nonzero prefix value at a gap of length $b$, the two sides at the embeddings and the unit bound at finite places give $b\mu/d\le h_{\rm coeff}+\log s$ by the product formula.
In (16) the right side is at least a constant times $(1+\log M_0)x^7$ and the left side is at most $x^{1+o(1)}+x^{o(1)}\log M_0$.
Induction up to the order of each row removes derivatives of the translating powers, since they multiply lower derivatives already zero in each block.
The remaining multipliers of order $i$ are integers of size at most $(1+sT_0)^i$.
The gap test therefore forces vanishing separately through every smaller order, proving the minimum formula for both maps.
Order zero needs only the fact that a nonzero value requires some nonzero block value.
An identically zero derivative sum has disjoint block supports, and a zero entry has infinite order.

In the combination in (15) there are still at most $s$ positions.
The finite maxima cannot increase and the archimedean multiplier is at most $2sM_0(1+sT_0)^s$.
This leaves the $\log s$ allowance in (16), so each combined block vanishes and can be translated.
This works for $l=1$ with the undifferentiated numerator and separately for every larger $l$ at its own root.

### Integral division and weighted lengths

The reduced denominator after substitution divides the image of $D_0$ since every factor has nonzero image.
The simple poles of $f_*$ give precisely one copy of each linear factor of $P$ in that denominator.
Consequently (19) gives $D_*\mid (L/P)\prod_iD_i(X^{T_i})$ by cancellation over the field.
This argument permits further collisions and cancellations under substitution.

At $\mathfrak p\mid M$ write $c(B)$ for the minimum integer valuation of the coefficients.
Reduction of primitive polynomials in the residue Laurent ring gives $c(AB)=c(A)+c(B)$.
The original and moved rows have the same coefficient lists, so $c(N_{\mathfrak p})=c(U)-c(V)$ when $P D_{*,\mathfrak p}$ is primitive.
Thus $\pi^{r_{\mathfrak p}}$ clears the numerator, including arbitrary initial denominators.
Factoring $G$ out of the original pair height leaves the average positive logarithmic integral and all positive finite log norms of the quotient after subtracting the nonnegative polynomial height of $G$.
This proves (18) without an estimate for the new archimedean height.

After clearing a Laurent power, $\pi^{r_{\mathfrak p}}(M N_{\mathfrak p}-aXP'D_{*,\mathfrak p})$ is integral and vanishes on all $d$ distinct roots in characteristic zero.
Its remainder on monic division is integral of degree below $d$ and hence zero.
Reduction modulo $\pi^m$ now kills the first term, and $a,X$ are units by coprimality and $P(0)=\pm1$.
This requires no separability of the reduction and no division by $P'$.
Monic division gives $L/P$ integral and the content identity gives an integral quotient by the primitive $D_{*,\mathfrak p}$ in the product with the primitive direction factors.
Multiplying the zero relation by that quotient uses $P'(L/P)\equiv L'\pmod P$ and retains the entire derivative.

The length of the quotient by $\pi^{r_{\mathfrak p}}$ is $d\min(m,r_{\mathfrak p})$, also when $r_{\mathfrak p}\ge m$.
The image of multiplication by one factor modulo the product is a quotient of the cokernel for the other factor, giving subadditivity.
For the unchanged integer representative $L'$, local diagonal valuations and the truncation level both scale by the ramification index, with zero diagonal entries contributing the full truncation.
The logarithmic weight scales by the residue degree.
Summing the products of these degrees and dividing by the field degree recovers the rational prime-power lengths, hence (17) by the Chinese remainder theorem.
It also gives $\sum_{\mathfrak p\mid M}\omega_{\mathfrak p}m=\log M$.
The zero product therefore proves (20) for every ramification pattern.

### Summing the families

In v10 (10) the common relation is $L$, the width parameter is $W_0$, the norm parameter is $J_2$, and the sparse multiple is $H_i$ with $2\le r\le s$ terms.
The degree and substitution bounds are $q_i\le\deg H_i\le Z$ and $1\le T_i\le N$.
After splitting, a nonunit root contributes a primitive factor reducing to a unit or a power of $X$, both invertible modulo the nilpotent ideal.
The unit roots retain their multiplicities.
In v10 the Vandermonde determinant on the exponents bounds the valuation of at least one of the first $r$ Taylor coefficients, limiting each close class to $r-1$ roots counted with multiplicity.
The scaled class images together form a subquotient of the original module.
Thus the distinguished coefficient costs at most $(r-1)dJ_2$ in total for one direction.
That coefficient is a single proper subsum chosen before localization in the large period case, by full degree of powers.
The small period case uses monic division.
The determinant of exponent differences is an integer common to all places, giving the logarithmic term in (10) without any field degree loss.

With $\log B_0=x^{\delta/2}+O(1)$, the logarithm of $s^2ZW_0B_0^{s-1}/d$ is at most $-x+x^{\delta/2+o(1)}$.
The logarithm of $2s^2ZN/(dB_0)$ is at most $-x^{\delta/2}+2x^{\delta/3}+o(x^{\delta/2})$.
The last fraction multiplied by $s^2$ is at most $x^{-\delta/2+o(1)}$.
All three tend to zero for fixed $0<\delta\le1$.
Even after summing the families and adding $dH$, the cost is $o(d\log M/s)$ because $sH=o(\log M)$.
This contradicts the saving $d\log M/(3s)$ in (9), uniformly for varying fields, presentations and moduli.

### The integral and the original question

The full ideal congruence makes $(PE-CR_P)/M$ integral and the signed monic denominator $PC$ gives finite maxima one.
At each orbit root $C$ is nonzero and the pole from $XP'/P$ has coefficient $+1$ before division by $M$, so the numerator polynomial is nonzero.
All other finite nonzero poles are torsion, allowing the empty product, both signs and repetitions.
Taking $\delta=1$ and $A_0=0$ gives (4) since $M\ge d$.
Reciprocity pairs the roots without fixed points.
For $q=d/(2M)\le1/2$ the kernel $K$ of C992 v1 gives $\max(1,|XP'/P-d/2|/M)\le |1+qK|$ almost everywhere.
Positive real part in the disk and $K(0)=1$ give log mean $\log(1+q)$ by Jensen, including integrable boundary singularities.
Adding the constant term and using the triangle inequality for $I$ costs only an absolute constant, also at $M=d$.
Since $m(PC)=\mu\le\mu_0$, averaging yields (5).

Failure of the original gap supplies strict drops of the minima over all degrees up to a bound, counting the leading coefficient.
Finiteness at fixed degree follows from the coefficient bounds at measure $\log 2$.
Below this threshold strict minimality forces a monic irreducible unit up to sign, and Smyth gives reciprocity on a shrinking tail.
If $E=\mathbb Q(\alpha^j)$ were smaller than $\mathbb Q(\alpha)$, the extensions of each embedding of $E$ would give equal moduli for $\alpha$.
The norm $\xi$ down to $E$ would have positive total measure $\mu/[E:\mathbb Q(\xi)]$ in lower degree, contradicting strict decrease.
This uses the global records supplied by the failure of the gap.
On a subsequence of such records, corrections with mean $o(\log\log\log d)$ would contradict (5).
Functions satisfying (1)–(3) with fixed parameters and $H=o(\log\log\log d)$ would likewise contradict (4).

### Source completeness and limits

I found the local source evidence sufficient at the cited scopes.
Den09 supplies the probability normalization and Hay59 supplies the centered Jensen formula after removal of zeros at zero.
Smy08 supplies the degree divisor for absolute height.
I used Vou96 at statement level and Erd32 at the inspected prime interval and endpoint level.
The coefficient lemma qualification in Smy71 concerns a constant endpoint absent from its main argument.
I compared the mathematical bodies of the fourteen direct Claim inputs, ending each before its assessment history with one newline, with the digests in their selected reviews.
They matched respectively R3289, R3298, R3314, R3316, R3318, R3323 and R3321 for C1028 versions 1, 3 and 7–11, R2224, R2861 and R2875 for C904 versions 286, 309 and 313, and R2555, R2441, R2829 and R1890 for C147 v311, C955 v1, C992 v1 and C933 v35.

Only the second alternative needs the size estimate of v8 when the explicit ceiling is unavailable.
The rational descent there precedes the estimates in the auxiliary fields.
The archimedean negative log mean is bounded by the excess in ND26 since the remaining finite terms count nonnegative excess valuations.
In Theorem 2.1 the factor $R^{32^{18}}$ multiplies the discriminant term as well as the degree term.
The two Witt tests use the same point and valuation sets fixed before choosing the tests.
The first gives decay on the second set, where elimination bounds the first coordinate and the constant test would contradict unitality.
The ND26 and Ser26 inspections match the digests in R2337.
The local covering argument there suffices independently of the unchecked attribution of the sharper constant on page 7.
I retain the reported build, external checker foundations, export fidelity and correspondence to Ser26 commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`.
The range and chain declarations are intermediate theorems outside the direct challenge targets.
The reference traversal in J218 supplies no type check.
I used the cited local inspections without rereading the original publications, repeating the build, replaying kernels or independently proving Witt vanishing.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1028 v12 Scope](../../claims/Yin_C_G1028_v12.md#origin) | I distinguished the earlier results and the new use of a rational relation. |
| [Finding](#finding) | [C1028 v12 Joint height](../../claims/Yin_C_G1028_v12.md#statement) | I checked the normalization, the full orbit, both size alternatives and the uniform quantifiers of (4). |
| [Finding](#finding) | [C1028 v12 Integral congruence](../../claims/Yin_C_G1028_v12.md#correction) | I checked the hypotheses of (5), including principal ideals and all moduli at least the degree. |
| [Finding](#finding) | [C1028 v12 Failure sequence](../../claims/Yin_C_G1028_v12.md#scales) | I checked (6), the box, the coefficient bounds and rational descent in (7). |
| [Finding](#finding) | [C1028 v12 Rational relation](../../claims/Yin_C_G1028_v12.md#circuit) | I checked both minimality arguments, the minor bound, the proper subsums and the full derivative estimate (9). |
| [Finding](#finding) | [C1028 v12 Geometric factors](../../claims/Yin_C_G1028_v12.md#directions) | I checked (10)–(13), including the extra poles, multiplicities and a sparse multiple in each direction. |
| [Finding](#finding) | [C1028 v12 Shortening](../../claims/Yin_C_G1028_v12.md#move) | I checked the kernel, signed short values, the translated relation and the bound (14). |
| [Finding](#finding) | [C1028 v12 Cancellation orders](../../claims/Yin_C_G1028_v12.md#orders) | I checked (15)–(16), the minimum formula and the leading coefficient separately at every root. |
| [Finding](#finding) | [C1028 v12 Finite lengths](../../claims/Yin_C_G1028_v12.md#lengths) | I checked (17)–(20), including coefficient denominators, monic division, ramification and unnormalized derivative content. |
| [Finding](#finding) | [C1028 v12 Family sum](../../claims/Yin_C_G1028_v12.md#sum) | I checked the substitution into v10 (10) and the uniform contradiction with (9). |
| [Finding](#finding) | [C1028 v12 Signed integral](../../claims/Yin_C_G1028_v12.md#application) | I checked the pole sign, integral pair, centered derivative and averaging for (5). |
| [Finding](#finding) | [C1028 v12 Scope of the implication](../../claims/Yin_C_G1028_v12.md#limits) | I checked the source qualifications and the conditional consequence on shrinking strict records. |
| [Finding](#finding) | [C904 v313 Pair heights](../../claims/Yin_C_G0904_v313.md#places) | I used the product formula, multiplicativity, extension weights and decomposition (7) for arbitrary presentations. |
| [Finding](#finding) | [C1028 v8 Common coefficient](../../claims/Yin_C_G1028_v8.md#statement) | I checked (2) at order minus one with a common signed reciprocal and the absolute small-measure threshold. |
| [Finding](#finding) | [C1028 v8 Asymmetric bound](../../claims/Yin_C_G1028_v8.md#inputs) | I checked the field dependence and source scope of the inequality used in the size estimate. |
| [Finding](#finding) | [C904 v309 Common box](../../claims/Yin_C_G0904_v309.md#box) | I checked the averaged determinant bounds and the support and height parameters for the original pair. |
| [Finding](#finding) | [C904 v309 Rational rows](../../claims/Yin_C_G0904_v309.md#descent) | I checked (5)–(6) for the denominator subvector and preservation of its rational divisor. |
| [Finding](#finding) | [C1028 v11 Gap and index](../../claims/Yin_C_G1028_v11.md#width) | I checked the suffix norm and (5) for the integer quotient with the full modulus. |
| [Finding](#finding) | [C1028 v11 Signed minors](../../claims/Yin_C_G1028_v11.md#derivative) | I checked (7) and the simultaneous residues up to the ideal generated by the auxiliary derivative. |
| [Finding](#finding) | [C1028 v9 Absolute polynomial height](../../claims/Yin_C_G1028_v9.md#heights) | I checked the height of a single geometric image as a sum over its roots with multiplicity. |
| [Finding](#finding) | [C1028 v9 Common quotient](../../claims/Yin_C_G1028_v9.md#statement) | I checked (A) on the three lifts, both kernels and nonzero images of divisors, together with (4). |
| [Finding](#finding) | [C1028 v9 Comparison parameters](../../claims/Yin_C_G1028_v9.md#size) | I checked the diameter, logarithmic length and radius and width estimates under (6). |
| [Finding](#finding) | [C1028 v9 Pole multiplicity](../../claims/Yin_C_G1028_v9.md#poles) | I checked the radical comparison and the additional term needed for actual poles outside the orbit. |
| [Finding](#finding) | [C1028 v9 Integral widths](../../claims/Yin_C_G1028_v9.md#directions) | I checked the separating functionals, primitive directions and coset count. |
| [Finding](#finding) | [C955 v1 Directional estimate](../../claims/Yin_C_G0955_v1.md#statement) | I checked (2) for absolute irreducibility on the support difference lattice and a single positive integral width. |
| [Finding](#finding) | [C147 v311 Integer solution](../../claims/Yin_C_G0147_v311.md#vector) | I checked the construction in (6) at the specified radius and cutoff, including both extreme ranks. |
| [Finding](#finding) | [C1028 v3 Short values](../../claims/Yin_C_G1028_v3.md#move) | I checked (12) for an arbitrary positive integer cutoff. |
| [Finding](#finding) | [C1028 v3 Block identity](../../claims/Yin_C_G1028_v3.md#blocks) | I checked the removal of derivatives of the translating powers and the extension to root-dependent orders. |
| [Finding](#finding) | [C904 v286 Gap inequality](../../claims/Yin_C_G0904_v286.md#cut) | I checked the strict product formula threshold over a common field for the two rows and their combination. |
| [Finding](#finding) | [C1028 v10 Local modules](../../claims/Yin_C_G1028_v10.md#statement) | I checked the length convention and the local estimate for repeated unit roots. |
| [Finding](#finding) | [C1028 v10 Simultaneous classes](../../claims/Yin_C_G1028_v10.md#separation) | I checked the two module maps that bound the total cost of the same coefficient. |
| [Finding](#finding) | [C1028 v10 Global length](../../claims/Yin_C_G1028_v10.md#global) | I checked (8)–(10), including fixed and primitive representatives, field extension and all substitutions. |
| [Finding](#finding) | [C1028 v10 Choice of coefficient](../../claims/Yin_C_G1028_v10.md#approximation) | I checked the common proper subsum, the degree alternative and the treatment of nonunit roots. |
| [Finding](#finding) | [C992 v1 Circle estimate](../../claims/Yin_C_G0992_v1.md#circle) | I checked the reflected kernel and Jensen calculation with the centered derivative divided by the modulus. |
| [Finding](#finding) | [C1028 v8 Integral pair](../../claims/Yin_C_G1028_v8.md#application) | I checked the comparison with the signed integral under the full congruence and the extension to the degree endpoint. |
| [Finding](#finding) | [C1028 v7 Earlier prime result](../../claims/Yin_C_G1028_v7.md#statement) | I checked its role as a comparison for rational integral corrections at primes above the degree. |
| [Finding](#finding) | [C1028 v7 Excess decomposition](../../claims/Yin_C_G1028_v7.md#excess) | I checked the nonnegative finite remainder and the uniform field parameters used by v8. |
| [Finding](#finding) | [C1028 v7 External evidence](../../claims/Yin_C_G1028_v7.md#sources) | I checked the stated limitations on both Witt steps used through v8. |
| [Finding](#finding) | [C933 v35 Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, reduction to reciprocal units and the norm descent over all integer competitors. |
| [Finding](#finding) | [C1028 v1 Full power degrees](../../claims/Yin_C_G1028_v1.md#support) | I checked the opening record argument and its use of reciprocity and degree preservation. |
| [Finding](#finding) | [Den09 U001 Haar measure](../literature/Den09/Yin_U001.md#mahler-measure) | I used Haar probability and the natural logarithm from arXiv 0905.0604v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 U001 Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction retaining the leading coefficient, multiplicities and monomial shifts. |
| [Finding](#finding) | [Hay59 U001 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the TIFR electronic edition, Part I, Section 1.2, pages 3–4, (1.2), including boundary zeros. |
| [Finding](#finding) | [Smy08 U001 Absolute height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked absolute height against total measure divided by degree in arXiv math/0701397v2, pages 322–327. |
| [Finding](#finding) | [Vou96 U001 Height bound](../literature/Vou96/Yin_U001.md#height) | I used Corollary 2 in Section 1 of the author manuscript, pages 1 and 3–4, at statement scope for nontorsion units. |
| [Finding](#finding) | [Erd32 U001 Prime interval](../literature/Erd32/Yin_U001.md#erd32-u001) | I used the prime interval in the journal edition, Sections 4–5, pages 197–198, at the inspected endpoint scope. |
| [Finding](#finding) | [ND26 U001 Theorem 2.1](../literature/ND26/Yin_U001.md#nd26-u001) | I checked Theorem 2.1 of Hexagon 2612.05226v1, page 6, with the exponent from page 10 and the stated field dependence. |
| [Finding](#finding) | [ND26 U001 Witt steps](../literature/ND26/Yin_U001.md#witt) | I checked the two families and the order of the tests on pages 8–9 at the recorded evidence depth. |
| [Finding](#finding) | [ND26 U001 Uniform ranges](../literature/ND26/Yin_U001.md#conclusion) | I checked the range split and uniformity over number fields in the inspection of Section 2. |
| [Finding](#finding) | [Ser26 U001 Range](../literature/Ser26/Yin_U001.md#parameters) | I checked the range of the two-round specialization in the pinned release. |
| [Finding](#finding) | [Ser26 U001 Chain](../literature/Ser26/Yin_U001.md#chain) | I checked the order of the quantifiers and the decay and constant tests in the transcribed chain. |
| [Finding](#finding) | [Ser26 U001 Verification](../literature/Ser26/Yin_U001.md#verification) | I checked the reported verification scope, intermediate declarations and reliance on release correspondence. |
| [Finding](#finding) | [BGH21 U001 Valuation convention](../literature/BGH21/Yin_U001.md#normalization) | I checked integer valuations and residue degree weights in arXiv 2108.09857v5, Section 2, page 4. |
| [Finding](#finding) | [Hen02 U001 Lattice minima](../literature/Hen02/Yin_U001.md#minima) | I checked the Euclidean specialization of Theorem 1.3, preprint page 2, used in the projected lattice bound of v9. |
| [Finding](#finding) | [Smy71 U001 Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the threshold in the published theorem on page 169 for the shrinking monic records. |
| [Finding](#finding) | [Smy71 U001 Coefficient lemma](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) | I checked the scope of the constant endpoint qualification in the retained inspection. |
| [Finding](#finding) | [R2337 v1](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I checked the uniform range and reliance on the two-step input for ND26 Theorem 2.1. |
| [Finding](#finding) | [R2334 v1](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I checked the limits of the reported kernel evidence and export comparison for the two intermediate declarations. |
