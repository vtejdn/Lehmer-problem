---
author: Yin
---

# Independent whole-proof review of the primitive power comparisons in G0917 v172

<a id="finding"></a>
## Finding on the arithmetic bounds and the finite positive semidefinite array

**The proof establishes (1) and all four assertions of (2) as stated.**
I found no mathematical gap or unresolved input at this scope.
For each sufficiently large real \(X\), one finite real symmetric positive semidefinite \(S_0\) gives the simultaneous inequalities, including every conductor outside the approximation range.
The finding supports a separate assessment of this fixed version and makes no adoption.

At 2026-12-13T13:29 UTC I completed the mathematical review for Yin as a separate Codex reviewer with no role in developing the proof.
I received the fixed [candidate](../../claims/Yin_C_G0917_v172.md#statement) and review instructions without proposer discussion or defenses.
I verified SHA-256 `20B0E3664F3DE5EB43B4735A175667F17AA5AFAECE7EFE3FFCC034E326473225` and examined the entire text from the opening comparison through the last estimate.
I formed my findings from the proof, the relevant mathematical arguments and the source passage before comparing the earlier project reviews of the premises.

### Arithmetic and normalization

The [product definition](../../claims/Yin_C_G0910_v14.md#products) counts ordered pairs, omitting equal indices only at \(a=b,n=1\).
It sums the natural logarithms over all primitive twists and divides by \(d\) alone.
Swapping the indices and inverting each twist preserves the absolute product.
For the given unit, if all conjugates had modulus at most one, the full monic integral power polynomials of degree \(d\) would have only finitely many possible coefficient lists by the binomial bounds.
Their roots would include all powers of a nonzero nontorsion number, a contradiction.
Thus the maximum modulus \(M\) exceeds one.
A coincidence after raising to the order \(n\) of the twist would give a common root of the two minimal polynomials at exponents \(an,bn\), whose maximum root moduli are \(M^{an},M^{bn}\).
The common root forces the minimal polynomials to coincide, so \(M^{an}=M^{bn}\) and \(a=b\).
Full degree at \(an\) then forces equal indices and the trivial twist.
The retained products are therefore nonzero rational algebraic integers by Galois invariance.
This includes the absolute discriminant at \(a=b,n=1\).

For \(n>1\), conjugate pairing and the factor at \(-1\) give positivity of \(\Phi_n(1)\).
The divisor product is \(n\), and the proposed prime-power values have the same divisor products, so they agree by induction.
At \(a=b\) the equal-index product is \(\Phi_n(1)^d(\prod_x x)^{a\varphi(n)}\), with the last factor of modulus one.
The complementary factors again form a nonzero integer product.

For \(b=ap^u\) put \(t=v_p(a)\).
In [G0904 v244](../../claims/Yin_C_G0904_v244.md#digits) each full-list coefficient after \(p\)-th powering has the form \(c_i^p+pH_i(c)\) with integral \(H_i\), by the elementary symmetric functions modulo \(p\).
On integral coefficients this fixes the reduction and improves congruence modulo \(p^j\) to \(p^{j+1}\) for \(j\ge1\) by binomial expansion, also at two and with repeated residues.
Starting at \(F_{a/p^t}\) gives [G0911 v1, (3)](../../claims/Yin_C_G0911_v1.md#digits) after \(t\) improvements.
All \(u\) successive differences from \(F_a\) to \(F_b\) are thus divisible by \(p^{1+t}\).
At \(n=1\) the \(d\) evaluations give divisibility by \(p^{d(1+t)}\).
At \(n=p^v\), reduction modulo \(1-\xi\) sends \(\xi\) to one and \(p=\prod_{\operatorname{ord}\eta=n}(1-\eta)\) to zero.
Hence \(\xi^d F_b(\xi^{-1}x^a)\) reduces to \(F_a(x^a)=0\).
Multiplying the divisors over twists and roots gives \(p^d\).
In both cases the rational quotient is an algebraic integer, hence an integer.
This proves precisely the two mixed lower bounds after division of the logarithm by \(d\), and integrality alone gives the remaining zero floors.

### Order of choices and harmonic averaging

The binomial argument in [G0219 v9](../../claims/Yin_C_G0219_v9.md#selection) bounds the logarithmic prime sum on \((N,2N]\) by \(N\log4\).
Summing on dyadic intervals and splitting the count at \(\sqrt y\) gives both stated upper bounds with absolute constants.
Since \(\log Y\ge(2/3)\log X\) for large \(X\), fix an absolute \(D\) with \(r_0\delta^2\le D\).
For \(r_0\ge1\), \(\sin\delta\ge\delta/2\) and \(\log\cos\delta\ge-\delta^2\) for small \(\delta\) give \(b_0\ge c\delta\) with \(c=e^{-D}/2\).
For \(Y<X\) each of the six \(|g_p|\) is at most \(6\log X\), since \(A_p(t,u)\) and \(p^{-1}A_p(t+1,u+1)\) lie in \([0,3\log p]\) and \(1-p^{-1}\ge1/2\).
Thus \(2\sum_{t<u\le3}|g_p(t,u)|\le72\log X\) and \(B b_0\ge Cc\log X\).
Also, once \(\log H\le2\log X\),
\[
 \frac{\log^2 H}{B sY}=\frac{1}{C}\left(\frac{\log H}{\log X}\right)^2\le\frac4C .
\]
One can fix \(C\ge\max(72/c,256)\) before choosing \(X\), meeting both demands on the same constant.
Then \(2\log H/B\le1\) eventually.
The ordering \(X^{1/3}<Y<H<K\) holds eventually, and both \(X^{4/3}/H=X^{1/3}/(10^4\log X)\) and \(Y^2/H=X^{1/3}\log X/10^4\) tend to infinity.
The threshold for the later small errors may now depend on this fixed absolute \(C\).
Only after fixing \(X\) is \(L\) taken large.

For fixed \(m,r\), the normalized weight of \(r\mid l\) is \(J_{\lfloor L/(mr)\rfloor}/(rJ_L)\to1/r\), including total limiting mass one at \(r=1\).
Differences of such weights give the geometric valuation law.
For distinct primes the joint divisibility modulus is the product, so finite cutoffs and constant tails need only finitely many such limits.

### The three matrices

For small \(p\), each summand in \(w_p\) is \(1,-1/(p-1)\) or zero.
There are at most \(k_p\) neighbors in either direction at that prime because \(H<K\), with no duplication across primes.
The proposed \(B_0\) therefore bounds each absolute off-diagonal row sum, giving a nonnegative quadratic form by \(2|x_i x_j|\le x_i^2+x_j^2\).
Since \(k_p\log p\le\log K\), the part through \(X^{1/6}\) is \(O(X^{1/6}\log^2 X)\).
The remaining \(k_p\) are bounded, so the logarithmic prime sum gives \(B_0=O(X^{1/3})\).
For \(t=v_p(a)\le k_p\) the first \(t\) summands contribute one each and for \(v>t\) the limiting numerator is \(p\,p^{-(v-t)}-p^{-(v-1-t)}=0\).
This yields the asserted average even at \(t=k_p\).

For the medium primes the sign law is nonnegative, with total mass one by simultaneous reversal.
Under uniform signs the exponential contributes \(i\sin\delta\) at each marked prime and \(\cos\delta\) at each unmarked prime.
Taking minus the imaginary part of the product gives mean \(-b_0\) for a single sign, zero for every positive even order and modulus at most \(\delta^3\) for orders at least three.
The conditional density is nonnegative by the choice of \(C\) and integrates to one.
For unequal levels \(t<u\le3\), only the matching cosine survives integration against the phase quotient, with factor \(1/2\) in either orientation.
This gives conditional mean \(\epsilon_p g_p(t,u)/(B b_0)\).
An unequal pair involving a higher level has mean zero by independent uniformity, and equal levels cancel exactly.
Thus for one differing prime the unconditional entry is \(-g_p(t,u)\).
The sum of \(p^{-v}(1-p^{-1})g_p(t+v,u+v)\) telescopes to \(A_p(t,u)\) with zero terminal term.
For several differing primes the conditional factors multiply and their sign-free coefficients have modulus at most one.
The sign moments therefore give zero for two and an entry bounded by \(B\delta^3\) for three or more.
In the latter case one side of the reduced ratio has at least two medium primes, so \(m>X^{2/3}\).
The empty prime set gives \(BI\).

For large primes the nonnegative phase density integrates to one and has Fourier coefficients \(1,-\log p/B,0\) at absolute frequencies \(0,1,\ge2\), respectively.
Independence gives the claimed single-prime entries and bounds every multiple-prime entry by \(B(\log H/B)^2\), with \(m>Y\) for a contributing pair.
The differences of valuations and the condition of equality outside the prime set are invariant under simultaneous multiplication.

In both phase constructions the contribution of a class to a real quadratic form is \(B\,\mathbb E|\sum_i x_i Z_i|^2\) for the stated unit variables \(Z_i\).
The real part and the direct sum over classes thus give real symmetric positive semidefinite matrices with diagonal \(B\).
The division by \(J_L>0\) applies to these two matrices and the small-prime matrix only.
Adding the unscaled nonnegative diagonal preserves positivity of \(S_0\).

### Finite approximation and separation

Each dilation in \(T\) restricts the zero extension of \(S_0\) to multiples of \(l\), so its positive weighted sum is positive semidefinite on every finite section.
The exact diagonal is
\[
 (B_0+2B)J_{\lfloor L/a\rfloor}/J_L+J_{\lfloor X^8/a\rfloor}
 \le C_X=B_0+2B+J_{\lfloor X^8\rfloor}\asymp B_X .
\]
Two-index minors give the global bound, including indices beyond \(L\).
For \(a\le K\), integral comparison with the floor endpoints gives an error \(O(a/X^8)=O(X^{-4})\) in replacing the second term by \(J_{\lfloor X^8\rfloor}-\log a\).
The finitely many normalized limits on the \(K\)-square allow a single integer \(L>X^8\) with the required \(X^{-3}\) accuracy, so the total error there is \(O(X^{-3})\).
Off the diagonal only one range can contribute, and even the small-prime magnitude \((1+v_p(a))\log p\) is at most \(\log b\) for \(b=ap^u\).
The other bounds are \(O(\log X)\) as well.
The separation for \(a<b\le X\) is therefore \(2C_X+O(\log X)\gg B_X\).
No positivity of the idealized \(T^*\) or rate for \(L\) is needed.

### All primitive differences

Write \(z=mn\) and \(W=s m\varphi(n)\).
For \(z\le K\) every divisor pair lies in the square.
On the diagonal at \(n>1\) the constant cancels and the transform of \(\log v\) gives \(\log\Phi_n(1)\).
The excluded \(a=b,n=1\) would retain the negative diagonal.
For \(a<b\) with just one differing prime write \(b=ap^u\), \(t=v_p(a)\), \(j=t+u\).
A function of \(v_p(v)\) has zero primitive difference at \(n>1\) containing any other prime, by cancellation over that prime.
At \(n=p^w\) with \(w\ge1\) the difference is the value at \(w\) minus that at \(w-1\).
At \(n=1\) it is the value at zero.

* The small-prime values of \(-T^*\) for \(p^u\le H\) are \((1+t+w)\log p\) at \(v=p^w\), giving the mixed floors including \(w=0\) at \(n=1\).
  Omitted powers have \(m>H\).
* The medium-prime values have the additional indicator \(j+w\le3\).
  At \(n=1\) a missing value requires \(j\ge4\).
  For \(w\ge1\) the increment is \(\log p\) through level three, \(-(4-u)\log p\) at \(j+w=4\), and zero thereafter.
  At the crossing \(1\le u\le3\), so the negative term costs at most \(3\log p\) **in addition** to the missing \(\log p\).
  Each truncation requires \(z\ge p^4>X^{4/3}>H\).
* For \(Y<p\le H\) only \(u=1\) contributes, constantly \(\log p\), so the difference at \(n>1\) vanishes.
  Any deficit requires \(u\ge2\), \(t\ge1\) or \(p\mid n\), so \(p^2\mid bn\) and \(z>H\).
  A prime above \(H\) already forces \(m>H\).

Thus the single-prime comparisons are exact for \(z\le H\) in the limit.
For \(z>H\) any positive target is at most \(\log z\) and requires \(n=1\) or a prime power, giving \(\varphi(n)\ge n/2\).
Its ratio to \(W\) is at most \(2X\log H/H\to 2/10^4<1/64\) by monotonicity.
The additional negative crossing costs at most \(6X\log z/z\le8X^{-1/3}\log X=o(1)\) relative to \(W\).

For several differing primes the target is zero.
A large-prime contribution cancels for \(n>1\) and costs at most \(sY/64\le W/64\) at \(n=1\).
For the other estimates write \(\tau=\tau_{\rm div}\).
The [elementary bound](../../claims/Yin_C_G0147_v7.md#sampling) at exponent \(1/20\) follows from \(e+1\le2^e\le p^{e/20}\) for sufficiently large primes and finite suprema of \((e+1)p^{-e/20}\) for the others.
Since \((e+1)(1-1/p)\ge1\) for \(e\ge1\), [G0910 v13](../../claims/Yin_C_G0910_v13.md#identities) gives \(\tau(n)/\varphi(n)\le\tau(n)^2/n\ll n^{-9/10}\), also at one.
For three or more medium primes the relative error is at most
\[
 B\delta^3\tau(n)/W\ll C X^{-1/3}\log X\,n^{-9/10}=o(1).
\]
Two medium primes, mixed ranges and all other unsupported ratios contribute zero.
The finite approximation costs \(O(X^{-2}n^{-9/10}/m)\) relative to \(W\) throughout the square of divisor pairs.

For \(z>K\) the global bound alone gives
\[
 |\Delta_n T(a,b)|/W\ll XB_X m^{-1}n^{-9/10}
 \le XB_X z^{-9/10}\le X^{-34/15}\log X .
\]
The target estimate for \(z>H\) still applies.
Even adding both \(1/64\) allowances and all uniform \(o(1)\) errors leaves a total below \(1/4\) for sufficiently large \(X\).
Symmetry covers \(a>b\).

### Source completeness and limits

I found the source support sufficient for these uses.
I checked [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) and the retained survey, arXiv math/0701397v2, printed p. 322 (PDF p. 1), equation (2) and the following Kronecker passage.
For the irreducible monic minimum with nonzero constant term, measure one would force a root of unity.
The qualification about products of cyclotomic factors for reducible polynomials does not affect this use.
The local finite-list argument proves the needed implication independently of the attribution.
I did not audit Kronecker's original proof.

The subsequent comparisons with [R1663](Yin_R_G1663_v1.md#finding), [R1126](Yin_R_G1126_v1.md#finding), [R0562 v1967](Yin_R_G0562_v1967.md#finding), [R1457](Yin_R_G1457_v1.md#finding), [R1662](Yin_R_G1662_v1.md#finding) and [R1257](Yin_R_G1257_v1.md#finding) agree at the interfaces checked above.
No larger theorem from those arguments is required.
In the [earlier matrix](../../claims/Yin_C_G0910_v13.md#matrix), \(r=n\gcd(a,b)\) contributes in (8) through its own \(mn\le H\) cutoff.
The [exterior-root comparison](../../claims/Yin_C_G0910_v14.md#margins) extracts \(as\) and \(bs\) in the two orders per sampled neutral point and twist, explaining the scale of the allowance under that comparison's hypotheses.
Neither construction is assumed to realize the new array.

The separation is a squared distance in the harmonic Gram form.
There is no unit-diagonal requirement, identification with the [skew matrix](../../claims/Yin_C_G0917_v171.md#skew), or construction of reflected polynomial traces satisfying the [inverse test](../../claims/Yin_C_G0917_v170.md#criteria).
The finding gives no uniform size estimate for \(L\), arithmetic sufficiency of the table, integral polynomial realization or resolution of [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Arithmetic floors](../../claims/Yin_C_G0917_v172.md#floors) | Table and complete proof of (1) for nontorsion units of full degree at every positive power. |
| [Finding](#finding) | [Array statement](../../claims/Yin_C_G0917_v172.md#statement) | Definitions, joint existence, all four bounds in (2), absolute constants, ranges and exception. |
| [Finding](#finding) | [Averages](../../claims/Yin_C_G0917_v172.md#average) | Valuation limits, prime counts and order of all parameter choices. |
| [Finding](#finding) | [Small primes](../../claims/Yin_C_G0917_v172.md#small) | Row sums, positivity, size and weighted valuation averages. |
| [Finding](#finding) | [Medium primes](../../claims/Yin_C_G0917_v172.md#medium) | Sign law, conditional densities, real Gram blocks, telescoping and higher correlations. |
| [Finding](#finding) | [Large primes](../../claims/Yin_C_G0917_v172.md#large) | Positivity, phase coefficients, ratio invariance and multiple-prime bound. |
| [Finding](#finding) | [Diagonal](../../claims/Yin_C_G0917_v172.md#diagonal) | Finite matrix, common approximation, global bound and separation. |
| [Finding](#finding) | [Primitive differences](../../claims/Yin_C_G0917_v172.md#primitive) | All ratios and conductors, truncation losses, approximation, tail and final coefficient. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0910_v14.md#products) | Definition (1), ordered pairs, exceptional omission and degree normalization. |
| [Finding](#finding) | [Kronecker criterion](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Attribution and applicability at the irreducible unit minimum. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Formula (3) and its iteration at every valuation. |
| [Finding](#finding) | [Coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) | Universal integral coefficient map in the preceding congruence. |
| [Finding](#finding) | [Prime estimates](../../claims/Yin_C_G0219_v9.md#selection) | Two elementary upper bounds only. |
| [Finding](#finding) | [Primitive transform](../../claims/Yin_C_G0910_v13.md#identities) | Sign, divisor convention, divisor count and totient bounds. |
| [Finding](#finding) | [Divisor estimate](../../claims/Yin_C_G0147_v7.md#sampling) | Elementary divisor bound at exponent \(1/20\). |
