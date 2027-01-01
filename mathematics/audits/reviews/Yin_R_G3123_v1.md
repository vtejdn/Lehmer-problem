---
author: Yin
---

# Integral cofactors for rational recovery on Chebyshev fibers

## Finding

At 2027-01-01T01:56 UTC I found no mathematical gap in the full statement and argument of [C1019 v4](../../claims/Yin_C_G1019_v4.md#statement) at the stated hypotheses and degree bounds.
The SHA-256 of the entire working file was `965A5DC83BAF4EACF38CDEFEE693C389A3C6E70659D9A0FABCCBAB5CDFEF1AE7`.
Sheng Yin is the record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in proof development or repair.
I received the fixed input, the objective, the review scope and the requested points to challenge.
I formed my initial findings from the candidate and the relevant mathematical texts with assessment histories and selectors withheld.
I then checked the applicable input decisions, review findings and local source evidence.
I used no development dialogue or author defense.
This review concerns an intermediate result and makes no adoption or Task decision.

### From strict minima to the integral equations

The minimum through each degree is attained because the ceiling $m\le\log 2$ bounds the absolute coefficient of index $j$ in degree $d$ by $2\binom dj$.
Failure of a uniform gap would therefore force strict decreases at unbounded degrees.
Below this ceiling the leading coefficient has modulus one, a zero root is removable and the modulus of the nonzero constant coefficient is at most $e^m<2$.
A proper factorization would give a lower degree integer factor of positive measure at most the minimum.
The monic irreducible minimizer eventually satisfies the strict hypothesis $e^m<\theta_0$ of Smy71 at a root distinct from zero and one.
Reciprocity and the absence of roots $\pm1$ give inverse pairs, and the basis $1,C_1,\ldots,C_N$ recovers the monic integral trace of degree $N$.
For $L'=\mathbb Q(\alpha^n)\subseteq K'=\mathbb Q(\alpha)$, all extensions of a fixed embedding of $L'$ give the same modulus of $\alpha$.
Thus $\gamma=\mathrm N_{K'/L'}\alpha$ satisfies $m(P)=[L':\mathbb Q(\gamma)]m(\gamma)$, counting each embedding of its field with that multiplicity.
A proper inclusion gives a lower degree unit of positive measure at most $m(P)$, contradicting strict decrease even at equality.

A factorization of $Q$ would lift to one of $P$.
The power degree hypothesis and separability give $2N$ distinct powers, so a collision between trace values would identify two powers up to inversion from different pairs.
Consequently $M_n$ is the integral characteristic polynomial of $C_n(t)$ in the power basis, and $M_n^\sharp$ has simple nontorsion roots and measure $n\mu$.
Monic division gives the two unit triangular coefficient changes in (6), so simultaneous integrality is exactly the trace condition on $\mathcal B_n+t\mathcal B_n$.
In the identity for $QT$ the factor $a_i-X$ gives the minus sign in (1).
The basis $X^j C_n^b$ for $0\le j<n$ has distinct leading degrees and unit leading coefficients.
It separates the two outer polynomials even for $n=2$ and recovers integral coefficients from integral $T$.
Monic division by $Q$ gives the reverse implication.
At $y_i$ the denominator has value $r_i M_n'(y_i)$, nonzero at every node for $r\ne0$.
Interpolation below degree $N$ therefore proves both the converse and uniqueness, including exclusion of a nonzero equation with zero denominator.

The product $QW_n=M_n(C_n)$ lifts to $M_n^\sharp(z^n)$, whose boundary mean is unchanged by powering the variable.
This leaves $(n-1)\mu$ for $W_n^\sharp$.
The ratio $T/W_n$ gives the remaining integral in (2) since monomials have modulus one and the minus sign has zero cost.
Subtraction of integrable logarithms handles coincident zeros and poles even on the circle.

### The two quantitative bounds

For $F=QT$ the leading coefficient survives lifting, so modulus at least two gives $m(F^\sharp)\ge\log 2$.
Otherwise $a=\pm1$ and the three values in (9) lie on the same affine function of $x_i$.
I obtain the coefficients $a\zeta_i^{-d}(\zeta_j^{-1}-\zeta_k^{-1})$ after multiplication by $z^{d+1}$, all nonzero.
Each entry has constant one and algebraic integer coefficients.
At $\alpha_s$ equality $x_i=a_s$ for $i=1,2$ would force $\zeta_i=1$ or $\alpha_s^2=\zeta_i^{-1}$.
The binomials cannot vanish there either, so only the first entry vanishes by the denominator evaluation.
Proportionality of any pair would force all three proportional by the full relation.

Reversal turns each entry into a monic polynomial with algebraic integer coefficients, so its roots are algebraic integers.
Reversing the appropriate monic subproducts therefore gives a normalized common divisor and quotients with algebraic integer coefficients.
Uniqueness gives descent to the same cyclotomic field, hence joint relative degree one.
The divisor misses $\alpha_s$ and has nonnegative measure at every embedding.
Every embedding sends each phase to a root of unity, preserving the rotated measures and the zero measures of the binomials.
The residual maximum sum is therefore at most $3m(F^\sharp)$ and its zero case is excluded by the surviving nontorsion root.
C978 v8 gives the uniform bound $\min(\log 2,\epsilon_1/3)$ in (3) after the two leading coefficient cases.
The argument requires three distinct rotations.

For the other bound the denominator $M_n^\sharp$ is monic of degree $2N$ with constant one.
At each $\beta=\alpha_i^{\pm n}$ its derivative is $\beta^N(1-\beta^{-2})M_n'(y_i)$.
The integral Laurent numerator in the candidate has the same nonzero prefactor times $D_n(y_i)$.
Thus the numerator is coprime to the denominator and each of the two roots gives residue $r_i$, so the absolute sum is $2\sum_i |r_i|$.
The numerator product is a nonzero integer by the unit property and Galois invariance.
The arithmetic and geometric mean inequality gives the logarithmic lower bound $\log(2N)-\log\Delta(M_n^\sharp)/(2N)$ with ordered differences.
With one coefficient embedding and $0<n\mu\le1$, C933 v245 (1)–(2) therefore give $\log(2\sum_i|r_i|)\ge c_*(n\mu)^{-1/3}\log(1/(n\mu))-4$.
When all images have the same real sign the leading term of $T$ has modulus $\sum_i|r_i|$ and loses only $\log 2$ in this estimate.
For $h=1$ equation (7) gives $\sum_i r_i=0$ since $N\ge2$, a direct test of the cancellation issue.

### The signed lattice and its quotient

The coefficient of $X^{N-1}$ in the interpolated remainder gives (7).
Column reversal makes the trace matrix for $t^i$ against $t^j/Q'(t)$ unit triangular even for a nonmaximal order.
The even and odd powers give $\Lambda_2=\mathcal A^\vee$ and the partial fractions evaluated at $-X$ give $(-1)^Nh(-X)$.
For the cubic the products $(u-a_i)(v-a_i)=K_{3,i}$ and the sign of $(1/(u-a_i)-1/(v-a_i))/(u-v)$ give (8).
Expansion gives multipliers $1,-X,X^2-3$ of the three displayed minors in order.
They form a unit triangular basis up to sign over $\mathbb Z[C_3]$, so divisibility holds coefficientwise also modulo composite integers.
Equation (1) supplies the polynomial at coincident nodes.

The tests on $1,t$ avoid division by two in (10).
Modulo 12 the centers $3,9$ force the neighbors $2,10$ to vanish and $4,8$ force $5,7$ to vanish after the multiples of three and four are removed.
For a surviving pair centered at $12m$, a residue $\pm1$ modulo five kills one member directly and $\pm2$ pairs one with a zero at $12m\pm3$.
The pair relation kills the other.
Conversely a multiple of any specified divisor of $L$ cannot be congruent to $\pm1$ or $\pm2$ modulo $L$ since that divisor exceeds two.
This leaves just the central pairs.
In the product spanning set for $H_L$, the equations for $2\le e\le L-2$ transfer $Lm+e$ to $L(m-1)+(L-e)$, closing induction from the first block.
This proves (11) in both directions for arbitrary additive targets, including the empty range of such $e$ for $L=3$.
For additional degrees the possible centers at distance one or two from $60j$ give exactly (12), also when residue classes coincide.

The kernel of projection to the last coefficient is the span of $1,X,\ldots,X^{L-2}$ over $\mathbb Z[C_L]$ and maps onto $H_L$ modulo $Q$.
The projections of $X^iQ$ recover $q_{L-1-i}$ successively with coefficient one, so the additive quotient is the ring $\mathbb Z[Y]/I_L$ viewed as a group.
Full rank of $\mathcal B_L$ gives finiteness.
Lifting character values on the power basis and using (7) gives every character with kernel of the parametrization equal to $\Lambda_2$.
The order of the class of one in the quotient ring kills the ring, and its character of that order extends since multiplication by each positive integer on $\mathbb Q/\mathbb Z$ is onto.
This proves attainment of $e_L$ even for the trivial quotient, where a nonzero dual weight is available.
For primitive $h$ division by $b$ gives exact character order $b$ whenever the divided list is integral.
Conversely the content of $h$ representing $e_Lr$ at maximum order is coprime to $e_L$, so removing that content preserves divisibility by $e_L$.
This also checks the cubic saturation using all rational $h$.

Reduction modulo $p$ gives a nonzero quotient precisely when multiplication by $p$ fails to be onto on the finite group.
This happens exactly for $p\mid e_L$ by the class of $e_L/p$ in that case and Bézout's identity otherwise.
The monic remainder modulo $C_L-b$ has coefficients $\overline q_j(b)$ and detects the entire fiber with multiplicities.
In particular $g(C_L)$ divides $\overline Q$ and $L\deg g\le N$.

### Testing a denominator prime

Minimality of $d(r)$ makes its cleared trace functional nonzero modulo any prime dividing it.
Conversely lifting a nonzero functional by (7) and dividing by $p$ gives exact denominator $p$.
This tests existence of such a weight.
When $b=\deg g=0$ there is no nonzero functional.
Otherwise projection of $C_{59}$ gives one, and $C_{60}C_{59}=C_{119}+C_1$ starts the recurrence giving $v_j=-\lambda(S_{j-1})$ for $j\ge1$.
The formal inverse at zero and $g(Y)=0$ yield (13) with numerator of degree at most $2b-1$ and zero constant.
Conversely the recurrence starting at $2b$ truncates the product, and symmetry about $b$ recovers a polynomial of degree below $b$ in $z+z^{-1}$ after centering.
The first $b$ monic $S_i$ give injectivity, and dimension $b$ gives surjectivity even at repeated factors.
Odd extension supplies negative indices.
Finitely many initial vectors and the finite state consisting of the last $2b$ entries and the index residue suffice to decide the progression test.

A nonzero proper $V$ regular at zero has a nonempty finite pole set away from zero.
For $\ell\ne p$ the four progressions select four distinct Fourier coefficients because $60$ is invertible modulo $\ell\ge7$.
The parameter $1-(\xi z)/(\xi w)=1-z/w$ preserves the leading polar coefficient without differentiation even if $p$ divides its order.
After shifting the four exponents by two, moments $0,1,3,4$ vanish.
One or two frequencies are impossible by the first two moments.
With three frequencies the Vandermonde determinant forces the second moment to be nonzero.
The cubic recurrence then forces the first two elementary symmetric functions to vanish, so every ratio has order dividing both three and $\ell$.
This excludes three distinct points also in characteristics two and three.
Inside one occupied product coset the prime coordinates are independent by coprimality.
An occupied line parallel to the first coordinate gives at least four distinct first coordinates, and each resulting slice retains the other line conditions.
Induction from a single point for $k=0$ gives $4^k\le|\mathcal S|\le2b$.
If $p$ occurs as an additional degree, (12) still tests it and the prime count omits it.

I tested an inseparable case using the calibration with $L=120,B=4$ and the quotient for maps $3,4,5$ at $p=2$.
Here $\overline Q=C_{60}^2$, hence $g=Y^2$ and $g^\sharp=(1+z)^4$.
Writing $a=\lambda(1)$ and $c=\lambda(Y)$ gives $(v_1,v_2,v_3)=(a,c,a)$.
Adding degree seven forces $v_2=v_3=0$ since $120\equiv1$ and $180\equiv-2$ modulo seven.
Directly, $119$ is a multiple of seven and the pair around $182$ has a zero at $183$ by degree three.
These kill $u_{119}$ and $u_{181}=u_{59}$, the latter equality following from $C_{120}C_{61}=C_{181}+C_{59}$ in this quotient.
The projections of $C_{59},C_{119}$ are $1,Y$, so both free coordinates disappear.
Exact elimination of the columns $C_n^j,XC_n^j$ for $0\le j<120$ modulo $2,Q$ gave successive ranks $80,110,118,120$ upon adjoining the four maps in order.
Here $2b=4$ meets the numerical threshold for one extra prime, which shows why the progression test matters.

### Calibration and the finite minimum

The alternating signs at the $L$ specified points and the sign change above two account for all $L$ simple trace roots.
The exterior root satisfies $\alpha>B$ by the displayed ratio.
At a torsion root every conjugate of $C_{L-1}$ would have modulus at most $2/B<1$, forcing norm zero.
Two consecutive zeros contradict $C_0=2$.
Gauss's lemma makes monic rational factors integral, so a factor missing the unique exterior root would have zero measure and a torsion root by Kronecker since its constant term is nonzero.
This proves irreducibility.
The characteristic polynomial of every positive power has a simple exterior root, so its exponent over the minimal polynomial must be one.

Reducing the two outer polynomials modulo $C_{L/n}$ gives degree at most $n(L/n-1)+1\le L-2$ after substitution modulo $B,Q$.
The top coefficient pairing with $1/Q'(t)$ therefore vanishes modulo $B$ on each required subgroup, while $t^{L-1}$ pairs with $r$ to $1/B$.
For the cubic the phases of $L-1$ interchange the two primitive cube roots, producing the minus sign and trace degree $L-2$.
The resulting lift $-(z^{2L-2}-1)/(z^2-1)$ has measure zero.
At $L=3,B=6$ I get $Q=Y+12-6X^2$ with $Y=C_3(X)$ and $-XQ=6Y-X(Y-6)$.
The constant cofactor one fails the $X^2$ test, while $T=-X$ occurs with denominator six.
Its lift $-(z^2+1)$ gives $(y+1)^2$ after one squaring and $(y-1)^2$ after two and all subsequent squarings.
This checks a collision with multiplicity at $K_0=16$ and gives length four there.

For every nonzero lift of degree $D\le4N-4$, Graeffe iteration preserves $D$, raises the leading coefficient to $K_0$ and multiplies the logarithmic measure by $K_0$.
The circle supremum and the lengths of the linear factors bound the iterated length between $\exp(K_0m)$ and $2^D\exp(K_0m)$.
Any improvement on the initial weight for either objective satisfies $K_0m\le\log B_0$.
Applying the length bound before iteration gives exactly the finite coefficient restriction in the proof, which also includes the initial weight.
Centering a reciprocal polynomial of even degree with nonzero constant term gives a unique integral trace of half its degree, including degree zero.
The two outer degree restrictions and vanishing last coordinate then test precisely the image of $\Lambda_3$ by the converse of (2).
Both minima are attained in the finite set.
Using the lower inequality at the length minimizer and the upper one at the measure minimizer gives (15).
The error tends to zero since $K_0\ge N^2$.
Nonnegativity and the cubic offset $2\mu$ in (2) give both subsequence equivalences.
The example stays above $\log 3$ in initial measure and supplies no small cofactor construction for shrinking records.
The proposed upper estimate on every such sequence remains unproved.

### Evidence and limits

I found the local source evidence adequate for these uses.
I used the recorded source inspections at the editions and passages bound below without reopening the original proofs.
The probability normalization comes from Den09 and the root formula follows from the centered Jensen formula after removing any power of $z$, with the leading coefficient retained.
The interpolation and Graeffe identities were also checked directly.
The coefficient bound uses exact arithmetic and needs no floating point enclosure.

The mathematical bodies ending with one LF before assessment history match the reviewed SHA-256 values for C933 v35 in R1890, C1019 v1 in R3113 and R3114, C978 v8 in R2671 and C933 v245 in R2921.
R2671 expressly left the extraction in C978 v7 subject to acceptance.
Its cited digest matches the v7 body and R2670, which covers strict rank growth and the simultaneous substitutions selected by the proved v7 decision.
I relied on the fixed quantitative results at those reviewed scopes and checked their application here.
I did not repeat all upstream proofs or run an exhaustive minimization.
The conclusions concern the specified Chebyshev maps and outer degree bounds.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1019 v4](../../claims/Yin_C_G1019_v4.md#statement) | I checked all hypotheses, both bounds in (3), the additive quotients and the quantifiers in (5). |
| [Finding](#finding) | [Scope of recovery](../../claims/Yin_C_G1019_v4.md#origin) | I checked how prescribing one trace factor leaves a cofactor in the stated equation. |
| [Finding](#finding) | [Outer polynomials](../../claims/Yin_C_G1019_v4.md#representation) | I checked (1), (2), (6), the degree bounds, uniqueness, integrality and the boundary integrals. |
| [Finding](#finding) | [Quadratic and cubic cofactors](../../claims/Yin_C_G1019_v4.md#cubic) | I checked (7), the order dual, both signs, (8) and the minors modulo each integer. |
| [Finding](#finding) | [Three rotations](../../claims/Yin_C_G1019_v4.md#rotation) | I checked the full relation (9), pairwise nonproportionality, the surviving root and the factor of three. |
| [Finding](#finding) | [Absolute residues](../../claims/Yin_C_G1019_v4.md#residues) | I checked coprimality, the two residues per trace, the constants and the sign restriction. |
| [Finding](#finding) | [Moment conditions](../../claims/Yin_C_G1019_v4.md#progressions) | I checked both directions of (10)–(12), including the two initial values and coincident classes. |
| [Finding](#finding) | [Integral division](../../claims/Yin_C_G1019_v4.md#saturation) | I checked projection, character extension, primitive content, saturation and complete fibers with multiplicities. |
| [Finding](#finding) | [Prime test](../../claims/Yin_C_G1019_v4.md#recurrence) | I checked the two directions of the functional criterion, (13), the initial symmetry, the converse and finite termination. |
| [Finding](#finding) | [Prime coordinates](../../claims/Yin_C_G1019_v4.md#degree) | I checked (14), maximal pole orders, the four moments and the product count with the characteristic excluded. |
| [Finding](#finding) | [Cubic example](../../claims/Yin_C_G1019_v4.md#calibration) | I checked irreducibility, every power degree, exact common denominator and the zero cost of the lifted cofactor. |
| [Finding](#finding) | [Finite minimum](../../claims/Yin_C_G1019_v4.md#finite) | I checked the length bound for both objectives, the full image test, attainment and the error in (15). |
| [Finding](#finding) | [Upper estimate](../../claims/Yin_C_G1019_v4.md#scope) | I checked the subsequence equivalences and the missing uniform construction. |
| [Finding](#finding) | [C345 v952](../../claims/Yin_C_G0345_v952.md#statement) | I checked the trace lift and the normalization of the monic Chebyshev polynomials. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minima in (9), all degree competitors, reciprocity and the relative norm argument for every power. |
| [Finding](#finding) | [C1019 v1 trace](../../claims/Yin_C_G1019_v1.md#records) | I checked the integral expansion of a centered reciprocal record on the eventual even degree tail. |
| [Finding](#finding) | [C1019 v1 cofactor](../../claims/Yin_C_G1019_v1.md#scope) | I checked the distinction between the whole equation and a prescribed factor as context. |
| [Finding](#finding) | [C1019 v1 rotations](../../claims/Yin_C_G1019_v1.md#rotation) | I compared the earlier rotation identity with the new three evaluations. |
| [Finding](#finding) | [C1019 v2](../../claims/Yin_C_G1019_v2.md#statement) | I checked the shifted quadratic order hypothesis as context for the change of outer maps. |
| [Finding](#finding) | [C978 v8](../../claims/Yin_C_G0978_v8.md#statement) | I checked (1) at joint relative degree one, its maximum over embeddings and its zero case. |
| [Finding](#finding) | [C978 v8 common factors](../../claims/Yin_C_G0978_v8.md#scope) | I checked integral normalized division in the coefficient field and the cost at every embedding. |
| [Finding](#finding) | [C933 v245](../../claims/Yin_C_G0933_v245.md#statement) | I checked the squarefree unit hypotheses, the full measure interval, the absolute constant and (1)–(2). |
| [Finding](#finding) | [C933 v245 residues](../../claims/Yin_C_G0933_v245.md#conclusion) | I checked the derivative product and the logarithmic mean inequality for the rational coefficient field. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in arXiv:0905.0604v1, §1, pp. 1–2. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) in the TIFR electronic edition, Part I, §1.2, pp. 3–4, including boundary zeros. |
| [Finding](#finding) | [Nat26](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | I checked DLMF 1.2.8, (3.3.1)–(3.3.2), for distinct complex nodes. |
| [Finding](#finding) | [Sut19](../literature/Sut19/readme.md#power-basis) | I checked the integral closure hypothesis in Lecture 12, Proposition 12.23, p. 9, for comparison only. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11, pp. 162–163, for primitive products over the integers. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the Kronecker criterion with multiplicities on p. 322 of arXiv:math/0701397v2 for a factor with nonzero constant. |
| [Finding](#finding) | [MV226](../literature/MV226/Yin_U001.md#mv226-graeffe-transform) | I checked the exact squaring and coefficient bounds in version 1.0 at 25cfec7, §2(a)–(g). |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the published theorem on p. 169 at the strict multiplicative threshold in the record reduction. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the recorded inspection of pp. 169–175 and the unused endpoint qualification. |
| [Finding](#finding) | [C978 v7](../../claims/Yin_C_G0978_v7.md#statement) | I checked the strict increase, generation and order limits required by C978 v8. |
| [Finding](#finding) | [C978 v7 substitutions](../../claims/Yin_C_G0978_v7.md#cone) | I checked the uniform substitution conclusion required for the second reduction. |
| [Finding](#finding) | [R2670](Yin_R_G2670_v1.md#finding) | I checked the reviewed v7 digest and the coverage of growth and simultaneous substitutions. |
| [Finding](#finding) | [R2671](Yin_R_G2671_v1.md#finding) | I checked the reviewed v8 digest, embedding maximum, common division and the condition on v7. |
| [Finding](#finding) | [R2921](Yin_R_G2921_v1.md#finding) | I checked the reviewed v245 digest and coverage of the uniform estimate and residue inequality. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the reviewed v35 digest and coverage of strict records and all powers. |
| [Finding](#finding) | [R3113](Yin_R_G3113_v1.md#finding) | I checked the reviewed v1 digest and the conversion to a monic integral trace. |
| [Finding](#finding) | [R3114](Yin_R_G3114_v1.md#finding) | I checked the matching v1 digest and the strict threshold and trace hypotheses. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the scope with the unrestricted total measure including all integer leading coefficients. |
