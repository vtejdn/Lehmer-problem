---
author: Yin
---

# Harmonic sums of cyclotomic resultants and small residue orders of units

<a id="harmonic"></a>
## A simultaneous bound for all orders in a finite interval

Let \(\alpha\) be a nontorsion algebraic integer unit of degree \(d\), let \(F=\mathbb Q(\alpha)\), and put \(\mu=\sum_\sigma\log^+|\sigma\alpha|\), with \(\sigma\) ranging over the \(d\) embeddings of \(F\).
For integers \(a,m\ge1\) put \(R_{a,m}=|N_{F/\mathbb Q}\Phi_m(\alpha^a)|\), where \(\Phi_m\) is the \(m\)-th cyclotomic polynomial.
All these norms are positive integers, including when the field of \(\alpha^a\) has smaller degree.
For \(M\ge1\) and any integer \(K\ge2M\),
\[
 S_a(M)=\sum_{m\le M}\frac{\log R_{a,m}}m
 \ \le\ \frac{4d\log K}{K}+\frac43\,a\mu K.                           \tag{1}
\]
In particular the [earlier bound for a complete cyclic norm](Yin_C_G0147_v5.md#statement) can be sharpened for \(h=a\mu/d\to0\) to \(\log|N(\alpha^a-1)|/d\ll\sqrt{h\log(1/h)}\).
The same upper bound holds for \(S_a(M)/d\) throughout \(M\le\frac12\sqrt{\log(1/h)/h}\), by rounding \(K=\lceil\sqrt{\log(1/h)/h}\rceil\).

The underlying inequality for all complete cyclic norms appears in Dubickas, *Three problems for polynomials of small measure*, Section 3, printed p. 283, from the determinant used by Bugeaud.
We use its full cyclotomic factorization.
For completeness set \(V_K(z)=\prod_{1\le j<K}(1-z^j)^{K-j}\) of degree \(D=K(K^2-1)/6\).
On the unit circle its absolute value equals that of the Vandermonde determinant on \(1,z,\ldots,z^{K-1}\).
Each row of the power matrix has Euclidean norm \(\sqrt K\), so \(|V_K|\le K^{K/2}\) there.
The maximum principle applied inside the disk and to the reverse polynomial gives \(|V_K(z)|\le K^{K/2}\max(1,|z|)^D\) everywhere.
Taking products over the original embeddings at \(z=\sigma(\alpha^a)\) gives
\[
 \sum_{m<K}\left(\sum_{\substack{1\le j<K\\m\mid j}}(K-j)\right)\log R_{a,m}
 \ \le\ (dK/2)\log K + D a\mu .
\]
For \(m\le K/2\) keep \(j=m,2m,\ldots,\lfloor K/(2m)\rfloor m\).
Each contributes at least \(K/2\) and there are at least \(K/(4m)\) of them.
Dropping the remaining nonnegative summands gives (1). [Dubickas, publisher's edition, p. 283](https://doi.org/10.4064/aa98-3-5)

<a id="places"></a>
## The prime ideals and their complete contributions

At a prime ideal \(\mathfrak p\) of \(F\) above \(p\), let \(r\) be the multiplicative order of \(\alpha\) in its residue field and set \(s=r/\gcd(a,r)\).
Write \(v=v_{\mathfrak p}\) for the additive valuation with value group \(\mathbb Z\).
In (1) the contribution of this prime is exactly
\[
 \log N\mathfrak p\left(\frac{v(\alpha^{as}-1)}s\,{\bf1}_{s\le M}
   +\sum_{\substack{j\ge1\\sp^j\le M}}
          \frac{v(\alpha^{as p^j}-1)-v(\alpha^{as p^{j-1}}-1)}{sp^j}\right).       \tag{2}
\]
In characteristic \(p\), the zeros of \(\Phi_m\) have exact order the prime-to-\(p\) part of \(m\).
Indeed for \((b,p)=1\) the roots of \(\Phi_b\) have exact order \(b\) by separability and the factorization of \(X^b-1\).
For \(j\ge1\), reduction of \(\Phi_{bp^j}(X)=\Phi_b(X^{p^j})/\Phi_b(X^{p^{j-1}})\) gives \(\Phi_b(X)^{p^{j-1}(p-1)}\).
Consequently only \(m=sp^j\) occurs at this place.
In the factorization of \(\alpha^{as p^j}-1\) the supported divisors are precisely \(s,sp,\ldots,sp^j\).
Taking successive differences and summing ideal valuations of each norm yields (2), without restrictions on ramification or an index of an order.
In particular (1) bounds \(\sum_{\mathfrak p:\,s\le M}\log N\mathfrak p/s\) simultaneously over all rational primes.
For \(a=1\) the full norm \(R_{1,m}\) equals the absolute resultant of the monic minimum of \(\alpha\) and \(\Phi_m\).

<a id="scale"></a>
## A necessary condition on the original degree scale

For a sequence of nontorsion units of degrees \(d\) with positive \(\mu\to0\), the degrees tend to infinity.
Indeed in bounded degree the coefficients of their minima are bounded by \(2^d e^\mu\), leaving only finitely many possibilities.
Put \(T_d=\sqrt{d\log(2d)}\).
For every fixed \(L>0\) and every sequence of positive integer bounds \(b_d\) such that \(b_d\mu\to0\),
\[
             \max_{1\le a\le b_d}S_a(LT_d)/T_d\longrightarrow0 .       \tag{3}
\]
To verify this, first fix any \(A>2L\) and use \(K=\lceil A T_d\rceil\) in (1).
The limsup of the first term divided by \(T_d\) is \(2/A\), while the second term divided by \(T_d\) tends to zero uniformly over these powers.
Let \(A\) increase.
Conversely, for an individual \(a\), any arithmetic lower bound \(S_a(M)\ge B\) gives
\[
                  \mu\ge \frac{3}{4aK}
                     \left(B-\frac{4d\log K}{K}\right)
                   \qquad(K\ge2M).
\]
Thus for \(a=1\) a uniform lower bound \(S_1(LT_d)\ge c T_d\) in large degree on all sufficiently small positive-measure units would give a uniform gap, by choosing \(A>\max(2L,2/c)\).
The determinant argument gives only the upper estimate, leaving that arithmetic lower bound open.

## Assessment history

### Decision harmonic-cyclotomic-bound

| Field | Value |
| --- | --- |
| date | 2026-12-10T18:34 |
| status | proved |
| reason | The complete norms of cyclotomic values obey the finite harmonic upper bound, prime-ideal identity and uniform original-degree restriction for small measures. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Harmonic cyclotomic sums](#harmonic) | Harmonic cyclotomic sums. |
| argument | [All finite places](#places) | All finite places. |
| argument | [Original degree scale](#scale) | Original degree scale. |
| dependency | [Earlier complete cyclic bound](Yin_C_G0147_v5.md#statement) | Earlier complete cyclic bound. |
| review | [Independent review of the harmonic norm bound](../audits/reviews/Yin_R_G1255_v1.md#finding) | Independent review of the harmonic norm bound. |

## Current assessment

[Selected decision](#decision-harmonic-cyclotomic-bound)
