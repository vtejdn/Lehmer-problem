---
author: Yin
---

# Four-square interpolation, poles and the modified Motzkin family

## Finding

At 2026-12-30T12:53 UTC I found **no mathematical gap** in the [statement](../../claims/Yin_C_G1002_v1.md#statement) or any argument of the working C1002 v1 with SHA-256 `18EAF3720AA76A3AD0F36A9911BAE4F38CFB3F90EDAB58575E40DE99B8CC4F5D`.
The finding covers (1)–(13), the local tests, the examples and the conditional conclusion for shrinking records.
Sheng Yin is the human author of this record.
I reviewed the fixed candidate as a delegated Codex agent in a fresh isolated context with no role in its development or repair.
I received the specified input, questions for scrutiny, Task context and startup facts.
I formed my initial findings from the candidate and the cited mathematical sections with assessment histories withheld and without proposer discussion or defenses.
I then checked the applicable decisions, earlier findings and local source records at their points of use.
This intermediate review gives no Task verdict.

### Finite costs and normalization

In BGH21 each unit increase in the ideal exponent at $\mathfrak p$ contributes $\log\mathrm N\mathfrak p=f\log p$ to the log norm.
The local absolute value extending the rational one has log weight $-(\operatorname{ord}_{\mathfrak p}c/e) \log p$ before weighting by the local degree $ef$.
This gives the sign and factor in (1), and C904 v275 (16) applied to a quotient of integers gives (10).
For an integral scalar the finite positive terms of the absolute height vanish, so the normalized log norm is at most $h(q)$.
Unique ideal factorization and the residue field quotients $\mathfrak p^i/\mathfrak p^{i+1}$ give the stated ideal norms by multiplication.
Each layer is killed by $\mathfrak p$ and becomes one dimensional via a uniformizer after localization, which preserves the layer since every element outside $\mathfrak p$ already acts invertibly.
This avoids assigning an action of the residue field to the entire quotient by a higher power.
Under extension the order and log norm scale by the relative $e$ and $f$ respectively, with $\sum ef$ equal to the relative degree, and each real embedding repeats with that degree for totally real extensions.

Writing $u$ for the least coefficient order, the local exponent in (1) is $(\operatorname{ord}q-2u)_+$.
Multiplication of the list by $c$ and the scalar by $c^2$ leaves it unchanged and allows common rational denominator clearing.
The degree $2s$ coefficient in the four squares and the extreme coefficient at $g$ in (5) for $U=1$ express $\pm q$ as a sum of products of two coefficients.
This gives $\operatorname{ord}q\ge 2u$ and the integral ideal in (11) in those two cases.
Substitution of $X+X^{-1}$ gives integral combinations of coefficients and recovers them successively from the highest remaining exponent, so it preserves the coefficient ideal.

### Planes and the finite cokernel

The factor idempotents of the squarefree quotient separate the given plane into its field components.
The quotient $R^4/L$ has dimension $2\deg B=4s$ over $K$, leaving at least four dimensions in $V_L$.
If $[t^s]F=0$ in $V_L$, then $B$ divides $Q(F)$ by isotropy and $\deg Q(F)\le2s-2$ whenever $Q(F)\ne0$.
Since $\deg B=2s$, the norm vanishes.
Evaluation over the fixed real embedding makes each entry zero.
The leading vector therefore parametrizes $V_L$ bijectively, and comparison in degree $2s$ followed by polarization gives the claimed Gram matrix.

For $Q(A)=qB$ the highest squares cannot cancel at a real embedding, so the maximum degree is $s$ and $Q(a)=q$ for its leading vector.
I checked the row and column products of $\mathcal H$ by expansion.
The normalized product $\mathcal H(A)\mathcal H(a)^{\mathsf T}/q$ has leading matrix $I_4$, Gram matrix $BI_4$ and determinant $B^2$ with the positive leading sign.
At each irreducible factor $b$ isotropy bounds the column rank by two.
Rank $k<2$ would allow an invertible row operation modulo $b$ leaving $4-k$ zero rows.
Any polynomial lift has determinant a unit at $b$, forcing order at least $4-k>2$ in the determinant, a contradiction.
This applies separately to every factor, including after further splitting, and recovers the prescribed plane from the interpolated matrix by equality of dimensions.

The leading identity makes the least matrix coefficient order nonpositive.
Its negative is the local denominator exponent, bounded for the normalized product by $\operatorname{ord}q-2u$ since the leading vector uses coefficients of the list.
Thus $(q)\mathfrak a^{-2}\subseteq\mathfrak d_L$, and each column costs at most $2\lambda(L)$ with scalar one.
For fixed $K$ the integral ideal norms are positive integers, so both minima in (3) are attained when planes exist.
The integer clearing factor is the additive order of one modulo $\mathfrak d_L$, giving $\log b_L\le D\lambda(L)$.
The cleared column retains its finite cost and has scalar height at most $2D\lambda(L)$.
Over $\mathbb Q$ integral rows give $(q)\subseteq\mathfrak d_L$ for the associated plane, so $b_L\mid q$, while clearing a minimizing column gives the upper square bound.

The image of $R_0^4$ in $R^4/L$ identifies with $W$ and monic division gives $W_{2s}=W$.
The degree argument gives injectivity of $\Phi$.
For each column the class of $a t^s e_i$ vanishes modulo $W_s$ exactly when the unique vector with that leading coefficient reducing into $L$, namely $aM_Le_i$, has integral lower coefficients.
Intersecting the four conditions gives $\operatorname{Ann}J=\mathfrak d_L$.
Thus $J$ is a quotient of four copies of $\mathcal O/\mathfrak d_L$.
Conversely the product of the annihilators of its successive cyclic factors kills $J$ and has norm $\#J$, giving the other size inequality.
Multiplication on $W$ by $t^k$ carries $W_s$ into $W_{s+k}$ and maps the four generators of $J$ onto generators of $W_{s+k+1}/W_{s+k}$.
These $s$ quotients start with $J$, proving finiteness and both bounds for $C$, including $C=J$ when $s=1$.
Localization commutes with the four annihilator conditions by common denominator clearing.
The successive surjections and the inclusion $J\subseteq C$ identify the prime support of $C$.
The recovered exponent is the exponent of the annihilator of $J$.
The bounds on the costs follow with factors $2,4,4s$ as stated, without an assertion that $C$ carries multiplication by $t$ or has that same annihilator.

### Arithmetic tests in the field factors

For nonzero isotropic $v$, the maps giving the second and third quaternion columns square to $-I$ and anticommute.
A common eigenvector would give two nonzero eigenvalues whose product equals its negative in characteristic zero.
Thus the isotropic columns span a plane.
At odd residue size $m$ the two sets of size $(m+1)/2$ intersect.
Starting at $u=1$, the correction has positive order and the error becomes its old square divided by the unit $4u^2$, which proves convergence in the completion with a unit coordinate.
For odd dyadic residue degree the multiplicative group has order prime to three, so a primitive pair has unit $N_0$ and each nonzero pair has even norm order.
I expanded the displayed change to obtain $N_0(u,v)+2N_0(a,b)$ and checked invertibility using the sum $3v/2$ of the last three coordinates.
Odd ramification gives opposite parities for two nonzero terms, while a single nonzero term cannot vanish.
These are local tests and give no simultaneous global denominator estimate.
An odd coefficient at an odd exponent of $B$ is a unit above two, and each product at that exponent on the left occurs twice.
Summing the resulting lower bound $\operatorname{ord}_{\mathfrak p}2$ for the cost exponent gives $E\ge\log 2$ and $\lambda(L)\ge(\log 2)/2$ for any plane.

### Laurent rows and pole proportions

The product formula applied to $c^2/q$ gives (12) since each finite logarithm is bounded above by the corresponding nonnegative charge in (1).
For $U=1$ the constant Laurent coefficient of $\theta$ at each embedding is the sum of $|\sigma c|^2/(\sigma q)$ over the coefficients $c$ counted separately in each row.
Each nonzero coefficient contributes at least $e^{-E}$ on averaging by the arithmetic and geometric mean inequality, proving (6).
Removing the lowest monomial of a row preserves boundary modulus and gives a polynomial nonzero at the center.
The centered Jensen formula in Hay59 (1.2) applies with radius one and allows boundary zeros with integrable logarithms.
It gives both the row lower estimate and the root formula with leading coefficient in the Den09 normalization.
For general $U$ the identity makes each $U^\sigma$ nonnegative on the circle, and the zero sets omitted when taking logs are finite.
The arithmetic and geometric mean inequality over the nonzero rows gives $\log r-E\le\mu+D^{-1}\sum_\sigma m(U^\sigma)\le\mu+\Gamma(U)$.

For $F_j=A_j^2/q$ the archimedean maximum against $\theta$ is bounded by $\theta\max(1,U^\sigma)$, and convolution bounds the finite maximum against the primitive denominator by the quantity charged in (1).
This gives $T(F_j,\theta)\le H$ on the given pair even with shared factors.
At a root of $P$ the left side has order one by separability and the assumed nonvanishing of $U$.
Common vanishing at both inverse endpoints would force order at least two in every product.
Counting the union therefore gives some row with $\rho\ge1/(2r)$, improved to $1/r$ for trace rows since their two values agree.
The golden ratio example has $\phi^2+\phi^{-2}=3$, unit coefficients and its only zero at $\phi^2$, confirming the possible loss of one endpoint.
A nonzero matrix entry has at most $2s$ nonzero roots after shifting against $4s$ roots of $P$, so every such entry retains at least half the orbit.
Zero entries may be omitted from its column identity.

For C904 v311 (2), $P$ is primitive, irreducible, has constant coefficient one and has no torsion roots.
The chosen row meets the pole condition after cancellation in the given embedding.
All nonzero finite poles of the conjugates lie in the same rational orbit because $\theta$ is a signed monomial times $P$, so the squarefree primitive polynomial of the relevant orbits is $P$ itself.
Here $\log(1/\rho)\le H+\log 2\le e^{4H}$ for $H\ge0$, whence $e^{12H}\le Y\le2e^{12H}$ and $\log(2+Y)\gg 1+H$.
This yields the absolute estimate (7), also with $H=\mu+2\lambda(L)$ in the column case.

### Irreducibility and every positive power

The three nonnegative monomials in $M$ have geometric mean $x^2y^2z^2$.
The correction is at least $(3/2)x^8$, and at $x=0$ the congruence $n^2\equiv4\bmod 6$ gives $z=-1$.
This proves strict positivity on the whole real axis.
The monic recurrence gives a unique top term of degree $g=8n^2$ from $z^8$, and the Laurent shift gives both endpoint coefficients one.
Repeated doubling gives $B_n\equiv t^g\bmod 2$ and $P_n\equiv(X+1)^d\bmod 2$.
At $(1,2,2)$ I get $M=36$ and $P_n(1)=256+72+6=334$, so the monic translate is Eisenstein at two.
All roots are units.
The polynomial $Xx=X^2-X+1$ has both roots on the circle and log measure zero.
Integrating the correction bound gives $\log(3/2)$, and the coordinate bounds $3,2,2$ give absolute upper bounds for the measure and constant Laurent coefficient.

Normalize the splitting field valuation by $v(2)=1$.
Every $a=\alpha-1$ has positive valuation and the translated equation balances its leading term against the constant since the intermediate terms have order greater than one.
Thus $v(a)=1/d$ and $a^d/2$ reduces to $-167$.
The quotient of two such shifts has residue one since $d$ is a power of two, giving $v(\beta-\alpha)>1/d$.
A torsion ratio reduces to one, and an odd part of order greater than one contradicts the residue of its geometric sum.
For order $2^k$ the odd powers have equal distance from one by the unit odd sums, so evaluation of $Z^{2^{k-1}}+1$ at one gives $v(1-\xi)=2^{1-k}$ for the ratio $\xi$.
Since $d$ is a power of two and $\alpha$ is a unit, $v(1-\xi)=v(\beta-\alpha)>1/d$ implies $v(\beta-\alpha)\ge2/d$.
Also $v(\alpha+1)=1/d$, so $v(\alpha^2-1)=2/d$ and $v(\alpha\beta-1)\ge2/d$.
The trace difference therefore has order at least $4/d$ by (13).

At $t=0$ the two even indices give $y=z=2$ and vanishing derivatives.
I obtain $M_x(-1,2,2)=-16-32+96=48$ and the derivative of $x^8(x^2+x+1)$ there is $-9$.
Thus $B_n'(0)=78$ and $G'(0)=39$ for $B_n=t^g+2G$.
Every trace root $T$ has positive valuation, so $G'(T)$ is a unit and $v(B_n'(T))=1$.
For a distinct trace root $T+u$ every intermediate coefficient before division by $u$ has order at least one by the even binomial coefficients.
After division the constant has order one and every intermediate term has order greater than one.
The leading term forces $v(u)=1/(g-1)<2/g=4/d$, ruling out a torsion ratio for distinct traces.
Equal traces of distinct roots give an inverse pair whose torsion ratio would force a circle root.
Hence each positive power has $d$ distinct conjugates and has degree $d$ since it belongs to the original degree $d$ field.

### Lifting and the two multiplier cases

The new term has coordinate exponents of modulus at most ten.
Comparisons among left terms, right terms and across the two sides give integer rows of sum norm at most four for $D_0$ and entries of modulus at most twenty for $D_1$.
At rank $l$ each augmented determinant coefficient has modulus at most $32^{l+1}$ since each row has length at most $\sqrt{4^2+20^2}$.
For $n>32^{N+1}$ the signed coefficients in a vanishing quadratic in $n$ are all strictly smaller than $n$ in modulus.
Reduction and division successively force all three to vanish, giving the required rational column inclusion even at rank zero, with full row rank automatic.
The lifted frequencies preserve every cancelling group.
Additional coincidences preserve the identity because the scalar $q$ is fixed and every old group has sum zero.

At the stated angles the coordinate derivative is diagonal with entries $-\sqrt3,-2,-2$.
The first form is $2qM$ in those linear coordinates since both added terms start in order at least eight.
The least nonzero order among the real and imaginary parts must be three by positivity of the leading squares.
The absent pure sixth powers exclude $x^3,y^3$ from each cubic.
The zero coefficients of $x^4z^2,y^4z^2$ then exclude $x^2z,y^2z$, and those of $x^2z^4,y^2z^4$ exclude $xz^2,yz^2$.
Among $x^2y,xy^2,z^3,xyz$ only the last square contributes to $x^2y^2z^2$, contradicting the coefficient $-3$.
Thus $\log n\le(N+1)\log32\le2N\log32$, so (6) and $d=16n^2$ give (9) uniformly, including the smallest allowed $n$.
Applying (9) to a column of $M_L$ gives $2\lambda(L)\ge\log\log d-O(1)$ for every plane.
For integral rows and integral $q$ the inequality $E\le h(q)$ transfers the lower bound to the scalar height.
For arbitrary rows the bound concerns the invariant cost $E$, which includes row denominators.

For a cyclotomic product $F$ each root of multiplicity $k$ gives order $2k$ along the circle on the left.
The least row order is exactly $k$ by positivity of the leading squared moduli, so monic division after shifts removes $F$ from all rows over $K$.
Reduction of unit-maximum factors gives multiplicativity of the finite coefficient maximum, preserving $E$ since $F$ is monic integral.
For $U=x^2+y^2+z^2$ I expanded the squares of C962 v1 and obtained, after division by two,
\[
 x^2y^2(x^2+y^2)^2-2x^2y^2(x^2+y^2)z^2-3x^2y^2z^4+(x^2+y^2)z^6+z^8=UM.
\]
The remaining terms use products of sums of integral squares and $(x+1)^2+x^2+1=2(x^2+x+1)$.
Here $0<U\le17$ on the circle, and the row $xz^4$ and $U$ are rational trace polynomials of degrees $1+4n^2$ and $2n^2$ respectively.
Both shifted degrees are less than $d$, so irreducibility over $\mathbb Q$ excludes any common root with $P_n$, also after field extension.
Here $q=1$, $E=0$ and $\Gamma(U)\le\log17$, so the square of this row against $\theta$ has joint height at most $m(P_n)+\log17$.
This example rules out extending (9) to every integral polynomial multiplier of bounded $\Gamma$.

### Scope of the evidence

I checked the local source records at the passages bound below and used the stated classical inputs at their recorded scope without a new audit of the original works.
The centered Jensen corollary resolves the display issue recorded for Hay59, and the translate satisfies the corrected monic scope of Con26d.
AP09 supplies secondary attribution only.
I checked the polynomial identities by expansion, including a separate exact coefficient calculation for the quaternion, dyadic and Motzkin identities and the two numerical specializations.
The mathematical prefixes of the five cited Claim files through their final sentence and newline match the SHA-256 values in the corresponding earlier findings.
I checked those decisions and bindings at the interfaces used here and relied on the reviewed pole theorem of C904 v311 (2) for the last estimate of (7).
This review covers its application without repeating its upstream proof chain.

The [selected poles question](../../strategies/Yin_S_G0048.md#selected-poles) concerns a supply of quotients on the original orbit.
Strict minimality includes all integer competitors through degree $d$ and a strict decrease from earlier degrees.
The family (8) stays above a fixed positive measure and the scalar obstruction leaves general polynomial multipliers available.
On shrinking records whose trace polynomial is positive on the whole real axis, $w(J)=o(\log(1/\mu))$ would give $H=o(\log(1/\mu))$, contradicting $\log(1/\mu)\le36H-3\log(1+H)+O(1)$.
The candidate supplies no plane with that simultaneous bound.
A real zero of a squarefree sum of polynomial squares would have multiplicity at least two, and the Laurent argument assumes strict positivity on the circle.
Records with circle roots remain outside this test.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1002_v1.md#origin) | I checked the orbit question and the relation to the earlier one-block example. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1002_v1.md#statement) | I checked all hypotheses, quantifiers, normalizations and conclusions (1)–(9). |
| [Finding](#finding) | [Places](../../claims/Yin_C_G1002_v1.md#places) | I checked (10)–(11), extension, scaling and the trace coefficient ideal. |
| [Finding](#finding) | [Planes](../../claims/Yin_C_G1002_v1.md#planes) | I checked interpolation, the converse at each factor, both minima and integer clearing. |
| [Finding](#finding) | [Module](../../claims/Yin_C_G1002_v1.md#module) | I checked the annihilator, localization, filtration and every bound in (4). |
| [Finding](#finding) | [Local tests](../../claims/Yin_C_G1002_v1.md#local) | I checked the isotropic columns, odd prime lift, dyadic obstruction and dyadic cost. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_G1002_v1.md#rows) | I checked (12), coefficient counting, Jensen, endpoint survival, the example and both uses of (7). |
| [Finding](#finding) | [Family](../../claims/Yin_C_G1002_v1.md#family) | I checked real positivity, the degree, Eisenstein translation and both measure bounds. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G1002_v1.md#powers) | I checked the shifted roots, torsion distances, (13), trace separation and all power degrees. |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_G1002_v1.md#lifting) | I checked the minors, collisions, analytic leading terms and uniform cost in (9). |
| [Finding](#finding) | [Multipliers](../../claims/Yin_C_G1002_v1.md#multipliers) | I checked multiplicities, finite norms, integral squares, coprimality and the height bound. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1002_v1.md#limits) | I checked the conditional contradiction and the restrictions on the trace polynomial. |
| [Finding](#finding) | [Norm identity](../../claims/Yin_C_G0904_v275.md#layers) | I used (16) for integral numerators and denominators with the stated prime weights. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G0904_v309.md#statement) | I checked the definition on the given pair with all embeddings and finite maxima. |
| [Finding](#finding) | [Pole proportion](../../claims/Yin_C_G0904_v311.md#statement) | I checked (1) and applied (2) to the sole nontorsion orbit with the stated parameter Y. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked the comparison with the minima and strict decrease in (9). |
| [Finding](#finding) | [One block](../../claims/Yin_C_G0962_v1.md#example) | I compared the sextic, substitution and modified term with the one-block construction. |
| [Finding](#finding) | [Exponent comparisons](../../claims/Yin_C_G0962_v1.md#lifting) | I checked the adaptation to a fixed scalar, larger exponents and possible extra coincidences. |
| [Finding](#finding) | [Cubic obstruction](../../claims/Yin_C_G0962_v1.md#singularity) | I checked the real leading forms and coefficient exclusions for the same sextic. |
| [Finding](#finding) | [Integral identity](../../claims/Yin_C_G0962_v1.md#contrast) | I verified the expansion for twice the sextic times the quadratic multiplier. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability measure, natural log, root formula and monomial shifts. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the order, residue degree, ideal norm and absolute height conventions. |
| [Finding](#finding) | [Sut21d](../literature/Sut21d/readme.md#edition) | I used Corollary 3.13 for factorization of nonzero fractional ideals. |
| [Finding](#finding) | [Sut21e](../literature/Sut21e/readme.md#edition) | I used Corollary 5.27 and Theorem 5.35 for rings of integers and the prime degree formula. |
| [Finding](#finding) | [Prime powers](../literature/Sut21e/readme.md#quotient) | I checked that the residue field acts on each successive layer used here. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U003.md#local-valuation-interface) | I checked the discrete valuation and uniformizer facts at nonzero primes under tags 034X and 00PD. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the centered corollary (1.2) with the boundary zero qualification. |
| [Finding](#finding) | [AP09](../literature/AP09/readme.md#edition) | I checked the secondary attribution in Example 2.1, equation (3), of the recorded first version. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the scope of the accepted monic criterion. |
| [Finding](#finding) | [Eisenstein](../literature/Con26d/Yin_U001.md#source-and-inspection) | I matched Theorem 4.1 on pages 3–4 to the monic translate at two. |
| [Finding](#finding) | [R2203](Yin_R_G2203_v1.md#finding) | I checked the earlier coverage of (16) and the ramification weights. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked the earlier coverage of the height convention and extension weights. |
| [Finding](#finding) | [R2869](Yin_R_G2869_v1.md#finding) | I checked the evidence for C904 v311 (2), its absolute constant and orbit scope. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the earlier coverage of the strict record comparison. |
| [Finding](#finding) | [R2491](Yin_R_G2491_v1.md#finding) | I checked the earlier scope of the one-block lift, singularity and integral identity. |
| [Finding](#finding) | [Individual context](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited continuation of the unchanged objective. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the intermediate scope with the unrestricted total measure question. |
