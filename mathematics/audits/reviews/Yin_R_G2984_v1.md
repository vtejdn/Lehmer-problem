---
author: Yin
---
# Late power sums, reciprocal sums and strict records in C1006 v2

## Finding

At 2026-12-30T23:36 UTC I completed an isolated independent review for Sheng Yin of the entire working [C1006 v2](../../claims/Yin_C_G1006_v2.md#statement) with file SHA-256 `526D5255C3C3D8003677979A8C5999A278A728354EDA8368C64F6C6D4ED495D5`.
I found no mathematical gap in (1)–(6), the converse with supplied Salem numbers or the stated limits.
This finding covers the intermediate claim at those bytes and supplies no Task verdict.

I was a fresh-context agent with no role in developing the proof.
The assignment supplied the fixed candidate, review questions, project context and adoption metadata for earlier work.
I formed my initial findings from the candidate and the cited mathematical sections with assessment history and selectors excluded.
I then compared the fixed input decisions, the relevant portions of their selected reviews and the local source evidence with the uses below.
I used no development dialogue, author defense or prior verdict on this candidate.

### Observation blocks and rational filling

For constant term one, the leading coefficient has modulus equal to the product of the nonzero parameter moduli.
Combining its logarithm with the contributions of their reciprocals gives exactly the sum of the positive logarithms in the statement.
Zero padding preserves that sum and every positive power sum.

The budget gives $s\log(2M)=o(M)$ and $\sigma=o(1)$.
A hole in the first $2s+1$ places of a block of length $4s+2$ leaves the next $2s+1$ places after it observed, even at the last possible hole position in that first part.
After shifting the row offsets to start at zero, two columns using the same node are proportional, and a zero node contributes a zero column.
Thus each surviving term pays at most $3M\sigma$ in logarithmic growth over all its node columns together.
The logarithm of $d!(s+1)^d$ is $O(\Lambda)$ for $d\le s+1$.
At size $s+1$ an error column forces an integral determinant of modulus below one.

The selected rows of a maximal nonsingular minor span the row space, so the signed minors with an extra column give a relation on every row.
Trimming leaves $l_0+d\le s$, $n\le M+3s+1$ and all windows through $n+s+d$ in the first run.
Rank zero permits a coordinate relation.
The first $s$ small values of $F(E)Y$ control its generating numerator of degree below $s$.
Inverting the denominator costs at most $\binom{j+s-1}{s-1}e^{j\sigma}$ per coefficient through $3M$, with logarithm $O(\Lambda)$.
This avoids repeated multiplication of an error by the coefficients of $F$.

At each hole in the retained interval the preceding $d$ terms are observed and $j-d\ge n$.
Subtracting the relation for $Y$ costs at most $\rho^M e^{O(\Lambda)}$ after division by $F_d$.
The common denominator divides $F_d$, so $F_d F(E)U$ is integral and has modulus below one on every complete window.
The two nonzero end coefficients give a unique bilateral rational continuation for $d>0$.
For $d=0$ the filled interval vanishes, and for $s=0$ all observed integers vanish directly.

### The two determinants and continuation to earlier indices

For the minimal bilateral annihilator $f$ the shift is invertible, so $f(0)\ne0$.
When $b>0$, $l_0+b\le s$ puts the first square inside the original run, and the final run gives $q\ge2M-7s-2\ge M$ eventually.
A rational dependence in $H_0$ would vanish on $b$ consecutive rows and hence everywhere by the recurrence in both directions, violating minimality.
The column shift gives $H_q=H_0T^q$ even for repeated characteristic roots.
Each of the $2^b$ mixed determinants still uses the same rows and observed entries, so (7) bounds the full coefficient length in (9) by $e^{O(\Lambda)}$.

The multiplication determinant modulo $W^q-X$ gives $a^q\prod_\gamma(X-\gamma^q)$ up to sign over characteristic zero.
After reduction at any prime, the nonzero reduction of $af$ has only constant-field algebraic roots, which cannot satisfy $W^q=X$ for transcendental $X$.
This proves primitivity even at primes dividing $q$ and with collisions of powered values.
Consequently $a^q$ divides $\det H_0$.
The polynomial $D_q$ has nonzero constant term, and its boundary logarithmic mean is at most $\log\|D_q\|_1$ even with circle zeros.
This gives $q\,m(af)\le m(D_q)=O(\Lambda)$, forcing $a=1$ and then $|f(0)|=1$.
Balance of positive and negative logarithms gives the two-sided root bound, and the observed initial integers now extend integrally backwards as well as forwards.
For $b=0$ the sequence is zero.

The first $b+s$ differences used at infinity end at $n+b+s-1\le3M$.
Multiplication by $fG$ and division on the selected circle cost $e^{O(\Lambda)}$ in total, since the $f$ roots stay a fixed distance outside and the $G$ factors cost at most $O(s\log(s+1))$ in logarithm.
From $L_n=zL_{n-1}-U_{n-1}$ the coefficient at degree $h-1$ is $-U_{n-h}$.
The interior nodes give only negative powers on the circle, while each exterior node contributes $-y_i^{n-h}$ at that degree.
For $h=n-j$ the worst extraction loss is bounded by $v_0^{-M}e^{O(s+1)}$.
Thus $\rho<v_0$ controls all earlier indices, and $s v_1^n$ controls the discarded tail on the later interval.
Integrality gives $U_0=t$ and restores every observed $S_j$ before $n$, using the additional $s v_1^M$ there.

### Finite recovery and matching

Formal differentiation gives $j!w_j\in\mathbb Z$ by induction since $(j-1)!$ clears every earlier denominator.
Through $t+b\le2s$ the logarithmic difference costs at most $(t+b)e^{-cM}$ in coefficient length.
Exponentiation and multiplication by $B_v$ preserve exponential decay after decreasing $c$.
Since $\log((t+b)!)=O(\Lambda)$, this forces every coefficient from $t+1$ through $t+b$ to vanish.
The degree $t$ coefficient survives because $v_0^t=e^{-o(M)}$.
The two rational series then agree through degree $t+b$, exactly the upper bound for the numerator degree after clearing $B$ and $R_bf$.

At $1/x$ the term $m_x xz/(1-xz)$ has residue $-m_x/x\ne0$, and other distinct parameters are regular there.
Hence $f(x)=0$ and the exponent $t$ in $R_tB\mid f^t$ accommodates every multiplicity.
Monic division over the rationals and Gauss's lemma give integral factors with constant terms dividing a unit.
For $t=0$ the rational identity gives vanishing positive moments and all omitted nodes have modulus below one.

Along the monic interpolation a root of modulus at least four would require $2^{-t}\le e^{-cM}$.
For smaller roots the factor $4^t$ is absorbed in $e^{cM/2}$, giving the fixed disk cover of radius $\eta=e^{-cM/(2t)}$.
Small disjoint circles around the distinct roots at each parameter avoid the other components and admit strict Rouché comparison for nearby parameters.
Their counts exhaust the degree, so component counts stay constant even for touching disks or repeated roots.
A chain uses at most $t$ disks, giving matching distance $2t\eta$ and measure error $2t^2\eta$ by the Lipschitz bound.
For $t>0$, $M/t$ dominates $\log M$, so this error beats every fixed negative power of $M$.

### Obtaining and extending the observations

In (3) the sign of $A(1)$ and the nonzero integer $P(1)$ give (12) and force $D\to\infty$.
The real stable bound applies with hyperbolic parameter $\operatorname{arcosh}\lambda$ and both delays positive.
For strict records, finiteness at bounded degree forces $N\to\infty$, and a proper factor of positive measure would violate the strict decrease.
The reciprocal unit conclusion of C933 v35 applies below the Smyth threshold, giving $P(1)\ne0$ by irreducibility and positive measure.

Under the provisional sparse-count assumption for records, take $D=N$ and both delays zero.
Then padding supplies the powers of $z$ in the reversed product and $\deg Q<N$ gives $W(0)=0$.
In both cases the small factors on the disk of radius $h_0$ have ratio at most $(u+h_0)/(1-u h_0)<1$.
The $r=o(D)$ exceptions cost only a fixed factor each since $|a_i|\le2$ eventually.
The binomial ratio is uniformly bounded for all positive $k$, and the estimate uses no real-node inequality from C980 v15.
The choices of $\delta$ absorb $2j h_0^{-j}$ for $j\le3M$ and give $D u^M+e^{-aD/2}\le\rho^M$.
For $k>0$ the $k$ binomial parameters contribute exactly $T_j$ by summing the roots of unity and cost only $\log\lambda$ in $\sigma$ when included.

Since $(r+L)L=o(D)$, we have $KL=o(D)$ and $K/(r+L)\to\infty$.
Thus adjoining $k\le K$ nodes fits the degree budget, while for $k>K$ omitted multiples have spacing at least $2r+2$ eventually.
Both choices give $\Lambda=o(M)$, including the case of no retained nodes.
All fixed radii and the ratio $M/D$ in the limit can be chosen in terms of $u$ alone.

Subtracting the recovered powers gives (14) also below $M$ at every available index.
At available indices from $J_0$ onwards the integer difference has modulus below one.
For $1\le j<J_0$, every tested prime gives $J_0\le pj=O_u(L^3)\le3M$ eventually.
If $K<k\le3M$, removing primes dividing $k$ costs only $\log(3M)$ in the logarithm of their product, and $j<k$ ensures the remaining indices are available.
For $k>3M$ no index is lost.
At modulus one the main term on $(L^2,2L^2]$ is at least $L^2/\log(2L^2)$ and the combined error is $O(L^2/(\log L)^2)$.
The remaining prime product has logarithm $\gg L^2$.
In the formal product formula every divisor of $pj$ missing from the divisor sum at $j$ is a multiple of $p$.
The resulting congruence applies to $P$ and $B$ with the same change of sign, so that product divides each early $\Delta_j$ and exceeds its bound $D+1$.

The available prefix ends at $h-1$, giving the logarithmic tail bound $Dv_1^h/(1-v_1)$ in addition to the exponentially small initial cost.
Exponentiation is valid in the absolutely summable coefficient norm since every discarded modulus is at most $v_1<1$.
For $k\le K$ we have $h=3M+1$ and $r=o(D)$.
For $k>K$ we have $h\gg_u\min(k,D)$ and $r+L=o(\min(k,D))$.
These estimates absorb $D$ and $3^r$ in (15) in their respective ranges.

### Shifts and the uniform record bound

For $k\le K$ integral coefficients and the length bound below one give $P=B+R_NB$, so $B(1)=P(1)/2\ne0$.
For $k>K$ the approximation to $A$ and (12) also exclude $B(1)=0$.
Every monic irreducible factor of $B$ has multiplicative measure at most $\exp m(B)\to1$ and excludes zero and one as roots.
Smy71 therefore gives positive reciprocity for each factor, and $B(0)=1$ fixes the sign.

When $k>K$, both $k$ and $N-k-t=D+\ell-t$ are positive.
At their minimum the shifted product has coefficient $-\lambda$ or $-2\lambda$ according as one or both shifts begin there.
As $\lambda\to1^+$ the only possible nearby integer is respectively $-1$ or $-2$.
Writing $H_*=\min(k,D)$ gives $\lambda-1\le e^{-c_u H_*}$, whereas $A(1)\le2^r+o(1)$ since $r=o(H_*)$ and $A_1-1$ has exponentially small length in $H_*$.
This contradicts $2(\lambda-1)A(1)\ge1$.

The surviving identity is (16) with $t=o(D)$.
For records $t=0$ gives zero measure and $0<t<N$ gives a proper factorization.
Failure of a common eventual constant for fixed $u$ would give, for every $j$, a violation with normalized count below $1/j$, $N>j$ and both measures below $1/j$.
These choices form precisely the excluded sequence, proving the uniformity in (6) for arbitrary admissible real summands.

### Exterior roots and the Salem factor

In (3) the surviving case has $1\le k\le t\le k+r$, $t\log(D+2)=o(D)$ and $m(B)=m(P)>0$.
A positive-measure irreducible factor has degree $2\le d\le t$ and nonzero nontorsion roots, since rational roots of this monic unit polynomial can only be signs.
Vou96 gives the lower bound $2/\log^3(3d)$ for the total measure $d\,h(\alpha)$ of that factor.
The matching error is smaller than every fixed negative power of $D$, so $\log\lambda\gg1/\log^3(3D)$.
The radial margin is at least $(\log\lambda)/k$, and the mutual separation for $k\ge2$ is at least $4/k$.
This gives $k$ distinct matched exterior roots.

For a real summand with no circle zero and $K'$ disk zeros the winding number of $R_NQ/Q$ is $N-2K'$.
Each signed crossing contributes at most the multiplicity of the corresponding circle root of $P$, so $P$ has at most $K'$ disk roots by reciprocity.
Here $K'=k$, proving exhaustion and simplicity even when $P$ has multiple circle roots.
At a matched root, every other linear factor in $R_tB_v$ has modulus at least $D^{-2}$ eventually by the radial and mutual margins.
The loss $3^t D^{2(t-1)}k3^{k-1}=e^{o(D)}$ therefore preserves exponential accuracy in (17).

The squarefree polynomial on the powered roots is monic integral, so its nonzero discriminant gives Vandermonde modulus at least one.
For any two exterior powers the difference of their $i$th powers is bounded by $2i2^{i-1}e^{-c_uD}$ for $i\ge1$.
Subtracting the retained exterior row thus saves one exponential factor for each of the other $q-1$ exterior rows.
For $q\ge2$, division of the logarithmic upper bound by $D(q-1)$ leaves at most $-c_u+o(1)$ since $q/(q-1)\le2$ and $t\log(2D)=o(D)$.
This contradicts the discriminant lower bound.

Conjugation and proximity to $\lambda$ give a single positive exterior power $\tau>1$.
The $k$ simple exterior roots form the entire set of $k$th roots of $\tau$, forcing the polynomial of degree below $k$ on the residue classes to vanish identically.
Monic division by the minimal polynomial $C$ in every class gives $C(z^k)\mid B$ over the integers.
All conjugates occur among the powers, so $m(C)=\log\tau\to0$ and Smy71 gives reciprocity.
Inversion leaves only the pair $\tau,\tau^{-1}$ off the circle.
Odd degree would force $-1$ as a root, and a quadratic would give an integer trace approaching two from above.
Bounded degree cannot recur infinitely often since all conjugates eventually have modulus at most two and $\tau\to1^+$.
The quotient has no exterior or zero roots, so finiteness of the integral polynomials on its successive root powers gives a cyclotomic product with multiplicities allowed.
The exterior moduli yield $m(P)=k\log(\tau^{1/k})$, and $k\deg C\le t\le k+r$ gives the asserted restriction on $r$.

### Supplied Salem numbers and limits

For fixed $\tau,k,h$ the simple roots of $C(z^k)$ are nontorsion, so the two factors of $P$ have disjoint simple roots.
The reversal of $\theta P$ is $NP-\theta P$, giving the required reciprocal sum for $Q_\epsilon$.
The term at $N$ cancels and the coefficient at $kh>kd$ is $\epsilon d/(d+h)$.
At roots of the binomial we have $\xi P'(\xi)=-khR(\xi)$, and at roots of $R$ only the derivative term in $Q_\epsilon$ survives.
The crossing ratios for the roots of $R$ and of the binomial respectively are $\epsilon/N$ and $(1-\epsilon)/(kh)+\epsilon/N$, both strictly positive.
They exclude circle zeros of $Q_\epsilon$ and give equality of disk counts, hence exactly $k$ disk roots.

In $w=z^k$ the sole disk root is simple and real and tends to $\tau^{-1}$ by strict Rouché comparison on isolating circles.
It is positive for small $\epsilon$, and removing its binomial leaves a real stable factor of degree $D\ge k(h-1)$ with $\ell=N-\deg Q_\epsilon\ge1$.
On a fixed circle of radius below $\min(u,\tau^{-1/k})$ the limiting reversal $z^{kh}C(z^k)$ has exactly $kh$ interior zeros.
The strict comparison for small $\epsilon$ counts padding as well, leaving at most $kd$ parameters above $u$, of which $k$ belong to the binomial.
For each prescribed pair $d,k$ the ratio $k(d-1)\log(k(d+h)+2)/(k(h-1))$ tends to zero as $h$ grows.
Choosing it below $1/j$ with $h> \max(d,j)$ at index $j$, then taking $\epsilon$ small enough also for $|\lambda_\epsilon-\tau|<1/j$, proves (4) with the prescribed $k$.
The exterior roots of $P$ give exactly $\log\tau$ as total measure.

The example $1+2^{-M^2}$ meets the budget and the observation tolerance by the displayed exponential estimate and remains rational and nonintegral.
Recovery concerns a nearby integral polynomial on the selected sublist.
The converse presupposes Salem numbers approaching one, and (6) bounds a count while leaving cancellation in the power sums open.

### Source scope

I found the cited source evidence adequate for these uses.
I accepted the stated inputs at the inspected editions and passages in the bindings below and checked the local adaptations directly.
Ked07 and Vou96 supply statement-level inputs, and the retained Smy71 inspection covers its main proof including the endpoint qualification.
I used the local inspections without undertaking new reviews of the original source proofs.
The formal recurrence, monic factor argument, row subtraction estimate and bounded-power argument are justified in the candidate at their actual scope.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1006_v2.md#origin) | I checked the comparisons with labelled recovery and fixed degree. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1006_v2.md#statement) | I checked all three assertions, the converse, the total measure and the uniformity of the constants. |
| [Finding](#finding) | [Observed minors](../../claims/Yin_C_G1006_v2.md#minors) | I checked run length, joint node growth, rank and trimming. |
| [Finding](#finding) | [Missing observations](../../claims/Yin_C_G1006_v2.md#holes) | I checked propagation, common denominators and bilateral continuation. |
| [Finding](#finding) | [Powering](../../claims/Yin_C_G1006_v2.md#powers) | I checked both observed squares, primitivity, Jensen and integral extension. |
| [Finding](#finding) | [Laurent coefficients](../../claims/Yin_C_G1006_v2.md#circle) | I checked circle separation, coefficient signs, earlier indices and the count at zero. |
| [Finding](#finding) | [Multiplicity](../../claims/Yin_C_G1006_v2.md#multiplicity) | I checked the factorial bound, rational identity, residues and integral factors. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_G1006_v2.md#matching) | I checked interpolation, component counts and both error scales. |
| [Finding](#finding) | [Observed interval](../../claims/Yin_C_G1006_v2.md#interval) | I checked padding, uniform analytic estimates and the split at K. |
| [Finding](#finding) | [Prefix](../../claims/Yin_C_G1006_v2.md#prefix) | I checked prime exclusions, congruences, all small indices and the two tail estimates. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G1006_v2.md#shifts) | I checked reciprocity, coincident shifts, exclusion of large delays and the uniform record bound. |
| [Finding](#finding) | [Exterior roots](../../claims/Yin_C_G1006_v2.md#exterior) | I checked degree and height normalization, root counts and exponential accuracy after powering. |
| [Finding](#finding) | [Salem factor](../../claims/Yin_C_G1006_v2.md#salem) | I checked the discriminant estimate, all preimages, divisibility, degree growth and quotient. |
| [Finding](#finding) | [Calibration](../../claims/Yin_C_G1006_v2.md#calibration) | I checked the two signs, stability, padding, both delays and the order of the choices. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1006_v2.md#limits) | I checked the nonintegral example and the limits of both applications. |
| [Finding](#finding) | [C1006 v1 statement](../../claims/Yin_C_G1006_v1.md#statement) | The earlier comparison requires labels from a common integer polynomial. |
| [Finding](#finding) | [C1006 v1 powers](../../claims/Yin_C_G1006_v1.md#powers) | I checked the use of primitive powering with variable degree. |
| [Finding](#finding) | [C1004 v2 statement](../../claims/Yin_C_G1004_v2.md#statement) | The earlier statement concerns exact prefix agreement at fixed degree. |
| [Finding](#finding) | [C1004 v2 shift](../../claims/Yin_C_G1004_v2.md#shift) | I checked the companion determinant (4) and primitivity independently of fixed-degree finiteness. |
| [Finding](#finding) | [C1004 v2 congruence](../../claims/Yin_C_G1004_v2.md#classes) | I checked (5) for both integral series after negating the logarithmic derivatives. |
| [Finding](#finding) | [C980 v1 construction](../../claims/Yin_C_G0980_v1.md#construction) | I checked (1)–(2) for real stable input, positive delays and the hyperbolic parameter. |
| [Finding](#finding) | [C980 v15 moments](../../claims/Yin_C_G0980_v15.md#moments) | I checked the expansion in (8) and the separate disk estimate for complex parameters here. |
| [Finding](#finding) | [C980 v2 notation](../../claims/Yin_C_G0980_v2.md#minimum) | I checked the real reciprocal target and summand hypotheses used for counting. |
| [Finding](#finding) | [C980 v2 crossings](../../claims/Yin_C_G0980_v2.md#crossing) | I checked the inequality in (5)–(6) and equality under (7) for the calibration. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all degree competitors, irreducibility and reciprocal units below the threshold. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of the v1 preprint gives the one-variable formula with the leading coefficient. |
| [Finding](#finding) | [Smy08 U003 definition](../literature/Smy08/Yin_U003.md#smy08-salem-number) | I checked the degree and conjugate convention in the v2 preprint inspection. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | The TIFR centered formula (1.2) allows the boundary zeros in (10). |
| [Finding](#finding) | [Mas12 attribution](../literature/Mas12/readme.md#newton-identity-selected-attribution) | Problem 7(a) identifies the polynomial Newton recurrence, with the formal version derived here. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 on primitive products applies over the integers after clearing rational contents. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 in the May 2023 notes counts multiplicities under strict boundary comparison in all three uses. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked Theorem 4 on page 3 at modulus one with absolute error exponent two. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 and exclusion of zero and one in each use. |
| [Finding](#finding) | [Smy71 U001 scope](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection of pages 169–175 and the qualification on the coefficient lemma. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 in the author manuscript on pages 1 and 3–4 for the degree of the individual factor. |
| [Finding](#finding) | [Smy08 U003 rows](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the row estimate behind Section 9, (33) and the extra subtraction on the squarefree polynomial. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | The page 322 Kronecker convention allows a product with repetitions and the nonzero constant excludes zero roots. |
