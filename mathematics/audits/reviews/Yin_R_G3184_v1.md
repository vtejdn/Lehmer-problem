---
author: Yin
---

# Common projections, sign translates and joint precision on the negative dyadic grid

## Finding

I found no mathematical gap in the full argument of [C931 v7](../../claims/Yin_C_G0931_v7.md#statement) at its stated scope.
The matrix rates, integral projections, dimension estimates and arithmetic comparisons hold unconditionally.
The four-site conclusions hold for the single price with the geometric laws and unrestricted one-place implication specified there.
The missing step for the proposed record test is simultaneous control of the error and the dimension of the sign translates in (13).
This is an intermediate proof review and makes no Task decision.

I reviewed the working file for Sheng Yin at 2027-01-01T05:38 UTC as an isolated agent with no role in developing the proof.
The SHA-256 of `mathematics/claims/Yin_C_G0931_v7.md` was `92A8E77958958A905D3A386B8E2D47F3E561877B655D9CE352AB7472D4EDEB37`.
I formed my initial findings from the candidate and the cited mathematical bodies with assessment histories withheld.
A note before the history in C262 v2 mentions the older v1 registration.
I then checked the relevant decisions, the proof sections of C21, C231 and C262 located after their decision tables, the applicable input findings and the cited source evidence.
I received no proof-development dialogue or author defense.

### The two indices and the local generators

For $N$ a power of two, $(1+z)^N+1$ reduces to $z^N$ modulo two and its constant coefficient is two.
Monic Eisenstein applies, so every nonzero rational polynomial of degree below $N$ acts invertibly over the rationals.
The evaluation columns are orthogonal with squared length $N$ by the geometric sum, and evaluation intertwines multiplication with diagonal scaling.
This calculation also covers $N=2$, outside the matrix range specified in C931 v1.
Indeed the two rows are $(1,i)$ and $(1,-i)$, and multiplication by $a+bz$ has columns $(a,b)^t,(-b,a)^t$.
For general $N$, negation permutes the grid and inversion conjugates the signed shift to its transpose.
Transposing the horizontal presentation of the ideal and applying the inversion permutations on both sides therefore gives the vertical matrix $U$.

A basis of the image lattice has determinant of modulus $G$ by successive coordinate reduction.
In that basis the horizontal map has an integral right inverse, so the determinant expansion of the identity expresses one as an integral combination of its maximal minors.
This gives the exact gcd $G$ for $U$, and inclusion of the first image gives $G\mid R$.
At two the multiplicity $s$ is strictly less than $N$ by primitivity and the degree bound.
The product of the $N$ odd conjugates of $\pi=1-z$ is two, so $2/\pi^s$ belongs to $\pi A_N$.
After division by $\pi^s$ both signs are units modulo two, since the residue algebra is truncated at $\pi^N$.
As $|\det M_\pi|=2$, the inclusions $P A_N\subseteq\mathfrak a\subseteq\pi^s A_N$ give $\operatorname{ord}_2 G=\operatorname{ord}_2 R=s$, including $s=0$.

At odd $p$ the relevant space is $\mathfrak a/p\mathfrak a$ with its own lattice basis.
The characteristic polynomial of the shift is unchanged over the rationals and has simple reduction.
The two generators therefore cover every eigenline, and the interpolation projector has coefficients in the field of the eigenvalue.
Vanishing propagates across its conjugates, so Bézout in $\mathbb F_p[z]$ selects one generator on each irreducible factor, including a constant choice when a group is empty.
The selected vector is cyclic since its projection on every eigenline is nonzero.
Thus $[\mathfrak a:QA_N]$ is prime to $p$, proving (6).
The adjugate identity shows that this index annihilates the quotient, which gives the reverse map in (7) over $\mathbb Z_{(p)}$.
The forward map comes from membership in the ideal.
The same reasoning applies to $Q=P$ at two.
Both maps contract the finite norm, so $M_Q$ has norm one even if its coefficients have common factors elsewhere.

### The rank discount and the common projection

All three matrices have rank $N$ and finite entry norm one.
For the stack, the Gram eigenvalues are $2r(t)^2$ and the squared entry norm is $2NC^2$.
In the top exterior norm the product of the singular values contributes $\tfrac12\log 2+J$ per input dimension.
Subtracting this and $\tfrac12\log N$ from the log entry norm leaves $\log C-J$.
A single sign gives $\log C-q$.
The maximal minors give exactly the valuations of $G$ and $R$ at finite primes, so summation yields (3) with only primes dividing $R$ involved.
The pointwise geometric mean and the mean of $r^2$ give $g\le q\le J\le\log C$.

I checked the rank threshold in C928 v29 for rectangular matrices.
Elimination at maximal pivots uses integral operations with integral inverses at the chosen prime, and orthonormal changes preserve the Euclidean entry norm.
A word type of entropy $h$ has multiplicity $\exp(kh+O_N(\log(k+1)))$.
Keeping the types below the budget exponent with strict slack fits the rank budget.
For a type above that exponent the compressed approximant has kernel dimension at least the type multiplicity minus the budget.
The squared Euclidean error there counts each kernel direction, while a vector scaled by a largest coordinate gives the finite lower bound.
This yields the half-entropy term only at infinity.
Approximating real factors through the chosen rank preserves the rational rank bound.
The uniform type is the limit as the discount decreases to zero.
For unequal moduli a displacement toward a larger one has positive first variation of the linear objective and zero first variation of entropy.
This excludes every positive limiting endpoint for discounts strictly between zero and $\log N$.
At larger discounts including $\log N$, rank at most one gives rate zero.
Equal moduli give threshold zero, as do the constant primitive inputs at all places.

For a fixed finite list of pairs $(Y,p)$, the map stacking the rational approximants has kernel $K$ on $\mathbb Z^n$ and torsion-free finitely generated image.
Lifting a basis of that image splits the quotient integrally and gives $S_k^2=S_k$ with $\operatorname{im}(I-S_k)=K$.
For $l$ pairs the rank is at most $lne^{-k\delta_0}\le ne^{-k\delta_0/2}$ eventually.
Since $Z_{Y,p,k}(I-S_k)=0$, the new error is $(Y^{\otimes k}-Z_{Y,p,k})(I-S_k)$, and the integral right factor contracts the maximum entry norm at every prime.
The $2^k$ blocks already belong to a single approximation of the stack, so their maximum incurs no factor in this rank estimate.
There is no bound here on the real norm of the projection.
For a rank-deficient multiplication map the reduction at two is singular and its multiplier lies in the nilpotent ideal generated by the $k$ truncated variables.
Its complement is invertible there, so the nonzero reduction of $Y^{\otimes k}$ survives and the relative error is one.

### What transfers to four sites

A primitive $2N$-th root supplies both the twist and the character field of C931 v6.
I checked the scalar upper bound there with the same price throughout.
After the twist, the cell acts in character coordinates by $(r,t)\mapsto(r-t,t)$ with a nonzero weight on $t$.
The dual vertex acts by $(u,w)\mapsto(-u,u-w)$.
In the three chambers the pairs $12,34,13$ determine the cells and the complementary pairs determine the vertices.
Processing in decreasing projection order recovers every tuple, with $2(2s+1)$ external determining labels for an $s$ by $s$ square.
Each full tuple permits reversible insertion of its nonzero weight in the copying argument.
In C928 v29 the two nonnegative total weights first impose equality of the read and new labels and then equality of all auxiliary labels.
Interpolation on powers makes their extraction cost per copy tend to zero.
The resulting projection integral cancels the common outer support function since every determining set has the full support cardinality.
The surviving triangle has support function $\max(L\eta,-L\eta,-\xi)$ and half perimeter $L+\sqrt{1+L^2}$.
This gives equality in the contraction price bound for the weighted boundary.

With $m=s^2$ and $d_s=2s+1$, independent shifts give a failure bound proportional to $\exp(k(2d_s\log N-\gamma m))$ on the fixed finite set of places.
The reverse conditioning on these shifts leaves independent first operations for the Euclidean error estimate.
Averaging characters and translations gives the scalar squared norm divided by $N^{2k}$ per cell.
The two probability bounds allow one common choice.
Only the external Fourier inverses cost at bad primes, at most $2d_s k\log N$ after weighting.
Together with the infinite multiplicity this gives the $3d_s k\log N$ term in the height bound.
The rational resultant cancels by the product formula.
For a proposed excess $\eta>0$, choosing the tolerance and then $s$ gives relative error at most $e^{-km\eta/2}$ and height below $n_u km\eta/8$ at the selected weight $n_u$.
Every remaining term after subtracting the all-error tensor contains a discounted cell.
After fixing one large available $k$, the new power $j$ saves at least $jk\delta/2-O_{s,L}(j)$ and its discarded words cost at most $4^j e^{-jkm\eta/4}$ in relative error.
This violates the assumed one-place bound for that fixed boundary.
The argument requires arbitrary approximants over the fixed field, including at the bad primes.

For the converse, collapse gives the signed replication with Gram matrix $NI$ and an integral left inverse.
At every fixed positive height, the coordinate changes at infinity and at $p\nmid N$ are isometric, the omitted columns obey the norm bound and the retained label set has an exponential saving.
Expanding the four external maps and one center map over the completion gives at most $[F_u:\mathbb Q_v]^5$ terms after projecting to the base coordinate.
The projection has bounded norm independent of $k$, so strict slack allows rational approximation of these maps at bounded additional price.

For v7, the first-component projection and $UM_+^{-1}$ act on the same lower right leg and give equality of prices.
Clearing a rational scalar polynomial rescales the target and its approximants by corresponding powers and preserves relative precision.
At $p$, (7) transfers arbitrary arrays in both directions with unit norm ratio, and the content correction in v6 vanishes at this prime.
At infinity the interpolant of $s_t=\sqrt2\,r(t)$ is real by conjugation symmetry.
In the evaluation basis each column of $U$ has norm $s_t$ and its left inverse from the Gram matrix has norm $1/s_t$.
The two operator norms in (8) are therefore $\max_t |Q(t)|/s_t$ and $\max_t s_t/|Q(t)|$, both tending to one as the rational coefficients approach the interpolant.
The Euclidean tensor norm is $\sqrt N$ times the matrix norm in each case.
Both transfer costs per copy therefore tend to zero in logarithms, and the scalar threshold tends to $\tfrac12\log(2C^2)-\tfrac12\log 2-J$.
One fixes $Q$ inside the strict margin before taking powers in either direction.

Replicating the columns of $Y^{\otimes k}S_k$ uses signed shifts of the outputs, so it preserves each finite maximum error and costs at most the log rank between the two midpoints.
Moving the four legs back costs at most $kL(2\log N+\tfrac12\log 2)$, from three dimensions $N$ and one at most $2N$ per copy.
Since the target price is at least $\log N$, a sufficiently small fixed height leaves a positive common saving.
The upper bounds hold at every height, and strict rates are achievable at every fixed positive height when two is omitted.
The suprema allowing the height to vary agree with (3).
Endpoint attainment for four sites and general fixed-height attainment at two remain outside this conclusion.

### Sign translates and the record criterion

Negation respects the wrap since $N$ is even.
Every $D_\sigma$ preserves $W(V)$, so all block errors on its orthogonal complement have the same squared norm.
That complement lies in $V^\perp$, giving (9).
In the orthonormal evaluation basis the factor $2^k$ cancels and the residual projection weights in (10) lie in $[0,1]$ with sum $n-\dim W$.
The centered finite log list has log moment generating function $O(u^2)$ near zero.
For $b<J$, taking $\varepsilon=(J-b)/2$ bounds the missing fraction by the exponentially small lower tail plus $e^{-k(J-b)}$.
For $b>J$, the upper tail above $J+\varepsilon<b$ spans an exponentially small fraction and leaves error at most $e^{k(J+\varepsilon)}$.
Conjugation gives a real form and sign invariance splits it by physical index parities.
Rationally approximating bases within each parity class preserves dimension and invariance, and continuity of the orthogonal projection absorbs the perturbation at each fixed power.
The empty span also satisfies this argument when the tail is empty.

The root product retains $|a_d|^N$ and all multiplicities, so each factor costs at most $\log 2$ beyond its contribution to $Nm(P)$.
At $m(P)\le\log 2$ the binomial coefficient bounds give a finite box in each bounded degree, so the positive minimum is attained.
A strict drop below that ceiling forces a monic irreducible unit up to sign, and Smyth's strict threshold gives reciprocity and even degree eventually.
If powering lowered degree, the extensions of each embedding of $L=\mathbb Q(\alpha^b)$ would have equal moduli on $\alpha$.
Their product gives the norm $\gamma$ with $m(P)=[L:\mathbb Q(\gamma)]m(\gamma)>0$, contradicting the previous minimum even in the equality case.
The constant term supplies the even part, and absence of the odd part would identify opposite roots on squaring.

For nonzero parts, $r(t)^2=|E(t)|^2+|O(t)|^2\ge 2|E(t)O(t)|$ and each determinant has modulus at least one.
By (3) the losses in infinite and total precision are $J-q$ and $J-g$, respectively.
Thus $J\ge\tfrac12\log 2$ and both losses are at least $\tfrac12\log 2-m(P)-(d/N)\log 2$.
For a fixed $0<\eta<\tfrac12\log 2$, (13) on unbounded powers for the same spaces forces $q+\eta\ge J$ separately on each chosen grid.
The discounts may depend on the input.
One such grid per shrinking record with $N/d\to\infty$ would contradict (11).
The separate matrix rate supplies the first inequality by row projection, with the zero space sufficient when $\log C-q\le\eta$.
For $\Phi_{15}$ both parities occur and $G=R=1$ on every allowed grid, so the first inequality forces the translated dimension fraction to tend to one exponentially.
This zero-measure test leaves the proposed extra condition on positive strict records unresolved.

### Denominators, equal degrees and the common ideal

The first column is the coefficient vector padded with zeros, so it is injective on the $d/2$ rational reciprocal perturbation directions.
In the specified one-prime construction the trace constant is chosen last, with valuation $-j$ strictly below every other coefficient.
The rational prefix permits this choice at any prime, and the lift after clearing has only its middle monomial modulo $p$.
The product of all $b$ rotations of the cleared polynomial retains a single nonzero monomial modulo the selected place even when $p\mid b$, since each rotating scalar is a unit.
The multiplication determinant modulo $x^b-y$ keeps the coefficients integral away from $p$.
Thus the exact denominator is $p^{bj}$ for the full power, both raw norms are $p^{bj}$ and primitive clearing adds $bj\log p$.
The cleared monomial acts invertibly even in the nonreduced dyadic algebra.
Both single rates and the joint rate at $p$ are zero, unchanged by scaling.

For each $h=K,9K$, the six terms on the two-variable curve have minimal blocks with relative orders dividing $30$ by the prime-power and square-free grouping argument.
Rank below two for their exponent differences would give a vanishing one-parameter translate, excluded by the fixed second coordinate test or by reaching $Y=1$.
Two independent differences bound both orders by $120(h+1)$.
For the chosen integer $u$ and a prime $\ell$ dividing $\Phi_{L_{9K}}(u)$, separability gives $u$ order $L_{9K}$ modulo $\ell$.
Including every prime up to the cutoff in $u$ forces $\ell$ above it.
The congruences for the two choices of $h$ reduce a possible torsion root to the golden-ratio completion, whose pole comparison gives $\varphi(m)\le8$ and $m\le128$.
Then $m\mid h$ makes the value $-2x$ nonzero.
For the multinacci polynomial, strict concavity of $\log((2-r)r^{\ell+1})$ between its two zeros excludes an intermediate root modulus.
The endpoint equalities and the decreasing positive root sum give one simple exterior root tending to two and no circle roots.
The strict disk comparison for the parent with reciprocal term scaled by $0<t<1$ leaves at most one exterior root in the limit.
The signs at $\theta_{\ell+1}$ and two give exactly one, and Kronecker excludes any further irreducible factor of the torsion-free quotient.

All padding orders retain the primes three and five, giving a unit on the dyadic grid.
Evenness here means invariance of the product polynomial under $z\mapsto-z$.
The common unit preserves the ideal and adds zero to both logarithmic averages, and the cyclotomic padding has measure zero.
The adjacent translates overlap with inner product four, giving $7(6K+4)-32=42K-4$ against $54K+4$ at degree $9K\ell+2$.
Modulo two the two multiplicities add to $1+(\kappa-1)=\kappa<N$, unchanged by padding.
Thus the dyadic index valuation is positive on the whole range $N>d$.

The torsion factors of $F_h(z)$ and $F_h(-z)$ have disjoint roots since $\ell$ is odd, and the monic irreducibles $Q_h(z)$ and $Q_h(-z)$ are distinct by their linear coefficients.
Coprimality forces each multiplier in the Sylvester kernel to vanish by its degree bound.
The determinant expansion is bounded by the product of the column sums of absolute values, at most $8^{2D}$.
Reduction by monic $Q_h$ supplies representatives of degree below $2D$ in the grid quotient even when $2D<N$.
Both column families vanish there, so its order divides the cokernel order.
This gives (14) uniformly since $D=O(d)$.

### The three-torus limit and separation

Substitution of $u=x^\ell$ and $v=x^{h\ell}$ gives the six terms exactly, and negation changes $x,u$ together and fixes $v$.
For any fixed nontrivial Laurent character the exponent $a+\ell(b+ch)$ is eventually nonzero and of modulus less than $N$ as $K\to\infty$ and $N/d\to\infty$.
Its grid average vanishes by a geometric sum.
The normalized Fejér kernels have integral one and uniformly vanishing mass off each neighborhood of one, giving convergence on continuous functions by product convolution.

Half the numerator difference has modulus at least $2-|1-v|=|1+v|^2/(2+|1-v|)$.
The denominator vector has norm two, so this half difference is bounded above by $\sqrt2 H_0$.
This proves the lower constant in (15), and the six coefficients give the upper constant eight.
The positive log tail is controlled by the negative log distances to $\pm1$ in $u$, and the negative log tail by twice the negative log distance to $-1$ in $v$, up to constants.
The odd power $\ell$ permutes the grid, and $\gcd(h\ell,N)=\kappa$ gives exactly $\kappa$ preimages of each value of $v$.
The two marginal negative grids have lengths $N$ and $N/\kappa$, both even and tending to infinity.
The ordered chord bound and $m^{-1}\sum_{j=1}^m\log^2(m/j)\le2$ give a uniform second moment without independence.
The Haar comparison is the same integral bound.
Continuous cutoffs remove the exceptional coordinate sets for each fixed truncation because the limiting marginal masses of shrinking neighborhoods tend to zero.
The remaining log tails cost $O(1/T)$ uniformly, proving (16).

For $F=a-vb$, the identity $b=ux^2\bar a$ gives a boundary zero in the $v$ integral whenever $a\ne0$.
The exceptional zero set of $a$ is null by the $u$ slices.
Successive Jensen means give $\log|a|$, $\log|1-2x|$ and $\log 2$.
Subtracting the log moduli from fixed upper bounds justifies the integrations by nonnegativity and the finite resulting means.
The denominator has mean log modulus zero and the sign change preserves Haar measure.
Each component thus has mean log modulus $\log 2$.
At $(1,i,-1)$ the numerators are zero and $4(1-i)$, so the quadratic mean strictly exceeds the geometric mean on an open set.
The common limit therefore exceeds $\log 2$.
Equation (14) and the norm ratio give the limiting difference $\tfrac12\log(9/7)$ for both suprema.

For every dyadic $N>d$, the Gram determinant $D_P=e^{2NJ}$ is a positive integer.
The upper bound in (15) gives $H_0|1-u^2|\le16$, with product of the denominator factors equal to four, so $D_A\le16^{2N}$.
Likewise $G_B\le R_B\le8^N$ from the six terms and unit padding.
The gcd of the squared norms divides $384$ by the linear combination with coefficients $42,-54$.
For their reduced ratio $a/b$, equality would force $a^N$ to divide $D_A$ for the infinite rates or $D_A G_B^2$ for the totals.
Both imply $a\le16^2 8^2$, contradicting $a\to\infty$ independently of the grid.
This proves eventual inequality without a uniform separation estimate in this larger range.

### Source coverage and limits

I found the local source evidence sufficient for the uses above.
I accepted the stated algebra, disk, singular value, valuation, reciprocity and Jensen results at the indicated interfaces using the retained inspections.
Den09 supplies the Haar convention, and the root formula is the local deduction from Hay59 with zeros at the center removed and boundary zeros allowed.
DTU17 supplies the kernel formula.
Paper I supplies the conditional comparison for a compatible extension satisfying the dyadic test.
Existence of such a price, original source proof audits and companion formalizations are outside this finding.

With one terminal newline, the pre-decision texts of C931 v6, C931 v2 and the citation-corrected C928 v29 reproduce the corresponding input review digests.
For C931 v1 replacing the clarified statement heading by its former heading in memory reproduces the R1797 digest.
The present pre-decision text of C147 v202 did not reproduce the digest in R1478.
I checked the required single-polynomial grid estimate directly from the root product and used R1478 only for comparison.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0931_v7.md#origin) | I checked the two meanings of a shared input. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0931_v7.md#statement) | I checked (1)–(5), all quantifiers and the price hypotheses. |
| [Finding](#finding) | [Index](../../claims/Yin_C_G0931_v7.md#index) | I checked the lattice, both prime cases and (6)–(7). |
| [Finding](#finding) | [Matrix rates](../../claims/Yin_C_G0931_v7.md#matrix) | I checked (3), the common idempotent and the dyadic obstruction. |
| [Finding](#finding) | [Four sites](../../claims/Yin_C_G0931_v7.md#rectangle) | I checked both transfers in (8), replication and movement. |
| [Finding](#finding) | [Sign translates](../../claims/Yin_C_G0931_v7.md#signs) | I checked (9)–(10), both tails and rational approximation. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0931_v7.md#records) | I checked (11)–(13) and the cyclotomic test. |
| [Finding](#finding) | [Denominators](../../claims/Yin_C_G0931_v7.md#denominator) | I checked rank, full powers, raw norms and clearing. |
| [Finding](#finding) | [Equal degrees](../../claims/Yin_C_G0931_v7.md#controls) | I checked padding, dyadic multiplicity and (14). |
| [Finding](#finding) | [Torus](../../claims/Yin_C_G0931_v7.md#torus) | I checked (15)–(16), strictness and both separations. |
| [Finding](#finding) | [Implications](../../claims/Yin_C_G0931_v7.md#limits) | I checked the sufficient condition and its missing hypothesis. |
| [Finding](#finding) | [S18](../../strategies/Yin_S_G0018.md#rational-grid) | I identified the cited placement as context only. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the scope of the individual question. |
| [Finding](#finding) | [Adoption](../../tasks/Yin_T_G0001_v1.md#task-coordination) | I checked adoption of the full joint question. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total measure and both alternatives. |
| [Finding](#finding) | [C931 v1](../../claims/Yin_C_G0931_v1.md#statement) | I checked the range of the matrix convention. |
| [Finding](#finding) | [C931 v1](../../claims/Yin_C_G0931_v1.md#coordinates) | I checked the monic dyadic translate. |
| [Finding](#finding) | [C931 v1](../../claims/Yin_C_G0931_v1.md#argument) | I checked evaluation, inversion and the full rotation product. |
| [Finding](#finding) | [C931 v1](../../claims/Yin_C_G0931_v1.md#padding) | I checked unit resultants at the dyadic orders. |
| [Finding](#finding) | [C931 v1](../../claims/Yin_C_G0931_v1.md#controls) | I checked (5)–(6), the shared prime and the overlaps. |
| [Finding](#finding) | [C931 v1](../../claims/Yin_C_G0931_v1.md#cost) | I used only the multiplicity at one. |
| [Finding](#finding) | [C931 v1](../../claims/Yin_C_G0931_v1.md#denominator) | I checked the cleared monomial and integrality elsewhere. |
| [Finding](#finding) | [C928 v29](../../claims/Yin_C_G0928_v29.md#statement) | I checked the distance-one specialization of (2)–(3). |
| [Finding](#finding) | [C928 v29](../../claims/Yin_C_G0928_v29.md#norms) | I checked local bases, weights and the exterior norm. |
| [Finding](#finding) | [C928 v29](../../claims/Yin_C_G0928_v29.md#rates) | I checked the type counts and kernel lower bounds. |
| [Finding](#finding) | [C928 v29](../../claims/Yin_C_G0928_v29.md#limit) | I checked exclusion of endpoints and common discounts. |
| [Finding](#finding) | [C928 v29](../../claims/Yin_C_G0928_v29.md#copy) | I checked the two weight extractions on exact support. |
| [Finding](#finding) | [C928 v29](../../claims/Yin_C_G0928_v29.md#flux) | I checked the projection integral for weighted decoding. |
| [Finding](#finding) | [C931 v2](../../claims/Yin_C_G0931_v2.md#axioms) | I checked the price laws, triangle bound and movement. |
| [Finding](#finding) | [C931 v2](../../claims/Yin_C_G0931_v2.md#forces) | I checked the exact phase price in (9). |
| [Finding](#finding) | [C931 v6](../../claims/Yin_C_G0931_v6.md#statement) | I checked the scalar rates including content and bad primes. |
| [Finding](#finding) | [C931 v6](../../claims/Yin_C_G0931_v6.md#coordinates) | I checked the twists, character action and norms. |
| [Finding](#finding) | [C931 v6](../../claims/Yin_C_G0931_v6.md#square) | I checked the dual sweep and exact boundary price. |
| [Finding](#finding) | [C931 v6](../../claims/Yin_C_G0931_v6.md#balance) | I checked simultaneous selection and external costs. |
| [Finding](#finding) | [C931 v6](../../claims/Yin_C_G0931_v6.md#error) | I checked the fixed boundary in the one-place test. |
| [Finding](#finding) | [C931 v6](../../claims/Yin_C_G0931_v6.md#attain) | I checked the collapsed matrix at small heights. |
| [Finding](#finding) | [C931 v6](../../claims/Yin_C_G0931_v6.md#fixed) | I checked rational descent at the allowed places. |
| [Finding](#finding) | [C931 v6](../../claims/Yin_C_G0931_v6.md#controls) | I checked the six terms and gcd bound. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minima, reciprocity and power degrees. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding multiplicities in (17)–(18). |
| [Finding](#finding) | [C147 v202](../../claims/Yin_C_G0147_v202.md#grid) | I checked the upper grid estimate factor by factor. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#observations) | I checked the rational perturbation dimension. |
| [Finding](#finding) | [C910 v6](../../claims/Yin_C_G0910_v6.md#range) | I checked the monic family with one prime. |
| [Finding](#finding) | [C910 v6](../../claims/Yin_C_G0910_v6.md#amplification) | I checked the fixed prefix and last coefficient choice. |
| [Finding](#finding) | [C910 v5](../../claims/Yin_C_G0910_v5.md#arithmetic) | I checked strict valuation dominance at any prime. |
| [Finding](#finding) | [C147 v64](../../claims/Yin_C_G0147_v64.md#torsion) | I checked the six terms and the order bound. |
| [Finding](#finding) | [C147 v64](../../claims/Yin_C_G0147_v64.md#salem) | I checked prime selection and both moving parents. |
| [Finding](#finding) | [C262 v2](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | I checked the local proof for blocks of size at most six. |
| [Finding](#finding) | [C147 v26](../../claims/Yin_C_G0147_v26.md#seed) | I checked the degree-two order cutoff. |
| [Finding](#finding) | [C21 v1](../../claims/Yin_C_G0021_v1.md#multinacci-local-roots-irreducibility-and-measure) | I checked root location and convergence to two. |
| [Finding](#finding) | [C917 v200](../../claims/Yin_C_G0917_v200.md#elimination) | I checked the shifted-column kernel test only. |
| [Finding](#finding) | [Hun74 IV.6](../literature/Hun74/Yin_U005.md#main-proof-chain) | I checked freeness for the lattice and the quotient. |
| [Finding](#finding) | [Hun74 III.3](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | I checked Bézout over the polynomial PID. |
| [Finding](#finding) | [Paper I](../literature/Ope26af/Yin_U001.md#ope26af-u001) | I checked the singleton specialization of Theorem 2.2. |
| [Finding](#finding) | [Paper I scope](../literature/Ope26af/Yin_U001.md#limits) | I checked the extension and existence qualifications. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar normalization and natural logarithms. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the leading coefficient and every multiplicity. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked (1.2) with zeros on the circle. |
| [Finding](#finding) | [DTU17 v3](../literature/DTU17/readme.md#edition) | I checked the index shift in the kernel on page 15. |
| [Finding](#finding) | [Conrad](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked Theorem 4.1 in the monic case. |
| [Finding](#finding) | [Louboutin](../literature/Lou97/Yin_U001.md#lou97-u001) | I checked the unit case for distinct orders. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold. |
| [Finding](#finding) | [Kronecker](../literature/Smy08/Yin_U001.md#smy08-u001) | I checked the irreducible unit case. |
| [Finding](#finding) | [Disk count](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict comparison with multiplicities. |
| [Finding](#finding) | [Kronecker proof](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | I checked the finite coefficient box argument. |
| [Finding](#finding) | [Local norms](../literature/BGH21/Yin_U001.md#normalization) | I checked normalization by ramification. |
| [Finding](#finding) | [Local degrees](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the full degree sum in Tag 09E8. |
| [Finding](#finding) | [R3172](Yin_R_G3172_v1.md#finding) | I compared the weighted boundary estimates for v6. |
| [Finding](#finding) | [R3173](Yin_R_G3173_v1.md#finding) | I compared the scalar descent and height restrictions. |
| [Finding](#finding) | [R3163](Yin_R_G3163_v1.md#finding) | I checked the matrix endpoint and source scope. |
| [Finding](#finding) | [R3164](Yin_R_G3164_v1.md#finding) | I checked the exterior norm and price qualifications. |
| [Finding](#finding) | [R3165](Yin_R_G3165_v1.md#finding) | I checked natural units and movement. |
| [Finding](#finding) | [R3166](Yin_R_G3166_v1.md#finding) | I checked the price and field hypotheses. |
| [Finding](#finding) | [R1797](Yin_R_G1797_v1.md#finding) | I compared the arithmetic inputs and source limits. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the proof for strict records. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the self-review scope for descent. |
| [Finding](#finding) | [R1478](Yin_R_G1478_v1.md#finding) | I compared the grid calculation only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | I checked the observation binding. |
| [Finding](#finding) | [R1241](Yin_R_G1241_v1.md#finding) | I checked the one-prime choice after fixing the prefix. |
| [Finding](#finding) | [R1317](Yin_R_G1317_v1.md#finding) | I compared the torsion exclusion and Salem proof. |
| [Finding](#finding) | [R1908](Yin_R_G1908_v1.md#finding) | I checked the Sylvester convention and degree test. |
