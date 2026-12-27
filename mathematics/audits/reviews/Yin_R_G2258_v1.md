---
author: Yin
---

# Independent review of the affine blocks and their positive factors

## Finding

I found no mathematical gap in the statement or proof of [Yin_C_G0938_v2](../../claims/Yin_C_G0938_v2.md#statement) at the reviewed revision.
The reduction preserves the unrestricted positive infimum for individual factors.
The growth criterion characterizes vanishing average measure under the stated coefficient bound.
Existence of a sequence meeting that criterion and the unrestricted gap question remain open in this argument.

I reviewed the working file for Sheng Yin at `2026-12-27T04:52` UTC as an isolated agent with no role in developing the proof.
The SHA-256 digest of the entire file was `7C20266158BB2B2E607677C7F161BB4BA564F5500EC97DAFC10C9F8462C689EA`.
I first examined the candidate, the polynomial questions in both contracts and the cited mathematical passages with assessment histories excluded.
I formed my findings before consulting the relevant earlier decisions, source inspection records and prior review findings.
I received no proof development discussion or author defense.
This finding covers the whole intermediate argument and the uses listed below.
It makes no Task completion assessment.

### The two representations

The nonzero coordinates identify the basis $v_i$ of the sum-zero space with the coordinate basis in dimension $N$.
In $X^{-g^j}v_i=e_{g^i-g^j}-e_{-g^j}$ the second index never vanishes.
The first vanishes exactly for $i=j$.
Summing the dilations leaves $p e_0-\sum_t e_t$ times the coordinate at zero, and applying $X-1$ gives $p\delta_{ij}v_0$.
For the shift $U$, multiplying $\sum_j T^{N-1-j}v_j$ by $TI-U$ leaves $(T^N-1)v_0$.
The rank-one determinant therefore subtracts $p\sum_j c_jT^{N-1-j}$ from $T^N-1$, with the coefficient order in (1).

The $N$ nontrivial translation characters are distinct and the dilation permutes them transitively by $u\mapsto u/g$.
Interpolation in $X$ isolates a nonzero component of any nonzero invariant subspace, which proves irreducibility.
In the left regular action, dilation sends $(b,a)$ to $(gb,ga)$ and hence sends Fourier indices $(u,a)$ to $(u/g,ga)$.
Each nonzero product $ua$ gives one copy of this irreducible representation with $a$ determined by $u$.
The zero frequency gives the remaining $N$ dimensions, on which the perturbation vanishes and $Y$ acts by one cycle.
Thus (2) accounts for $N^2+N=pN$ dimensions, including any overlap of cyclotomic roots between the two displayed factors.

### Individual factors and the original infimum

A monic divisor reduces without degree loss, and $T^N-1$ has precisely the simple nonzero residues as roots.
Conversely lifting the complementary monic factor produces a block, including the quotient $1$ when $d=N$.
The centered lift bounds every coefficient of the quotient, including its leading one, by $(p-1)/2$.
Convolution and the constant term of $T^N-1$ give the claimed bound on each $c_j$.

In the splitting field, distinct embeddings differ on a generating root, so only finitely many integer choices of $b$ fail to separate them.
Separability at each adjunction gives the full field degree in embeddings, hence also in the minimal polynomial $F$ of the integral generator $\theta$.
Monic division makes the identity after clearing $D_0$ valid modulo $F$ over the integers.
For a supposed finite list of prime divisors with product $L_0$, the nonconstant integer polynomial $F(a+cL_0t)/c$ is congruent to one modulo every listed prime.
An absolute value greater than one forces a new prime even for an empty list.
After the finite exclusions, evaluation at a root of $F$ modulo $p$ specializes all the root expressions at once.
The discriminant and unit constant of $f$ ensure distinctness and nonvanishing.
These arbitrarily large primes allow $\max_j |c_j|\le p^L$ for each fixed $L>0$ with $f$ fixed first.

Each positive block factor belongs to the unrestricted class.
In the other direction, a positive measure below $\log 2$ forces absolute leading coefficient one and, after discarding zero roots, absolute constant coefficient one by the product formula for $M$.
This also excludes nonunit content and constants in that interval.
Additivity and nonnegativity give an irreducible factor of positive measure at most the original measure.
Up to sign it is monic with constant term $\pm1$, so its roots are algebraic units, and positive measure excludes torsion.
The example $T^2-T-1$ places the infimum below $\log 2$, so both inequalities between the infima follow without a degree restriction.

### Reduction and the dense family

For $\ell\nmid u$, the orders in $\Phi_u(T^{\ell^a})$ are $u\ell^j$ for $0\le j\le a$, each root occurring once in characteristic zero.
For $a\ge1$, dividing by the preceding composition and applying Frobenius gives exponent $\ell^a-\ell^{a-1}=\varphi(\ell^a)$ in the reduction.
For $a=0$ the exponent is one directly.
Separability of $T^u-1$ separates its divisor factors and forces exact order $u$.
Squarefreeness and nonvanishing at zero modulo $p$ pass to $Q$ by monicity.
Since $p$ is odd, an index divisible by $p$ would give multiplicity at least two.
Every cyclotomic index in $Q$ thus divides $N$.
For a positive factor the norm of $(\alpha^N-1)/p$ is a nonzero integer, even if $\alpha$ is a nonunit.
The estimate $|z^N-1|\le 2\max(1,|z|)^N$ gives (3) and forces $p\to\infty$ and $d=o(N/\log p)$ along a shrinking sequence.

Raising to $6^{k-1}$ leaves order six precisely from order $6^k$, which verifies the formula for $\Phi_h$.
Its value at six exceeds one and is coprime to six, so each chosen prime has $h\mid p-1$.
Symmetry of the signs gives reciprocity, and $pB>1$ prevents cancellation at the middle coefficient.
Reduction modulo $p$ forces any cyclotomic divisor of $P$ to have index $h$ and hence to exhaust its degree, impossible since $H\ne0$.
The quotient $Q/P$ is a product of cyclotomic polynomials, and every irreducible factor of $P$ is the minimal polynomial of a nontorsion algebraic unit.

For each fixed prime $\ell$, eventually $\ell\mid B$.
A monic factor retains a root over $\overline{\mathbb F}_\ell$ and its whole Frobenius orbit even in the presence of repetitions.
The order $u$ is $3^k$ at two, $2^k$ at three and $6^k$ elsewhere.
The orbit length $s$ satisfies $\ell^s\ge u+1$, uniformly over the factors for that fixed prime.
This counts distinct geometric roots and supplies no minimum over moving primes.
For the orbit at five, $v_2(5-1)=2$ and $v_3(25-1)=1$ start the two inductions.
Squaring gains one factor of two since $x+1\equiv2\pmod4$ for $x\equiv1\pmod4$, and cubing gains one factor of three since $x^2+x+1\equiv3\pmod9$ for $x\equiv1\pmod3$.
An exponent giving one modulo three must be even.
The remaining coprime powers preserve these valuations by the geometric sum.
The least common multiple of $2^{k-2}$ and $2\cdot3^{k-1}$ is $h/12=D/4$.
Since $5\mid B$ for $k\ge25$ and $5\nmid h$, the reduction of $P$ at five is separable and every factor degree is a positive multiple of this orbit length.
Thus there are at most four factors.
At $\alpha$ the identity $\alpha^h-1=-pB H(\alpha)J_h(\alpha)\ne0$ gives the norm divisor $(pB)^d$ at exponent $h$, proving (4).

### Removing the cyclotomic factors

With $Q=EU$ and $T^N-1=EC$, cancellation of the nonzero $\bar E$ gives $\bar U=\bar C$.
Degree $s=0$ gives precisely the exceptional block.
For $s>0$ the two monic squarefree polynomials $U,C$ are coprime in characteristic zero and $m(UC)=m(U)=m(Q)>0$.
In the free rank $s$ quotient by $U$, multiplication by $C$ equals multiplication by $C-U$.
Every matrix column is divisible by $p$, and evaluation at the distinct roots of $U$ identifies the determinant with the nonzero resultant.
This yields the full $p^s$.

For $C=\prod_{e\in I}\Phi_e$, every cross resultant has absolute value at least one.
The power basis identifies the cyclotomic field discriminant with the polynomial discriminant, and $\Phi_1$ has discriminant one directly.
Writing $t_e=\varphi(e)$ gives
\[
 \log|\operatorname{disc} C|
 \ge \sum_{e\in I}t_e\log t_e-sA_N
 \ge s\log(s/|I|)-sA_N
\]
by $e\ge t_e$, $A_e\le A_N$ and convexity.
Here $1\le |I|\le\tau(N)$, which proves (6).
The squared cross resultant in $\operatorname{disc}(UC)$ contributes at least $s\log p$ to its half logarithm, and $|\operatorname{disc}U|\ge1$.
The $2s$ Vandermonde rows give the upper bound $s\log(2s)+(2s-1)m(Q)$ for the same half logarithm, including $s=1$.
Subtracting half of (6) leaves the loss $\log 2+\tfrac12(\log s+\log\tau(N)+A_N)$ inside (7).
For each $\epsilon>0$, bounding $a+1$ by $\ell^{\epsilon a}$ for large primes and absorbing the finitely many remaining suprema gives $\log\tau(N)\le\epsilon\log N+O_\epsilon(1)$.
Splitting the prime sum at $1/(\ell-1)=\epsilon$ gives the same bound for $A_N$.
Thus the bracket is eventually positive and at least $(1/2-o(1))\log p$ uniformly for $1\le s\le N$.
Multiplication by $s/(2s-1)\ge1/2$ proves (5) uniformly in all coefficients.

### Scope of the count

For positive blocks the minimum is bounded by the average, and passage to the regular representation multiplies both the positive count and the total logarithmic measure by $N$.
Bounded primes give bounded degrees and hence bounded counts.
Together with (5) this excludes bounded total measure with unbounded positive count for either polynomial.
By (3) a vanishing average requires $p\to\infty$, so (5) then forces $r_+(Q)/\log p\to\infty$ without any coefficient restriction.
Conversely that growth forces $p\to\infty$ by the degree bound.
For fixed $L\ge0$ the circle integral gives $m(Q)\le\log(2+Np^{L+1})=O_L(\log p)$ under the coefficient hypothesis, proving sufficiency even at $L=0$.
The ratio uses the distinct positive factors within $Q$.
Under the coefficient bound this growth would produce arbitrarily small positive measures by selection of a least positive factor.
Necessity of this growth for a sequence of individual factors of vanishing measure does not follow.
The lifting argument gives no bound on the other measures relative to the prescribed factor’s measure.

### Source coverage

I accepted the classical inputs at the exact passages recorded in the five source units below and checked their applicability.
The product convention includes repeated cyclotomic factors and integrable logarithmic singularities on the circle.
The discriminant estimate uses Smy08 (33) in degree $2s$.
The power basis and discriminant use the corrected attributions recorded in the two Bel17 units.
I did not inspect the original source proofs anew.
I checked the reduction and determinant arguments directly, with the earlier modular findings used only for comparison.
In the Heisenberg comparison, shifting the index by $u/t$ for $t\ne0$ absorbs the extra phase and explains the $p$ copies.
The scalar congruence gives a single residue because $X^p-s=(X-s)^p$ in characteristic $p$ for integral $s$.
The earlier bounded support statement concerns the minimum over primes, which the fixed-prime limits here leave uncontrolled.
These comparisons supply no premise for the estimates.

Source attribution remains incomplete in the splitting argument.
The local proof includes the primitive element construction, Schur's theorem on prime divisors of nonzero values of a nonconstant integer polynomial, and the infinitude of completely splitting primes in this setting.
The cited inputs give no checked attribution for these results.
The remaining source work is to supply matching references and locators for those classical results.
The complete local derivation leaves no mathematical premise outstanding there.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Affine block statement](../../claims/Yin_C_G0938_v2.md#statement) | I checked (1) through (5), the unrestricted infimum, the fixed-prime quantifier and the average criterion. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0938_v2.md#origin) | I checked the mathematical comparisons as motivation only. |
| [Finding](#finding) | [Affine action](../../claims/Yin_C_G0938_v2.md#affine) | I checked the integral element, determinant, irreducibility and all regular multiplicities. |
| [Finding](#finding) | [Universality](../../claims/Yin_C_G0938_v2.md#universality) | I checked the lifting equivalence, coefficient bounds, splitting primes and both infimum inequalities. |
| [Finding](#finding) | [Cyclotomic divisors](../../claims/Yin_C_G0938_v2.md#cyclotomic) | I checked reduction, exact orders, squarefreeness, the norm and the degree restriction. |
| [Finding](#finding) | [Dense family](../../claims/Yin_C_G0938_v2.md#dense) | I checked all sign choices, the geometric root count, the orbit at five and the norm at exponent $h$. |
| [Finding](#finding) | [Whole block](../../claims/Yin_C_G0938_v2.md#block) | I checked cancellation, the resultant, both discriminant bounds and uniformity in the remaining degree. |
| [Finding](#finding) | [Positive counts](../../claims/Yin_C_G0938_v2.md#counts) | I checked multiplicities, bounded cost and both implications with their respective hypotheses. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | I compared the polynomial question and total logarithmic normalization. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked coverage of the full polynomial domain in the infimum reduction. |
| [Finding](#finding) | [Factor criterion](../../ledger/Yin_L_G0450_v1.md#positive-factor-counterexample-bridge) | I checked the primitive counting convention and the minimum bound with multiplicities. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the circle integral, natural logarithms, zero roots and the measure-one characterization on page 322. |
| [Finding](#finding) | [Con26c U001](../literature/Con26c/Yin_U001.md#con26c-u001) | I checked the prime field case of Theorem A.6 on page 8 for the generator of the dilation group. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the cyclotomic factorization, integrality, irreducibility and power basis on pages 3 and 6–7. |
| [Finding](#finding) | [Cyclotomic reduction](../../claims/Yin_C_G0904_v19.md#progression) | I checked the prime-power multiplicity and disjointness for different prime-to-characteristic orders. |
| [Finding](#finding) | [Modular determinant](../../claims/Yin_C_G0904_v2.md#modular) | I checked the full nullity case of the determinant argument without using any window hypotheses. |
| [Finding](#finding) | [Bel17 U002](../literature/Bel17/Yin_U002.md#bel17-u002) | I checked the page 7 discriminant formula for every divisor index used in (6). |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked Section 9, equation (33), and its Vandermonde exponents for the monic product. |
| [Finding](#finding) | [Heisenberg example](../../claims/Yin_C_G0938_v1.md#example) | I checked how translation of the Fourier index yields the repeated block in the comparison. |
| [Finding](#finding) | [Scalar congruence](../../claims/Yin_C_G0938_v1.md#statement) | I checked the single residue implication of (1) in characteristic $p$ for context. |
| [Finding](#finding) | [Bounded residue support](../../claims/Yin_C_G0901_v259.md#statement) | I compared the minimum over primes with the fixed-prime quantifier here. |
| [Finding](#finding) | [Earlier progression review](Yin_R_G0562_v1633.md#finding) | I compared the separation of prime-to-characteristic orders in the earlier review. |
| [Finding](#finding) | [Earlier determinant review](Yin_R_G0562_v1281.md#finding) | I compared the kernel dimension and divisibility when the integral determinant is nonzero. |
