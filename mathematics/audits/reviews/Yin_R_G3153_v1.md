---
author: Yin
---

# Independent review of the polynomial of all critical values

## Finding

I completed this independent review for Sheng Yin at 2027-01-01T03:43 UTC.
I checked the entire working version of [C1022 v1](../../claims/Yin_C_G1022_v1.md#statement), SHA-256 `85D8BEBE01FD08AD1C18738F324DD03F168F44C4ADDD442034DB4D852426655C`.
I was the isolated reviewing agent in a fresh context and took no part in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical passages of its inputs with assessment histories withheld.
I then checked the cited versions, the comparison in C426 §6 following its assessment history and the applicable source evidence.
I used no development dialogue, author defense or previous project review verdict.

I find the exact formula (1), the degree restriction (2), the sequence assertion (4) and the example (23) justified as stated.
The estimates apply to the total logarithmic measure of the entire reciprocal lift, counting repeated critical values.
By (1), a sequence with $b=n$ and positive critical sum tending to zero would produce integer polynomials of positive measure tending to zero.
The proof leaves the existence of such a sequence open and gives no lower bound for individual factors of positive measure or arbitrary integer polynomials of positive measure.
This finding covers the intermediate claim only.

### Elimination and analytic estimates

For $H=F'/b$, evaluation at the distinct roots over a splitting field of $\mathbb Q(Y)$ gives the determinant of multiplication by $H$ modulo $F-Y$.
Reversing the differences in the double product has sign $(-1)^{n(n-1)}=1$.
At every prime the reduction of $H$ is nonzero, possibly constant, and any of its roots is algebraic over the prime field.
The indeterminate $Y$ precludes a common root with $F-Y$, so multiplication remains invertible over $\mathbb F_p(Y)$ even if $F-Y$ becomes inseparable.
Thus the determinant is primitive, scaling by $b$ contributes $b^n$, and the positive leading convention changes the factors $F(c)-Y$ to $Y-F(c)$.
Each factor gives a monic reciprocal quadratic, with leading multiplier $(n/b)^n$ for the whole product.
This proves both degrees and the leading term in (1), including collisions of values and repeated quadratic roots at the endpoints.

The larger root modulus is continuous by continuity of the unordered pair of roots and equals one exactly for $y\in[-2,2]$.
For $b<n$ the leading term alone costs at least $n\log 2$.
For $b=n$, divisibility of $(n-1)a$ by $n$ permits the integer translation by $-a/n$, preserving the derivative normalization and the critical multiset.
The centered derivative coefficients give $n\mid jA_j$, equivalent to (5) even at $j=n$.

In (7) the roots at $t=0$ are simple, and a collision elsewhere in the disk would cost $n\log(1/|t|)>\mu$ at one critical point.
The disjoint root circles give local holomorphic choices by the two contour integrals.
A finite subdivision along a radius continues to work for nearby endpoints because the subsegments lie in open neighborhoods and matching simple roots agree locally at the joints.
The radial prescription therefore defines a holomorphic branch, with zero linear coefficient in $U$ by centering.
The $n$ rotated branches are distinct near infinity and a meeting would force identical branches on the connected exterior.
They exhaust every fiber there.
Equality of two images forces equality of the two outer quadratic roots $w_i^n$, hence equality of the parameters by this distinctness.
The derivative of $w^n+w^{-n}$ never vanishes there.

For $r>R$, the inequality $|y|\le 2\exp(\rho(y))$ bounds the sublevel set because $F$ tends to infinity in modulus.
Exhaustion identifies the entire equality level with the image of the circle, and the inner annulus maps to its inner side with orientation preserved.
The slice calculation is valid also for disconnected slices since only finitely many coordinate levels are tangent to the analytic regular curve.
The integral of $\overline B\,dB/(2i)$ reduces to the integral of $U_1\,dV_1$, with Jacobian $|B'|^2$.
This retains multiplicity for a noninjective polynomial weight.
Angular integration gives $\pi l r^{2l}$ per squared coefficient with its sign, and the constant term disappears.
Dividing by $\pi h r^{2h}$ and passing first to $R$ in finite subsums proves (9) without boundary convergence at $R$.

The inverse near infinity takes the large quadratic root and the normalized $n$th root.
Substitution preserves the coefficient of the logarithmic differential because exact differentials have zero residue and $W'/W$ has coefficient one at $X^{-1}$.
Differentiating $X^hW^k$ gives the factor $-h/k$ and the coefficient at index $h+k$ in $(W/X)^k$.
The omitted relative series starts at $2n$ even after taking any positive integral power, so (10) is exact at every index used.

### The two exceptional indices and descent

Below the first index $e$ outside the multiples of $d$, recursion in (7) preserves support on those multiples in every positive power of $U$.
For $j=d$ or $j=e$ the new coefficient in $U^h$ is $-hA_j/n$ because no sum of earlier positive indices reaches $j$.
For $h<e$ every subtraction clearing lower positive powers involves $\psi^{h-md}$ with $0<md<h$, whose required index $e-md$ is absent.
This verifies (11) even with intervening multiples.
For $\mu<1/100$ the separate choices $h=\lfloor j/2\rfloor$ give $|jA_j/n|\le jR^j/\sqrt{h(j-h)}\le 3\exp(1/100)/\sqrt 2<3$.
Thus the nonzero integer magnitudes are one or two, giving $e\mid 2n$ and leaving only the even case with $|u|=2$ to check for $d\mid n$.

For $d=2h$ and $|u|=2$, $s=n/h$ is integral and $-s\varepsilon=A_d$.
The two solutions $\xi,\varepsilon/\xi$ of the quadratic give (13) by the recurrence and differentiation.
The divided difference has initial polynomials $1,Y$ and the same integral recurrence, proving $F_0'/n$ integral.
The change of sign allowed at order $2n$ cannot affect a first discrepancy $k\le n$.
Since $\psi_0^h=w^h+\varepsilon w^{-h}$, that discrepancy gives a separate coefficient $-h\Delta/n$ at $w^{-(k-h)}$ alongside $\varepsilon$ at $w^{-h}$, with $k-h>h$, in the same application of (9).
By (5) for both polynomials $|\Delta|/n\ge1/\gcd(n,k)$, and $(k-h)/\gcd(n,k)^2\ge 1/(2k)\ge 1/(2n)$.
The resulting lower bound $h e^{-2\mu}/(2n)$ exceeds the available $4h\mu/n$.
Hence $F=F_0$, also immediate for $d=n$.
At $\xi^2=\varepsilon$ the divided difference equals $s\xi^{s-1}\ne0$.
Thus every critical image of $T_s$ has square $4\varepsilon^s$, with the possible extra image $T_s(0)$ from $h>1$ in the segment.
This gives zero measure or a contribution $\log(1+\sqrt2)$ from a value $\pm2i$, including the cases $h=1$ and $s=2$ in the dichotomy.

A counterexample of least degree to (2) has $0<\mu<1/100$, so the centered monomial is excluded.
When $F=G(X^d)$, distinct exponents in the derivative give integrality of $G'/q$ for $q=n/d$.
At a root of $G'$ of multiplicity $r$ the pullback contributes total multiplicity $dr$, including at zero where the extra $d-1$ is added separately.
This proves (14).
An integer $G(0)$ outside the segment costs at least $\log((3+\sqrt5)/2)$.
Otherwise $0<\mu(G)<1/100$ contradicts the linear convention for $q=1$ or minimality since both degree classes are closed under divisors.

When $e$ exists and $n$ is a power of two, $d\mid n$ and $e\mid 2n$ force $d\mid e$, a contradiction.
In odd degree the coprime integers $a=d/t$ and $f=e/t$ satisfy $f>a\ge3$, with $a$ odd and $4\nmid f$.
Each therefore contains an odd prime of $n$, excluding odd prime powers.
With just two primes they exhaust the prime support even if $t$ shares primes with $a$ or $f$.
No prime of $n/t$ divides $a+f$, proving (15).
At $d+e<2n$ any nonlinear contribution needs a nonmultiple of $d$ at least $e$ and another index at least $d$.
Only the pair $d,e$ fits in either series.
Consequently (16) gives $c_{d,e}\equiv-uv\pmod a$ since $a\mid A_e$ and $dA_{d+e}/n\in a\mathbb Z$, including the zero extension beyond $n$.
This integer is nonzero because $a>1$ is odd and $|uv|$ is a power of two.
From $af\mid 2n/t$ we get $(d+e)\mu/n<4/(100a)<1/(2(a+1))\le\log(e/d)/2$.
The only positive power of $\psi^d$ is $w^d$, so (9) gives the contradictory strict bound below one.

### Nearby indices and all later coefficients

A subsequence with $d\mu/n\to0$ forces $b=n$ eventually since otherwise $d\mu/n\ge d\log2$.
Uniformly for $0\le j\le4d$ we have $0\le j\log R\le4d\mu/n=o(1)$.
Eventually $e<2d$ and $n\ge de>4d$, so all coefficient extractions are valid.

For the single choice $B=X^{(d-1)/2}$ the indices $d,e,2d,d+e$ give distinct negative powers in one inequality.
Below $2d$ the series is linear in the coefficients at each index as in (17).
The first two weights tend to $1/4$, so integer squares with sum at least five are impossible even along a subsequence.
At $2d$ and $d+e$ the only nonlinear decompositions are $d+d$ and $d+e$ respectively.
Oddness of $n$ permits cancellation of two in the divisibilities of (18), and $n/d$ is odd while $n/(de)$ is integral.
Thus $\ell\in\mathbb Z+1/2$ and $\beta\in\mathbb Z$.
The quadratic terms after division by $j-h$ have coefficients $(2d-h)/2$ on $L_d^2$ and $d+e-h$ on $L_dL_e$.
The two weights in (19) tend to $3/4$ and the shifts tend to $3/4$ and $3/2$, so both parameters are bounded before taking the asymptotic inequality.
A distance of at least $3/4$ for the first parameter already forces a lower bound $1/2+(3/4)(9/16+1/4)=71/64$ in the limit.
A distance of at least $3/2$ for the second also exceeds the bound.
The surviving choices $\ell=-1/2$ and $\beta\in\{-1,-2\}$ in (20) cost $47/64+o(1)$ in total.
Each additional index in $(e,2d)$ contributes at least $3/16-o(1)$ uniformly by the range of $h/j$ and integrality in (17).
Two would cost at least $71/64-o(1)$ together with the four fixed contributions.

At the odd index $J=2d+e$, a pair avoiding $d,e$ would use two indices in $(e,2d)$ and thus repeat the sole possible extra index.
Parity excludes this pair.
Only $d,d,e$ can occur as a triple and $J<4d$ excludes higher powers.
The same reasoning applies to the exponential since $L$ has the original support below $2d$.
In the logarithm the three orderings cancel the cubic divisor three.
The mixed products in (21) are integral by $d\mid A_{d+e}$ and $e\mid A_{2d}$, using $\gcd(d,e)=\gcd(2d,e)=1$.
The cubic contribution is the integer $ve(n/(de))^2$ and (5) places $A_J/n$ in $g^{-1}\mathbb Z$, giving the same inclusion for $L_J$.

In the exponential the three orderings give $3/6=1/2$.
Substitution of $\ell=-1/2$ leaves $-dL_J-v(2\beta-s/e+2s^2/(de))$, giving (22) since $2s-d=e$.
The separate choice $B=X^d$ bounds its modulus by a quantity tending to $1/\sqrt2$.
Since $v(2\beta+s/d)$ is bounded, the inequality $|dL_J|\ge d/g\to\infty$ excludes nonzero $L_J$ along any infinite subsequence.
Once $L_J=0$, the possible absolute values approach one or three, giving the contradiction even if the choices alternate.
This proves the stated positive lower limit and identifies the precise use of $g=o(d)$.

In (23) the odd factors are pairwise coprime by their differences and the residues $4,-2,-8$ give $g=1$.
For $r\in\{d,e\}$ the normalized derivative of $(X^r+1)^{n/r}$ is $X^{r-1}(X^r+1)^{n/r-1}$, so the power has critical values zero and one.
The subtraction leaves the sum monic and $s\mid n$ makes the correction and its normalized derivative integral.
Overlapping binomial terms add, and the correction at $d+e$ lies outside both sets of multiples.
The growing support and the first two indices persist for arbitrary varying integral $a$, with $\beta=a$ since $n/(de)=s$.

### Source scope

I accept the Haar normalization from Den09, arXiv:0905.0604v1, §1, pages 1–2 and the centered Jensen formula from Hay59, TIFR electronic edition, Part I, §1.2, pages 3–4, (1.2), at the cited units' inspected scope.
For each quadratic the center value is one, and for the lift it is the nonzero leading multiplier.
Adding the interior corrections to the logarithm of the center modulus retains the leading coefficient and exactly the exterior root contributions.
Circle zeros have integrable logarithms and zero correction even with multiplicity.
This uses the centered modulus formula and avoids the defective electronic theorem display identified in the Hay59 unit.
The root sum is the deduction in the Den09 unit and involves no division by degree.
I found adequate evidence for these proof inputs and did not re-audit the original source proofs.

The four project references supply comparisons or elementary methods verified locally.
The Hay59 area note concerns a univalent map, and (8) supplies the needed polynomial weight directly.
I did not independently verify the comparison with McM25, Theorem 4.14, printed page 114, in the original PDF.
No estimate depends on that comparison.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Orientation](../../claims/Yin_C_G1022_v1.md#origin) | I checked the distinction between critical locations and their images. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1022_v1.md#statement) | I checked the leading coefficient, multiplicities and quantifiers in (1)–(4). |
| [Finding](#finding) | [Primitive elimination](../../claims/Yin_C_G1022_v1.md#content) | I checked primitivity at every prime, the sign, translation and (5). |
| [Finding](#finding) | [Exterior inverse](../../claims/Yin_C_G1022_v1.md#branch) | I checked the disk of simple roots, radial continuation, exhaustion and injectivity. |
| [Finding](#finding) | [Weighted area](../../claims/Yin_C_G1022_v1.md#area) | I checked the boundary orientation, polynomial Jacobian, coefficient weights and limit in (8)–(9). |
| [Finding](#finding) | [Change of variable](../../claims/Yin_C_G1022_v1.md#change) | I checked the sign and strict cutoff in (10). |
| [Finding](#finding) | [First indices](../../claims/Yin_C_G1022_v1.md#indices) | I checked the elimination of positive powers and the integer restrictions in (11)–(12). |
| [Finding](#finding) | [Even index](../../claims/Yin_C_G1022_v1.md#even) | I checked both signs, the first discrepancy and all critical images in the exceptional case. |
| [Finding](#finding) | [Degree classes](../../claims/Yin_C_G1022_v1.md#degree) | I checked (14)–(16), including prime powers, two odd primes and indices beyond the degree. |
| [Finding](#finding) | [Nearby indices](../../claims/Yin_C_G1022_v1.md#nearby) | I checked the simultaneous degree choice, the two discrete restrictions and the uniform bound on further indices. |
| [Finding](#finding) | [Mixed coefficient](../../claims/Yin_C_G1022_v1.md#mixed) | I checked the possible collisions, the denominator in (21) and the limiting contradiction from (22). |
| [Finding](#finding) | [Example](../../claims/Yin_C_G1022_v1.md#example) | I checked (23) for arbitrary integral corrections, including the two surviving choices. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1022_v1.md#limits) | I checked the conditional implication and its scope for the entire lift. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the preprint's natural logarithm and Haar probability convention in the cited unit. |
| [Finding](#finding) | [One-variable formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading constant and unit-circle zeros. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the hypotheses, signs and boundary terms of (1.2) used for the root sum. |
| [Finding](#finding) | [Hay59 area comparison](../literature/Hay59/readme.md#area) | I checked the recorded annular weights and the scope of the comparison with (8). |
| [Finding](#finding) | [C426 v1](../../claims/Yin_C_G0426_v1.md#critical-factor-and-value-account) | I checked the unnormalized critical-value resultant in §6, (13), as context for (1). |
| [Finding](#finding) | [C1019 v3](../../claims/Yin_C_G1019_v3.md#fibers) | I checked that (4) weights locations of repeated roots away from the support over nonzero levels. |
| [Finding](#finding) | [C901 v553](../../claims/Yin_C_G0901_v553.md#norms) | I checked the exact differential argument reused in the derivation of (10). |
| [Finding](#finding) | [C904 v43](../../claims/Yin_C_G0904_v43.md#statement) | I checked the parameter-one Dickson recurrence compared with (13). |
