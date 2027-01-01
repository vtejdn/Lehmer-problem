---
author: Yin
---

# Independent review of power trace corrections in C1021 v6

## Finding

At 2027-01-01T03:52 UTC I found no mathematical gap in the full fixed argument of C1021 v6, including the two uniform assertions and the degree-ten calculation.
I reviewed the working file `mathematics/claims/Yin_C_G1021_v6.md` with SHA-256 `E1DC9586DEBC49454246CB2C5462FA17F6DB879F2C46533EE293AD9A04BC10C8`.
I acted as an isolated Codex reviewer for Sheng Yin and had no role in developing the proof.
I formed my first findings from the candidate, the cited mathematical inputs available before the assessment histories and independent calculations.
For C399 v1 the cited proof follows its history, so I first checked the quintic and discriminant directly and then checked the cited proof passages.
I consulted the relevant fixed decisions, earlier findings and source inspections only after forming my own conclusions.
The review covers this intermediate claim and gives no Task verdict.

### Trace data and normalization

A monic reciprocal polynomial here has constant coefficient one, and positive measure excludes a root of unity by irreducibility.
For strict records the bound on coefficients at multiplicative measure at most two gives finiteness at each bounded degree.
Removing a zero root preserves the measure, and a proper factorization would give a lower-degree positive competitor by additivity and nonnegativity.
Below $\log 2$ both extreme coefficients have absolute value one, and below $\log\theta$ for $\theta^3-\theta-1=0$ with $\theta>1$, Smy71 applies to the monic irreducible minimum since its root is neither zero nor one.
This gives the asserted eventual reciprocity with positive sign.
The normalized circle mean uses the natural logarithm.
Removing powers of $X$ and applying the centered formula to the remaining polynomial gives the total root sum including $\log|a|$, multiplicities and integrable boundary zeros.

For the integral matrix of multiplication by $z^k$, the trace of the square modulo two is the sum of the squares of the diagonal entries since the off-diagonal terms pair up.
Thus $t_{2k}-t_k$ is even, while the other shifted differences require the stated parity test.
Multiplying the partial fraction sum for $W$ by $P$ gives the polynomial whose values at the roots $u=\sigma z$ are $P'(u)\sigma W$.
The first $d$ coefficients at infinity determine that polynomial because every later term gives strictly negative powers.
Conversely the omitted negative part divided by $P$ starts at order $X^{-d-1}$, so the residues of $B_e/P$ give exactly the prescribed $d$ traces.
Distinct roots and $P'(z)\ne0$ give uniqueness, also for the zero vector.
For $W=D_k(z)$ the same evaluations give the remainder of $D_kP'$.
The integral linear map to the polynomial part takes congruent vectors to congruent coefficients, giving $A_e\in\mathbb Z[X]$ and both identities in (1).
In particular $\operatorname{Tr}_{K/\mathbb Q}(yz^j)=(t_{j+2k}-t_{j+k}-e_j)/2$ is integral for $0\le j<d$, proving the pairing assertion for the entire order.

### Denominators and simultaneous minima

Put $p=P'(z)$, $A=A_e(z)$ and $\mathfrak g=(p,A)$ in $\mathcal O_K$.
At a prime with normalized integer valuation $v$, an element of $\mathcal O_K$ clears the denominator exactly when its order is at least $\max(0,v(p)-v(A))=v(p)-v(\mathfrak g)$.
This computes $\mathfrak b_e=(p)\mathfrak g^{-1}$ even above two and gives the unit ideal if $A=0$.
The product of the root differences gives $N((p))=|N_{K/\mathbb Q}(p)|=\Delta$, the absolute polynomial discriminant.

The determinant of multiplication modulo the monic $P$ is integral for integral input and diagonalizes by evaluation over the splitting field $L$.
At each prime of $L$, dividing every factor $T\sigma p-\sigma A$ by a coefficient of least order leaves nonzero polynomials modulo that prime.
Their product stays nonzero, proving additivity of the minimum order and hence the claimed identity of coefficient ideals.
The integer coefficient ideal extends to $c_e\mathcal O_L$, with $c_e>0$ since the leading coefficient has modulus $\Delta$.
For each $\sigma$ the extension of $\sigma\mathfrak g$ has norm $(N\mathfrak g)^{[L:\sigma K]}$ by the sum of all relative ramification indices times residue degrees above each prime.
The $d$ exponents sum to $[L:\mathbb Q]$, proving $c_e=N\mathfrak g$ and (2) without a maximality hypothesis on $\mathbb Z[z]$.
Only primes dividing $(p)$ can contribute to $b_e$.
A separate minimum at each such prime gives (7) as a lower bound, with no assurance of a common minimizing vector.

The actual error has modulus $|\sigma E|/2$, so the scale in $a_e$ is $2\rho$.
The product for $H_q$ has degree $d$, leading modulus $\Delta^q r^{dq}$ and roots $(\sigma E/r)^q$ with all repetitions.
Thus $m(H_q)/(dq)=d^{-1}\log\Delta+\log r+a_e$, also when $E=0$.
The circle supremum is bounded by the coefficient length and the length is at most $|a|\prod_i(1+|u_i|)\le 2^d\exp m(H_q)$ for its leading coefficient $a$ and roots $u_i$.
Subtracting the indicated terms gives (3) and its single-cost variant with the same one-sided error $\log(2)/q$.
The uniform bounds pass to minima by evaluating the upper estimate at a true minimizer and using the lower estimate at every choice.
Rational $r$ keeps the determinants, absolute coefficient values and integer contents exact before logarithms.

### Nonzero and zero vectors

For nonempty support, a prescribed trace is nonzero and $\mathfrak b_e(E)$ is a nonzero integral ideal since $E=D_k(z)-2y$.
Its norm is at least one, so $N\mathfrak b_e\ge\Delta/|N_{K/\mathbb Q}(B_e(z))|$.
Each signed truncation has length at most $\|P\|_1$ and degree at most $d-1$.
Multiplication over the $d$ embeddings gives the upper bound $(w_k\|P\|_1)^d\exp((d-1)\mu)$ for the absolute field norm of $B_e(z)$ and hence (4).

For empty support $E=0$ and $z^k$ is a unit, so the denominator of $z^k(z^k-1)/2$ has norm $2^d/N(2,z^k-1)$.
The ideal contains the nonzero principal ideal $(z^k-1)$, giving the required direction of the inequality for $\log 2-b_e$.
In C345 v730 the product of the differences of $1,X,\ldots,X^{s-1}$ on the circle has modulus at most $s^{s/2}$ by the row norms of the Vandermonde matrix.
Removing the monomial leaves degree $s(s^2-1)/6$ and a factor $(X-1)^{s(s-1)/2}$ with integral cofactor.
The disk bound and its reversal, multiplied over the original field at $X=z^k$, therefore give
\[
 0\le \log 2-b_e\le \frac{\log|N_{K/\mathbb Q}(z^k-1)|}{d}
 \le \frac{\log s}{s-1}+\frac{s+1}{3}\frac{k\mu}{d}.
\]
Nontorsion ensures nonvanishing and the full field counts each powered embedding with its extension multiplicity.
Since $k\le d$, choosing $s$ large and then $\mu$ small works uniformly, and $a_e=0$ throughout this case.

### The reciprocal family

For $n=2^m$ with $m\ge2$, the reduction $X^{2n}+1$ is separable in characteristic three and every root has exact order $4n$.
Starting from $3^2-1=8$, each squaring adds one to the two-adic order because the other factor is two modulo eight.
This gives order $n$ for three modulo $4n$, and the residues of its powers modulo eight exclude $-1$.
The Frobenius map $v\mapsto v^3$ therefore gives two orbits of size $n$ exchanged by inversion.
The signs of $\cos(n\theta)-3\cos\theta$ at $0,\pi/2$ are negative and positive, respectively.
The rational irreducible factor through an intervening circle root contains its inverse by conjugation and equals its monic reciprocal.
Gauss's lemma gives integral monic factors with unit constant terms, so reduction preserves degree and inversion.
The reduction must contain both orbits, proving irreducibility for every such $n$.

At the first positive crossing $s$ in the two-factor comparison both factors are strictly positive.
Their product decreases from one to zero while $8x^{2n}$ increases, and the reverse triangle inequalities exclude roots of smaller modulus.
Equality on the circle of radius $s$ requires both powers with exponents $n-1,n+1$ to be positive real.
Their gcd is one, so only $s$ works and $\alpha=s^{-1}$ is uniquely largest in modulus.
Transitivity transports any collision of two distinct conjugates under the same positive power to a collision involving $\alpha$, contradicting uniqueness of its modulus.
This proves degree $2n$ for every root and every positive power.

Dividing the equation for $\alpha$ by $\alpha>1$ gives $\alpha^{n-1}<6$, controlling both radii by reciprocity.
The length is eight, and $z^{2n}+1=3z^{n-1}(z^2+1)$ is nonzero since $z^2=-1$ would give $z^{2n}=1$ for even $n$.
Its absolute norm lies between $3^{2n}$ and $2^{2n}\exp(2n\,m(P_n))$ by divisibility and the triangle inequality, proving both measure bounds.

The reciprocal trace series reduces modulo two to the sum of the series for multiples of the two odd exponents $n-1,n+1$.
Each shifted window of length $2n$ meets at most three and two such multiples respectively, giving $w_k\le10$.
The factors are separable and the two copies of the common root one cancel in the power sums.
The remaining $2n-2$ distinct nonzero nodes give an invertible Vandermonde matrix on the first $2n-2$ rows.
An all-even vector would thus force every node to satisfy $\lambda^k=1$.
Including one gives divisibility by each binomial and hence $n^2-1\mid k$, impossible even at $n=4$ since $1\le k\le2n$.

If $e^{i\theta_0}$ were a root of unity, adding its inverse would make $2/3$ a rational algebraic integer.
The positive distance of $n\theta_0/\pi$ from the integers doubles whenever it is below $1/4$, so infinitely many of these powers of two satisfy $|\sin(n\theta_0)|\ge1/\sqrt2$.
Differentiating $X^{-n}P_n(X)$ and evaluating at a root gives the stated expression for $u^{1-n}P_n'(u)$.
Failure of the uniform lower bound would give roots on a subsequence with $|P_n'(u)|=o(\sqrt n)$.
The annulus bounds $|u^{1-n}|$ and $|u-u^{-1}|$, giving $u^n-u^{-n}=o(n^{-1/2})$.
Squaring and using the root equation gives $9(u^2+1)^2-4u^2=o(1/n)$.
Its four zeros $\pm e^{\pm i\theta_0}$ are simple, so along a convergent subsequence $u-w=o(1/n)$ for one such zero.
The inverse difference is also $o(1/n)$, and each power difference is bounded by $6n$ times the corresponding base difference by the geometric sum.
This contradicts $|w^n-w^{-n}|\ge\sqrt2$.
The uniform numerator bound $10\cdot8\cdot6^3$ now gives $|\sigma E|\le C/\sqrt n$ for every embedding and every choice.
All these $E$ are nonzero, so $N\mathfrak b_e\ge(\sqrt n/C)^{2n}$, proving (6) and eventual zero cost $a_e$ for each fixed $\rho$.

### Exact degree-ten check

I checked the trace substitution $P(X)=X^5 Q(X+X^{-1})$ with $Q(U)=U^5+U^4-5U^3-5U^2+4U+3$.
The reduction of $Q$ modulo two vanishes at neither zero nor one and has remainder $U$ modulo the only irreducible quadratic $U^2+U+1$, excluding every proper factorization of a quintic.
I also verified $U^{32}\equiv U\bmod Q$ over $\mathbb F_2$ and the endpoint signs $(-,+),(+,-),(-,+),(+,-),(-,+)$ in the five C399 brackets in order.
They give four trace roots in $(-2,2)$ and one above two, with the expanding root of $P$ between $117/100$ and $118/100$ by direct signs.
The negative image of $U^2-4$ at an interior embedding forces quadratic degree over the quintic field.

I inspected and ran [verify.py](../../computations/programs/Yin_J_G0225/verify.py) read-only with Python bytecode disabled, at SHA-256 `967B76DABEF4853C1AF96CE426E753005CCF95A5095DFABD8FED933DF7B2EEA8`.
Its shift subtracts the old top coefficient times the lower coefficients of the monic modulus.
Powers through index $38$ suffice for the last diagonal entry at trace index $29$.
The determinant rows represent the transpose of multiplication in the column convention.
At row $i$ only masks of size $i$ contribute, and extending by column $j$ adds exactly the number of used columns greater than $j$ to the inversion count.
Thus the in-place updates sum each signed permutation once.
The coefficients of $B_e$ use precisely the retained terms $P_{i+j+1}e_j$, and the shifted derivatives test integrality coefficient by coefficient.

Independently I used Newton sums through index $29$, sign masks, rational polynomial remainders and the Euclidean resultant recursion.
For degrees $m,n$ and nonzero remainder $R=F\bmod G$ I used
\[
 \operatorname{Res}(F,G)=(-1)^{mn}\operatorname{lc}(G)^{m-\deg R}\operatorname{Res}(G,R),
\]
which follows by swapping the inputs and evaluating at the roots of $G$.
The supports in order were `12367 246 1259 478 356 2349 28 8 5679 35679`, giving $32+8+16+8+8+16+4+2+16+32=142$ choices.
I obtained $\Delta=1332031009=36497^2$ and norm product residue $807069879$ coprime to $\Delta$.
I also interpolated $\operatorname{Res}(P,TP'-A_e)$ by exact forward differences at $0,\ldots,10$ and obtained content one for each of the 142 choices.
Any prime containing $P'(z)$ and $A_e(z)$ would contain $B_e(z)$, so its rational prime would divide both $\Delta$ and the norm product.
This independently explains the full denominator in every case.

At $k=8$ and $e_8=1$ I obtained $B_e=X+1$ and the descending coefficients of the negative resultant
\[
 (1332031009,0,-43759903,7262903,-929514,264973,-14046,1295,-113,8,-1).
\]
Its degree is at most ten by the ten linear factors, so the eleven distinct evaluation points certify the polynomial identity.
For $|T|\ge1/3$ the lower terms divided in modulus by $|T|^{10}$ have sum at most $743646186<1332031009$.
All images of $E$ are therefore strictly inside the disk and $a_e=0$ at $\rho=1/6$.

### Source evidence and scope

The cited local source inspections support the conventions and established statements at the passages bound below.
I checked the source interfaces and their application using those records, including the ideal norm formulas cited in C933 v4 and the strict threshold used in C933 v35.
I found no missing source input at this scope and performed no new audit of the original external proofs.
The earlier project findings served as checks on the cited interfaces after my independent calculations.
The J225 reference back to C1021 explains the interpretation of its arithmetic, which the verifier computes directly from $P$.

Both costs are nonnegative, so any common choice with sum tending to zero must eventually have positive support by the all-even bound.
Then $\min_{w_k>0}L_k$ from (7) is at most the chosen $b_e$ and must tend to zero, with the stated empty-set convention.
This necessary condition leaves the simultaneous choice unresolved.
The degree-ten example and the infinite family have measures bounded away from zero and establish no conclusion about existence of shrinking strict records.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1021 v6 statement](../../claims/Yin_C_G1021_v6.md#statement) | I checked the hypotheses, scales, quantifiers and all conclusions (1) through (6) and the finite example. |
| [Finding](#finding) | [C1021 v6 origin](../../claims/Yin_C_G1021_v6.md#origin) | I checked the divided trace motivation and the asserted separation of the two costs. |
| [Finding](#finding) | [C1021 v6 trace](../../claims/Yin_C_G1021_v6.md#trace) | I checked interpolation, uniqueness, congruence and the trace pairing. |
| [Finding](#finding) | [C1021 v6 ideals](../../claims/Yin_C_G1021_v6.md#ideals) | I checked the denominator, splitting field content, norms and the primewise relaxation (7). |
| [Finding](#finding) | [C1021 v6 length](../../claims/Yin_C_G1021_v6.md#length) | I checked the two length estimates, simultaneous minimization and rational evaluation. |
| [Finding](#finding) | [C1021 v6 bounds](../../claims/Yin_C_G1021_v6.md#bounds) | I checked the nonzero norm argument and the uniform all-even limit including power multiplicities. |
| [Finding](#finding) | [C1021 v6 family](../../claims/Yin_C_G1021_v6.md#family) | I checked irreducibility, all power degrees, the annulus and both measure bounds. |
| [Finding](#finding) | [C1021 v6 parity](../../claims/Yin_C_G1021_v6.md#parity) | I checked the two windows and exclusion of empty supports for every allowed exponent. |
| [Finding](#finding) | [C1021 v6 derivative](../../claims/Yin_C_G1021_v6.md#derivative) | I checked the subsequence, simple roots, both power differences and uniform consequences. |
| [Finding](#finding) | [C1021 v6 lehmer](../../claims/Yin_C_G1021_v6.md#lehmer) | I checked the degree-ten field, exhaustive norm test and witness radius. |
| [Finding](#finding) | [C1021 v6 limits](../../claims/Yin_C_G1021_v6.md#limits) | I checked the necessary condition, the empty minimum and the scope of both examples. |
| [Finding](#finding) | [G0001 continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the stated objective solely as context for the individual work. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization with the original question for all integer polynomials. |
| [Finding](#finding) | [S87 mechanism](../../strategies/Yin_S_G0087.md#mechanism) | I checked the common correction, fixed radius and normalized denominator requirement as motivation. |
| [Finding](#finding) | [C147 v193 setup](../../claims/Yin_C_G0147_v193.md#support) | I checked the integral companion matrix and the choice of prime two and exponent one. |
| [Finding](#finding) | [C147 v193 series](../../claims/Yin_C_G0147_v193.md#generating) | I checked the divided trace and logarithmic derivative with reduction modulo two. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment and the eventual monic irreducible reciprocal hypotheses. |
| [Finding](#finding) | [C901 v400 pairing](../../claims/Yin_C_G0901_v400.md#coordinate) | I checked the top coefficient pairing on the integral power basis. |
| [Finding](#finding) | [C147 v322 finite norms](../../claims/Yin_C_G0147_v322.md#places) | I checked additivity of minimum coefficient orders by reduction. |
| [Finding](#finding) | [C933 v4 extension](../../claims/Yin_C_G0933_v4.md#weights) | I checked extension of valuations, relative residue degrees and the resulting absolute norm power. |
| [Finding](#finding) | [C345 v730 estimate](../../claims/Yin_C_G0345_v730.md#statement) | I checked (1) at order one for the full norm in the original field. |
| [Finding](#finding) | [C345 v730 proof](../../claims/Yin_C_G0345_v730.md#auxiliary) | I checked the Vandermonde bound, reversal and both constants after division by the exponent of the linear factor. |
| [Finding](#finding) | [C147 v179 comparison](../../claims/Yin_C_G0147_v179.md#family) | I checked the adapted two-factor argument with coefficients three and eight in v6. |
| [Finding](#finding) | [C399 v1 input](../../claims/Yin_C_G0399_v1.md#lehmer-infinite-core-proof) | I checked the trace quintic, irreducibility and root locations. |
| [Finding](#finding) | [C399 v1 discriminant](../../claims/Yin_C_G0399_v1.md#lehmer-compact-complete-enumeration) | I compared only the polynomial discriminant with the independent calculation. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithm in v1, pages 1–2. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction including the leading coefficient and monomials. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) on pages 3–4 and the treatment of boundary zeros. |
| [Finding](#finding) | [JT26 conventions](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked Section 2 coefficient length and the order and normalization of the monic resultant. |
| [Finding](#finding) | [BGH21 orders](../literature/BGH21/Yin_U001.md#normalization) | I checked the v5 Section 2 integer prime orders, absolute norms and degree-normalized height. |
| [Finding](#finding) | [The26b degree sum](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tag 09E8 for every prime in a finite separable extension of number fields. |
| [Finding](#finding) | [Hun74 Frobenius](../literature/Hun74/Yin_U006.md#hun74-u006) | I checked Chapter V Section 5 for cubing on a finite splitting field over the prime field. |
| [Finding](#finding) | [Hun74 Gauss lemma](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 for primitive integral factors and monic normalization. |
| [Finding](#finding) | [Mil22 transitivity](../literature/Mil22/readme.md#finite-splitting-field) | I checked the orbit description in Remark 3.14 for the irreducible characteristic-zero polynomial. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the inspection scope and endpoint qualification behind the records argument. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 and the sign of reciprocity. |
| [Finding](#finding) | [J225 program](../../computations/programs/Yin_J_G0225/readme.md#files) | I inspected the shift, trace and signed determinant implementation. |
| [Finding](#finding) | [J225 reproduction](../../computations/programs/Yin_J_G0225/readme.md#reproduction) | I ran the verifier from the project root using only its native inputs. |
| [Finding](#finding) | [J225 control](../../computations/programs/Yin_J_G0225/readme.md#control) | I reproduced all 142 choices and checked the discriminant, product residue, witness polynomial and weighted sum independently. |
| [Finding](#finding) | [R1467 v1](Yin_R_G1467_v1.md#finding) | I compared the integrality and trace series check. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I compared the strict record and Smyth threshold checks. |
| [Finding](#finding) | [R0562 v1517](Yin_R_G0562_v1517.md#finding) | I compared the power basis duality calculation. |
| [Finding](#finding) | [R2860 v1](Yin_R_G2860_v1.md#finding) | I compared the reduction argument for local Gauss multiplicativity. |
| [Finding](#finding) | [R1818 v1](Yin_R_G1818_v1.md#finding) | I checked the extension calculation and the recorded Sut21c Lecture 6, pages 4–5, ideal norm evidence. |
| [Finding](#finding) | [R0562 v870](Yin_R_G0562_v870.md#finding) | I compared the auxiliary polynomial calculation and original-field multiplicities. |
| [Finding](#finding) | [R1436 v1](Yin_R_G1436_v1.md#finding) | I compared the extremal root and power separation mechanism. |
| [Finding](#finding) | [R0607 v1](Yin_R_G0607_v1.md#whole-lehmer-core-independent-finding) | I compared the quintic, root brackets and discriminant only. |
