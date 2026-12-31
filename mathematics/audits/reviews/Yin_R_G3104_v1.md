---
author: Yin
---

# Independent review of the scalar cut obstruction and finite precision constructions

## Finding

At 2026-12-31T10:29 UTC I completed an isolated independent review for Sheng Yin of the entire working [C1015 v7](../../claims/Yin_C_G1015_v7.md#statement) with SHA-256 `3B9A4C2FB27DED78950BEF1B355A02DE8117B166634D12700D7C7B47DD07F078`.
I found no mathematical gap in (1) through (11) or unresolved source dependency at the stated scope.
I reviewed the argument as a Codex agent in a fresh context and took no part in developing it.
The delegation supplied the fixed candidate, the questions to check, Task context and earlier adoption information.
I formed my initial findings from the candidate and the relevant mathematical sections of C1015 v1 and v3 with assessment histories excluded.
I then checked the cited source evidence, the fixed input decisions and the relevant passages of R3090 and R3094.
I used no development dialogue or author defense.

### Cut orientations and scalar evaluation

In the original graph each separating term of C1015 v1 at one acquires the factor $-q^{-r}$, independently of the vertex weights.
Writing $j(S)=c(S)-r\epsilon(S)$, toggling $R$ reverses the sign and replaces $j(S)$ by $M-j(S)$.
Both exponents are nonnegative by the minimum cut assumption and even by regularity and even $r$.
Complementation pairs the two equal terminal assignments and the two separating orientations.
Among sets omitting both terminals only the empty set has cut zero, and toggling $R$ takes the sets of cut size $M$ in this class bijectively to the $s$ minimum separating sets containing $v$.
The sets $\{u\}$ and $V\setminus\{v\}$ give distinct witnesses for $s\ge2$.
Thus $U$ has end coefficients $1,s$, and $2(U-U^*)$ has degree $D$ with end coefficients $2(1-s),2(s-1)$ in ascending order.

The hypotheses of the strict bounds in v3 hold even at $b=2$.
In each pair formed by toggling $u$ from a nonseparating set the separating exponent can only decrease or stay equal.
It decreases by two for a singleton neighbor of $u$ different from $v$, which exists by simplicity and the degree bound.
Each pair contributes more than $-1$ since the positive summand is nonzero and the negative magnitude is at most one.
This gives $-2^{n-1}<f(q)<0$ and makes $N=b^M P(q^2)=-a^M f(t)$ a nonzero integer with the sign in (1).

### Primitive factors, evaluations and degrees

The primitive product rule over $\mathbb Z$ makes the positive rational multiplier of the primitive factors the integer content $c_0$.
Each $J_i$ is integral because $b^{2d_i}$ clears the denominator of $P_i(a^2/b^2)$.
Their product times $c_0$ is $N$ since $2\sum_i d_i=M$.
Hence every $J_i$ is nonzero.
All the polynomials have nonzero constant term.
For each one, the centered boundary mean adds the contributions of its interior roots to the logarithm of its absolute constant term.
This cancels precisely the interior root logarithms, retaining the leading coefficient, all multiplicities and the exterior root logarithms.
Counting signed subset contributions before cancellation bounds the sum of the absolute coefficients of $P$ by $2^n$.
This sum bounds the exponential of the normalized log integral even with boundary zeros.

For each root $\alpha$ of $P_i$ the cleared factor has magnitude at most $(a^2+b^2)\max(1,|\alpha|)$.
This gives the claimed bound on $|J_i|$ with the full multiplicative measure.
For indices in $D_\eta$ the defining upper bound suffices.
For the remaining indices the product of the measure factors times $[c_0]_b$ is at most $\mathcal M(P)$ since each omitted measure is at least one.
The resulting exponent of $b$ is $2(1-\eta)D_\eta+2(D-D_\eta)=M-2\eta D_\eta$.
This proves (2) and the necessity of (3), with exact divisibility still required separately at every prime of a composite base.

As $n\ge2r$ and $r\ge4$, $n/D\le4/3$.
Division of (3) by $D\log b$ gives the asserted vanishing proportion for fixed $\eta$ as $b/r$ tends to infinity.
Reduction of $J_i$ modulo each $p\mid b$ leaves the leading coefficient times the unit $a^{2d_i}$.
A factor with leading coefficient coprime to $b$ therefore contributes its entire degree to $D_\eta$.
Every irreducible divisor of the monic $U^*$ has a monic primitive representative by the content rule.
Its common multiplicity in $U,U^*$ survives in their difference, proving (4).
The factors omitted from $D_\eta$ have leading coefficients at least two and total degree eventually at least $D/2$.
Their number with multiplicity is bounded by $\log_2(2(s-1))$ by the leading coefficient product.
A fixed boundary determines a set up to complement by connectivity, so the orientation gives $s\le\binom mr$.
Averaging over these factors proves (5), including the evaluation bound by the choice of indices.
Since $\log_2(2(s-1))\le1+2r\log_2 n$ and $D=r(n-2)/4$, the degree lower bound in (5) is at least $c n/\log n$ for an absolute $c>0$.

### Common factors and graph operations

Fixing the exterior memberships and both ports fixes the terminal contribution.
Every remaining sum over the interior uses one of the two conditional entries because complementation preserves cuts.
Thus $h$ divides $x^r f(x)$, and $h(0)=1$ removes the power of $x$ from this divisibility.
Monic division gives an integer quotient of degree $M-e$.
Clearing its value at $q$ proves that $b^e h(q)$ divides $N$.
This divisor is at least $b^e$ and congruent to $a^e$ modulo $b$, so its product with $b^{\nu_b(N)}$ divides $N$.
The strict magnitude bound above proves (6), including exclusion at equality in the threshold for $e$.

In series, summation over the shared vertex gives matrix multiplication and a change of endpoint membership must occur in at least one component.
Choosing a component of smallest minimum and extending one of its minimum cuts by constant memberships on all others attains the lower bound.
In parallel, independent interiors give entrywise multiplication and the minimum sizes add.
The sum and difference eigenvalues multiply in series.
Taking half their sum and difference over $\mathbb Q[x]$ and then using monic division justifies the common factor over $\mathbb Z[x]$.

For $W$ the shifts two and one traversed in opposite directions advance the left index by one and visit every vertex, also when the length equals $r$.
This cycle survives deletion of the shift zero edge and leaves no bridge within a block.
The chain restores every missing incidence and has exactly its $p+1$ connecting and port edges as bridges.
Each bridge gives one separating minimum assignment with fixed orientation.
Connectivity gives $X(0)=1$ and $Y(0)=0$.
The unique full cut with the first port omitted selects the other port by bipartiteness, so $Y$ is monic of degree $m_0>\deg X$.
The degree sum gives $2(m_0-1)/r$ internal vertices.

### The two constructions of the factor

I checked the displayed row and column sums, the paths avoiding the direct edge and the eight left membership triples for each matrix.
The direct edge and the indicated second path give the lower bound two, attained by isolating a port.
For a column of degree $d'$ receiving $u_h$ selected incidences the two choices give exponents $u_h,d'-u_h$ with the minus sign confined to the selected first right port for $B$.
I also enumerated all $2^7$ assignments per matrix with $L_0$ omitted, counting each edge with its multiplicity.
In ascending powers of $z^2$ the coefficients were $(1,3,17,43,43,17,3,1)$ for the sum of $A$ and $(1,-1,15,-15,15,-15,1,-1)$ for the difference of $B$.
These equal the coefficients of $(1+z^2)^3$ and $(1-z^2)(1+z^4)$ respectively multiplied by $1+14z^4+z^8$.

For $r=4d$ the replacement multiplies each original degree by $d$ and gives $d$ edge-disjoint paths above each of the two original paths.
The port degree and minimum are both $2d=k$.
The substitution in the rational function field is legitimate since $X(0)=1$, and the prefactor $X^{14d}$ clears every term.
The sum eigenvalue of the series product inherits the factor from $A$ and the difference eigenvalue inherits it from $B$, so both contain $X^{8d}+14X^{4d}Y^{4d}+Y^{8d}$.
The two sections give equally colored outer ports, and the appended fixed bundle of $k$ networks restores opposite colors and preserves the factor and minimum.

For $r=2k$ with $k$ odd, the bundles of widths $2,r-2,2$ give both junctions degree $r$.
The sum eigenvalue of the first bundle contains $X^2+Y^2$, which also divides the middle difference since $4\mid r-2$.
The odd series has opposite ports and minimum two.
Adding $k-2$ fixed parallel networks raises both the minimum and port degrees to $k$, including at $k=3$.
In both constructions the highest power of $Y$ alone gives the leading term of $h$, of degree $8dm_0$ or $2m_0$ respectively.
The values at zero are one and $X(q)\ge1$, $Y(q)>0$ give $h(q)\ge1$.
Fresh interiors and the absence of a direct port edge after replacement ensure simplicity through all subsequent identifications.

### Residues, parity and size

All networks used for the ratios are connected with minimum separating size $k$.
Removing $t^k$ term by term before reduction gives $E$ in $\mathbb Z[1/a]$ even when $H\le k$.
Only the constant assignment survives in $C$ modulo $b$, and $E$ counts oriented minima there.
Coprimality of $a,b$ identifies the quotient with $\mathbb Z/b^H\mathbb Z$.
Series multiplication gives normalized entries proportional to $1+t^{2k}z_1z_2$ and $z_1+z_2$.
The denominator is a unit for every pair of residues.
The symmetric threefold numerator and denominator in (9) give associativity, and negation gives the inverse for this operation.
The two completed branches have independent interiors and $2k=r$, so the separating powers cancel before reduction.
Complementation doubles the difference of the two products, giving (10) with the minus sign from (1).
Only $a^M C_1 C_2$ needs cancellation, preserving the factor two for even $b$.

For the repeated sum the even and odd binomial terms arise from the two entries of a matrix power with the off-diagonal power removed polynomially.
For $\ell=b^j$ and odd $i\ge3$, the identity for $i\binom{\ell}{i}$ bounds the valuation of the coefficient after removal from below by
\[
 j v_p(b)+k(i-1)v_p(b)-v_p(i)\ \ge\ (j+1)v_p(b)
\]
for each $p\mid b$, since $k\ge2$ and $v_p(i)\le i-1$.
The denominator equals one modulo $b$, which preserves the linear term $b^jz$ modulo $b^{j+1}$.
This proves (11) starting at $j=0$ and gives zero modulo $b^H$ at $j=H$.
Adding a multiple of the $b^j$ step has denominator one modulo $b^{j+1}$ by (9).
A unit $z$ thus gives all $b$ lifts uniquely at each stage, including the first digit for $H=1$.

Each correcting bundle has $(b+1)^k$ oriented minima, so its ratio is one modulo $b$.
Among infinitely many distinct sizes a single unit residue recurs infinitely often at fixed precision.
This permits the whole list, the second branch and avoidance of the optional size to be fixed before varying $W$.
To enforce $R_1R_2=1$ the corrections must sum under (9) to $(-z_0)\oplus R_2^{-1}$ for the current ratio $z_0$.
Only $R_2$ needs an ordinary multiplicative inverse, and the first $\ell$ list members give the required sum for some $0\le\ell<b^H$.
For odd $b$, adding the period $b^H$ changes the parity when needed and uses fewer than $2b^H$ list members.
For even $b$, the optional bundle has $2^k$ minima and hence zero ratio modulo two.
Since the list ratio is odd and (9) reduces to addition modulo two, inserting this bundle for odd $\ell$ leaves the recomputed $\ell'$ odd.
Thus $1+\ell$ in the even count case and $2+\ell'$ in the insertion case are odd.
The second branch consists of one network.
Interchanging color classes as needed matches successive ports, so both branches end opposite $u$ and their terminal colors agree.
All junctions and both terminals have degree $2k$, and the two branch minima sum to $r$.
This realizes the sufficient product condition at every prescribed $H$.

Only the interiors of the $28d$ or $2(k+1)$ growing copies contribute unboundedly to $n$ at fixed $r,b,H$.
The bounded remainder is uniform over the chosen prefixes.
The factor network has no internal terminal even for a first branch consisting only of that network.
Dividing the two factor degrees by the corresponding vertex counts gives $r/7$ and $k/(k+1)$, both strictly above $1/2\ge\log_b2$ for $b\ge4$.
Consequently (6) excludes $b^M\mid N$ for all sufficiently large choices, while $M>H$ and $n-2\ge b^r$ hold eventually.
The corrections have distinct vertex counts despite using a common residue.
Identical copies of $W$ supply the factor, and the argument gives neither a lower bound on the number of corrections nor an exact value of $\nu_b(N)$.

### Sources and limits

I accept the listed external inputs at their recorded scope using the local source inspections.
Hun74, Lemma III.6.11 on pages 162–163, applies over the unique factorization domain $\mathbb Z$.
Den09 v1, Section 1 on pages 1–2, supplies the normalized Haar integral with natural logarithm.
The root formula is a deduction in Den09 U001 from Hay59, Part I, Section 1.2 on pages 3–4, formula (1.2).
The latter audit addresses the electronic display issue and the integrable boundary singularities.
The polynomials here are entire with nonzero center value, so the centered formula applies at radius one with multiplicities and zero boundary correction.
I found the source identifications and hypothesis matches sufficient and did not independently reread the originals or audit their complete proofs.

The earlier finite precision and length results motivate the construction.
The proof of (9) through (11) stands on its own for these networks.
For the size comparison in v1, take the smaller of the minimum nonterminal weight and the weight of the terminal pair.
At that weight any set meeting a nonterminal must be a singleton, and a terminal singleton contributes $-1$.
The terminal pair would have cut size at least $2r-2>r$, giving a uniquely lowest valuation at every prime dividing $b$ and contradicting integrality.
The remaining nonterminal singleton count must be a positive multiple of $b^r$.
Evaluation at one sums the coefficient conditions of v1 and leaves their simultaneous satisfaction unresolved.
This finding covers the intermediate Claim alone and gives no Task verdict, no universal exclusion of scalar integrality and no construction of integral polynomials with shrinking positive measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1015 v7 statement](../../claims/Yin_C_G1015_v7.md#statement) | I checked the graph and weight hypotheses, the two ranges of bases, the factor estimates and the order of quantifiers in (1) through (8). |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1015_v7.md#origin) | I distinguished the scalar question and earlier motivation from the mathematical inputs. |
| [Finding](#finding) | [Cut orientations](../../claims/Yin_C_G1015_v7.md#cuts) | I checked parity, complement counts, reversal of exponents, the leading coefficients and the strict bounds. |
| [Finding](#finding) | [Product](../../claims/Yin_C_G1015_v7.md#product) | I checked content, cleared evaluations, the logarithmic integral, the root estimate and both inequalities in (2). |
| [Finding](#finding) | [Degrees](../../claims/Yin_C_G1015_v7.md#degree) | I checked the degree proportion, common multiplicities, leading coefficient budget and oriented cut count. |
| [Finding](#finding) | [Local factor](../../claims/Yin_C_G1015_v7.md#local) | I checked the exterior conditioning, monic quotient, coprime divisor and strict inequality in (6). |
| [Finding](#finding) | [Ports](../../claims/Yin_C_G1015_v7.md#ports) | I checked composition, the surviving cycle, bridge counts, internal degrees and matching of colors. |
| [Finding](#finding) | [Matrices](../../claims/Yin_C_G1015_v7.md#rows) | I checked both multigraphs, each column contribution and both eigenvalue polynomials. |
| [Finding](#finding) | [Degree divisible by four](../../claims/Yin_C_G1015_v7.md#four) | I checked edge substitution, minimum cuts, the common factor and the last series connection. |
| [Finding](#finding) | [Odd half degree](../../claims/Yin_C_G1015_v7.md#twice) | I checked all bundle widths, the difference factor and the parallel extension. |
| [Finding](#finding) | [Branch ratios](../../claims/Yin_C_G1015_v7.md#residue) | I checked the quotient ring, removal of powers before reduction, the group law and both orientations in (10). |
| [Finding](#finding) | [Correction](../../claims/Yin_C_G1015_v7.md#lift) | I checked the binomial valuations, complete lifting, size selection, both parity cases and the list length. |
| [Finding](#finding) | [Size](../../claims/Yin_C_G1015_v7.md#size) | I checked the counts of growing interiors, both limits and the simultaneous conclusions of (7). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1015_v7.md#limits) | I checked exactly which repetitions occur and which arithmetic conditions remain open. |
| [Finding](#finding) | [C1015 v1 statement](../../claims/Yin_C_G1015_v1.md#statement) | I checked the original edge convention, arbitrary positive vertex weights and specialization of the exceptional parameter. |
| [Finding](#finding) | [First nonterminal weight](../../claims/Yin_C_G1015_v1.md#weights) | I checked the necessary size comparison for the selected parameter and degree range. |
| [Finding](#finding) | [All coefficients](../../claims/Yin_C_G1015_v1.md#congruence) | I checked the distinction between the separate coefficient congruences and their sum. |
| [Finding](#finding) | [C1015 v1 decision](../../claims/Yin_C_G1015_v1.md#decision-exceptional-edge) | I confirmed the adopted size and divisibility interfaces at this version. |
| [Finding](#finding) | [C1015 v3 statement](../../claims/Yin_C_G1015_v3.md#statement) | I checked the hypotheses for the strict scalar bounds and the earlier finite precision result cited for context. |
| [Finding](#finding) | [Strict sign](../../claims/Yin_C_G1015_v3.md#cuts) | I checked the terminal pairing and both strict inequalities at the specified rational weight. |
| [Finding](#finding) | [Length classes](../../claims/Yin_C_G1015_v3.md#classes) | I checked the role of the earlier ratio calculation as motivation only. |
| [Finding](#finding) | [C1015 v3 decision](../../claims/Yin_C_G1015_v3.md#decision-finite-precision) | I confirmed the selection of the scalar bounds and the scope of the earlier length result. |
| [Finding](#finding) | [R3090](Yin_R_G3090_v1.md#finding) | I compared the prior coverage of the v1 size test and coefficient conditions after forming my findings. |
| [Finding](#finding) | [R3094](Yin_R_G3094_v1.md#finding) | I compared the prior coverage of the v3 sign and length calculation after forming my findings. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the recorded content lemma over the integers and its use for primitive representatives. |
| [Finding](#finding) | [Den09 U001 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the normalization, natural logarithm and treatment of zeros. |
| [Finding](#finding) | [Den09 U001 deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the root formula with leading coefficient and its attribution to the centered calculation. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered identity, interior zero signs, multiplicities and integrability at circle zeros. |
| [Finding](#finding) | [Common weight test](../../strategies/Yin_S_G0079.md#test) | I checked the scalar specialization as context for the question about all coefficients. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited assignment context only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | I checked the unrestricted objective to delimit the scope of this review. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the full domain and total logarithmic measure convention as context. |
