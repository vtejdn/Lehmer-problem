---
author: Yin
---

# Cancellation at splitting primes and the surviving grid modulo $5^d$

## Finding

At 2026-12-30T08:21 UTC I found the full argument of [C992 v4](../../claims/Yin_C_G0992_v4.md#statement) mathematically supported under its stated hypotheses.
This includes the quantifiers in (1) and (2), the constants in (3), the translate and its size in (4), the forced levels in (5) and the implication from (6).
The argument leaves the total derivative multiplicity uncontrolled even under (6).

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair.
I checked the entire working candidate dated 30 December 2026 with SHA-256 `841728D26B781557CF215CC85E16402E8BF520A0370DA50D2FEB554614FB3A13`.
I received the fixed object, scope, task context and applicable instructions without development dialogue or author defenses.
I formed my initial findings from the candidate and the cited mathematical sections with assessment histories and selectors withheld.
I then compared the relevant decisions, earlier findings and local source evidence at the interfaces below.
I used no parallel calculation.

### The pencil and the record hypotheses

The root formula includes the logarithm of the absolute leading coefficient and counts every conjugate with multiplicity.
Below $\log 2$ a strict minimizer has unit leading coefficient up to sign, and removing a zero root would contradict strict decrease.
Its nonzero constant coefficient has absolute value at most $\exp(\mu)<2$.
A proper factorization would give a lower degree positive competitor by additivity and nonnegativity.
For the resulting monic irreducible unit, Smyth's strict threshold applies eventually since $\exp(\mu)\to1$ and neither zero nor one is a root.
Reciprocity then gives an even degree with constant coefficient one.
If $L=\mathbb Q(\alpha^n)$ were properly contained in $K=\mathbb Q(\alpha)$, every extension of a given embedding of $L$ would have the same modulus on $\alpha$.
Thus $\gamma=N_{K/L}\alpha$ satisfies $m(P)=[L:\mathbb Q(\gamma)]m(\gamma)$ by grouping the positive logarithms over those embeddings.
The lower degree of $\gamma$ contradicts the strict record even if the measures agree.
This checks the use of (9) of C933 v35, whose mathematical text through its last sentence agrees with the digest in R1890 when terminated by one newline.

Inversion gives the bilateral trace symmetry and the product $P(X)=\prod_\alpha(1-\alpha X)$.
Its logarithmic derivative gives integral traces at positive indices, and the unit leading and constant coefficients make the finite block shift a permutation modulo $D$.
The coefficient of $X^{kT}$ for $k\ge1$ in $Y/H$ is $-d$ because $Y=gH-\sum_{j=0}^{T-1}r_jX^j$.
The constant is $-g$, which cancels the constant in $W/P$.
Thus multiplying the integral series for $L/A$ by $A$ gives an integral polynomial.
The simple roots of $P$ avoid all roots of unity by irreducibility and positive measure.
At those roots $DL=HXP'$ is nonzero, while at $\xi^T=1$ the value is $-P(\xi)Y(\xi)$.
This proves the normalized common divisor identity and counts its degree without multiplicity loss.
Summing $\xi^{k-j}$ over $\mu_T$ verifies the sign and factor $1/T$ in (7).
Rationality and cyclotomic irreducibility make the support a union of primitive orbits, closed under inversion.
The shift therefore has eigenvalues in the zero set of the integral squarefree polynomial $C$ on the contributing exponentials, proving both assertions in (8).

### Rank and the choice of primes

A torsion quotient of distinct roots would identify two embeddings on a positive power, contrary to its full degree.
Applying this also to the inverse of one root shows that the labels of C345 v264 are precisely the $g$ inverse pairs and that compression leaves degree $d$.
Changing a representative negates its vector in the rationalized multiplicative group modulo torsion.
Clearing denominators identifies independence there with the definition of $R$.
For bounded $d$ and bounded measure the root product bounds every integer coefficient, so $\mu\to0^+$ forces $d\to\infty$.
C345 v270 with ceiling one gives independence after omitting one label per block, hence $R\ge g-u$ with $u\ll(\log(3d))^{212}=o(g)$.
This implies the strict inequality even for odd $g$.
I used the proved block and rank result at the scope of R562 v270, including its reliance on the separate classical subspace exclusion.

For a fixed independent tuple a putative relation modulo $q$ gives a unit $z$ in the fixed splitting field with all conjugates bounded independently of $q$.
There are finitely many such $z$ by the degree and coefficient bounds.
Occurrence of the same $z$ for distinct primes would force $q'e_j=qe'_j$ by independence, impossible for a nonzero vector with $0\le e_j<q$.
The exceptional primes are finite, and even taking the maximum over the finitely many choices of tuple gives a threshold depending only on $P$.
For every larger pair in the statement, $\ell_1\nmid\ell_2-1$ and $\ell_2>\ell_1$ make the cyclotomic relative degree prime to both.
The norm followed by Bézout's identity preserves independence for both primes over $K_0$.

For each $q=\ell_i$ the radicals of inverse roots are obtained by inversion and multiplication by $\mu_q$.
The indicated fields are splitting fields in characteristic zero, also over the intermediate bases used for the relative groups.
If a nonzero linear form vanished on the projection to the independent coordinates, the entire relative group would fix the associated radical monomial.
Its membership in the fixed field $K_0$ would contradict independence on taking the $q$-th power.
The image thus has dimension at least $R$, and killing the $|I_i|$ coordinates leaves a nonzero vector.
The two relative degrees are coprime prime powers, so the tower lower bound and the spanning upper bound give their product for the compositum degree.
Restriction is injective and both groups have this same order.
This realizes both vectors in one automorphism fixing $K_0$.

For each fixed pair Chebotarev gives positive density $|[\sigma]|/[\Omega:\mathbb Q]$ and permits all the finite exclusions.
If a prime above $p$ has arithmetic Frobenius $\rho^{-1}\sigma\rho$, its image under $\rho$ has Frobenius $\sigma$ by conjugating the residue identity.
Inverting a geometric class gives the same density.
Thus the same reduction sends the roots and $\mu_{\ell_1\ell_2}$ into $\mathbb F_p$ with distinct reductions within each set.
For either $q$, dividing the Frobenius identity for the unit radical by its reduction proves (9).
A nonzero coordinate forces the full $q$-part of $p-1$ into the corresponding order, even when $q^2\mid p-1$.
The Vandermonde system on all $d$ distinct reductions proves that $T$ is exactly the least common multiple of the orders.
Consequently $\gcd(T,(p-1)/q)=T/q$ for both primes.
Monic division gives $\alpha^T-1\in p\mathbb Z[\alpha]$, and its nonzero norm lies between $p^d$ and $2^d\exp(T\mu)$ in absolute value.
This gives $T\mu\ge d\log(p/2)$.

Each centered partial trace is even in its index, has $T/\ell_i$ as a period and starts at $2|I_i|<p/2$.
Their sum starts at $d$ and has absolute value at most $p-1$.
Its difference from the centered total is a multiple of $p$ of absolute value less than $2p$, including at the possible singleton $T/2$.
The two geometric sums restrict the support to grids of sizes $T/\ell_i$ with intersection of size $T/(\ell_1\ell_2)$, proving (2).
For every sufficiently large odd prime $\ell_1$, each prime divisor of $\ell_1!-1$ exceeds $\ell_1$ and at least one differs from one modulo $\ell_1$ since the product with multiplicities is $-1$ there.
Taking $2/\ell_1<\varepsilon$ before choosing $p$ gives (1) with strict inequality.
No uniform density in a varying extension is required.

### The local components and the two bounds on the period

In a finite residue field containing the roots, the fifth power permutes the roots of a given order with their multiplicities.
Each $f_h$ is therefore defined over $\mathbb F_5$ and the different $f_h$ are coprime.
The corrections to the monic lifts are determined modulo each whole $f_h$, and the degree bound below $d$ makes the resulting identity exact modulo five.
This works for repeated roots within a factor.
The reciprocal polynomial of $P_{[h]}$ has constant one and gives integral power sums at positive indices by logarithmic differentiation.
The unit constant of $P_{[h]}$ extends the recurrence backwards.
The product of the other lifted factors has a polynomial inverse modulo $P_{[h]}$ because its multiplication matrix is invertible modulo five.
The resulting projections preserve congruences, so a period of the sum is a period of each component.

The initial value $d_h$ satisfies $0<d_h<5^d$ even when $5\mid d_h$.
If $h\nmid u$, the operator $E^u-I$ is invertible on this component and cannot kill it at precision $d$.
Conversely $5^s\ge d$ absorbs every multiplicity in $(X^h-1)^{5^s}$ modulo five.
Successive fifth powers of the resulting matrix lift the identity one digit at a time.
This proves the least periods $h5^{a_h}$, the least common multiple formula and $a\le s+d-1$.
Two distinct inverse orbits of length $b$ cost $2b$ roots and contribute orders dividing $5^b-1$.
On a self-inverse orbit away from $\pm1$, inversion is a nonidentity involution commuting with a cycle, hence the half-turn on an orbit of length $2b$.
Its orders divide $5^b+1$.
Counting each length once per sign costs at most $d$ roots in total, and $\pm1$ contribute at most two to the least common multiple.
The remaining product of $1+5^{-b}$ is bounded by $\exp(\sum_{b\ge1}5^{-b})=\exp(1/4)$, as in (3).

### The lower bound at five

Weighting the $d$ period differences by the coefficients of $P(X)/(X-x)$ kills every other conjugate and leaves $P'(x)(x^T-1)$.
At a closest $\omega$, maximality gives $v(x-\eta)\le v(\omega-\eta)$ for each other grid point, also in a tie.
The sum of these latter valuations is $v(T)=a$ by the derivative at $\omega$.
Thus $d-a\le v(P'(x))+\delta$ and $v(P(\omega))\ge\delta$.

For a prime-to-five root $\tau$, the lifted factor of its residue minimal polynomial also vanishes at $\tau^5$.
After dividing any nonzero remainder by its common coefficient power of five, the reduction has degree below the common residue degree and vanishes at neither residue.
This gives integral valuations in $\mathbb Z_5[\tau]$ and equality at the two Frobenius conjugates, with a zero remainder giving infinity at both.
For $\omega=\tau$ the integral difference quotient now yields $v(P(x^5))\ge\delta$.
For $\omega=\tau\theta$ with $\theta$ of order $5^j$ and $j\ge1$, the geometric sum and $\Phi_{5^j}(1)=5$ give $v(\theta'-1)=1/\varphi(5^j)$ for every primitive $\theta'$.
The nonzero remainder after division by $\Phi_{5^j}(1+Z)$ has term valuations with distinct fractional parts, so its minimum is unchanged on replacing $\theta$ by $\theta'$.
The exponent $1+5^{j-1}$ is prime to five even at $j=1$.
This permits $\theta'=\theta\xi$ with $\xi$ a nontrivial fifth root and gives $v(P(\xi x))\ge\delta$.

The full degree of $x^5$ and $m(P_5)=5\mu>\mu$ ensure that $F=PP_5$ is monic, integral and squarefree.
The integral difference quotients give $v(P_5'(x^5))\ge v(P'(x))$.
In the wild case differentiation of $\prod_{\eta^5=1}P(\eta X)=P_5(X^5)$ gives exactly
$$
v(P'(x))+\sum_{\eta^5=1,\ \eta\ne1}v(P(\eta x))=1+v(P_5'(x^5)).
$$
The term for $\xi$ is at least $\delta$ and all the others are nonnegative.
In both cases $v(F'(x^5))\ge d-a-1$.
The $d$ roots $x^5$ are distinct, and the valuations at all other roots are nonnegative.
Since the discriminant is a nonzero integer, $\log|\operatorname{disc} F|\ge d(d-a-1)\log 5$.
Orthogonalizing the Vandermonde rows bounds the determinant by the product of their lengths, giving the squared bound $(2d)^{2d}\exp(2(2d-1)6\mu)$.
Division by $d\log 5$ gives exactly
$$
a\ge d-1-\frac{2\log(2d)+12(2-1/d)\mu}{\log 5}.
$$

### Surviving roots and the derivative

When $a\ge1$, (7) would give period $T/5$ if every active root had order dividing $T/5$.
Multiplying an active root of order $h5^a$ with $5\nmid h$ by an element of $\mu_{5^{a-1}}$ preserves its order, including for $a=1$, so cyclotomic irreducibility gives the complete translate.
For $\mu\le M$ the preceding inequality gives $5^a\ge 5^d/(20d^2\exp(24M))$.
Substituting its square root into the bound for $N$ yields $T\le 2\sqrt{20}\exp(1/4+12M)d(5^a)^{3/2}$.
Both estimates in (4) follow after division of $5^a$ by five, and the upper and lower bounds on $T$ give $\log T\asymp_M d$.

For $5\nmid k$, separability at order $k$ and the characteristic-zero quotient of the two substituted cyclotomic polynomials give $\bar\Phi_{k5^j}=\bar\Phi_k^{\varphi(5^j)}$ for $j\ge1$.
Thus every factor with $k\ne h$ acts invertibly on $U_h$.
For $j>s$, writing $B=E^{h5^{j-1}}=I+5V$ gives $\sum_{i=0}^4 B^i\equiv5I\bmod25$ since $\sum i=10$.
After removing the invertible factors for proper divisors of $h$, each high level contributes five times an automorphism commuting with $E$.
If one such level through $a$ were missing, $C(E)$ would have at most $a-s-1$ such factors at $h$.
Multiplication by the missing low factors, the complementary nonnegative power of five and the quotient of the commuting automorphisms would give $E^{h5^{a-1}}-I$ on $U_h$.
This also works for $a=s+1$ with zero high factors.
Projection of (8) would contradict the least period for any $a_h=a$.

The forced sets for different $h$ are disjoint and contribute $\varphi(h)(5^a-5^s)$ each, giving (5).
Their totient sum over $h$ is at most $N$.
Under (6) the inactive fraction is at most the normalized deficit plus $5^{s-a}=O_M(d^3/5^d)=o(1/\log T)$.
This estimate is uniform over the allowed integral lifts at five regardless of their size.
The translate alone accounts for $1/(5N)$ of the grid.
On the splitting side, taking $\varepsilon\to0^+$ after the rank threshold gives the stated possibility $t/T\to1$ along a hypothetical shrinking sequence.

On the grid $\partial H=-T$ gives $\mathcal J(\xi)=TP(\xi)L(\xi)$, and at a root of $P$ the factors in $-L\partial A$ are nonzero.
The product rule extracts $G^2$ and leaves the residual orders in the sum.
The proof gives neither (6) on general shrinking records nor control of that residual sum or a small upper bound for $m(B_\pm/G)$.
This finding addresses the intermediate claim alone.

### Source evidence

I accept the statements at the editions and scopes bound below from the recorded primary-source inspections.
Den09 supplies the root convention, with the separate normalized-height issue excluded.
Mil22 applies to positive cyclotomic orders over $\mathbb Q$ and separable splitting polynomials over characteristic-zero fields.
KW22 is used for one finite Galois extension of number fields at a time with base $\mathbb Q$.
Hun74 supplies the fifth-power action over the prime field inside a finite extension.
The Kummer references identify the method only, since the argument proves the needed projection and compositum degree directly.
I did not inspect private originals, re-audit external proofs or repeat the full antecedent group classification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0992_v4.md#origin) | I checked how division in the trace pencil leads to the question about lost grid points. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0992_v4.md#statement) | I checked the hypotheses, all lift conventions, prime quantifiers, inequalities (1)–(5) and the uniform implication from (6). |
| [Finding](#finding) | [Pencil](../../claims/Yin_C_G0992_v4.md#pencil) | I checked trace integrality, the formal series, the common divisor, Fourier inversion and the integral annihilator in (7)–(8). |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0992_v4.md#rank) | I checked the reduction to inverse pairs, the rational rank and the eventual strict threshold. |
| [Finding](#finding) | [Radicals](../../claims/Yin_C_G0992_v4.md#radicals) | I checked the finite exceptional set, norm descent, both projections and their simultaneous realization. |
| [Finding](#finding) | [Split primes](../../claims/Yin_C_G0992_v4.md#split) | I checked the choice of a common prime above each selected rational prime, (9), the exact period, the norm and the centered lift with its two supports. |
| [Finding](#finding) | [Components](../../claims/Yin_C_G0992_v4.md#components) | I checked lifting with multiplicities, integral bilateral traces, projections and exact least periods. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0992_v4.md#orders) | I checked the inverse orbit count and the constant bounding the prime-to-five part. |
| [Finding](#finding) | [Contact](../../claims/Yin_C_G0992_v4.md#contact) | I checked (10)–(13), including ties, Frobenius transport and wild orders starting at five. |
| [Finding](#finding) | [Discriminant](../../claims/Yin_C_G0992_v4.md#depth) | I checked the powered minimal polynomial, the loss of one valuation unit, all derivative contributions and the constants in (14). |
| [Finding](#finding) | [Translate](../../claims/Yin_C_G0992_v4.md#grid) | I checked the full five-part, order preservation, the endpoint and both uniform size estimates. |
| [Finding](#finding) | [Levels](../../claims/Yin_C_G0992_v4.md#levels) | I checked the omission argument on each maximal component, disjoint primitive counts and the asymptotic implication. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_G0992_v4.md#limits) | I checked the product rule, the exact translate fraction and the limits of both constructions. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all integer competitors, reciprocity and the degree of every positive power. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding multiplicities and equality case in (17)–(19) as used by the record argument. |
| [Finding](#finding) | [Labels](../../claims/Yin_C_G0345_v264.md#labels) | I checked the class product and identification modulo torsion for reciprocal units. |
| [Finding](#finding) | [Block theorem](../../claims/Yin_C_G0345_v270.md#statement) | I used the proved bound on the number of blocks and independence at fixed measure ceiling one. |
| [Finding](#finding) | [Signed relations](../../claims/Yin_C_G0345_v270.md#rank) | I checked how omission in each block gives a rationally independent subset for any representatives. |
| [Finding](#finding) | [Precision convention](../../claims/Yin_C_G0147_v195.md#minimum) | I compared the lattice parameters and the first high index for prime five and rank equal to the degree. |
| [Finding](#finding) | [Local action](../../claims/Yin_C_G0147_v195.md#local) | I checked the coprime lifts and high-level action on the full primary module, including repeated reductions. |
| [Finding](#finding) | [Congruence context](../../claims/Yin_C_G0345_v999.md#congruence) | I compared (4) with the binomial of sign minus one and its symmetric numerator. |
| [Finding](#finding) | [Pencil context](../../claims/Yin_C_G0992_v1.md#statement) | I compared the trace and Gaussian polynomial definitions in (1)–(3). |
| [Finding](#finding) | [Grid context](../../claims/Yin_C_G0992_v2.md#statement) | I compared the definitions of the derivative, lost roots and total multiplicity at the least period. |
| [Finding](#finding) | [Fourier context](../../claims/Yin_C_G0147_v190.md#atomic) | I compared the finite periodic Fourier argument and annihilator necessity only. |
| [Finding](#finding) | [Radical context](../../claims/Yin_C_G0345_v768.md#fields) | I compared the multiplier pairing and checked the replacement of rational primes by units directly. |
| [Finding](#finding) | [Derivative context](../../claims/Yin_C_G0904_v303.md#support) | I checked the specialization of (6) to the period polynomial by isolating one root. |
| [Finding](#finding) | [Determinant bound](../../claims/Yin_C_G0904_v55.md#index) | I checked (4) with degree $2d$ and total logarithmic measure $6\mu$. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | The independent finding covers (9) of C933 v35, including equality in the descent. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | The fixed review covers the uniform block count and the signed rank argument at the stated classification interface. |
| [Finding](#finding) | [R1469](Yin_R_G1469_v1.md#finding) | The fixed review includes the integral action with repeated residue roots in C147 v195. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, section 1, pages 1–2, gives the natural logarithm and the full coefficient and root formula. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The published theorem on page 169 gives positive reciprocity below the strict multiplicative threshold for the record root. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | The inspection of pages 169–175 addresses the endpoint qualification and its scope for the theorem. |
| [Finding](#finding) | [Cyclotomic irreducibility](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | Theorem 5.10 on pages 83–84 gives complete primitive orbits over the rationals for every order used here. |
| [Finding](#finding) | [Splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | Proposition 3.2 and Theorem 3.10 on pages 42 and 44–45 give the relative group orders and fixed fields. |
| [Finding](#finding) | [Chebotarev](../literature/KW22/Yin_U001.md#kw22-u001) | The first display on page 1 of arXiv v2 counts unramified primes for a fixed class, giving positive density after the finite exclusions. |
| [Finding](#finding) | [Finite fields](../literature/Hun74/Yin_U006.md#hun74-u006) | Chapter V, section 5, Lemma 5.5 and Proposition 5.10 on pages 279–281 justify the prime-field Frobenius convention. |
| [Finding](#finding) | [Mil22 edition](../literature/Mil22/readme.md#editions) | I checked the Kea Books pagination for the statements used and treated Remark 5.32 on pages 97–98 as attribution. |
| [Finding](#finding) | [PST21 edition](../literature/PST21/readme.md#edition) | The author preprint identifies the cited Theorem 1.1 for attribution. |
| [Finding](#finding) | [Kummer context](../literature/PST21/Yin_U001.md#division-fields) | The source note distinguishes independent generators and the positive level on page 5 from its displayed rank-one specialization. |
