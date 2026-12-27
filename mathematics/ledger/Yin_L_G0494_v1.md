---
author: Yin
---

# Testing the asymmetric height inequality on a record and its trace orders

<a id="question"></a>
## Can the field error be removed at the determinant length?

A strategy delegate for Sheng Yin proposed both tests below on 27 December 2026 UTC for the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common contract](../tasks/Yin_T_G0002_v1.md#contract) and [the comparison with powers](../strategies/Yin_S_G0034.md#volumes).
I worked through the normalization and the sizes of the errors.
These are exploratory deductions without independent review of the applications.
We use the [asymmetric inequality](../audits/literature/ND26/Yin_U001.md#nd26-u001) at its [reviewed input scope](../audits/reviews/Yin_R_G2337_v1.md#finding), with an absolute constant \(C_*=32^{18}\).
No result of the later sections of ND26 is used.

Consider [shrinking strict records](../claims/Yin_C_G0933_v35.md#records) with monic irreducible reciprocal minimum \(P\), root \(\alpha\), degree \(d=2g\) and natural logarithmic measure \(\mu=m(P)\to0\).
Put \(\mathcal L=1+\log d\), take an even \(k\sim(2/\mu)^{1/3}\), and write \(\tau=k\log k\).
For \(s\ge d\) use the remainder determinant \(D_s(P)\) and \(\gamma_s(P)=d^{-1}(\log D_s(P)-2(s-d)\mu)\) from [C933 v178](../claims/Yin_C_G0933_v178.md#statement).
That comparison gives a length \(H\) with \(H\mu/d\sim\tau\) and \(\gamma_H(P)\ge(1-o(1))\tau\).
In particular \(\log(H/d)=o(\tau)\).
The [linear comparison](../claims/Yin_C_G0933_v181.md#linear) and its elementary upper bound give \(1/\mu\ll\mathcal L^3\).

<a id="orders"></a>
## A common square in the discriminants

The evaluation matrix of the \(d\) conjugates at exponents \(0,\ldots,s-1\) is the square Vandermonde matrix times the remainder matrix.
Its squared row volume is \(|\operatorname{disc}P|D_s(P)\).
The row at a conjugate \(\beta\) has norm at most \(\sqrt s\max(1,|\beta|)^{s-1}\).
Hadamard's inequality gives
\[
  \log d-\frac{\log|\operatorname{disc}P|}{d}
     \ge \gamma_s(P)-\log(s/d)-2(1-1/d)\mu .
\]
In particular the deficit is at least \((1-o(1))\tau\) at \(s=H\).
This use does not require the optimization of [C147 v280](../claims/Yin_C_G0147_v280.md#statement).

Let \(P_j\) be the minimum of \(\alpha^j\), of degree \(d\) by power preservation.
Write \(P_j(z)=z^g S_j(z+1/z)\), \(A_j=|\operatorname{disc} S_j|\).
Reciprocity pairs distinct roots \(u,u^{-1}\) and neither is \(1\) or \(-1\).
Thus \(S_j\) is the monic integral minimum of \(\alpha^j+\alpha^{-j}\), with \(g\) distinct roots.
Each quadratic \(z^2-xz+1\) contributes \(x^2-4\) to its own discriminant and the resultant for two such quadratics with parameters \(x,y\) is \((x-y)^2\).
Consequently
\[
 |\operatorname{disc} P_j|=|S_j(2)S_j(-2)| A_j^2,\qquad
 \log A_1\le g(\log d-(1-o(1))\tau),\qquad A_j\le(de^2)^g\quad(j\mu\le1).
\]
For the last inequality use the square Vandermonde bound at \(s=d\) with \(m(P_j)=j\mu\).
In particular \(\tau=O(\mathcal L)\).
The recursion for \(u^j+u^{-j}\) expresses \(\alpha^j+\alpha^{-j}\) integrally in \(\alpha+\alpha^{-1}\).
Both generated fields have degree \(g\), so the change of integral power bases has nonzero integer determinant of absolute value
\[
 J_j=[\mathbb Z[\alpha+\alpha^{-1}]:\mathbb Z[\alpha^j+\alpha^{-j}]],\qquad
                                  A_j=A_1 J_j^2.
\]

<a id="radicals"></a>
## Simultaneous test over the rational numbers

For a prime \(t\in[8d,16d]\), take \(B=t^g\) and \(c_j=\gcd(B,A_j)\).
For all but \(O(\mathcal L^4)\) such primes we have \(\log c_j\le d\) simultaneously for every \(1\le j\le1/\mu\).
Indeed the sum of \(\log A_j\) over that range is \(O(d\mathcal L^4)\), and a bad prime accounts for more than \(d\) of this sum.
For the remaining primes put \(x=1\pm A_j/B\).
Then \(h(x)\ll d\mathcal L\) and, writing \(\operatorname{rad}\) for the product of the distinct prime divisors of a positive integer,
\[
 \begin{aligned}
 E_{\mathbb Q}(x)&=\log(B/c_j)-\log\operatorname{rad}(A_j/c_j)\\
 &\ge\log(B/A_1)-\log J_j-\log c_j
 \ge \tfrac12\log(B/A_1)-\log c_j\gg d\tau ,\\
 \rho_{\mathbb Q}(x)&\le\log t+\log\operatorname{rad}|B\pm A_j| .
 \end{aligned}
\]
Here \(A_j=A_1J_j^2<B\) and \(\tau\to\infty\).
The index square is essential for preserving the initial deficit when \(j\mu\) is close to one.

Use Theorem 2.1 over \(\mathbb Q\) with \(R=\max(4,\lceil C\mathcal L/\tau\rceil)\) for sufficiently large absolute \(C\).
The contribution of \(h(x)/R\) is at most half the lower bound for \(E_{\mathbb Q}(x)\).
Also \(R^{C_*}=o(d\tau)\) for the fixed exponent.
This gives, for both signs throughout the same window,
\[
               \log\operatorname{rad}|t^g\pm A_1 J_j^2|
                             \gg d\tau^4/\mathcal L^3 .
 \tag{1}
\]
The term \(\log t\) is negligible at this scale.
By the prime number theorem the primes at most \(d/\mathcal L^3\) contribute \(O(d/\mathcal L^3)\).
A little-oh upper bound in (1) on the larger primes for even one admissible choice on a subsequence of every shrinking record sequence would suffice for a contradiction.
No reason was found for such a bound.
Outside \(t\) the primes dividing \(A_j\) do not divide the difference, so a restriction on the prime support of the order indices alone would miss the required support.
The same lower calculation works for integer lists with the displayed sizes and square ratios even without trace orders.

<a id="powers"></a>
## Why applying the inequality directly to powers still loses the scale

In \(K=\mathbb Q(\alpha)\) use the weights \((\log N\mathfrak p)/d\) at prime ideals.
Write \(u=\mu/d\).
The field discriminant divides \(\operatorname{disc}P\) by the index square and hence \(\delta_K\ll\mathcal L\).
For \(a\ge1\) the radical weight \(B(a)\) of the primes dividing \(\alpha^a-1\) satisfies
\[
 |B(a)-au|\ll au/R+R^{C_*}\mathcal L^{C_*},\qquad R\ge4 .
 \tag{2}
\]
Indeed \(h(\alpha^a-1)=au+O(1)\), \(\rho_K(\alpha^a)=0\), and the difference between this height and \(B(a)\) is precisely the excess in Theorem 2.1.
This also bounds the extra weight from multiplicities since the normalized logarithmic norm of the integral element is at most its height.

For comparison with the [simple primitive divisor question](../claims/Yin_C_G0933_v2.md#statement), take a positive integer \(n\) with \(nu\ge\mathcal L^{C_*+31}\).
The following calculation indicates the scale of a lower sieve.
Put \(z=\log(2n)\log\log(3n)\), \(R=\lceil(\log z)^4\rceil\).
In the measure \(B(n)\) mark a prime ideal for each prime \(p\mid n,\ p\le z\) for which the order of \(\alpha\) in its residue field divides \(n/p\).
For a squarefree product \(b\) of these primes the simultaneous weight is \(B(n/b)\), because the gcd of the indicated exponents is \(n/b\).

Use [the elementary Brun–Hooley construction](../claims/Yin_C_G0917_v18.md#sieve) with the sieving primes restricted to \(p\mid n,\ p\le z\).
The proof uses only upper bounds on the sum of reciprocals in each block, so they persist for this subset.
With the notation there the lower weight \(W-W'\) has independent expectation at least \(0.999\prod_{p\mid n,\,p\le z}(1-1/p)\).
The two expansions have coefficients bounded in absolute value by one each.
Indeed the exceptional block in \(W'\) has one factor more than the truncation allows in that block and all other blocks stay within their truncations.
The products are at most \(z^{30}\) for large \(z\), since \(\sum_{i\ge0}(11+2i)2^{-i}=26\) and the remaining exact primes have bounded product.
Replacing the independent densities \(1/b\) times \(nu\) by (2) costs at most
\[
                  O\left(nu(\log z)/R+z^{30}R^{C_*}\mathcal L^{C_*}\right).
\]
Here \(\sum_b 1/b\le\prod_{p\le z}(1+1/p)\ll\log z\).
Both errors are \(o(nu/\log z)\).
For the second, the function \(z^{30}R^{C_*}\log z/n\) is bounded by an eventually decreasing smooth majorant obtained using \(R\le2(\log z)^4\).
At \(n_0=\mathcal L^{C_*+31}/u\) one has \(\log n_0=O_{C_*}(\mathcal L)\) from \(1/\mu\ll\mathcal L^3\).
Thus the second relative error there is \(O_{C_*}((\log\mathcal L)^{4C_*+31}/\mathcal L)\).

The primes \(p\mid n,\ p>z\) together remove at most
\[
      \sum_{p\mid n,\ p>z}(nu/p+\log2)
      \le (nu/z+\log2)\,\log n/\log z=o(nu/\log z)
\]
by the trivial height bound.
The nonsimple prime ideals cost at most the excess at \(a=n\) in (2), also \(o(nu/\log z)\).
Since \(\varphi(n)/n\gg1/\log z\) by the small-prime product and the same large-prime estimate, this comparison would retain at least \(0.99\varphi(n)u\) of simple exact-order weight for sufficiently late inputs.
I have not submitted this proposed refinement for separate adoption.

The height error in (2) still dwarfs the target \(Hu\sim\tau\) at the determinant length and the range \(qu=o(1)\) of the [power returns](../claims/Yin_C_G0345_v996.md#statement).
Different conjugate pairs can also have coincidences over the same rational prime.
The test over \(\mathbb Q\) avoids this field error but the proposed upper estimate for (1) would require a new use of the trace orders.
I defer both tests at those missing steps.
