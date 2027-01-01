---
author: Yin
---

# Independent review of discriminants and ratios of nonzero critical values

## Finding

At 2027-01-01T07:50 UTC I found no mathematical gap in the statement or the full argument of [C1022 v8](../../claims/Yin_C_G1022_v8.md#statement) under its two arithmetic hypotheses on $U$.
The SHA-256 of the entire working file I reviewed is `F9BF2105FF4A87CD198AA4181EF7A0319F6E10AB8A3EA84DF21418950D33958A`.
The bounds apply to every indicated irreducible factor, and the cubic field divisibility extends to every element of the ring of values.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in developing the argument.
I received the fixed candidate, the requested checks and the scope of the underlying question.
I formed my initial findings from the candidate and the cited mathematical bodies with assessment histories and selectors withheld.
I then checked the relevant input decisions, the comparison in C426 placed after its decision history, the local source evidence and the indicated portions of earlier reviews.
I used no development dialogue or author defense.

### Multiplicities, units and the lift

Clearing denominators in a monic rational factorization over the integers gives primitive factors whose positive leading coefficients multiply to one by Gauss's lemma.
Differentiation removes one copy at each distinct root of $B$, giving $G$, the squarefree $S$ and the monic $U$ of degree $\ell-1$.
At $r$ the only surviving summand of $U(r)$ is $m_r S'(r)/b$.
The signed product of all remaining integral differences in the resultant is the inverse of any one $r-c$, with both lists counted with multiplicity.
Thus $U(r)$ and $B(c)$ are units and $S'(r)/U(r)=b/m_r$ is a rational algebraic integer.
Over the distinct roots the product of the $U(r)$ is an integer unit, so taking absolute products gives $\Delta(S)=\prod_r b/m_r$.
The sum of the $m_r$ is $b$, giving the lower bound $\ell^\ell$ by the arithmetic and geometric mean inequality.

The monic resultant gives $Q$ integral with the stated degree and unit constant term, including $U=Q=1$ when $\ell=1$.
Since $G(c)\ne0$, the order of $B'$ at $c$ is $h$, so $B-B(c)$ has order $h+1$ there in characteristic zero.
The other critical points have value zero.
Each embedding of the value field has exactly $k$ extensions to the point field, giving $hk$ copies of each conjugate value from $F^h$.
Adding these contributions over every factor with the same $P$ gives $t$ even when distinct point factors share values.
This proves the count here directly and explains the comparison with C426 (14), whose original trace hypotheses are unnecessary here.
Every value factor is a monic integral unit polynomial, so additivity and nonnegativity give $t\,m(P)\le\tau$.

For $A=B^2+1$ we have $\deg A-b=b$, $A(r)=1$ and $W=b(B^2-1)U$.
Its content is $b$ since $W/b$ is monic integral, and evaluation at the roots of $B$ gives absolute resultant one for $W/b$ against $B$.
The primitive elimination in C1022 v3 and the converse in v5 therefore give leading coefficient one.
Each of $B-1$ and $B+1$ supplies $b$ roots with multiplicity, lifting respectively to double roots at $1$ and $-1$.
Each zero of $U$ supplies its additional pair $B(c),B(c)^{-1}$ even at a shared zero.
The real logarithms of $|B(c)|$ sum to zero by the constant term of $Q$, so their absolute values sum to $2\tau$.

### Products between fibers

For C904 v296 (4) the input polynomial is $F$, the distinguished root is $c$, the block count is $d$ and the block size is $k$.
An automorphism preserves the block of $c$ exactly when it fixes $B(c)$, and transitivity on roots gives the entire block as the orbit under that stabilizer.
The fixed field is $K$ and $H_1$ is the monic minimal polynomial of $c$ over $K$.
Its integral coefficients and the independence of the first $k$ powers of $c$ give the product basis of $\mathcal O_K[c]$ of rank $kd$.
Removing the Vandermonde matrix of each block from the embedding matrix leaves $k$ copies of the integral basis matrix of $K$ up to permutations.
The squared absolute determinant is $D_K^k |N_{K/\mathbb Q}(\operatorname{disc} H_1)|$, and passage to the sublattice $\mathbb Z[c]$ multiplies it by $I^2$.
The removed factors in $\Delta(F)$ are exactly the ordered products within the blocks, giving (5) with the stated index direction.
The signed product between blocks is Galois invariant and integral.

Monic division by $H_i^{h+1}$ gives an integral quotient since every point of the block has the required order.
For each ordered pair of distinct blocks the evaluations at the $k$ points of the second block contribute $(\beta_j-\beta_i)^k$ on the right.
Thus the quotient of $\Delta(P)^k$ by $(D_K^k I^2)^{h+1}$ is rational and integral.
Comparing prime exponents gives $D_K^{h+1}\mid\Delta(P)$.
For $d=1$ the product is empty, $K=\mathbb Q$, $I=1$ and the value is a sign.
For $k=1$ the block discriminants equal one and $D_K I^2=\Delta(F)$.

In the expansion at $x$, subtracting $(y-x)V'(y)$ from $2(V(y)-V(x))$ cancels the quadratic term, and $V'(x)=0$ removes the linear term.
If $V'$ is twice an integral polynomial and $j$ is odd, then $2$ divides $ja_j$ and coprimality gives $2\mid a_j$.
For even $j$ the multiplier $2-j$ is even.
Cancellation of two in (6) therefore gives divisibility by $(y-x)^3$ even above two when $V=B$ and $b$ is even.
For even $b$ and $k=1$, multiplication over ordered pairs gives $\Delta(F)^3\mid\Delta(P)$ because all the values are distinct.

### Local coordinates and descent

For arbitrary $\gamma\in\mathcal R$, integrality follows from the monic point polynomials and the integral expression in the values.
The powers of each prime ideal over $p$ with exponents $je_w$ are cofinal among all its powers.
Localization preserves the corresponding quotients, so the Chinese remainder theorem and completion on a finite free integral basis give (7).
Inverting $p$ then gives the decomposition into fields and $\sum_w e_w f_w=n$ counts all embeddings.

The residue generator is separable, so its linear factor lifts over the complete valuation ring.
Two roots with that residue must agree since their divided difference reduces to the nonzero derivative.
The lifted generator has degree at least $f$ by reduction and at most $f$ by its polynomial, giving the unramified field $M_0$.
Successive reduction gives the integral basis over $\mathbb Z_p$, with trace determinant a unit by residue separability.
Over $M_0$ the term valuations in the first $e$ powers of $\pi$ are distinct modulo one, so their minimum determines integrality coefficient by coefficient.
This proves $\mathcal O_M=R[\pi]$, and the conjugate valuations $1/e$ give the Eisenstein coefficients of $a$.

The coefficient of degree $e-1$ in interpolation gives the asserted traces of $\pi^i/a'(\pi)$ for $i<e$.
Monic reduction handles the higher powers, so reversing the scaled basis gives a triangular pairing with unit diagonal.
Testing absolute traces also on all multiples by $R$ identifies the relative and absolute duals since $R$ is self-dual.
Thus the different is generated by $a'(\pi)$.
In $\operatorname{ord}_M=e v$ the leading derivative term has order $e-1+e v_p(e)$ and the other nonzero terms have order at least $e$, all distinct modulo $e$.
There is no cancellation at the minimum.
The dual quotient has $\delta_w$ successive factors of size $p^{f_w}$, yielding $v_p(D_L)=\sum_w f_w\delta_w$ by the trace determinant.
For $e=1$ the different has order zero and the reduced representative is constant.

For $e>1$ the same simple residue root lifts in $N_0$ and uniquely in $N$, giving $M_0\subseteq N_0$.
All the point images are integral, so the power basis in $N$ represents them and $\pi$ over $R'$.
The chain rule gives $A'(\rho)=0$ for the entire expression in the critical values.
The polynomial $q(J)-A$ vanishes at $\rho$, so monic division and differentiation give $q'(\pi)J'(\rho)=g'(\rho)E$ for some $E\in\mathcal O_N$.

The term of least order in $J(\rho)$ has order $s$ because $\operatorname{ord}_N(\pi)=s$.
The coefficient orders are multiples of $se$ and the exponents are below $se$, so $s<se$ forces a unit coefficient in degree $s$ and coefficients in $pR'$ below it.
In $a(J)=gW$ reduction gives $\bar J^e=T^{se}\bar W$ with exact order $se$ on the left.
Consequently $W(0)$ and $W(\rho)$ are units.
Differentiation gives $a'(\pi)J'(\rho)=g'(\rho)W(\rho)\ne0$ by separability.
Dividing the two derivative identities gives $q'(\pi)/a'(\pi)=E/W(\rho)\in M\cap\mathcal O_N=\mathcal O_M$.
This proves (9) with arbitrary further ramification and residue degree.
For representatives over $R$, monic division by $a$ gives the derivative congruence, and representing that integral quotient by $D$ gives $(q-aD)'(\pi)=0$.
The coefficient ring $R$ matters here and contains the coefficients of all compositions used below.

### Odd primes and the dyadic index

For a fixed embedding of $M_0$, the $e$ extensions give distinct images of $\gamma$ since they restrict to distinct embeddings of $L=\mathbb Q(\gamma)$ by density.
They use a common coefficient embedding in (10), so (6) applies to each pair of uniformizer images.
At odd $p$ division by two preserves integrality and gives the factor three in the valuation bound.
For each first image the sum of the uniformizer difference valuations is $\delta_w/e$ by the derivative product.
The ordered sum for this embedding is $\delta_w$, with $f_w$ embeddings at the place.
Integrality of all other differences permits their omission in the lower bound, proving (11).

At two, composition with any polynomial over $\mathbb Z_2$ preserves derivative zero in (10).
Reduction modulo $a$ therefore puts the derivative of each projected order representative in the different.
The term orders $e(v_2(i)+v(a_i))+i-1$ for $1\le i<e$ have distinct residues modulo $e$.
Thus every nonzero term has order at least $\delta$, giving (12) with integral coefficient valuations and no constraint on the constant.
For $\delta=eu+r$ the first $r$ ceilings equal $u+1$ and the others equal $u$, with sum $\delta-u$.
The upper bound in (8) gives $u\le v_2(e)$.
After subtracting $v_2((e-1)!)$ the sum of the truncated exponents is at least $\delta-v_2(e!)\ge\delta-(e-1)$ by the geometric bound on the floor sum.
This also gives zero for the empty sum when $e=1$.

Each constrained coefficient contributes index $2^{f_w b_i}$ in its copy of $R$.
The completed order lies in the product of the resulting additive subgroups because every projection satisfies its own constraints.
The index of that product multiplies over places, and containment gives a lower bound for the index of the completed order without assuming independent projections.
The integral basis change has determinant of modulus $J_\gamma$, so its index over $\mathbb Z_2$ is $2^{v_2(J_\gamma)}$.
Summing gives $v_2(J_\gamma)\ge v_2(D_L)-n+\sum_w f_w\ge v_2(D_L)-(n-1)$.
The trace determinant changes by the square of the index, hence $\Delta(V_\gamma)=D_L J_\gamma^2$.
The dyadic loss in the cubic bound is at most $2(n-1)$ in valuation, giving (15) together with (11), also for $n=1$.

### Torsion and small positive measure

Every order greater than two yields a power of odd prime order or of order four.
For these two cases the displayed polynomial of $\xi-1$ reduces to a pure power and its constant coefficient has valuation one.
The intermediate terms at the root have valuation greater than one, forcing $v(\xi-1)=1/m$.
This forces ramification index at least $m$ in a field of degree at most $m$, so $e=m>1$ and $f=1$.
The reduced representative $1+T$ has derivative one, impossible by (9) and $\delta\ge e-1$.
Both signs belong to the ring.
The monic unit equations put the inverses of all critical values under consideration in the same ring, allowing negative powers.
Conjugates over $\mathbb Q(\beta^n)$ are values with equal $n$-th power, so their ratios are signs and only the positive sign works for odd $n$.
Separability gives the two asserted degree bounds.

At $\tau=0$ the root formula and the absolute product one force every root of $Q$ onto the circle.
The elementary symmetric functions of their positive powers are integers bounded by the corresponding binomial coefficients.
Only finitely many monic polynomials occur, so every nonzero root has two equal positive powers.
The torsion conclusion gives (3) with multiplicities, and the converse follows immediately from the root formula, including the empty product.

C933 v233 (1) applies to $P$ with total measure $\mu=m(P)$, absolute discriminant and no power degree restriction.
For $0<\mu\le\tau/t\le\tau_0<1$, both positive factors in $\mu^{-1/3}\log(1/\mu)$ decrease with $\mu$, giving (16).
Dividing the logarithm of the first divisibility bound by $kd$ gives exactly the index term in (4).
The cubic field bound costs $(1-1/d)\log 4$ after division by $d$.
Thus with $E=C(t/\tau)^{1/3}\log(t/\tau)$ the two quantities in the final maximum are at most $4d\exp(-E)$ and $d\exp(-E)$ respectively.
Since $t\ge1$, the decay is uniform as $\tau$ decreases to zero, and $1\le\Delta(P)$ forces $\log d\ge E$.
Positive $\tau$ ensures at least one positive factor.
The proposed further lower bound would therefore suffice to exclude such a sequence in this family.

### The quartic and the collision

Expansion gives $D'=4(X+1)(X^2-X-1)$, and the multiplicities $2,1,1$ give $\Delta(S_D)=32$.
At $\xi^2=\xi+1$ one has $D(\xi)=-\xi^5=-5\xi-3$.
The two values have sum $-11$ and product $-1$, giving $Q_D=T^2+11T-1$ and discriminant $125$.
The discriminant five of $U_D$ is squarefree, so the common quadratic field has discriminant five and $h=k=t=1$ with $I=1$.
This attains the cubic exponent at five.
Since $\beta^{-1}=\beta+11$, the trace $2\beta+11$ has square $125$ and its two signs give discriminant $500$.
The two endpoint factors have multiplicity four each before lifting and eight each after lifting.
The remaining lift is $z^2((z+z^{-1})^2-125)=z^4-123z^2+1$.
The moduli $\varphi^5,\varphi^{-5}$ give $5\log\varphi$ for $Q_D$ and $10\log\varphi$ for the lift.

As $D(0)=-1$ and $U_D(0)=-1$, substitution gives $G=X^2+1$, $U=X(X^4-X^2-1)$ and the extra simple critical value factor $T+1$ alongside $Q_D^2$.
The norm $-1$ excludes a square root of $\xi$ in its quadratic field, so the point factor $F$ is irreducible of degree four.
Here $h=1$ and $k=t=2$.
The two quadratic blocks have resultant $(\xi-\xi')^2=5$, giving ordered product $25$, and their discriminants have absolute product $16$.
Thus $\Delta(F)=400$ and the actual divisibility is $25^2\mid125^2$.
The proposed replacement by the full point discriminant fails since $400^2$ does not divide $125$.

### Input evidence and limits

I checked the selected decisions of the cited fixed Claims at their uses.
The mathematical bodies through the last sentence before the assessment history with one final newline match the hashes in R3178, R3188, R3200, R2361 and R2817 for C1022 v3, v5, v7, C901 v618 and C933 v233 respectively.
The corresponding prefix of C904 v296 differs from the hash in R2236.
Its decision records later edits, and I verified the present block argument directly as detailed above.
I used R2236 for comparison only.
For C933 v233 I checked the statement, its uniformity and the induction against R2817, relying on that finding for the earlier remainder and power estimates at its recorded scope.
The single and multiple power tests in C1022 v6 and v7 provide context.

I found the source evidence adequate for these uses.
JT26 gives the resultant convention and Hun74 gives the primitive product lemma over $\mathbb Z$.
Den09 supplies the natural logarithm and Haar probability normalization.
The root sum follows from the centered Jensen formula in Hay59 after stripping any zero at the origin, with integrable boundary zeros and the term $\log|a|$ retained even for constants.
Smy08 supplies the discriminant convention and the attribution for the measure-one characterization proved here.
The Stacks Project passages cover finite separable degree sums and lifting over complete valuation rings, and Conrad's norm formula uses the full ring of integers.
The monogenic different formula is proved locally and its attribution is recorded with C901 v618.
I used the cited local source inspections and did not re-audit the original source proofs.

This review covers the intermediate mathematics through the final scope section.
The comparison of the denominator discriminant with the value field and order remains open, as does any representation of arbitrary small positive measures by this family.
I give no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G1022_v8.md#origin) | I checked the mathematical comparisons that motivate the exceptional family. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1022_v8.md#statement) | I checked all hypotheses, quantifiers, normalizations and conclusions in (1) through (4). |
| [Finding](#finding) | [Units and multiplicities](../../claims/Yin_C_G1022_v8.md#units) | I checked the unit products, orders of vanishing, total value count and full lift. |
| [Finding](#finding) | [Products between fibers](../../claims/Yin_C_G1022_v8.md#fibers) | I checked (5), the divisibilities, both extreme partitions and the cancellation in (6). |
| [Finding](#finding) | [Local basis](../../claims/Yin_C_G1022_v8.md#local) | I checked completion, trace duality, derivative orders and the discriminant sum in (7) and (8). |
| [Finding](#finding) | [Derivative descent](../../claims/Yin_C_G1022_v8.md#descent) | I checked the unit quotient, cancellation, restriction to the smaller field and the representative in (9) and (10). |
| [Finding](#finding) | [Odd primes](../../claims/Yin_C_G1022_v8.md#odd) | I checked the common coefficient embedding and the ordered valuation sum in (11). |
| [Finding](#finding) | [Index at two](../../claims/Yin_C_G1022_v8.md#dyadic) | I checked the individual coefficient constraints, factorial loss and product of local indices in (12) through (15). |
| [Finding](#finding) | [Torsion](../../claims/Yin_C_G1022_v8.md#torsion) | I checked both prime cases, signed ratios, power degrees and the equivalence in (3). |
| [Finding](#finding) | [Small positive measure](../../claims/Yin_C_G1022_v8.md#small) | I checked the range and uniformity of (16) and both logarithmic bounds in (4). |
| [Finding](#finding) | [Quartic and collision](../../claims/Yin_C_G1022_v8.md#example) | I checked the complete trace and lift, exact measures, irreducibility and both discriminant products. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1022_v8.md#scope) | I checked sufficiency of the proposed comparison and the limits of the family. |
| [Finding](#finding) | [C1022 v3 elimination](../../claims/Yin_C_G1022_v3.md#statement) | I checked the degrees and primitive positive leading coefficient in (1). |
| [Finding](#finding) | [C1022 v3 determinant](../../claims/Yin_C_G1022_v3.md#elimination) | I checked monic reduction and multiplicities in the finite critical divisor. |
| [Finding](#finding) | [C1022 v3 lift](../../claims/Yin_C_G1022_v3.md#exception) | I checked both endpoint factors and the remaining reciprocal pairs. |
| [Finding](#finding) | [C1022 v5 (3)](../../claims/Yin_C_G1022_v5.md#statement) | I checked the exceptional hypotheses and the converse for the chosen numerator. |
| [Finding](#finding) | [C1022 v5 converse](../../claims/Yin_C_G1022_v5.md#exception) | I checked content, resultant and doubling of the total measure. |
| [Finding](#finding) | [C1022 v6 comparison](../../claims/Yin_C_G1022_v6.md#statement) | I checked the scope of the single power test as background. |
| [Finding](#finding) | [C1022 v7 comparison](../../claims/Yin_C_G1022_v7.md#statement) | I checked the scope of the several power comparison as background. |
| [Finding](#finding) | [C1022 v7 (8)](../../claims/Yin_C_G1022_v7.md#centers) | I checked the substitution at zero and the extra critical value factor. |
| [Finding](#finding) | [C1022 v7 quartic](../../claims/Yin_C_G1022_v7.md#quartic) | I checked the value equation, resultant and exact measure. |
| [Finding](#finding) | [C426 v1 (14)](../../claims/Yin_C_G0426_v1.md#critical-factor-and-value-account) | I compared the embedding count and the possibility of coincident critical values. |
| [Finding](#finding) | [C904 v296 (4)](../../claims/Yin_C_G0904_v296.md#cross) | I checked the current partition lemma and the determinant calculation for both indices. |
| [Finding](#finding) | [C904 v296 decision](../../claims/Yin_C_G0904_v296.md#decision-integral-signs) | I checked the selected scope and its disclosure of changes after review. |
| [Finding](#finding) | [C901 v618 local basis](../../claims/Yin_C_G0901_v618.md#basis) | I checked the trace dual, power basis and derivative congruence over the unramified ring. |
| [Finding](#finding) | [C901 v618 prime powers](../../claims/Yin_C_G0901_v618.md#derivative) | I checked the shifted polynomials at odd prime order and order four. |
| [Finding](#finding) | [C901 v618 decision](../../claims/Yin_C_G0901_v618.md#decision-reduced-powers-and-differents) | I checked the recorded resolution of the attribution for the different. |
| [Finding](#finding) | [C933 v233 (1)](../../claims/Yin_C_G0933_v233.md#statement) | I checked the bound for all monic irreducible units of small positive total measure. |
| [Finding](#finding) | [C933 v233 uniformity](../../claims/Yin_C_G0933_v233.md#weights) | I checked the fixed threshold and independence of the degree in (8). |
| [Finding](#finding) | [C933 v233 induction](../../claims/Yin_C_G0933_v233.md#induction) | I checked the choice of constants and coverage of all power degrees. |
| [Finding](#finding) | [C933 v233 decision](../../claims/Yin_C_G0933_v233.md#decision-descent) | I checked selection of (1) with R2817 as its evidence. |
| [Finding](#finding) | [JT26 section 2](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the leading coefficient convention and evaluation with multiplicities. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability integral. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading term and all roots. |
| [Finding](#finding) | [Hay59 (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the center condition, signs and integrability of zeros on the boundary. |
| [Finding](#finding) | [Smy08 section 9](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the squared root differences for monic polynomials. |
| [Finding](#finding) | [Hun74 III.6.11](../literature/Hun74/readme.md#primitive-products) | I checked the primitive product argument over the integers. |
| [Finding](#finding) | [The26b Tag 09E8](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the degree sum over all primes for a finite separable number field. |
| [Finding](#finding) | [ND26 local sources](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked Tags 09E8, 09E9, 04GM and 04GG for degree and lifting in complete fields. |
| [Finding](#finding) | [ND26 trace convention](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the identification of the inverse trace dual used in C901 v618. |
| [Finding](#finding) | [Con26g Theorem 4.8 and (4.12)](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the ideal norm, residue weights and prime valuation conventions. |
| [Finding](#finding) | [Sut19 Proposition 12.23](../literature/Sut19/readme.md#power-basis) | I checked attribution of the formula for a monogenic integral closure. |
| [Finding](#finding) | [Smy08 page 322](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the Kronecker attribution with products and multiplicities. |
| [Finding](#finding) | [R3178](Yin_R_G3178_v1.md#finding) | I compared the primitive elimination and exceptional lift against the inspected v3 body. |
| [Finding](#finding) | [R3188](Yin_R_G3188_v1.md#finding) | I compared the converse and the shared roots in v5. |
| [Finding](#finding) | [R3200](Yin_R_G3200_v1.md#finding) | I compared the substitution and quartic computations in v7. |
| [Finding](#finding) | [R2236](Yin_R_G2236_v1.md#finding) | I compared the block determinant reasoning at its recorded scope. |
| [Finding](#finding) | [R2361](Yin_R_G2361_v1.md#finding) | I checked the basis argument, the prime power valuation and the attribution question. |
| [Finding](#finding) | [R2817](Yin_R_G2817_v1.md#finding) | I checked coverage of the uniform discriminant estimate and its supporting power and remainder inputs. |
