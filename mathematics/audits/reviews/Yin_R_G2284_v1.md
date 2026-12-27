---
author: Yin
---

# Independent review of integral projections and periodic points in C933 v161

## Finding

At 2026-12-27T08:59 UTC I found no mathematical gap in the full argument of [C933 v161](../../claims/Yin_C_G0933_v161.md#statement) under its stated hypotheses.
The square of the period is necessary in general, and the criterion for order \(p^2\) at prime length is exact.
The estimate for shrinking records concerns the fraction of points obtained from either operation on the specified primes.
It gives no estimate for the least energy in the exceptional set and no verdict on the unrestricted Mahler measure problem.

The reviewed working file was `mathematics/claims/Yin_C_G0933_v161.md`, all 278 lines and 16,388 bytes, with SHA-256 `E48B8B658F71A45D8F9CFB0BD3AEC9EED67E8239336353AD1C47270F863F83E7`.
Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
The assignment supplied the fixed candidate, the original question, the points to test and the main agent's startup information.
I formed my first findings from the candidate and the relevant mathematical texts with Claim histories withheld, without proof-development dialogue, defenses or prior project review findings.
I then checked the relevant input decisions, earlier findings and the scope of the cited source inspections.

### Lifts, divisibility and the exponent

The \(N-d\) interval rows are independent because their polynomials \(z^iP\) have distinct leading degrees.
They span precisely the real multiples of \(P\) of degree below \(N\).
Monicity both extends the first \(d\) representatives to a lift in \(V_N\) and makes ordinary remainder commute with reduction modulo integers.
For such a lift \(u\), an integral padded remainder \(v\) has \(u-v\in V_N^\perp\), so \(\Pi_N v=u\).
Conversely projection of an integral vector preserves its remainder, and changing a lift by integers changes that remainder by integers.
The complementary projection gives the negative class.
For \(N=d\) the identity projection gives only zero modulo one, including \(N=d=1\).

The independent integer rows give a rational orthogonal projector, so a common denominator kills the image of \(\mathbb Z^N\) modulo one.
For a point of exact order \(k>1\), clearing denominators converts the remainder test into ordinary divisibility \(P\mid Z\) modulo \(k\).
The forward shift acts by \(z^{-1}\) modulo \(T_N\), where \(P(z^{-1})=z^{-d}P(z)\) and \(z\) is invertible.
Thus periodicity gives \(T_N\mid PZ\).
Together the tests imply \(Z^2=0\) in the cyclic quotient, even over the composite residue ring.

For a coefficient lift \(Z_0\) of degree below \(N\), evaluation gives \(Z_0(\xi)^2\in k\mathbb Z[\xi]\) at every \(N\)-th root.
A monic equation for the square shows that \(Z_0(\xi)/\sqrt{k}\) is integral over \(\mathbb Z\).
Summing with weights \(\xi^{-j}\) leaves \(Nb_j/\sqrt{k}\), whose square is a rational algebraic integer.
For each prime dividing \(k\), exact order supplies some coefficient prime to it, possibly a different one for each prime.
Hence \(k\mid N^2\).

For odd \(N\ge3\), write \(P=S_N+hNz^h\) with \(h=(N-1)/2\).
In the cyclic quotient the first two terms of the square sum to \(N(1+2h)S_N=N^2S_N\), and the last is a multiple of \(N^2\).
This gives both tests for \(P/N^2\), with exact order \(N^2\) from its constant term.
At length three the cyclic coefficients of \((1+4z+z^2)^2\) are \(9,9,18\).
The differentiated identity retains \(T_N B'\) modulo \(P\).
If this term vanished, the unit \(z\) modulo \(P\) would give \(P\mid NB\), and cancellation of the monic \(P\) in \(NPZ=T_N NB\) would give \(T_N\mid NZ\).
The degree bound would force \(NZ=0\), which contradicts these examples.

### Prime torsion and prime length

Over \(\mathbb F_\ell\) the two divisors required of \(Z\) are \(P\) and \(T_N/G\), where \(G=\gcd(P,T_N)\).
Counting multiples of degree below \(N\) gives dimension \(\max\{0,N-\deg\operatorname{lcm}(P,T_N/G)\}\).
For multiplicities \(e,f\) of an irreducible in \(P,T_N\), respectively, the sum \(\min(e,f)+\min(e,f-\min(e,f))\) equals \(\min(2e,f)\).
This proves (2) with repeated factors included.
Finiteness and (1) reduce detection of a nonzero group to primes dividing \(N\).

For \(N=p\), the identity \(T_p=(z-1)^p\) in characteristic \(p\) gives (5).
For an element of order \(p^2\) and a primitive \(p\)-th root \(\zeta\), the square argument makes \(Z_0(\zeta)/p\) an algebraic integer.
The integral power basis represents this quotient by \(U(\zeta)\) with \(\deg U<p-1\).
Thus \(Z_0-pU=cS_p\) by the degree bound and minimal polynomial, and \(p\nmid c\) by exact order.
Ordinary divisibility modulo \(p\) forces \(\bar P=(z-1)^d\).

When \(d<p-1\), division of \(cP(1)S_p+pPU\equiv0\bmod p^2\) by \(p\) is valid in the free integral cyclic module.
Reducing modulo \(p\) and cancelling \((z-1)^d\) leaves \(U\equiv-c(P(1)/p)(z-1)^{p-1-d}\bmod (z-1)^{p-d}\).
Hence \(U(1)\equiv0\bmod p\) since \(p-1-d>0\).
Consequently \(Z_0(1)\equiv cp\bmod p^2\).
In the ordinary factorization modulo \(p^2\) the other factor reduces to \(c(z-1)^{p-1-d}\), so evaluation of the product gives zero modulo \(p^2\), a contradiction.

When \(d=p-1\), monicity forces every numerator modulo \(p^2\) to be a scalar multiple of \(P\).
A point of order \(p^2\) requires a unit scalar.
For \(P=S_p+pJ\), the cyclic square is \((2P(1)-p)S_p\) modulo \(p^2\), which vanishes exactly under the last congruence in (6).
In this case \(P/p^2\) generates the entire intersection by (1).
Otherwise the exponent divides \(p\), so (5) gives the full elementary abelian group.
For \(p=2,d=1\) the only polynomial is \(1+z\), giving rank one and failing (6), and \(d=p\) always gives zero.

### Small measure and circulant metrics

Write \(q=N/\ell^{v_\ell(N)}\).
In characteristic \(\ell\), \(T_N\) is a power of the separable \(z^q-1\).
If the total multiplicity of \(P\) on these roots is \(B\), then \(\deg\gcd(P^2,T_N)\le 2B\).
Positive rank forces \(B>d/2\).
The irreducible monic reciprocal input of positive measure defines a nontorsion unit, and reduction of the factored polynomial counts all original conjugates with their multiplicities.
For sufficiently small \(\mu>0\), applying C901 v265 with mass \(1/2\) on the \(k\le q\) occupied roots gives either \(k>\exp(a\mu^{-1/3})/2\) or \(\log\ell/(8k)\le C\mu\).
This proves (3) with \(c=\min(1/2,1/(8C))\).
Since \(\log\ell\ge\log 2\), the right side tends uniformly to infinity, excluding \(q=1\) at the only possible prime divisor of a prime power.

For the metric projection, \(C(u-v)\in V_N^\perp\) gives \(Cu\) the integral remainder of \(Cv\).
Commutation with the shift preserves \(K_N\), so \(Cx\in I_N\) by the lift criterion.
When \(I_N=0\) the projected periodic class lies in \(\ker C\), which is trivial for unimodular \(C\).
This reasoning also covers composite lengths with zero intersection.

### Repetition and folding

Repetition preserves the shift equation and is injective, so an admissible shorter point has finite order.
The disjoint coefficient blocks give (7).
Modulo \(T_n\) the repeating multiplier becomes \(q\), so \(P\mid qZ\) in this quotient and \(PZ=0\) there imply \(qZ^2=0\).
For exact shorter order \(k>1\), Fourier summation of the algebraic integers \(\sqrt{q/k}\,Z_0(\xi)\) over the \(n\)-th roots gives \(k\mid qn^2\) by the same prime-by-prime argument.

Folding commutes with the forward shift even at the last residue, where the blocks are cyclically permuted.
Now \(k\) is the longer order.
Every \(n\)-th root is an \(N\)-th root, and \(k\mid N^2\) makes \(N/\sqrt{k}\) integral over \(\mathbb Z\).
Multiplying by \(Z_0(\xi)/\sqrt{k}\) and summing with weights \(\xi^{-i}\) gives the rational integer \((nN/k)\sum_{j=0}^{q-1}b_{i+jn}\).
This kills the fold by \(nN=qn^2\).
Both bounds include zero and specialize to (1) for \(q=1\).

Over \(\mathbb F_\ell\), put \(G=\gcd(P,T_n)\).
The shorter kernel lists are \(T_n W/G\) with \(\deg W<\deg G\), including the zero list.
For \(G=1\) only zero occurs.
Otherwise the repeated lists are \(T_N W/G\), and testing \(W=1\) is necessary and sufficient for all of them to pass the remainder test.
This gives \(PG\mid T_N\), which requires \(\ell\mid q\) if \(\ell\nmid n\) because \(PG\) then has a repeated factor and \(T_N\) would be squarefree for \(\ell\nmid q\).

The restriction to periodic projections matters.
For example, with \(P=1+z+z^2\) and \(N=4\), the projection of the first coordinate vector is \((2,-1,-1,2)/5\), as both interval sums vanish and the residual is the combination of the two rows with coefficients \(3/5,-2/5\).
Its fold at \(n=2\) is \((1,1)/5\).
Both lists fail their cyclic equations and have order five, which divides neither \(4^2\) nor \(2^2\).

### Counting images on the retained primes

On a hypothetical shrinking sequence of strict records as in C933 v35, bounded degree and measure below \(\log 2\) give finitely many possible coefficient lists, so \(d\to\infty\).
Strict decrease excludes a zero root, and additivity on a proper factorization would give a lower-degree factor of positive measure at most \(\mu\).
The endpoint bounds thus give an irreducible monic polynomial with unit constant term.
Eventually \(\exp\mu<\theta_0\), where \(\theta_0>1\) solves \(\theta_0^3-\theta_0-1=0\), so Smyth's theorem gives reciprocity.
No root is torsion, so the degree is even and \(P(1)P(\zeta)\ne0\) for the odd primes in the range of interest.

I checked the surjection in C933 v154 with the sign \(\zeta^{-j}\), which makes the shift act by \(\zeta\).
For \(O=\mathbb Z[\zeta]\) and \(y\in P(\zeta)^{-1}O\), the residue of \(P(\zeta)y\) modulo \(\zeta-1\) has an integer representative \(b\).
The constant frequency \(b/P(1)\) then gives a lift mapping to \(y+O\), and integral changes of the lift preserve that class.
In the module notation of v154 the quotient used here is \(T_1=M_1/(M_1\cap\sum_{a\ne1}M_a)\), with the intersection taken against the entire sum.
The simultaneous surjection from \(\sum_a M_a\) to \(\bigoplus_a T_a\) descends modulo each integer \(k>0\).
By conjugacy and equality of kernel and cokernel sizes for multiplication by \(k\), the left side of \((\#T_1[k])^{(n-1)/2}\le k^{n-1}\) is bounded by the size of the \(k\)-torsion in the sum.
The sum lies in \(\mathbb Q(\zeta)/O\simeq(\mathbb Q/\mathbb Z)^{n-1}\), giving the right side.
The real associates of the \(P(\zeta^a)\) split every summand in the same two coordinates of \(O=A\oplus\zeta A\), with \(A=\mathbb Z[\zeta+\zeta^{-1}]\).
Each of the two identical quotient factors has at most \(k\) elements killed by \(k\).
At its exponent \(m\) this gives size at most \(m\), and an element of order \(m\) exists by adding elements of maximal coprime prime power orders.
Thus the additive target is \((\mathbb Z/m\mathbb Z)^2\).

With \(X=d^3\) as the interval parameter of v154, Voutier's bound \(\mu>2/\log^3(3d)\) gives \(\log n=o(n\mu)\) and \(n\mu\to\infty\).
The error parameter in (21) is \(O((\log\log(3d))^2(\log^5(3d)/d^2+\log(3d)/\sqrt d))=o(1)\).
For fixed sufficiently large \(Q\), (21) therefore supplies \(2\log m=(1+o(1))n\mu\) outside a vanishing fraction of primes in \((X,QX]\).
The exclusions precede the choice of points and repetition counts.

The finite surjection has equal fibers.
Every image obtainable by either operation has order \(a\mid m\) with \(a\le Ln^2\) for \(q\le L\).
For each such divisor exactly \(a^2\) images are killed by \(a\).
Using their union once for both operations bounds the fraction by \(\tau(m)L^2n^4/m^2\).
For fixed \(\eta>0\), \(j+1\le 2^j\le l^{\eta j}\) for primes \(l\ge2^{1/\eta}\), and each remaining prime contributes a bounded ratio for all \(j\).
Thus \(\log\tau(m)=o(\log m)\).
With \(L=\exp((1/2-\epsilon)n\mu)\), the logarithm of the bound is at most \((1-2\epsilon)n\mu+4\log n+\log\tau(m)-2\log m=(-2\epsilon+o(1))n\mu\).
This gives the asserted exponent for each fixed \(0<\epsilon<1/2\) without any assumption about energies.

### Evidence and limits

I found the source evidence adequate for these uses.
Den09, preprint v1, Section 1, pages 1–2, supplies the total natural logarithmic convention via the recorded one-variable formula.
The disputed height normalization plays no role.
I accept the cyclotomic minimal polynomial and integer ring in Bel17, author notes of 12 April 2017, pages 6–7, at the statement scope of the source unit.
For the strict-record specialization I checked the recorded statements in Smy71, printed page 169, and Vou96, author manuscript v1, Section 1, Corollary 2, pages 1 and 3–4.
The latter bounds \(d\,h(\alpha)=\mu\) for a nonzero nontorsion root of degree \(d\ge2\).
I used the local source inspections without reopening the publications or independently auditing their original proofs.

The selected decisions for C901 v265, C933 v35 and C933 v154 cover the inputs used here.
I checked the original multiplicities and cutoff in the first, the strict decrease in the second and the group maps and varying prime range in the third.
The first 27,255 bytes of v35 and 31,091 bytes of v154 match the SHA-256 digests in R1890 and R2256 respectively.
I used the earlier findings listed below within these interfaces, without repeating all transitive proof reviews.
C933 v151 motivates the question about nonconstant points at large prime periods.
Its energy theorem is unnecessary for the assertions checked here.
This finding covers the intermediate Claim only and supplies no formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v161 question](../../claims/Yin_C_G0933_v161.md#origin) | I checked the distinction between the two simultaneous conditions and the motivating energy question. |
| [Finding](#finding) | [C933 v161 statement](../../claims/Yin_C_G0933_v161.md#statement) | I checked the hypotheses, projection criterion, (1)–(3), sharpness and metric assertion. |
| [Finding](#finding) | [Interval lifting](../../claims/Yin_C_G0933_v161.md#remainder) | I checked both directions for every recurrence lift and the empty system of rows. |
| [Finding](#finding) | [Square bound](../../claims/Yin_C_G0933_v161.md#order) | I checked finite denominators, (4), the integral Fourier sum, the differentiated congruence and the odd examples. |
| [Finding](#finding) | [Prime torsion](../../claims/Yin_C_G0933_v161.md#rank) | I checked the least common multiple with multiplicities and the finite triviality test. |
| [Finding](#finding) | [Prime length](../../claims/Yin_C_G0933_v161.md#prime) | I checked (5), necessity and sufficiency of (6), the generator and the endpoint cases. |
| [Finding](#finding) | [Residue concentration](../../claims/Yin_C_G0933_v161.md#dispersion) | I checked the strict half-mass threshold, the two cutoff cases and uniform exclusion at prime powers. |
| [Finding](#finding) | [Circulant metrics](../../claims/Yin_C_G0933_v161.md#metrics) | I checked commutation, the integral remainder and the kernel restriction. |
| [Finding](#finding) | [Repetition and folding](../../claims/Yin_C_G0933_v161.md#repetition) | I checked (7), both order bounds using the respective point orders and the full prime-field test (8). |
| [Finding](#finding) | [Point count](../../claims/Yin_C_G0933_v161.md#density) | I checked the quotient, the exceptional fraction of primes and the exponent for the union over both operations and all allowed counts. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v161.md#scope) | I checked the role of periodicity and the limits of the count for the energy minimum. |
| [Finding](#finding) | [C933 v151](../../claims/Yin_C_G0933_v151.md#statement) | I checked the period range and nonconstant energy convention as motivation only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total natural logarithm and the root formula with multiplicities. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the minimal polynomial and the full integral power basis at prime conductor. |
| [Finding](#finding) | [C901 v265](../../claims/Yin_C_G0901_v265.md#statement) | I checked (1) for one prime and mass one half on the original degree. |
| [Finding](#finding) | [Class products](../../claims/Yin_C_G0901_v265.md#integer) | I checked the dependence of the common discriminant on the original unit. |
| [Finding](#finding) | [Local counts](../../claims/Yin_C_G0901_v265.md#local) | I checked the original residue multiplicities in the local estimate. |
| [Finding](#finding) | [Cutoff](../../claims/Yin_C_G0901_v265.md#exception) | I checked the absolute cutoff and the case of one exceptional characteristic. |
| [Finding](#finding) | [C901 v265 decision](../../claims/Yin_C_G0901_v265.md#decision-summed-residue-mass-for-all-original-units) | I checked the selected support for (1) on arbitrary eligible units. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), bounded-degree finiteness and eventual irreducibility and reciprocity. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked inclusion of the strict-record reduction in the selected argument. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the edition and the scope of the recorded theorem inspection. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on a nonzero algebraic integer distinct from one. |
| [Finding](#finding) | [C933 v154 Fourier map](../../claims/Yin_C_G0933_v154.md#fourier) | I checked finiteness, the constant frequency and surjectivity in (3)–(4). |
| [Finding](#finding) | [C933 v154 quotient](../../claims/Yin_C_G0933_v154.md#quotient) | I checked the simultaneous intersection and the torsion estimate in (8)–(10). |
| [Finding](#finding) | [C933 v154 real factors](../../claims/Yin_C_G0933_v154.md#real) | I checked the common splitting and additive cyclic factors in (11). |
| [Finding](#finding) | [C933 v154 overlap sum](../../claims/Yin_C_G0933_v154.md#aggregate) | I checked the hypotheses and size of (17) used in the varying range. |
| [Finding](#finding) | [C933 v154 prime range](../../claims/Yin_C_G0933_v154.md#range) | I checked (21) at the cubic scale, growth of the modulus and the exceptional fraction. |
| [Finding](#finding) | [C933 v154 decision](../../claims/Yin_C_G0933_v154.md#decision-prime-fourier-cancellation) | I checked the selected support for the maps, group structure and varying range. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 in total logarithmic measure at the degree of the root. |
| [Finding](#finding) | [R562 v1378](Yin_R_G0562_v1378.md#finding) | I checked the earlier coverage of C901 v265 (1), including original multiplicities and the exceptional prime. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked earlier coverage of the record reduction in C933 v35. |
| [Finding](#finding) | [R2256](Yin_R_G2256_v1.md#finding) | I checked earlier coverage of the Fourier surjection, simultaneous quotient, two cyclic factors and (21). |
