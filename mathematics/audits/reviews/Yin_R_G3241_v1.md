---
author: Yin
---

# Heights of Laurent quotients on growing supports at strict records

## Finding

At 2027-01-01T09:03 UTC I found no mathematical gap in the full argument of [C904 v345](../../claims/Yin_C_G0904_v345.md#statement) at the stated hypotheses.
The uniform estimate (4) gives the fixed positive threshold (5) for every allowed presentation outside the signed Laurent monomials, including sequences with unbounded reduced joint integral.
The exclusion in (12) is unconditional on the subsequence satisfying (11).
The global spectral inequality remains a hypothesis in the description of the proposed test.
This intermediate review gives no Task verdict.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I checked the entire working candidate at SHA-256 `5D61EE48D29A32F7C4C71A8E44505F605843DAB76F7B559036B325F61FAEF313`.
I received the locator, digest, mathematical objective, requested checks and startup facts from the responsible agent.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories withheld, without proposer dialogue or defenses.
Only then did I inspect the pertinent fixed decisions, findings and local source evidence.
The review covers the mathematical text from the opening comparisons through the final limitations at this digest.

### Records and independence

The probability integral gives the sum of the positive parts of the root log moduli with multiplicity plus the leading coefficient logarithm, since removing a monomial at zero preserves the integral and Jensen's interior terms cancel the negative root logarithms.
For a primitive minimal polynomial, dividing this total by the degree gives the absolute logarithmic height.
At multiplicative measure at most two, the coefficient of index $i$ from the top in degree $j$ has modulus at most $2\binom ji$.
The constant two supplies a competitor, so bounded degrees give attained positive minima and a shrinking sequence requires $d\to\infty$.
A strict drop excludes zero roots and a proper factorization by additivity and nonnegativity.
Below $\log 2$ both endpoints have modulus one, and below $\log\theta$ Smyth applies to the monic irreducible polynomial since its root is neither zero nor one.
Reciprocity and exclusion of both fixed points of inversion give constant term one and even degree.

For $q\ne0$ let $L_q=\mathbb Q(\alpha^q)$ and $\gamma=N_{K/L_q}\alpha$.
The conjugates over each embedding of $L_q$ have equal moduli, so summing the positive parts of their log moduli gives the positive part of the log modulus of the norm in that embedding.
Thus $\mu=[L_q:\mathbb Q(\gamma)]m(P_\gamma)$ for the minimal polynomial of the unit $\gamma$.
If $L_q$ were proper, the norm would give a positive competitor of smaller degree even if the two measures agreed.
This works for every conjugate and both signs of $q$.

In the scaled matrix the log modulus belongs to $[-W|\log\rho|,0]$ on either side of the circle.
For $t\ge0$ the bound $1-e^{-t}\le t$ and the two factors of modulus at most one in a Gram entry give error at most $2W\mathbb E|\log\rho|=4W\mu/d$, also on the diagonal.
Here the positive and negative log masses both equal $\mu$ by the unit norm, counting all embeddings.
For each nonzero difference $q$, v344 (6) applies to $\alpha^q$ of degree $d$ and height at most $kC\mu$.
That estimate has no restriction on the frequency.
Voutier applies to the nontorsion root of degree at least two and gives $\log(2d)/(d\mu)=O(\log^4(3d)/d)$.
With $k\mu\le1$ the linear and square root errors are consequently bounded by $A_C\sqrt{k\mu}$ with a single constant.
For $E=kS$ the quadratic form error relative to squared Euclidean norm is at most $BA_C\sqrt{k\mu}$ by Cauchy–Schwarz.
Since $B\ge1$, taking $b_C\le1$ with $A_C b_C\le1/2$ ensures both the size hypothesis and positive definiteness.
Row scaling preserves every rational relation, and translation into $kS$ multiplies each smaller list by a common nonzero power.
This includes $0S$, singleton supports and arbitrary common shifts.

### Common factors and the full lattice

Shifting to $[0,D]$, cancelling the polynomial gcd and clearing joint content gives a coprime pair of degrees at most $D$, unique up to common sign since any two such pairs differ by a rational constant and both are primitive jointly.
The maximum modulus is positive throughout the circle and $T\ge m(f)\ge0$.
Independence gives both original evaluations nonzero, hence also $U(\alpha)\ne0$.
The support of the cross product difference lies in $(m+\ell)S$ before division, so its vanishing is a polynomial identity in the Laurent ring.
After cancellation, multiplying $Q=a_1P_1+a_2P_2$ by each reduced power and using Bézout gives $Qf^\ell=P_1$ and $Qg^\ell=P_2$.
The converse uses precisely the two product support restrictions.
Projection to the first coordinate is injective, while the translates of the original powered pair indexed by $(m-\ell)S$ are independent by cancellation of $F^\ell$ in the Laurent domain.
This proves both dimension bounds including $m=\ell$ without any sparsity assumption on $f,g$ or $Q$.

The successive coordinate image construction gives a free integral basis and clearing a rational basis gives rank $R$.
If a combination of its columns is divisible by $p$, its quotient by $p$ is integral and still solves the rational equations.
Uniqueness of coordinates in the lattice then makes the original coefficients multiples of $p$.
Consequently some maximal minor is a unit at each prime, which removes the finite term of this basis.
Independently, if $p$ divides a least common denominator $b$ of a nonzero multiplier, then $bQ$ survives reduction along with at least one of $f,g$.
The product with that surviving power is nonzero in the residue Laurent domain, contradicting $bP_i\equiv0$.
The zero multiplier is integral as well.
Individual contents may therefore be nontrivial.

Integer Euclidean operations on the least occupied coefficient preserve the lattice basis and leave every remaining column nonzero with larger least exponent.
The finite union of original multiplier supports suffices throughout.
In decreasing order of these exponents, even complex projection onto earlier columns leaves the current lowest coefficient unchanged and of modulus at least one.
A monomial shift puts it at the center for Jensen, giving mean log modulus at least zero with integrable boundary zeros.
All residual products are supported in $A$, so circle orthogonality gives their full squared norm with weight $|f|^{2\ell}+|g|^{2\ell}$.
By concavity and the pointwise maximum bound, half the log of this mean dominates the mean log modulus of the residual multiplier plus $\ell T$.
The Gram determinant with the adjoint is the sum of squared absolute maximal minors and also the product of squared successive distances.
Thus its half logarithm is at least $\ell RT$, with no loss from finite places or from gaps in $A$.

### Projective heights and the two scales

Expanding the evaluation equation in the rational power basis and applying the invertible conjugate power matrix preserves rank over the splitting field.
The further row scalings are nonzero, so $2N-R$ independent rows give the full bilinear annihilator.
For column and row bases in the forms $\binom{I}{C_1}$ and $(-C_1\ I)$, complementary minors expand to the same subdeterminant of $C_1$ up to sign.
The product formula cancels basis changes.
At a prime above $p$, local degree $ef$ times the normalized order $\operatorname{ord}/e$ times $\log p$ gives the integer order times the log prime ideal norm.
Summing above each place and counting extensions at infinity gives invariance after division by the field degree.

The row maximum is exactly the product of the two maxima in the candidate since $A-\min A$ contains $0$ and $mD$ and both blocks contain all these positions.
Summing its log over places gives $\ell H+mD h(\alpha)$ even when $y$ has denominators or lies in a proper subfield.
Each archimedean Euclidean norm costs at most an additional $\tfrac12\log(2N)$ in the normalized sum.
The product of row norms bounds exterior volume at infinity and the ultrametric determinant expansion gives the finite bound.
These facts and the lattice estimate give (6).

The $u$ successive size ratios telescope to $|u^2S|\le B$ by translation, so some $m=ju$ has $N/R\le B^{1/u}$ and $m+u\le k$.
Then $R/(2N-R)\ge(2B^{1/u}-1)^{-1}\ge B^{-2/u}$ by squaring $B^{1/u}-1$.
Division by $u(2N-R)$ is legitimate since $1\le R\le N$.
Using $T\ge0$, $N\le B$, $j\le u$ and $Dh(\alpha)\le C\mu$ gives exactly (4).
From (3), $\log B\le L/2$, so $1-B^{-2/u}\le L/u$, $\log(2B)/(2u)=O(1/\log L)$ and $Cu\mu\to0$.
This leaves the first error relative to $T$ for arbitrary coefficients.

### Growing supports and the fixed threshold

Counting multiplicities gives (9), and assigning each position to one covering interval gives at most $kw+1$ integers per multiplicity list in (10), even for overlapping intervals or zero width.
The binomial expansion at $t/k$ gives the displayed bound for $t>0$.
The derivative of $t\log(e(1+k/t))$ is $\log(1+k/t)+t/(k+t)>0$, and $t=0$ gives log count zero.
At $t=cL/\log L$ we have $k/t\sim c^{-1}L(\log L)^3$.
For fixed $r$ the interval multiplicities cost only $O_r(\log k)$.
Thus either alternative of (1) gives $\log(B\sqrt{k\mu})\le-\varepsilon L+o(L)$, uniformly for the fixed parameters.
The mixed regime gives the same estimate with $\varepsilon$ replaced by $1/2-c-\gamma>0$.

Bounded $H$ now forces bounded $T$.
For bounded $T$, v280 (1) holds for a list of length two at the single multiplicatively independent input $\alpha$.
Joint primitivity and rational coprimality exclude every common integral Laurent nonunit, and each reduced monomial height is at most $D\mu/d\le C\mu$.
Since $\alpha$ is a unit, both reduced values are integral and their archimedean mean of the log maximum equals the projective height plus the normalized log norm of the ideal they generate.
The product formula identifies this projective height with $H$.
Equation (2) of v280 controls that finite term and gives $H=T+o(1)$ without a bound on the reduced support size.

For arbitrary $T$, v276 applies its integral argument separately to each pair.
Jensen in a second variable gives $T=m(f+Yg)$.
In the specialization proof, injectivity on the finite support and its pairwise sums for sufficiently large specialization exponent transports any reciprocal pairing back with its sign.
The convergence and the choice of exponent are internal to this fixed polynomial.
The one-variable bound uses reversal at nonunit endpoints and Smyth on a nonreciprocal irreducible factor after monomial removal in the unit case.
If $f+Yg$ is reciprocal up to a unit, comparing the two powers of $Y$ gives $g=\pm X^v f(X^{-1})$ and $T=m(f)$.
Reciprocity of $f$ would then give a signed monomial quotient.
This proves the pointwise lower bound $\log\theta$ in both nonexceptional cases.
Substituting that constant into (4) gives (5) uniformly and excludes $H\le\log\theta-\delta$ for every fixed $\delta>0$ on the corresponding tail.

A formal signed monomial quotient forces both reduced entries to be signed monomials by coprimality and joint content.
Translation of the original supports yields $|j|\le D$, so $T=0$ and $H=|j|\mu/d\le C\mu$.
The monic equation with constant term one puts the inverse in $\mathbb Z[\alpha]$, and nontorsion forces uniqueness of sign and exponent.
The quotient $1/2$ lies outside that order since a rational algebraic integer is integral.

### The first-order test and the denominator quantifiers

With $\nu_v(p)=\log p$ the chosen chart is integral, including the unit boundary, and changing the integral lift adds an integral term to the derivative.
The negative part of its valuation is unchanged, also for the zero class.
The weights $[E_v:\mathbb Q_p]/[E:\mathbb Q]$ agree with C1022 v9 and the extension-invariant charge of v10.
For the first inequality of Theorem 1.1 at a nonrational algebraic point, a negative truncated valuation $d_v$ gives exactly $-j_v$.
For $0\le d_v\le c_v$ the subtracted square is at most $(\sqrt2-1)^2d_v$, giving a nonnegative summand.
The archimedean comparison $2h_2(x)\le 2h(x)+\log 2$ therefore gives the strict conditional consequence with $\kappa=0.8588-\log2$.
No total reality assumption enters this inequality.

For (12) the nonmonomial case uses only (4), the integral threshold and $J_0\ge0$.
There are exactly $d/2$ distinct integral traces because each trace determines its inverse pair by the quadratic equation.
Thus (11) has exactly the odd primes, polynomial discriminant exponent one and normalization $1/n$ of C995 v3.
For $x=\pm\alpha^j$ nonrationality excludes $j=0$.
The record has $\mu\le1$ eventually and satisfies irreducibility, reciprocity, all positive power degrees and every sufficiently large degree requirement at that ceiling.
In (A) the sign belongs to the prescribed solvable extension, $y=\alpha^j$ is nontorsion, the radical exponent is one and the torsion factor is one.
The single occupied pair takes exponent $j$ or $-j$ according to the required representative, respecting any oriented half.
Every nonzero integer exponent is allowed, and the estimate is uniform over these integers.
The block size $b\ge d^{2/3}$ gives $\rho_b\to1$ and $\log G_d/n=O((\log d+\log\log d)/d)$.
Substituting the fixed lower bound $\kappa+\eta$ for the prime sum before taking the limit avoids multiplying an unbounded sum by an error.
This yields the minimum in (12).
The cubic is increasing above one and negative at $5/4$.
Differentiation gives $\log t\ge 2(t-1)/(t+1)$ for $t\ge1$, so $\log\theta>2/9$, $(\log3)/4\ge1/4$ and $\kappa<1/5$.
For fixed $\eta>0$ this leaves a strict margin independent of the presentation.

Since $h\ge0$, a violation of the proposed strict consequence would exclude (3) for every combined support of span at most $Cd$ on that tail.
Any lower limit below $1/2$ for $s\log L/L$ would give an infinite subsequence under (1) with a single positive $\varepsilon$.
The power basis represents $1/x$ or $xG(\alpha)$ as needed when one support is unrestricted.
For $G=(1-P)/X$ the evaluated inverse is $\alpha$ while $XG=1-P$ precludes the formal identity.
For $F=G=X-2$ the uncancelled integral is $\log 2$ and the quotient has height zero.

C1022 v10 (1)–(4) takes the minimum over extensions containing $x$ and integral tuples with nonzero denominator, the value equation and the full gradient equation.
The value ideal is $B_0(c)(\mathcal O_M+x\mathcal O_M)$, so inclusion in the differential annihilator gives the lower bound on its normalized log norm.
Equality is attainable over a suitable finite extension.
Thus every such cost is at least $J_0(x)$ and can replace it on the left of (12) for a covered point.
The critical presentation and the support restriction on a Laurent representation are separate conditions.
Neither the required prime margin on all records nor a violating point follows.

### Evidence and limits

I found the source identifications sufficient for these uses at the editions and passages bound below.
I used the recorded local inspections for the established inputs and checked their hypotheses and normalization without reopening original publications or auditing their proofs anew.
The centered Jensen formula supports the root calculation and the boundary case, and the conjugation in the Gram identity is required with the transpose convention of Kni14.
The earlier attribution questions about specialization and principalization are addressed in the fixed v276 and C1022 v10 decisions, respectively.
I used the reviewed fixed results at the indicated interfaces without repeating their full upstream proofs.
The cited Ope26w inspection leaves the global comparison unverified.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v345 origin](../../claims/Yin_C_G0904_v345.md#origin) | I checked the comparisons with fixed sparsity, dense lists, exact recovery and the earlier small height test. |
| [Finding](#finding) | [C904 v345 statement](../../claims/Yin_C_G0904_v345.md#statement) | I checked the record, normalization, growing support hypotheses, all quantifiers and conclusions (1)–(5). |
| [Finding](#finding) | [C904 v345 powers](../../claims/Yin_C_G0904_v345.md#powers) | I checked the uniform phase and radius errors, Gram bound, nonvanishing and all smaller sums. |
| [Finding](#finding) | [C904 v345 kernel](../../claims/Yin_C_G0904_v345.md#kernel) | I checked the Laurent identity, cancellation, all multipliers and both dimension bounds in (6). |
| [Finding](#finding) | [C904 v345 lattice](../../claims/Yin_C_G0904_v345.md#lattice) | I checked saturation, joint content, elimination, complex residuals and the full volume bound (8). |
| [Finding](#finding) | [C904 v345 rows](../../claims/Yin_C_G0904_v345.md#rows) | I checked the rational rank, bilinear annihilator, complementary minors and all local row costs in (6). |
| [Finding](#finding) | [C904 v345 scales](../../claims/Yin_C_G0904_v345.md#scales) | I checked both sum sizes, the ratio of dimensions and the uniform errors in (4) and (2). |
| [Finding](#finding) | [C904 v345 covers](../../claims/Yin_C_G0904_v345.md#covers) | I checked (9), (10), both alternatives of (1) and the mixed range. |
| [Finding](#finding) | [C904 v345 gap](../../claims/Yin_C_G0904_v345.md#gap) | I checked boundedness in both directions, the fixed threshold, formal identities and signed units. |
| [Finding](#finding) | [C904 v345 test](../../claims/Yin_C_G0904_v345.md#test) | I checked the conditional test and every hypothesis and margin for the unconditional exclusion (11)–(12). |
| [Finding](#finding) | [C904 v345 limits](../../claims/Yin_C_G0904_v345.md#limits) | I checked simultaneous presentations, the lower limit, examples, critical costs and remaining scope. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the total measure and unrestricted domain solely to delimit the result. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minima, the unit reduction and power fields by relative norms. |
| [Finding](#finding) | [C904 v344 harmonics](../../claims/Yin_C_G0904_v344.md#harmonics) | I checked (6) for arbitrary nonzero differences with degree preserved. |
| [Finding](#finding) | [C904 v344 statement](../../claims/Yin_C_G0904_v344.md#statement) | I compared the earlier quotient height hypothesis and its permitted supports. |
| [Finding](#finding) | [C904 v344 count](../../claims/Yin_C_G0904_v344.md#count) | I checked the scope of the earlier cardinality argument used for comparison. |
| [Finding](#finding) | [C904 v275 layers](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local degree count and the conversion of integer orders in (16). |
| [Finding](#finding) | [C904 v279 equations](../../claims/Yin_C_G0904_v279.md#linear) | I checked how conjugate evaluation and rank in (7)–(9) extend to the stated finite sets. |
| [Finding](#finding) | [C904 v279 volume](../../claims/Yin_C_G0904_v279.md#volume) | I checked the height of maximal minors, duality and the norm conventions. |
| [Finding](#finding) | [C904 v279 rows](../../claims/Yin_C_G0904_v279.md#rows) | I checked the upper bound by independent row costs at all places. |
| [Finding](#finding) | [C904 v279 relative error](../../claims/Yin_C_G0904_v279.md#relative) | I compared the fixed support hypothesis of (13) with the growing sets here. |
| [Finding](#finding) | [C904 v276 statement](../../claims/Yin_C_G0904_v276.md#statement) | I checked the list conventions in (1)–(2) and the scope of the fixed support cap. |
| [Finding](#finding) | [C904 v276 threshold](../../claims/Yin_C_G0904_v276.md#threshold) | I checked (8), specialization and both reciprocity cases for each reduced pair. |
| [Finding](#finding) | [C904 v280 statement](../../claims/Yin_C_G0904_v280.md#statement) | I checked (1)–(2) for two reduced entries at small monomials with bounded joint integral. |
| [Finding](#finding) | [C904 v283 recovery](../../claims/Yin_C_G0904_v283.md#statement) | I compared the exact interval kernel hypothesis in (1). |
| [Finding](#finding) | [C904 v284 presentation](../../claims/Yin_C_G0904_v284.md#statement) | I checked the dependence of the alternative presentation in (2) on the given height bound. |
| [Finding](#finding) | [C995 v3 statement](../../claims/Yin_C_G0995_v3.md#statement) | I checked all hypotheses of (A), the sign, orientation, varying exponent and uniform loss. |
| [Finding](#finding) | [C995 v3 simple primes](../../claims/Yin_C_G0995_v3.md#simple) | I checked the polynomial discriminant convention and the passage to (A) at the simple primes. |
| [Finding](#finding) | [C1022 v9 charge](../../claims/Yin_C_G1022_v9.md#charge) | I checked both local cases and the conditional strict comparison in (3). |
| [Finding](#finding) | [C1022 v10 minimum](../../claims/Yin_C_G1022_v10.md#statement) | I checked the identification with the charge and the field and gradient quantifiers in (1)–(4). |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability Haar measure and natural logarithms in v1, section 1, pages 1–2. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient, multiplicities and zero roots. |
| [Finding](#finding) | [Hay59 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, section 1.2, (1.2), pages 3–4 for the shifted residual and boundary zeros. |
| [Finding](#finding) | [BGH21 heights](../literature/BGH21/Yin_U001.md#normalization) | I checked v5, section 2, page 4 for absolute height, local degrees and integer ideal orders. |
| [Finding](#finding) | [Vou96 Corollary 2](../literature/Vou96/Yin_U001.md#height) | I checked the author edition v1, page 4 bound on total measure for a nontorsion root. |
| [Finding](#finding) | [Hun74 principal ideals](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | I checked III.3.9 and III.3.11 on pages 139–140 for coprime powers over the rationals. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | I checked the use of Gauss's lemma III.6.11 on pages 162–163 after a Laurent shift. |
| [Finding](#finding) | [Kni14 Cauchy–Binet](../literature/Kni14/readme.md#edition) | I checked v3, (1) and Corollary 8 on pages 1 and 16 with the conjugated factor. |
| [Finding](#finding) | [Smy71 reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold on page 169 for the record and the one-variable specialization. |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the polynomial convention of section 9 for the monic trace polynomial. |
| [Finding](#finding) | [Ope26w first order](../literature/Ope26w/Yin_U001.md#first-order-ring) | I checked the local chart and the lift convention on pages 1, 8 and 10 of the 14 December 2026 preprint. |
| [Finding](#finding) | [Ope26w Theorem 1.1](../literature/Ope26w/Yin_U001.md#unrestricted-weights-and-opening) | I checked the first inequality on page 1 as a hypothesis for nonrational points. |
| [Finding](#finding) | [Ope26w inspection](../literature/Ope26w/Yin_U001.md#audit-scope) | I checked which deductions remain conditional on the global comparison. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the adopted review of the descent to strict records and the norm multiplicity. |
| [Finding](#finding) | [R2203](Yin_R_G2203_v1.md#finding) | I checked the reviewed local weights for the valuation formula. |
| [Finding](#finding) | [R2210](Yin_R_G2210_v1.md#finding) | I checked the reviewed pointwise threshold and the specialization attribution boundary. |
| [Finding](#finding) | [R2214](Yin_R_G2214_v1.md#finding) | I checked the reviewed bilinear duality and the estimates for exterior norms. |
| [Finding](#finding) | [R2216](Yin_R_G2216_v1.md#finding) | I checked the reviewed convergence for dense lists under a fixed integral bound. |
| [Finding](#finding) | [R3216](Yin_R_G3216_v1.md#finding) | I checked the reviewed conditional derivation of the strict charge inequality. |
| [Finding](#finding) | [R3223](Yin_R_G3223_v1.md#finding) | I checked the reviewed extension invariance and attainment of the unrestricted critical minimum. |
| [Finding](#finding) | [R3229](Yin_R_G3229_v1.md#finding) | I checked the reviewed simple-prime estimate, growing block size and uniformity of (A). |
| [Finding](#finding) | [R3230](Yin_R_G3230_v1.md#finding) | I checked the reviewed first phase moment and its dependence on degree and height. |
