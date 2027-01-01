---
author: Yin
---

# Independent review of the signed correction bound for every prime above the degree

## Finding

At 2027-01-01T12:45 UTC I found no mathematical gap in the full [statement and proof of C1028 v7](../../claims/Yin_C_G1028_v7.md#statement) at the source scope described below.
I reviewed the entire working file with SHA-256 `4F127CE7382F3A5CD1C6370C7A2DFEBB554B110E5DA4313BB802463F47238F5C`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, objective, scope and questions without proposer dialogue or defenses.
I first examined the candidate and the relevant mathematical bodies with assessment histories and selectors withheld.
The candidate itself describes the inherited evidence limits.
After forming my initial findings I consulted the relevant decisions, earlier findings, source evidence and the norm calculation following the history in C231 v1.
This finding covers the intermediate Claim alone.

### The deficit and the prime

The cost $I_0$ integrates the positive part of the natural logarithm after taking the modulus of the whole signed expression against probability arclength.
Removing zeros at the origin preserves this modulus on the circle.
Jensen's formula at the center cancels each negative logarithmic radius in the constant term, retains the leading coefficient and allows boundary zeros with their multiplicities.
A finite order pole also gives an integrable logarithmic singularity.
In particular $I_0$ is finite and nonnegative.

For degree at most ten and total measure at most one, the monic coefficient bounds $\binom bj e$ give a finite list.
Choosing $\mu_0$ strictly below its positive measures works even at the upper endpoint $\mu=\mu_0$.
With this choice fixed, failure of every additive constant would give deficits $a=\frac18\log\log D-I_0$ tending to infinity, where $D=\log d$ and $x=\log p$.
The expression is defined for $d\ge3$, and bounded degrees cannot give such deficits.
We have $e^{8I_0}=e^{-8a}\log D$, so the exponential in v5 (1) is $D^{o(1)}$.
The other term must exceed $D/2$ eventually, with $e^{4I_0}=o(\sqrt{\log D})$.
Thus $1+\log(1+x)\gg D/\sqrt{\log D}$ and $\log x\ge\sqrt D$ eventually.
This argument allows arbitrarily slow divergence of $a$.

The full power degrees, $\mu\le1$ and the coefficient congruence meet v5 (1).
The two denominators remain nonzero modulo $p$, and irreducibility excludes the root $-1$ of an odd degree reciprocal polynomial.
Thus v3 applies at precision $1/2$ to the same $P,p$, with either sign, repeated factors, an empty product and Laurent shifts allowed.
Its circle comparison gives $H\le I_0+1+\log 3$, hence $k^2=o(\log D)$.
The original cost thus controls the same $k$ for both rows before common division.

### The labelled relation and its span

The reduced numerator satisfies $pY_*(\gamma)=\gamma P'(\gamma)C_*(\gamma)\ne0$ by separability and positive height.
The residue $\gamma/p$ gives leading term $1/(pt)$ in the coordinate $X=\gamma e^t$.
A common monomial shift preserves the quotient and orders.
For row orders $l-1,l$ the Taylor coefficient ratio is $l\partial^{l-1}U_*(\gamma)/\partial^lV_*(\gamma)=1/p$, including $l=1$.
The Euler derivatives of orders zero through $s-1$ on $s$ distinct exponents give a Vandermonde matrix, forcing $l<s$.
Each full differentiated row has nonzero value, so a partition into minimal zero sums must contain a mixed part.
Minimality applies to labelled terms even at coincident exponents.
Every nonempty selection from one row is proper in the mixed part, hence nonzero at all conjugates.

Removing the factor $-p$ from the numerator terms leaves the length multiplier at most $lN^l$.
Integrality gives $q\le q_0\le\exp(O(k^2))=D^{o(1)}$.
Since $D\le(\log x)^2$, (7) gives $\log(2N)=O((\log x)^2)$, so $J=x^{o(1)}$ with no upper bound on $p$.
The norm of $B(\alpha)=pA(\alpha)$ has absolute value at least $p^d$.
Shifting $B$ to minimum exponent zero preserves that absolute norm and gives upper bound $\exp(dJ+W\mu)$.
At each distinct gap $u<v$, the prefix of $B-pA$ has nonzero integral norm.
Using the prefix at nonnegative logarithmic radii and the suffix at negative ones bounds its log absolute norm by $d(x+J)-(v-u)\mu$.
Summing at most $q-1$ gaps proves (9), in particular $x/2\le Wh\le2qx$ eventually.

### Field normalization and the auxiliary roots

At a finite prime with ramification index $e$ and residue degree $f$, the weight $ef/d_K$ converts one order into $\log N\mathfrak p/d_K$.
Computing the height of $1/(z-1)$ and removing one such step at each finite zero leaves precisely the excess orders and the mean of $\log^-|1-\sigma z|$.
The excess orders are nonnegative, and each complex pair contributes twice.
This proves the direction of (2) even at ramified primes.
The primes with nonzero order contribute at most $2h_{\rm abs}(z)$ by adding the finite height contributions of $z$ and $1/z$.
In (3) the local trace discriminant of the basis span equals the relative discriminant times the squared norm of the generated fractional ideal times an integral square.
The finite projective height contributes the negative log ideal norm divided by the absolute degree.
The archimedean row bounds give $\log b$ after squaring and normalizing, and the power basis has local maxima $\max(1,|\xi|_v)^{b-1}$.
Thus the relative estimate works for nonintegral generators and for $b=1$.

The two points in one half-open cube give $1\le T\le Q^q$ and $0\le b_i\le T$ by differencing floors, with $b_i=0$ at the zero exponent.
For the fixed exponent $a_*=32^{18}$, $\log T=O(q\log D)=o(\log x)$, and $\eta^{-1}=x^{o(1)}$.
Since $W\ge x/2$, rounding $W/T$ costs at most $T/2=o(\eta W/T)$ in each exponent.
We obtain $M\ge1$ and $TM\le2W$.
The constant coefficient of $G$ is nonzero by minimality of the mixed part, since it is a nonempty shifted subsum from $A$, and $G(\alpha^M)=F(\alpha)\ne0$.
Negative remainders preserve integrality because $\alpha$ is a unit.

The mean logarithmic coefficient bound is $J+(2\eta W/T)2h=H_1$, even when exponents coalesce.
Its pointwise majorant is nonnegative, so it also bounds the positive part for the constant coefficient.
Over a splitting field the finite Gauss norm factors by reduction of scaled factors, and Jensen bounds the infinite factors by the coefficient sums.
The leading modulus cancels by the product formula.
This charges $\sum_\zeta h_{\rm abs}(\zeta)\le H_1$ with every multiplicity, including an empty sum for constant $G$.
Factoring $G(\alpha^M)$ using $G(0)$ gives exactly the factors $1-\alpha^M/\zeta$.
Thus each $\alpha^M/\zeta$ differs from zero and one.
In a splitting field $M'$ over $K$, each embedding of $K(\zeta)$ has $[M':K(\zeta)]$ extensions.
Subadditivity of the negative part therefore gives each individual field mean once per listed root, plus at most $h_{\rm abs}(G(0))\le H_1$ for the constant.

Apply (2) separately over $K(\zeta)$, whose degree over $K$ is at most $T$.
The unit power affects only the height bound, and the three sums of heights, prime weights and normalized log discriminants are at most
$$
2Wh+H_1,\qquad 2H_1,\qquad T(D+2\mu+\log T)+2T H_1,
$$
respectively.
In particular the sum of the relative height costs is at most $2T\sum_\zeta h_{\rm abs}(\zeta)$.
For $r=\lceil D\rceil$, the losses $Wh/D$ and $D^{a_*}T H_1$ are $o(x)$ since $q/D\to0$ and the latter loss is at most $D^{a_*}TJ+8D^{-a_*-5}qx$.
This also controls $D^3H_1$, and $D^{a_*}T(1+D+\log T)^{a_*}=x^{o(1)}$.
This proves (10).

### The common gap and the two ratios

If $|t_\gamma|\le x/(4W)$, (8) gives $\log^-|F(\gamma)|\ge3x/4-J$.
Thus only $o(d)$ roots lie there, including any unit circle roots.
Inversion pairs the rest, and the total positive logarithmic radius $dh$ permits at most $d/8$ roots above $8h$.
Since $x/(4W)\ge h/(8q)$ this leaves at least $d/4$ roots in (14).

Every offset multiplied by $h$ in either row is the image of a difference of two box vectors under the same linear map $v\mapsto h\,w\cdot v$.
If all $n+1$ intervals were occupied, their representatives would be nonzero.
A minimally dependent subset of $a+1$ vectors has rank $a$, so the signed maximal minors on $a$ independent rows give an integer dependence on all rows, with some coefficient of modulus at least one.
The sum of absolute coefficients is at most $(n+1)(2nR_0)^n=D^{o(1)}$.
Successive selected positive values have ratio greater than $S_{i+2}/S_{i+1}\ge D^9$, even at the included right endpoints.
The largest value with nonzero coefficient therefore cannot cancel.
Also $\log S_{2n+1}=10^{2n+1}\log D=D^{o(1)}=o(\log x)$ by the dimension bound.
The example $q=\lceil(\log D)^2\rceil$ satisfies the term count estimate alone and would give $\log S_{2q+1}\gg D$, so the dimension matters here.

The empty interval includes its upper endpoint and leaves equality at $x/S^{10}$ in the retained part.
Each leading sum is nonzero on $\Omega$ by minimality, and the mean negative logarithmic radius $h$ gives the height bound $H_2$ in (15).
We have $H_2/\lambda=100qSJ/x+100q/S^9=o(1)$ and $\lambda=x^{1-o(1)}$.
The two simultaneous lower cutoffs discard at most $2dH_2/\lambda=o(d)$ roots, leaving at least $d/5$.
On these roots each relative error is at most $\exp(J+\lambda-25\lambda/2)\le e^{-10\lambda}$ eventually.
In $B=pA$ this gives $Z/p=(1+\varepsilon_A)/(1+\varepsilon_B)$ with denominator bounded away from zero.
Taking logarithms of moduli gives $u t_\gamma=x+O(J+\lambda)$, hence $u>0$ and $x/16\le uh\le Wh$.

### Fibers and the orbit of a pair

Rationality and nonvanishing make $Z$ equivariant on the full transitive orbit.
The action permutes the fibers transitively, so they have a common size $b$.
Each conjugate of a fiber product is a fiber product, giving a unit of degree at most $d/b$ and height at most $bh$.
Its total measure is at most $\mu$.
For $b\ge d/10$ the degree is at most ten, giving height zero by the fixed choice of $\mu_0$.
Equality within this fiber expresses $(\gamma/\gamma')^u$ as a quotient of four leading values of total height cost at most $4H_2$.
Multiplying over $\gamma'$ in the fiber gives $(\gamma^b/w_{\mathcal F})^u$ of height at most $4bH_2$.
Multiplication by the inverse fiber product raised to $u$ preserves height by subadditivity in both directions, so the same height is $buh$.
This contradicts (17) because $H_2=o(x)$.
The argument uses no minimality of $P$ among competitors.

Each good first root leaves at least $|\mathcal G|-b$ good second roots with different $Z$.
The two exterior roots cannot be inverses, so the count is at least $(d/5)(d/5-d/10)=d^2/50$ eligible ordered pairs.
A weighted average over orbits gives one with good fraction at least $1/50$, even though goodness need not be Galois invariant.
Transitivity permits the prescribed first coordinate in a representative.
Extension to the splitting field and generation by the two roots identify its orbit bijectively with the embeddings of $K_2$.
The two ratios to $p$ are each $1+O(e^{-10\lambda})$ on the good pairs.
Their quotient is distinct from one on the entire orbit and has distance $O(e^{-10\lambda})$ from one on that fraction.
This gives a lower bound $(10\lambda-O(1))/50$ in (18).

The two adjunctions give $d_{K_2}\le d^2$ and $\delta_{K_2}\le2D+4\mu$.
The height costs at most $2uh+4H_2=O(qx)$, while the unit $(\alpha/\beta)^u$ leaves only four prime supports of combined weight at most $8H_2$.
For $r=\lceil S^2\rceil$ the terms involving $x$ in (2), divided by $\lambda$, are $O(q^2/S+q/S^3)=o(1)$.
The remaining $S^6J$ and $S^{2a_*}D^{a_*}$ are $x^{o(1)}$.
The contradiction to (18) excludes an unbounded deficit, which proves (1) with a single absolute additive constant.

### Records and source limits

For all integer competitors the ceiling $\log 2$ gives coefficient bounds $2\binom ji$ at each degree $j$, so shrinking requires $d\to\infty$.
For monic minimizers a strict drop excludes zero roots and every proper factorization, since some lower-degree factor would carry positive measure at most $\mu$.
Below $\log2$ the two end coefficients have modulus one.
Smy71 applies eventually to the irreducible minimizer since $e^\mu$ is below the real root greater than one of $X^3-X-1$ and $\alpha$ is neither zero nor one.
It gives reciprocity and constant coefficient one.
The recorded qualification treats the coefficient lemma at $|e_0|=1$ separately by constancy.
If $L=\mathbb Q(\alpha^j)$ were a proper subfield of $K$, the extensions of each embedding of $L$ would have equal modulus on $\alpha$.
The positive parts of the logarithms then sum to the positive part for the norm $\gamma=N_{K/L}\alpha$.
Thus $\mu=[L:\mathbb Q(\gamma)]m(P_\gamma)$, contradicting strict decrease even if the measures agree.
All hypotheses hold eventually, uniformly over the permitted corrections.
The bound supplies no low-cost construction and settles neither alternative of the unrestricted problem.

I checked the public ND26 v1 digest against R2337, read the relevant passages on pp. 5–10 and checked the rendered inequality on p. 6 and the exponent on p. 10.
The factor $r^{a_*}$ multiplies the discriminant term for every field.
The substitute covering radius in ND26 U001 changes the denominator threshold by a factor with logarithm $O(1+\log d_K)$, which the auxiliary height bound allows.
The sharper covering attribution on p. 7 remains unchecked here.
I read the two named Ser26 declarations at the cited lines and used the recorded transcription and external evidence for commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`.
The parameters $(2,2,32,R,32^{18},0)$ and width $27$ allow a single chain fixed before the tests.
The first family gives simultaneous decay on the second set, where the strict weight bound on the elimination coefficients gives $|L(\xi_0)|\le e^{-t}$ in the notation of Lemma 2.3.
If $|\xi_0|>1$, then $t>0$ and the leading term contradicts this inequality.
The empty lists with multipliers one and $x$ therefore clear the constant one there, contradicting unitality.
Both intermediate declarations lie outside the direct challenge targets.
Reliance extends to the reported build, export fidelity and release correspondence, external checkers and their trusted foundations.
J218 traces references without type checking.
I did not rebuild the formalization, replay the export or kernels, or independently prove Witt vanishing.

For C1028 v1, v3, v4 and v5 the mathematical texts through the last prose line with one final LF match the respective pairs of review digests.
The same comparison holds for C901 v624, C944 v5 and C933 v35 against R2377, R2358 and R1890.
I used the proved inputs at the specified interfaces and the other source inspections at their recorded depths.
Vou96 Corollary 2 remains a statement-level input for the individual degree bounds.
The rational relation argument in the inherited cover allows coincident roots, with the attribution to Mann checked through Eve99.
R3296 checked the analytic denominator and entropy estimates of C147 v199 directly, and the historical digest in R1473 remains unmatched.
I did not rely on that digest or repeat all transitive proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1028 v7 statement](../../claims/Yin_C_G1028_v7.md#statement) | I checked the signed integral, all finite hypotheses, absolute constants, unrestricted auxiliary data and record conclusion. |
| [Finding](#finding) | [C1028 v7 motivation](../../claims/Yin_C_G1028_v7.md#origin) | I checked the roles of the earlier prime range, the common box and the two comparisons. |
| [Finding](#finding) | [Complex distances](../../claims/Yin_C_G1028_v7.md#excess) | I checked (2), finite orders, embedding weights, the power basis and (3). |
| [Finding](#finding) | [Deficit](../../claims/Yin_C_G1028_v7.md#scale) | I checked the small degree threshold, inversion, (4)–(6) and the substitution in v5. |
| [Finding](#finding) | [Labelled rows](../../claims/Yin_C_G1028_v7.md#rows) | I checked simultaneous compression, multiplicities, leading derivatives, minimality and the length bound in (7)–(8). |
| [Finding](#finding) | [Actual span](../../claims/Yin_C_G1028_v7.md#span) | I checked both norm bounds in (9) with repeated labels across rows. |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_G1028_v7.md#approximation) | I checked the cube count, rounding, remainders and both nonzero evaluations of the auxiliary polynomial. |
| [Finding](#finding) | [Root costs](../../claims/Yin_C_G1028_v7.md#roots) | I checked the leading coefficient, all multiplicities, individual extensions and the summed discriminants in (11)–(13). |
| [Finding](#finding) | [First application](../../claims/Yin_C_G1028_v7.md#first) | I checked averaging, the uniform error in (10), the exceptional roots and (14). |
| [Finding](#finding) | [Common gap](../../claims/Yin_C_G1028_v7.md#gap) | I checked the dependence coefficients, scale separation, endpoints and the height bound (15) for both rows. |
| [Finding](#finding) | [Leading values](../../claims/Yin_C_G1028_v7.md#leading) | I checked the simultaneous cutoffs, signs and error in (16) and the positive lower bound in (17). |
| [Finding](#finding) | [Fiber size](../../claims/Yin_C_G1028_v7.md#fibers) | I checked the product degree and measure, height zero and the contradiction for every large fiber. |
| [Finding](#finding) | [Second application](../../claims/Yin_C_G1028_v7.md#second) | I checked the orbit count, exclusion of equality, (18), all field costs and the additive conclusion. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1028_v7.md#sources) | I checked the two Witt steps, inherited evidence, strict records and the example separating dimension from term count. |
| [Finding](#finding) | [S94](../../strategies/Yin_S_G0094.md#degree) | The cited prime range in v5 gives the context for removing the upper restriction. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I compared the selected objective with the limited scope of this estimate. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total measure, leading coefficient and domain of competitors for the record application. |
| [Finding](#finding) | [C1028 v5](../../claims/Yin_C_G1028_v5.md#statement) | I checked all hypotheses of (1) and the roles of its three variables. |
| [Finding](#finding) | [C1028 v5 cover](../../claims/Yin_C_G1028_v5.md#cover) | I checked the common denominator and the separate order bounds underlying the prime estimate. |
| [Finding](#finding) | [C1028 v5 generators](../../claims/Yin_C_G1028_v5.md#generators) | I checked how the finite coset estimates and the dimension enter (9) there. |
| [Finding](#finding) | [C1028 v5 constants](../../claims/Yin_C_G1028_v5.md#size) | I checked the two absorptions and the uniform dependence on the original cost. |
| [Finding](#finding) | [C1028 v5 decision](../../claims/Yin_C_G1028_v5.md#decision-degree-and-prime-in-the-signed-cost) | The selected estimate includes (1) for every permitted prime. |
| [Finding](#finding) | [C1028 v3](../../claims/Yin_C_G1028_v3.md#statement) | I checked the common inputs and simultaneous conclusions of (1)–(3) at precision one half. |
| [Finding](#finding) | [C1028 v3 signed cost](../../claims/Yin_C_G1028_v3.md#poles) | I checked the circle comparison and original residues for the coefficient congruence. |
| [Finding](#finding) | [C1028 v3 derivatives](../../claims/Yin_C_G1028_v3.md#rows) | I checked the factor from the two leading factorials in (9). |
| [Finding](#finding) | [C1028 v3 blocks](../../claims/Yin_C_G1028_v3.md#blocks) | I checked preservation of the leading identity under common translations of each block. |
| [Finding](#finding) | [C1028 v3 shifts](../../claims/Yin_C_G1028_v3.md#move) | I checked the simultaneous support bounds and exact orders before cancellation. |
| [Finding](#finding) | [C1028 v3 recovery](../../claims/Yin_C_G1028_v3.md#precision) | I checked the integral proportionality and the residue of the recovered quotient. |
| [Finding](#finding) | [C1028 v3 orders](../../claims/Yin_C_G1028_v3.md#period) | I checked the forced cyclotomic factors and order ratios used in the v5 cover. |
| [Finding](#finding) | [C1028 v3 decision](../../claims/Yin_C_G1028_v3.md#decision-compression-at-the-same-prime) | The selected argument supplies the finite compression for the same prime. |
| [Finding](#finding) | [C1028 v4 width](../../claims/Yin_C_G1028_v4.md#subsum) | I compared the unit norm argument in (8) with the cuts of the labelled relation. |
| [Finding](#finding) | [C1028 v4 finite bounds](../../claims/Yin_C_G1028_v4.md#statement) | I checked the power degree and sparse relation hypotheses used in v5. |
| [Finding](#finding) | [C1028 v4 common factor](../../claims/Yin_C_G1028_v4.md#common) | I checked the small determinant certificate for the residue classes. |
| [Finding](#finding) | [C1028 v4 multiplicities](../../claims/Yin_C_G1028_v4.md#multiplicity) | I checked the distinct residue argument used to count reduced roots in v5. |
| [Finding](#finding) | [C1028 v4 cosets](../../claims/Yin_C_G1028_v4.md#coset) | I checked the proper subsum shared by the exceptional cosets. |
| [Finding](#finding) | [C1028 v4 determinant](../../claims/Yin_C_G1028_v4.md#norm) | I checked the joint bound for the exceptional points used in v5. |
| [Finding](#finding) | [C1028 v4 decision](../../claims/Yin_C_G1028_v4.md#decision-multiplicities-and-cosets) | I checked the selected support for the finite inputs to v5. |
| [Finding](#finding) | [C1028 v1 measure](../../claims/Yin_C_G1028_v1.md#statement) | I checked the joint height and the orbit estimate used in v5. |
| [Finding](#finding) | [C1028 v1 height](../../claims/Yin_C_G1028_v1.md#height) | I checked the simple pole class and scope of the inherited lower bound for the measure. |
| [Finding](#finding) | [C1028 v1 records](../../claims/Yin_C_G1028_v1.md#support) | I checked only the strict record reduction at the start of this section. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, irreducibility, reciprocity and the degree of every positive power. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17)–(19) at a hypothetical degree drop, including equality of the measures. |
| [Finding](#finding) | [C901 v624](../../claims/Yin_C_G0901_v624.md#excess) | I checked the two nonnegative parts of (7) and the field dependence of the estimate. |
| [Finding](#finding) | [C944 v5 roots](../../claims/Yin_C_G0944_v5.md#minor) | I checked the general sum of root heights with multiplicity and the constant case. |
| [Finding](#finding) | [C944 v5 bases](../../claims/Yin_C_G0944_v5.md#discriminants) | I checked (5) for arbitrary fractional generators and the power basis substitution. |
| [Finding](#finding) | [C944 v5 decision](../../claims/Yin_C_G0944_v5.md#decision-projective-ramification) | I checked the selection of the two general calculations within the projection argument. |
| [Finding](#finding) | [Discriminant normalization](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I checked the relative discriminant tower factor in the basis argument. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and natural logarithm conventions. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction after removing central zeros. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the centered formula (1.2) and the boundary argument despite the electronic display issue. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked primitive leading coefficients, degree normalization and extension invariance. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked integer orders, residue degrees, prime norms and local weights. |
| [Finding](#finding) | [Gent21](../literature/Gent21/Yin_U001.md#normalized-algebraic-square-norm) | I used the equal extension count in Lemma 7.2 for embedding averages. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the splitting field and conjugate orbit statements at their recorded depth. |
| [Finding](#finding) | [Len99a](../literature/Len99a/readme.md#yins-inspected-author-copy) | I checked the recorded statement locator for the gap method on printed page 270. |
| [Finding](#finding) | [AD22](../literature/AD22/Yin_U001.md#lacunary) | I compared the sum over cuts in the proof of Proposition 3.3 with the local argument. |
| [Finding](#finding) | [EPF26](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | I checked the attribution of simultaneous approximation and verified the strict cube estimate locally. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked the statement and scope of Corollary 2 for individual primitive minimal polynomials. |
| [Finding](#finding) | [Eve99](../literature/ND26/Yin_U005.md#nd26-u005-mann) | I checked the rational order relation with repeated roots and the scope of the attribution to Mann. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the exact strict multiplicative threshold on page 169. |
| [Finding](#finding) | [Smy71 endpoint](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) | I checked the separate constant case of the coefficient lemma. |
| [Finding](#finding) | [ND26 Theorem 2.1](../../literature/pdf/ND26--hexagon-v1.pdf#page=6) | I checked the definitions on page 5 and the rendered statement, quantifiers and parentheses on page 6. |
| [Finding](#finding) | [ND26 two steps](../../literature/pdf/ND26--hexagon-v1.pdf#page=8) | I compared the tests on pages 8–9 with the transcription and the use in Lemma 2.3. |
| [Finding](#finding) | [ND26 exponent](../../literature/pdf/ND26--hexagon-v1.pdf#page=10) | I checked the elimination weights and the rendered choice of exponent in the proof. |
| [Finding](#finding) | [ND26 U001](../literature/ND26/Yin_U001.md#nd26-u001) | I checked (2.1), its weights and the full field error. |
| [Finding](#finding) | [Local losses](../literature/ND26/Yin_U001.md#charts) | I checked the one-step truncation at finite primes and the archimedean contribution. |
| [Finding](#finding) | [Covering bound](../literature/ND26/Yin_U001.md#approximation) | I checked the sufficiency of the alternative radius for the height of the auxiliary number. |
| [Finding](#finding) | [Witt application](../literature/ND26/Yin_U001.md#witt) | I checked the two families, simultaneous tests and contradiction at the constant one. |
| [Finding](#finding) | [Elimination](../literature/ND26/Yin_U001.md#auxiliary) | I checked the strict weight margin needed on the second valuation set. |
| [Finding](#finding) | [ND26 uniformity](../literature/ND26/Yin_U001.md#conclusion) | I checked the small height and bounded parameter cases and the division yielding the cubic prime cost. |
| [Finding](#finding) | [Ser26 release](../literature/Ser26/readme.md#edition) | I matched the named files and declaration locators to the pinned release record. |
| [Finding](#finding) | [Ser26 range lemma](../../literature/pdf/Ser26/src--New--WittVanishing--Range.lean) | I read lines 320–327 for the numerical hypotheses and conclusion of `inVanishingRange_of_pow_mul_le`. |
| [Finding](#finding) | [Ser26 chain theorem](../../literature/pdf/Ser26/src--New--WittVanishing--Main.lean) | I read lines 162–169 for the parameters and quantifiers of `Atlas.exists_vanishingChain`. |
| [Finding](#finding) | [Ser26 parameters](../literature/Ser26/Yin_U001.md#parameters) | I checked the degree and discriminant threshold at depth two. |
| [Finding](#finding) | [Ser26 charts](../literature/Ser26/Yin_U001.md#charts) | I checked the width, inverse variable and multiplier conditions. |
| [Finding](#finding) | [Ser26 tests](../literature/Ser26/Yin_U001.md#chain) | I checked the order of quantifiers, weight bound, decay and final vanishing. |
| [Finding](#finding) | [Ser26 verification](../literature/Ser26/Yin_U001.md#verification) | I checked which evidence supports the mathematical transcription and which conclusions it leaves outside its scope. |
| [Finding](#finding) | [Sut26b](../literature/Sut26b/readme.md#edition) | I compared the report edition, release and separate exports through the local inspection. |
| [Finding](#finding) | [J218](../../computations/programs/Yin_J_G0218/readme.md#results) | I checked the reported theorem identifiers and the scope of the reference traversal. |
| [Finding](#finding) | [R2334](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I checked the reported verification boundary for the two intermediate declarations. |
| [Finding](#finding) | [R2334 tests](Yin_R_G2334_v1.md#the-two-tests) | I checked the specialization of the two tests and the use of empty lists. |
| [Finding](#finding) | [R2337](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I checked uniformity in the field and the inherited evidence for the two steps. |
| [Finding](#finding) | [R2337 covering](Yin_R_G2337_v1.md#simultaneous-approximation-and-the-covering-constant) | I checked the denominator threshold and the distinction between sufficiency and attribution. |
| [Finding](#finding) | [R2337 inputs](Yin_R_G2337_v1.md#finding) | I matched the preprint and the two cited source units to the recorded digests. |
| [Finding](#finding) | [R2358](Yin_R_G2358_v1.md#the-two-projections-and-the-field-term-in-4) | I checked the root count with multiplicity and the relative fractional ideal calculation. |
| [Finding](#finding) | [R2377](Yin_R_G2377_v1.md#excess-and-the-two-scales) | I compared the finite and infinite parts of the excess identity. |
| [Finding](#finding) | [R3296 limits](Yin_R_G3296_v1.md#evidence-and-limits) | I checked the unmatched earlier digest and the scope of direct inspection. |
| [Finding](#finding) | [R3296 estimates](Yin_R_G3296_v1.md#the-two-uses-of-the-integral-presentation) | I identified the direct checks of the analytic denominator and entropy comparison. |
| [Finding](#finding) | [R3297](Yin_R_G3297_v1.md#finding) | I matched the v4 input and the coverage of the finite bounds. |
| [Finding](#finding) | [R3298](Yin_R_G3298_v1.md#finding) | I checked the v3 input and coverage of both rows before common division. |
| [Finding](#finding) | [R3299](Yin_R_G3299_v1.md#finding) | I checked the v3 residue preservation and recovery of the original congruence. |
| [Finding](#finding) | [R3300](Yin_R_G3300_v1.md#finding) | I checked the v5 input, common denominator, finite cover and absolute constants. |
| [Finding](#finding) | [R3301](Yin_R_G3301_v1.md#finding) | I checked the v5 input, final estimates and inherited limits. |
| [Finding](#finding) | [R3288](Yin_R_G3288_v1.md#finding) | I matched the v1 input and inspected the record reduction. |
| [Finding](#finding) | [R3289](Yin_R_G3289_v1.md#finding) | I matched the v1 input and checked the norm equality at a degree drop. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the independent coverage of C933 v35 on records and the norm descent. |
| [Finding](#finding) | [R1890 records](Yin_R_G1890_v1.md#records-and-the-variable-rank) | I compared the precise embedding multiplicities and the equal-measure case. |
