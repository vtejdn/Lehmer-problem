---
author: Yin
---

# Independent review of the simultaneous cyclotomic multiplier and the sampling obstruction

## Finding

I found no mathematical gap in (1)–(6) or in the intermediate estimates and conditional deductions of [C943 v1](../../claims/Yin_C_G0943_v1.md#statement) at the input scopes below.
The multiplier bounds are uniform in the number of entries.
The sampling obstruction covers every finitely supported law in the statement, while the pointwise construction permits a different law for each angle.
The required common law with a bounded circle integral remains unproved.
This is an intermediate proof review and makes no Task decision.

I completed this review for Sheng Yin (Yin) at 2026-12-27T18:29 UTC as a delegated Codex agent in a fresh isolated context.
I took no part in developing the proof.
I checked the entire working candidate with SHA-256 `6565D307007BA5FE5932A4E5A905168C128EC4BF4ED10E2529A0E4762D61C7E1`.
I first read the fixed mathematical argument and the relevant mathematical passages of its inputs with assessment histories and selectors withheld.
I formed my initial findings before reading the selected input decisions, source inspection accounts or earlier findings.
I then checked the applicable decisions, source evidence and the cited findings at the interfaces identified below.
I received no proof-development dialogue or author defense.

### Integral fractions and the joint height

Shifting a nonzero polynomial to least exponent zero gives a nonzero value at the center, so the centered Jensen formula applies even with circle zeros.
Substituting the constant term as the leading coefficient times the signed product of the roots gives the total logarithmic measure used here.
The joint logarithm has a finite upper bound, and the integrable logarithm of any nonzero entry bounds it from below almost everywhere.
Thus removing $G$ subtracts $m(G)$ from the joint height, including the logarithm of the common integer content.
Gauss's lemma gives integral $F_i=B_i/G$ with joint content one and no common rational Laurent prime.
An individual $F_i$ can still have content $c_i>1$.
Zero entries cause no constraint, and a single nonzero entry becomes an integral unit.

A common shift of each pair preserves both its quotient and its height, so (2) of C147 v199 gives a single length bound $M(H)$ for all nonzero pairs used here.
I could not match the earlier working hash in R1473 to the present pre-assessment text, so I checked the current forward proof directly.
The common analytic denominator has value $e^{h(P,Q)}$ at zero and the two normalized coefficient sequences have combined squared norm at most two by the disk bounds and Parseval.
The even real logarithmic maximum gives real Taylor coefficients, and reflecting each interior zero preserves boundary modulus and majorizes its factor in the disk.
The first surviving integral coefficient gives separation $c=e^{-H}$.
With rounding scale $q=c/4$, the fourth moment bound $3M^4v^2$ for digit bound $M$ makes the small-coordinate entropy cost linear in $v$ since $v\log(1+1/v)\le1$.
The large-coordinate estimate $\log M+C_q$ permits the digit bound to be fixed before the small energy allowance, since $2\log(2M+1)-\tfrac32(\log M+C_q)$ tends to infinity.
The sumset growth bound depends only on the count at or above the upper threshold, so the next threshold can make the restored tail smaller than $c/2$ uniformly in the indices.
The rounded entropy is strictly below the input entropy and the collision has total coefficient error at most $q+c/2<c$.
This forces an exact relation with both differences nonzero and uniformly bounded lengths.

In C147 v154 the jointly scaled residuals specialize nontrivially and give the original quotient before any separate normalization.
Restriction of both original forms along a bounded primitive relation decreases rank with finite branching.
At termination the two specialized residuals $S,Q$ have bounded lengths and share no nontorsion zero in the punctured plane.
From $ST=QW$ and the cyclotomic nature of $T$, every nonzero root of $Q$ is torsion.
Since $T$ is primitive, $\operatorname{cont}(S)=\operatorname{cont}(Q)\operatorname{cont}(W)$.
Division by the denominator content is therefore simultaneous and integral, and a signed Laurent unit absorbs the remaining shift and sign.

For the resulting cyclotomic denominator, C147 v126 counts every multiplicity layer with boundedly many signed rotated binomials.
For rotation order $t$, averaging gives the indicator that the appropriate power has exact order $t$, divided by $\varphi(t)$.
The complete root groups in its Möbius expansion cost $2^{\omega(t)}/\varphi(t)\le2$ in coefficient length, with $\omega(t)$ the number of distinct prime divisors.
As in C147 v149 the value at primitive order $d$ sums the collected coefficients over multiples of $d$ in one finite divisor lattice.
Descending subtraction proves integrality even for repeated roots.
The constant terms fix the residual sign, and moving negative powers upstairs costs at most a factor two per binomial.
This proves (7) with bounds independent of the second presentation and with the stated empty choice for zero.

### Fejér division and simultaneous selection

Parseval makes the strict test in (8) equivalent to a sum of integral squares less than $K$.
Fewer than $K$ occupied indices over all progressions exclude fewer than $K$ residues of the quotient index modulo $K$.
One common residue therefore ends zero-sum blocks on every progression, including at negative indices.
Partial sums reset to zero at each endpoint and taking differences gives exactly $A$.
Each absolute coefficient contributes to at most $K$ partial sums.
Equality in the test goes to the retained case.

Minimizing the largest absolute exponent leaves a finite tie set because the coefficients are integral and the lengths and factor counts are bounded.
Fixing the tie rule and the original positions makes the record for each row independent of the sample.
At position $j$ the current numerator has length at most $M_j$ even after earlier divisions.
Markov's inequality gives $\nu(E_j)\le B_*/(1+4M_j^2B_*)\le1/(4M_j^2)$, also at $B_*=0$.
Away from this set the factor being tested contributes at most $4/K_j$ after squaring and weighting, and the other factors contribute at most $4^{J-1}$.
Thus at least $1/2$ of the integral for a retained factor lies on $E_j$, which yields (10) by the numerator bound.
Finite exceptional sets of zeros and poles do not change these integrals.

For fixed positive harmonics $a,b<K_j$ and one distinct frequency $n_i$, at most one $n_l$ solves $a n_i=b n_l$.
Counting the two signs gives (11) even if many frequencies divide one another.
For $N>0$, subtracting $\nu(E_j)$ from the average of (10) gives a lower bound of $1/(4M_j^2)$ for the integral of the average kernel minus one over $E_j$.
Cauchy–Schwarz and (11) bound this same integral above by $\sqrt{2/N}(K_j-1)$.
This gives $N\le32M_j^4(K_j-1)^2$ without bounding the frequencies themselves.
Matching by position preserves repeated factors, and the unused factors cost at most $2^{bJ}$ in length.
This proves (12) and the constant-entry case of (1)–(2) with the sign chosen to make the product monic.
The selection and these bounds use no factorization input from Nguyen-Dang.

### The reference entry and the use of C345 v1004

For each prime $Q$ in $N_0$, the rational Laurent gcd condition gives an index $i$ with $v_Q(F_i)=0$.
Then $v_Q(V_i)=v_Q(F_0)+v_Q(U_i)\ge v_Q(N_0)$.
Every such $Q$ is a primitive nonunit divisor of $V_i^\circ$ after choosing its integral representative.
C345 v1004 (2) gives the same positive $\delta_M$ for all these primes because each parent has length at most $M$.
Additivity and $m(N_0)\le H$ bound their total count with multiplicity by $\lfloor H/\delta_M\rfloor$.
A single chosen index can serve several primes because the valuation inequality holds for each of them in that same denominator.

The product $V$ over distinct chosen indices is nonzero and has length at most $M^{\lfloor H/\delta_M\rfloor}$.
Its rational nontorsion part contains the entire primitive $N_0$ with the required multiplicities.
C345 v1004 (1) applies to that divisor with the enlarged integral parent bound, even if $N_0$ is nonmonic or $V^\circ$ has other factors.
Changing a negative exponent contributes only an integral unit and $N_0=1$ allows the empty product.
This gives a bound for both $\ell(A_0)$ and the number of factors in $D_0$ depending only on $H$.

Each $c_i$ is at most $e^H$ and the reduced denominators of $c_i/c_0$ all divide $c_0$.
The factor $c_0$ makes $R_i=\epsilon_0 z^{-d_0}D_0F_i/T_0$ an integral numerator over one monic cyclotomic denominator, while $c_0A_0U_i/V_i$ supplies the short presentation.
Almost everywhere $\max_i|F_i|/|F_0|\ge1$, so $\log(c_0\ell(A_0))+\log(\max_i|F_i|/|F_0|)$ is a nonnegative majorant for the positive logarithm in (13).
Integration cancels $\log c_0$ against the corresponding part of $m(F_0)$, giving the asserted bound $\log K(H)+H$.

Now (12) gives $T_0\mid DD_0F_i$ over the rational Laurent ring for every $i$.
For each prime of $T_0$, taking an entry with valuation zero proves divisibility of $DD_0$ by the entire corresponding power.
Both products have nonzero constant terms and leading coefficient of modulus one, so $DD_0/T_0$ is a cyclotomic product up to sign.
Consequently $DR_i$ differs from $CF_i$ by an integral unit.
Taking the maximum of the bounds for the two constructions gives one $L(H)$ for (1)–(2).

I verified that the first 23,951 bytes of C345 v1004 match the candidate digest in R2347.
I used its reviewed theorem at the stated scope of the first assertion of Nguyen-Dang's Theorem A over $\mathbb Q$ in Hexagon 2612.05226v1, p. 2.
The threshold there is for a fixed equation, the column may be nonprimitive and torsion is removed after evaluation.
The uniform parent-length bound used here comes from C345 v1004.
I relied on R2347 for the composition of the source checks, including the closed-disc replacement and the reported external checks underlying the formal input.
I performed no new source-proof audit, compilation or kernel check.

### Blocks and shrinking records

Primitivity, rational irreducibility and the nonzero constant term make $P$ prime after Laurent localization.
Gauss's lemma and shifts identify $\lambda(P)$ with the least vanishing length for a root, allowing the sign normalization in C345 v1004 (3).
The nonmultiple block excludes $P\mid G$, so $P\mid F$ implies $P\mid F/G$.
For a completion, $G$ divides $T$ up to an integral unit since $PT$ is primitive and $G$ is prime to $P$.
The triangle inequality gives the scalar cost in (3), and the union of the shifted supports costs at most $kL$ regardless of scalars or overlap.

C345 v1004 (3) gives divergence of $\lambda$ on every stated shrinking sequence.
For a support minimizer the whole product $PT$ is integral with $m(PT)=m(P)>0$ by Kronecker's characterization and additivity.
A subsequence of bounded support size would contradict DS17 Theorem 2 at a fixed support bound, hence $\Lambda\ge\sigma\to\infty$.
Dividing each inequality in (3) by its corresponding minimum rules out bounded-height subsequences under the stated little-o conditions.
In a cancellation-free proper partition each nonempty block has length strictly below the minimum vanishing length, and the block coefficients can all be taken equal to one.

### Sampling and the remaining implication

If the full sample has low height with probability greater than $1/2$, the probability $p$ of high height for a group of $b+1$ satisfies $(1-p)^q>1/2$ by monotonicity and independence.
Thus $p<\epsilon^{b+1}$, and the probability of a single inadmissible draw is at most $p$.
Suppose that at one position the probability of a positive label outside any given set of at most $b$ positive labels exceeded $\epsilon$.
Conditioning successively on the history would produce $b+1$ distinct positive labels with probability at least $\epsilon^{b+1}$.
Such a group violates the low-height bound.
Zero labels and inadmissibility are counted separately.

The most probable labels give deterministic covering sets from the law.
Their single binomial product $D$ is fixed before averaging, and the union bound gives exceptional probability at most $(J+1)\epsilon$ without independence between positions.
The coefficientwise mean, (4) and convexity of coefficient length give $s\le\ell(\mathbb E[DB])\le L_*+D_*s(J+1)\epsilon\le L_*+s/4$.
This fails for $s\ge\lfloor4L_*/3\rfloor+1$, leaving probability at least $1/2$ for the strict inequality in (5).
The averaging step uses only finite support of the law, the length bound and the prescribed mean, together with (4) and the coverage estimate.
No representation of those draws as subsets is required.

For (6), repeated signed terms have distinct indices and no opposite signs at a common exponent.
The cyclic windows therefore have length $s$ and the claimed marginal probabilities.
At a fixed angle the real constraint rank is at most three.
Moving along a kernel direction to either endpoint reduces the fractional count, giving a finite vertex mixture preserving the initial vector in expectation.
Conditionally rounding two fractional coordinates at a time preserves the sum and both coordinate means by the endpoint weights.
Integrality of $s$ excludes a lone fractional coordinate.
At most three coordinates can change from their vertex values, and each signed term has modulus one at the chosen angle.
This bounds the error by three and gives zero error at $s=\Lambda$.

The degree minima in C933 v35 are attained by the coefficient bounds at multiplicative measure at most two.
Failure of the unrestricted gap would give infinitely many strict decreases to zero.
Below $\log 2$ a minimizer has unit content and leading coefficient of modulus one, so one can make it monic.
Removal of a zero root or selection of a proper factor of positive measure would contradict strict decrease, giving the required irreducible records.
Every minimizing completion satisfies (4) because a further binomial product is cyclotomic up to sign.
With one absolute $H$ the choices $s_0(H),r(H)$ precede selection of the subsequence, and eventually $\Lambda(P)\ge s_0(H)$.
The proposed probability strictly above one half would then contradict (5).
The angle-dependent construction retains the mean term and supplies no common distribution for that integral.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0943_v1.md#origin) | I checked the list-size dependence of the earlier construction and the role of the proposed divisor input. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0943_v1.md#statement) | I checked the normalizations, minima, quantifiers and all assertions (1)–(6). |
| [Finding](#finding) | [Short fractions](../../claims/Yin_C_G0943_v1.md#fractions) | I checked the jointly scaled pair, scalar cancellation and integral binomial presentation (7). |
| [Finding](#finding) | [Division](../../claims/Yin_C_G0943_v1.md#division) | I checked the strict threshold, simultaneous residue choice and quotient length in (8). |
| [Finding](#finding) | [Frequencies](../../claims/Yin_C_G0943_v1.md#frequencies) | I checked the deterministic choices and (9)–(11) uniformly over all positions and frequencies. |
| [Finding](#finding) | [Product](../../claims/Yin_C_G0943_v1.md#product) | I checked the position counts, repetitions, unused factors and constant-entry specialization of (12). |
| [Finding](#finding) | [Reference entry](../../claims/Yin_C_G0943_v1.md#anchor) | I checked both applications of C345, scalar clearing, (13) and exact division by the torsion denominator. |
| [Finding](#finding) | [Blocks](../../claims/Yin_C_G0943_v1.md#blocks) | I checked (3), the support and length limits and the deductions for partitions. |
| [Finding](#finding) | [Independent draws](../../claims/Yin_C_G0943_v1.md#sampling) | I checked the group probabilities, deterministic coverage, expectation and integer threshold in (5). |
| [Finding](#finding) | [Single angle](../../claims/Yin_C_G0943_v1.md#pointwise) | I checked the window law, finite convex decomposition and conditional rounding for (6). |
| [Finding](#finding) | [Conditional implication](../../claims/Yin_C_G0943_v1.md#limits) | I checked the choice of constants and subsequences and the outstanding integral estimate. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#height) | I checked the forward pair estimate (2) for common shifts, arbitrary contents and common factors. |
| [Finding](#finding) | [Pair separation](../../claims/Yin_C_G0147_v199.md#separation) | I checked the analytic normalization and the first surviving integer coefficient. |
| [Finding](#finding) | [Pair entropy](../../claims/Yin_C_G0147_v199.md#entropy) | I checked the two rounding bounds and the order of the parameter choices. |
| [Finding](#finding) | [Pair shifts](../../claims/Yin_C_G0147_v199.md#supports) | I checked the small sumset and the energy band without a diameter bound. |
| [Finding](#finding) | [Pair relation](../../claims/Yin_C_G0147_v199.md#collision) | I checked that the entropy deficit and the restored tail force an exact quotient. |
| [Finding](#finding) | [C147 v154](../../claims/Yin_C_G0147_v154.md#descent) | I checked the intermediate integral residual pair before separate primitive normalization. |
| [Finding](#finding) | [C147 v126](../../claims/Yin_C_G0147_v126.md#torsion) | I checked the signed rotated binomial bound for the full multiplicity function. |
| [Finding](#finding) | [C147 v149](../../claims/Yin_C_G0147_v149.md#support) | I checked the Galois average and integral inversion for multiplicities. |
| [Finding](#finding) | [C345 v1004](../../claims/Yin_C_G0345_v1004.md#statement) | I checked (2) on individual denominator primes, (1) on the specified product divisor and (3) on the least vanishing length. |
| [Finding](#finding) | [C345 source scope](../../claims/Yin_C_G0345_v1004.md#source) | I checked the precise factorization premise and the verification limits carried into (1) and the block consequences. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#lists) | I checked the dependence of the denominator product on list size for comparison only. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the existence of shrinking strict records under failure of the full gap. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted domain and total logarithmic normalization used in the conditional implication. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability, natural logarithm and Laurent convention in arXiv 0905.0604v1, pp. 1–2. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula (1.2) with boundary zeros in the TIFR electronic edition, pp. 1–4. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 on pp. 162–163 for content multiplication after monomial shifts. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the rational height, primitive minimal polynomial and measure-one case with multiplicity in math/0701397v2. |
| [Finding](#finding) | [DS17 U001](../literature/DS17/Yin_U001.md#ds17-u001) | I checked Theorem 2 of arXiv 1606.04376v2, p. 2, for the complete integral polynomial at fixed support. |
| [Finding](#finding) | [ND26 U005](../literature/ND26/Yin_U005.md#nd26-u005-statement) | I matched the first assertion of Theorem A on p. 2 to the scope recorded in C345 v1004. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | I compared the pair argument and checked its current forward steps directly. |
| [Finding](#finding) | [R1408](Yin_R_G1408_v1.md#finding) | I checked the reviewed scope of the common-factor descent through the terminal specialization. |
| [Finding](#finding) | [R1379](Yin_R_G1379_v1.md#finding) | I checked coverage of the cosets and repeated-root layers. |
| [Finding](#finding) | [R1403](Yin_R_G1403_v1.md#finding) | I checked coverage of the signed average and inversion on primitive orders. |
| [Finding](#finding) | [R2347](Yin_R_G2347_v1.md#finding) | I checked the digest of the mathematical text and coverage of the divisor theorem, its consequences and source evidence. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked coverage of the degree minima and strict decreases used here. |
