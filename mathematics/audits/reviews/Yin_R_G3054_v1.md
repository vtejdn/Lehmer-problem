---
author: Yin
---

# Independent review of integral normalized derivatives in C1011 v6

## Finding

At 2026-12-31T06:07 UTC I found no mathematical gap in the full argument of [C1011 v6](../../claims/Yin_C_G1011_v6.md#statement), including (3) and (4) with their separate polynomial growth hypotheses.
I reviewed the working file with whole-file SHA-256 `FC601285D9000639AC606DE11D8EE2E5CA5A563479407899B87620ECA5B96A26`.
I was the isolated reviewing agent for Sheng Yin in a fresh context and took no part in developing the proof.
The assignment supplied the fixed target, research context and status information about other work.
I formed my initial findings from the candidate and the mathematical passages of its cited inputs with assessment histories withheld.
I then checked the [C1003 v4 selection](../../claims/Yin_C_G1003_v4.md#decision-growing-exceptional-count), the applicable parts of [R2966](Yin_R_G2966_v1.md#finding), source evidence and the context of the opening paragraph.
I used no development dialogue, defense or earlier verdict on this candidate.

For monic integer polynomials with all roots real in intervals of uniformly bounded length, integrality of the whole normalized derivative forces scalar inputs eventually whenever \(2\le k=o(n)\).
The proof itself forces \(k\to\infty\) along any hypothetical nonscalar subsequence.
The [construction](../../strategies/Yin_S_G0075.md#mechanism) and [continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) explain the test.
An integral factor obtained after clearing denominators need not make every coefficient of the original normalized derivative integral.
The [unrestricted total Mahler measure question](../../tasks/Yin_T_G0002_v1.md#contract) includes the leading coefficient and imposes no degree or coefficient bound.
This review covers only the intermediate theorem.

### Reciprocal phase sums

For \(T\le Y^{3/4}\) the derivative has magnitude comparable to \(T/Y\) and eventually below \(1/2\).
The successive differences are monotone on one side of zero, so integrating the reciprocal denominator's derivative from distance \(\delta\) to \(1/2\) costs \(O(1/\delta)\).
Telescoping with these weights and retaining the last term gives the normalized bound \(O(1/T)\).

Above that threshold write \(d=j_0\) and \(D=\lceil 2K-1\rceil\).
Then \(1\le d\le D\) and \(1/4\le v/d\le1/2\), using \(v>1/4\) for \(d=1\) and \(2v>d-1\) otherwise.
After Cauchy–Schwarz the expanded square of the translation sum has \(H\) diagonal terms and at most \(2H\) terms per positive lag on a support of size at most \(Y+H+1\).
This gives the stated \(O(1/H)\) diagonal error after normalization.
Squaring at each iteration and bounding the square of a shift average by its mean square preserves that error up to a constant depending on \(D\).
The surviving arguments lie in the original interval, so the integral of the derivative of order \(d+1\) has constant sign and monotone magnitude.
Outside a fraction \(O_D(Y^{-1/(4d)})\) of tuples, \(\prod_i(h_i/Y)\) lies between \(2^{-d}Y^{-v-1/4}\) and \(Y^{-v}\).
Multiplication by \(T/Y=Y^{v-1/2}\) gives precisely the derivative bounds in the proof, up to fixed constants.
The good sums cost \(O(Y^{-1/4})\) after normalization, and \(H^{-1}=O(Y^{-1/2})\).
Taking the \(2^d\)-th root allows \(c=1/(4D\,2^D)\) in (5), uniformly even on short subintervals.

### Passing to primes

Put \(\ell=\log X\).
I accept JY22, arXiv 2204.01980v2, Theorem 1.1 (1.3), at the statement and applicability depth documented in the cited audit.
Its bound \(9.39x(\log x)^{1.515}\exp(-0.8274\sqrt{\log x})\) for the absolute error in \(\psi(x)\) applies for \(x\ge2\).
On fixed proportional intervals this gives \(O(X\ell^{-A'})\) for every fixed \(A'>0\).
Prime powers of exponent at least two cost \(O(\sqrt X\,\ell^2)\) by counting bases and exponents.
For \(T\le\ell^{500}\), partial summation against a function of variation \(O(T)\) thus costs \(O(X\ell^{-10})\) with exponent \(510\).
The reciprocal phase derivative has monotone reciprocal of size \(O(X/T)\), giving an integral of that order by parts.

For \(T>\ell^{500}\) the first two convolutions in Vaughan's identity combine to \((\mu_0)_{\le Z}*\mathbf 1*\Lambda_{>Z}\).
Adding the third recovers \(\Lambda_{>Z}\), and \(AX>Z\) removes the last term.
This checks the signs and both real cutoffs in Hel12, arXiv 1205.5252v4, Section 2.5 (2.20)–(2.21).
The identity applies coefficientwise before insertion of the reciprocal phase.
For \(m\le Z^2\), the interval scale \(AX/m\gg X^{4/5}\) permits a fixed enlargement of \(K\) in (5).
The bound \(1+\log m\), harmonic summation and the extra logarithmic weight cost at most three powers of \(\ell\), leaving \(O(X\ell^{-197})\).

In the bilinear sum the least common multiple of \(gu,gv\) for coprime \(u,v\) is \(guv\).
The three harmonic sums give \(O(M\ell^3)\) for the squared coefficient norm.
After Cauchy–Schwarz the two von Mangoldt factors cost at most \(O(\ell^2)\), and the two product restrictions cut out one interval in the \(m\) box.
There are \(O(N^2\ell^{-150}+N)\) close pairs.
For the others the mean value theorem gives scale comparable to \(T|j-j'|/N\), at least a constant times \(\ell^{350}\) and at most a fixed power of \(M\) since \(M\ge X^{1/10}\).
Thus (5) gives the claimed \(O(M\ell^{-150})\) uniformly.
The squared box bound is \(O(M^2N^2\ell^5(\ell^{-150}+N^{-1}))\).
Summing the square roots over \(O(\ell^2)\) boxes costs \(O(X\ell^{-141/2}+X^{19/20}\ell^{9/2})=o(X)\), proving (6).

### Distribution and common valuations

For (7), every fixed nontrivial character meets (6) on each fixed subinterval, and the zero character gives that subinterval's length by JY22.
The product kernels have unit mass and vanishing mass off each neighborhood of zero by the geometric sum bound.
Uniform approximation followed by continuous upper and lower bounds on boxes therefore gives product length with total mass \(B-A\).
For the moving residue sets it suffices to remove fixed small neighborhoods of the finitely many cuts and boundary graphs, take the limit, then shrink those neighborhoods.

Since \(N\) is polynomially bounded and \(p\ge AX\), only boundedly many powers need consideration.
When \(N/X^a\to0\), \(0<N-cX\le N<p^a\) eventually.
A finite positive limit restricts \(p/X\) to shrinking neighborhoods of finitely many points by strict monotonicity of the limiting ratio.
An infinite limit permits (6) with \(W=hN\) and exponent \(a\) for each fixed nonzero integer \(h\).
A multiple then requires distance \(O(X^{1-a})\) to an integer, which has vanishing weight by the fixed neighborhood argument.
Every subsequence permits this further extraction, proving the required \(o(X)\) logarithmic loss.
The extension of C1003 v4 concerns that loss alone and uses no interpolation rate from the earlier argument.

At level \(q=p^a\), the difference of the three factorial floors in (8) equals one precisely when the remainder of \(N\) is smaller than that of \(j\) modulo \(q\).
Thus the valuation times \(\log p\) is at most \(\log n\).
The central binomial bound in C1003 v4 gives \(\sum_{p\le y}\log p=O(y)\) by dyadic summation and hence \(\pi(y)=O(y/\log y)\) by splitting at \(\sqrt y\).
With \(n=O(k^C)\) this makes the small prime cost \(O_C(\epsilon k)\) in the limit for fixed \(\epsilon\).
Above \(2k+1\) the two blocks span at most \(2k\) between extremes.
Only the shared endpoint \(n-k\) for \(j=k+1\) can contribute, with total cost at most \(\log(n-k)\).

For intermediate primes the preceding higher power estimate applies with \(N=n,\ X=k,\ c=2\), and \(\log n/\log p\) stays bounded.
The needed reading of the sentence about \(j!\) is \(\lfloor j/p^a\rfloor=0\) for \(a\ge2\), since \(p^2>j\) eventually.
Several distinct factors of \(j!\) can still be divisible by \(p\).
Only the first level of each binomial valuation survives, and the gcd uses their minimum.
For \(c_x=\{1/x\}\) and \(0\le t<c_x\), the second inequality reduces to \(1+t-c_x<c_x\).
This gives length \((2c_x-1)_+\), including zero for \(c_x\le1/2\).
Changing \(j\) by one moves the threshold by \(1/p\) away from the cuts, and the one extra endpoint costs \(O(\log k)\).
Sending \(\epsilon\) to zero is justified by the small prime estimate and the bounded integrand.
After inversion the first interval contributes \(2\log 2-1\).
The tail is at most \(\tfrac14\sum_{a\ge1}(a+1/2)^{-2}\le1/4\) by integrating the convex function \(x^{-2}\) on each unit interval.
The final strict margin is \(3/4-\log 2>0\) since \(1+3/4+9/32>2\).

For (4) the frequency \((h_1+h_2)n-h_2k\) divided by \(m\) diverges in modulus for every nonzero fixed pair, including \(h_1=-h_2\).
Both inputs are polynomially bounded in \(m\).
For \(p>m\) the first inequality ensures a numerator multiple, and the second excludes every multiple in the other block.
The stated higher power discard is harmless and in fact redundant on this set.
For fixed \(B\), integrating the product of lengths \(x^{-1}(1-x^{-1})\) gives \(\log B-1+1/B\).
Taking the lower limit before increasing \(B\) proves divergence without uniformity in \(B\).

### Integrality and the coefficient comparison

Differentiating gives the multiplier \((n-j)_k/(n)_k=(n-k)_j/(n)_j\).
In MSS15, arXiv 1504.00350v2, Definition 1.4 (4), the signed coefficients at dimension \(n\) are \((-1)^j b_j\) and \(\binom{n-k}{j}\), with the latter zero past \(n-k\).
The output is exactly \(X^kF\) without any appeal to a root preservation theorem.
For \(1\le j\le n-k\) the reduced denominator \(\binom nj/G_j\) divides \(b_j\).
The quantifier in (11) should use this positive range since \(G_j\) was defined there, and index zero would simply have denominator one.

Translation by an integer commutes with differentiation and gives a fixed root bound \(C_0\) by centering the mean.
The first coefficients of \(Q\) and \(F\) yield \(n\xi,(n-k)\xi\in\mathbb Z\), and twice the two second coefficients give the two multiples of \(A\).
Subtracting gives \(k(k+1-2n)A\), whose product with \(k-1+2n\) differs from \(k(k^2-1)A\) by \(-4kn(n-1)A\).
Thus \((k^2-1)(k\xi)^2-k^2(k^2-1)A\) is integral and equals the quantity in (9).
Since \(0<V\le C_0^2\) for nonscalar real lists and \(k\ge2\), this gives \(n-1\le C_0^2 k^4\).
The order restriction matters already here, as \(Q=(X^2-1)^s\) gives integral \(F=X(X^2-1)^{s-1}\) at order one.

The last nonzero coefficient satisfies \(1\le |b_m|\le C_0^m\).
On any bounded-\(m\) subsequence \(m\ge1\) and eventually \(m\le n-k\), so the nonzero integer \(b_m(1-R_m)\) would tend to zero.
For \(i<m\), two consecutive zeros force multiplicity at least two at zero after \(n-i-1\) derivatives.
The inherited multiplicities and one root per open gap exhaust the derivative degree at every step by Rolle's theorem.
The original multiplicity would then be at least \(n-i+1>n-m\).
Thus both index pairs in (10) supply a nonzero coefficient eventually.
The positive factors in \(R_a\) strictly decrease, so \(R_i^{1/i}>R_j^{1/j}\).
Each factor differs from \(1-k/n\) by \(kt/(n(n-t))=O(1/n)\) in magnitude for \(0\le t\le3\).
Comparing the two products of \(ij\) factors gives the upper bound in (10), and their denominator product is at most \((C_0m)^{2ij}\).
This proves \(n=O_{C_0}(m^{16})\).

If \(m=k\) use \(b_m\), and if \(m>k\) the consecutive zero test supplies \(j=k\) or \(k+1\), both eventually admissible.
For \(|z|=2j/n\), the linear term in the logarithmic modulus of the reversed polynomial is at most \(n|\xi||z|\le j\), and the remainder is uniformly \(O_{C_0}(j^2/n)=o(j)\).
Coefficient integration and integral comparison for \(\log(j!)\) give a loss of at least \(j\log 2+o(j)\) relative to \(\log\binom nj\).
This exceeds the permitted loss in (3) and (11) since \(j/k\to1\).
For \(ck\le m<k\) the disjoint blocks span \(k+m-1<2k\), giving \(\log G_m=O(\pi(2k)\log n)=O_c(m)\).
The lower bound \(\binom nm\ge(n/m)^m\) follows factor by factor and contradicts \(|b_m|\le C_0^m\) via (11).
In the remaining case \(m=o(k)\), (9) and (10) supply exponents \(4\) and \(16\) for (4), yielding the same contradiction.
For \(Q=(X-a)^n\), the sum of the roots makes \(a\) rational, monicity makes it integral, and differentiation gives \(F=(X-a)^{n-k}\).

### Source scope and attribution

I used the cited local source inspections for edition and passage verification and checked the substitutions and deductions above.
I did not re-audit the external proofs or the numerical work in JY22.
MSS15 supplies the coefficient convention, Hel12 identifies Vaughan's identity, and JY22 supplies the prime estimate.
Tao10, Section 1 of the author's 28 March 2010 notes, supplies the comparisons to Proposition 1 and Corollary 5.
The growing shift bound and the weighted moving-set argument are justified locally.
The earlier C1003 v4 review covers its own prime count, higher power range and real-rooted coefficient test.
I checked the uses in v6 independently.

Two attribution limits remain within the supplied material.
The monotone derivative estimate is a form of the first derivative test for exponential sums.
The Kusmin–Landau inequality is an attribution lead for that step.
The cited passages give no separate locator for this test, so its bibliographic attribution remains to be checked.
The sentence after (9) gives no locator for the parallel fixed-order investigation, so I cannot verify that historical attribution.
Both arguments are complete in the candidate and neither attribution supplies a premise.

### Verified clarifications

At 2026-12-31T06:11 UTC I verified the four clarifications in [C1011 v6](../../claims/Yin_C_G1011_v6.md#statement) with working file SHA-256 `B346B2F79C6A73738A8EAE368B72BCB8A9D9FF29C2C4278DAAE05335AAC623EF`.
Each specified replacement occurred once, and reversing just those four replacements in memory recovered the reviewed SHA-256 `FC601285D9000639AC606DE11D8EE2E5CA5A563479407899B87620ECA5B96A26`.
The original mathematical finding applies to the revised text, and the two attribution questions above are resolved at the scope of the cited passages.

In the [common valuation calculation](../../claims/Yin_C_G1011_v6.md#common), \(p\ge\epsilon k\) gives \(p^2>k+1\ge j\) eventually for fixed \(\epsilon>0\).
Thus the first factorial floor \(\lfloor j/p\rfloor\) counts all the multiples in \(j!\), and the higher floors vanish.
The [coefficient comparison](../../claims/Yin_C_G1011_v6.md#finish) now states (11) for \(1\le j\le n-k\), exactly the domain of \(G_j\) and sufficient for every use.

For the [first derivative estimate](../../claims/Yin_C_G1011_v6.md#sums) I checked [Ari20, Lemma 1 and (1), p. 1](../literature/Ari20/readme.md#increments) at the recorded statement and applicability depth.
Taking the negative of the phase if needed makes the increments positive, and the mean value theorem makes them monotone with values in \([\delta,1/2]\subseteq[\delta,1-\delta]\).
If they are nonincreasing, negating the reversed list makes them nondecreasing while preserving the modulus of the sum.
With \(\theta=\delta\), the bound \(2/\sin(\pi\delta)\le1/\delta\) follows from concavity of sine on \([0,\pi/2]\).
This verifies the Kuzmin–Landau attribution for the locally proved estimate.

I checked only the [two-coefficient passage of C1011 v5](../../claims/Yin_C_G1011_v5.md#variance) for the comparison after [v6 (9)](../../claims/Yin_C_G1011_v6.md#variance).
With \(d=n-k\) and \(b=k\mu\), the displayed identities there give \((k^2-1)b^2-k(2n+k-1)(W-U)-4k^2U=k^2(k^2-1)V/(n-1)\).
The left side is integral and the right side is positive for a nonscalar real list in the shared range \(2\le k\le n-2\).
This confirms the comparison, and v6 derives (9) independently.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1011 v6 statement](../../claims/Yin_C_G1011_v6.md#statement) | I checked the order quantifiers, interval hypothesis, normalization and both arithmetic estimates. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1011_v6.md#origin) | I checked the input with roots zero and one and its role in the multiplicative construction. |
| [Finding](#finding) | [Reciprocal sums](../../claims/Yin_C_G1011_v6.md#sums) | I checked the first derivative bound, shift count, diagonal errors and uniform saving. |
| [Finding](#finding) | [Primes](../../claims/Yin_C_G1011_v6.md#primes) | I checked both frequency ranges, the convolution identity and all logarithmic losses. |
| [Finding](#finding) | [Distribution](../../claims/Yin_C_G1011_v6.md#distribution) | I checked product length, moving boundaries and all three limits for the higher powers. |
| [Finding](#finding) | [Common factors](../../claims/Yin_C_G1011_v6.md#common) | I checked the valuations, endpoint overlap, limiting length and strict constant in (3). |
| [Finding](#finding) | [Separated blocks](../../claims/Yin_C_G1011_v6.md#separated) | I checked the joint frequencies, divisibility and order of limits in (4). |
| [Finding](#finding) | [Initial coefficients](../../claims/Yin_C_G1011_v6.md#variance) | I checked centering, positivity, nonzero indices and both polynomial bounds. |
| [Finding](#finding) | [Final comparison](../../claims/Yin_C_G1011_v6.md#finish) | I checked the reduced denominator, circle estimate and all subsequence cases. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1011_v6.md#limits) | I checked the scalar case and the need for integrality of the whole derivative. |
| [Finding](#finding) | [MSS15 U001](../literature/MSS15/Yin_U001.md#finite-free-definitions) | I matched the dimension, signs and binomial denominator in Definition 1.4. |
| [Finding](#finding) | [Tao10 U001](../literature/Tao10/Yin_U001.md#tao10-u001) | I checked the qualitative character criterion and fixed shift comparison at their stated scope. |
| [Finding](#finding) | [JY22](../literature/JY22/readme.md#error) | I checked the accepted theorem's interval consequence for exponent 510 and the limiting prime mass. |
| [Finding](#finding) | [Hel12](../literature/Hel12/readme.md#identity) | I checked the cutoffs, signs and finite coefficient form of Vaughan's identity. |
| [Finding](#finding) | [C1003 v4 prime count](../../claims/Yin_C_G1003_v4.md#large) | I checked the central binomial estimate and both uses of the count. |
| [Finding](#finding) | [C1003 v4 higher powers](../../claims/Yin_C_G1003_v4.md#powers) | I checked the scope of the comparison with the earlier fourth-power range. |
| [Finding](#finding) | [C1003 v4 real roots](../../claims/Yin_C_G1003_v4.md#mean) | I checked the multiplicity argument and its use after translation. |
| [Finding](#finding) | [C1003 v4 selection](../../claims/Yin_C_G1003_v4.md#decision-growing-exceptional-count) | I checked which version and sections the decision selects for the cited inputs. |
| [Finding](#finding) | [R2966](Yin_R_G2966_v1.md#finding) | I checked the earlier coverage of the prime count, higher powers and multiplicity argument as context. |
