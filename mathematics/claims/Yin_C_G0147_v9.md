---
author: Yin
---

# Dickman limits for primitive cyclotomic samples at least-common-multiple exponents

<a id="limit"></a>
## The torus and graph components at a fixed logarithmic power

Fix a real \(u>0\) and an integer \(c\).
For an integer \(Y\to\infty\) put
\[
 D_Y=\operatorname{lcm}(1,\ldots,Y),\qquad n=D_Y+c,\qquad M=Y^u .
\]
Write \(h_2\) for Haar probability on \(\mathbb T^2\) and \(h_c^{\rm gr}\) for the image of circle Haar probability by \(x\mapsto(x,x^c)\).
The [primitive-order measure](Yin_C_G0147_v7.md#sampling), with mass \(1/(Mm)\) at \((x,x^n)\) for every \(x\) of exact order \(m\le M\), satisfies
\[
     \nu_{n,M}\ \longrightarrow\
           \frac{(1-\rho(u))h_2+\rho(u) h_c^{\rm gr}}{\zeta(2)} .               \tag{1}
\]
Here \(\rho\) is the Dickman function, equal to one on \([0,1]\) and determined for \(v>1\) by \(v\rho'(v)=-\rho(v-1)\).
In particular the sampled sets retain a positive graph component at every fixed \(u\).
Since \(\log D_Y=\sum_{p^e\le Y}\log p\sim Y\) by the [prime number theorem at modulus one](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz), the cutoff satisfies \(M\sim(\log n)^u\).

For fixed integers \(a,b\) let \(A=a+bc\) and \(h=a+bn=A+bD_Y\).
If \(A\ne0\), the character integral in (1) tends to zero.
Indeed \(h\ne0\) eventually, and \(\log(2+|h|)=O_{a,b,c}(Y)\).
A divisor of both \(D_Y\) and \(h\) divides \(A\).
Among the other divisors \(m\le M\) of \(h\), those with a prime factor greater than \(Y\) number at most
\[
           M\sum_{\substack{p\mid h\\p>Y}}\frac1p
                  \le \frac{M\log(2+|h|)}{Y\log Y}.
\]
Every remaining \(m\) has all prime factors at most \(Y\) but exceeds the exponent of some \(p\) in \(D_Y\).
Let \(k_p\) be the smallest integer \(k\ge1\) with \(p^k>Y\).
Among all integers through \(M\) at most \(M\sum_{p\le Y}p^{-k_p}\ll M/\sqrt Y\) have this property.
For \(p\le\sqrt Y\) each summand is at most \(1/Y\), and for \(p>\sqrt Y\) bound it by \(1/p^2\).
Thus the number \(D_M(h)\) of all these divisors, including those of \(A\), is \(o(M)\).
The absolute character estimate \(2D_M(h)/M\) in the [sampling criterion](Yin_C_G0147_v7.md#sampling) proves the assertion.

If \(A=0\) and \(b\ne0\), then \(h=bD_Y\).
For \(m\mid D_Y\) the Ramanujan sum \(c_m(h)=\sum_{\operatorname{ord}x=m}x^h\) equals \(\varphi(m)\).
For \(m\) divisible by \(p>Y\), eventually \(p\nmid bD_Y\).
Multiplicativity of \(c_m(h)\) in \(m\) gives \(|c_m(h)|/m\le1/p\), since \(c_p(h)=-1\), \(c_{p^e}(h)=0\) for \(e\ge2\), and every other normalized factor has magnitude at most one.
These identities also follow from the divisor formula for \(c_m\) in the sampling criterion.
The remaining integers \(m\nmid D_Y\) with all prime factors at most \(Y\) have proportion \(O(Y^{-1/2})\) as above.
Consequently the character integral differs by \(o(1)\) from
\[
                   W_Y=\frac1M\sum_{\substack{m\le M\\m\mid D_Y}}
                                      \frac{\varphi(m)}m .                    \tag{2}
\]
The following computation gives \(W_Y\to\rho(u)/\zeta(2)\).
Finally the constant character has limiting mass \(1/\zeta(2)\) by the same sampling formula.
These are exactly the character integrals on the right of (1), which proves weak convergence by trigonometric approximation.

<a id="smooth"></a>
## The fixed-parameter smooth density and its totient weight

Let \(\Psi(x,Y)\) count positive integers at most \(x\) with all prime factors at most \(Y\), including one.
For \(x=Y^{v_Y}\) with \(v_Y\to u>0\), one has
\[
            \frac{\Psi(x,Y)}x\longrightarrow
            \sum_{j=0}^{\lfloor u\rfloor}\frac{(-1)^j}{j!}I_j(u),\qquad
 I_j(u)=\int_{\substack{t_1,\ldots,t_j\ge1\\t_1+\cdots+t_j\le u}}
                    \frac{dt_1\cdots dt_j}{t_1\cdots t_j},\quad I_0(u)=1.
                                                                            \tag{3}
\]
To prove this use inclusion-exclusion on the prime factors exceeding \(Y\), writing the \(j\)-th sum over ordered distinct primes and dividing by \(j!\).
There are at most \(\lceil u+1\rceil\) factors on a tail.
For \(j\ge1\), replacing \(\lfloor x/(p_1\cdots p_j)\rfloor\) by \(x/(p_1\cdots p_j)\) on tuples with product at most \(x\) costs \(O_u(x/\log Y)\).
Indeed after fixing the first \(j-1\) primes, the count of final primes is at most \(C x/(p_1\cdots p_{j-1}\log Y)\) whenever the last range is nonempty.
The sum \(\sum_{Y<p\le Y^{u+1}}1/p\) is bounded in terms of \(u\) by partial summation from the prime number theorem.
After division by \(x\) the extra tuples from allowing repeated primes have total reciprocal weight \(o(1)\), since any repeated pair costs \(\sum_{p>Y}p^{-2}\) times a bounded product of prime reciprocal sums.
On \([1,u+1]\), the measures \(\sum_{Y<p\le Y^{u+1}}p^{-1}\delta_{\log p/\log Y}\) converge weakly to \(dt/t\).
Indeed on every fixed interval with endpoints \(1\le v<w\le u+1\) the prime reciprocal sum tends to \(\log(w/v)\) by the same partial summation.
Their \(j\)-fold products give the integrals in (3), since the simplex boundary has limiting measure zero, also for \(v_Y\to u\) and \(u=j\).

The right side of (3) is continuous and is one through \(u=1\).
For \(v>1\) the boundary integral for \(I_j'(v)\) is obtained by setting \(t_j=v-\sum_{i<j}t_i\).
Multiplying the integrand by \(v=\sum_i t_i\) cancels each denominator in turn, and symmetry of the simplex boundary gives \(v I_j'(v)=j I_{j-1}(v-1)\).
At a threshold \(v=j>1\) the new term has zero derivative because its domain starts at a point and the \((j-1)\)-dimensional boundary volume is zero.
It follows that the right side of (3) satisfies the stated Dickman equation and hence equals \(\rho\), by successive integration over unit intervals.
It is nonnegative by (3), and \(v\rho(v)=\int_{v-1}^v\rho(t)\,dt\) for \(v\ge1\) by differentiation and the value at one.
This excludes a first positive zero, and the differential equation then gives \(0<\rho(v)<1\) for \(v>1\).

In (2) one may sum over all smooth \(m\) instead, with error \(O(Y^{-1/2})\) by the prime-power count in the first section.
Expanding \(\varphi(m)/m=\sum_{d\mid m}\mu_{\rm M}(d)/d\) over the smooth integers gives
\[
 W_Y=\sum_{\substack{d\le M\\ d\text{ has all prime factors }\le Y}}
                  \frac{\mu_{\rm M}(d)}{Md}\Psi(M/d,Y)+O(Y^{-1/2}).
\]
The summands are bounded in absolute value by \(1/d^2\).
For each fixed \(d\) the relative parameter of \(M/d\) tends to \(u\).
Dominated convergence and \(\sum_d\mu_{\rm M}(d)/d^2=1/\zeta(2)\) now prove the claimed limit of \(W_Y\).

<a id="resultants"></a>
## Exact cyclotomic resultant limits for the Selmer units

Set \(P_n(z)=z^n-z-1\), \(n=D_Y+c\), and retain \(M=Y^u\).
These are the [irreducible units of full degree under powers](Yin_C_G0147_v7.md#trinomial) for all large \(Y\).
With \(c_*=\int_{\mathbb T}\log^+|1+x|\,dh(x)\) and \(h\) circle Haar probability, one has
\[
 \frac1M\sum_{m\le M}\frac{\log|\operatorname{Res}(P_n,\Phi_m)|}{m}
   \longrightarrow
   \frac{(1-\rho(u))c_*+\rho(u)\int_{\mathbb T}\log|x^c-1-x|\,dh(x)}
        {\zeta(2)} .                                                        \tag{4}
\]
The normalizing weight is the [primitive resultant product](Yin_C_G0147_v7.md#resultants), so the left side is the integral of \(\log|y-1-x|\) against \(\nu_{n,M}\).
The logarithm has a singularity on the two-dimensional torus, and (1) by itself only applies to continuous tests.
For \(|x|=|y|=1\), the reverse triangle inequality gives
\[
       |y-1-x|\ge\big||1+x|-1\big|
                 =\frac{|x^2+x+1|}{1+|1+x|}.
\]
Thus the only singular projections are the two primitive cube roots, comprising a set \(Z\).
At \(x\in Z\), \(1+x\) has order six while \(x^n\) has order dividing three, so the finitely many possible sampled logarithms there are uniformly bounded.
Their total contribution is \(O(1/M)\).
Away from exact coincidences every primitive root of order \(m\le M\) has distance \(\gg1/M\) from \(Z\) by separation of rational arguments.
The disk count in the [fixed-polynomial resultant estimate](Yin_C_G0147_v7.md#resultants) bounds the first-coordinate mass within distance \(t\) of \(Z\) by \(O(t+\log(2M)/M)\).
Integrating this estimate down to the minimum distance, including the boundary term at \(\delta\), gives a limiting negative-tail bound \(O(\delta\log(2/\delta))\) on \(0<\operatorname{dist}(x,Z)<\delta\).
Both limiting components have uniform first marginal, so the same bound there follows by integrating \(\log(1/\operatorname{dist}(x,Z))\) on the circle.
These estimates permit truncation from below and passage to the full logarithm in (1).
Jensen integration in \(y\) gives \(c_*\) on \(h_2\), while restriction to the graph gives the second integral in (4).

For \(c=0\) or \(c=1\) the graph contributes zero, since its Laurent polynomial is \(-x\) or \(-1\).
The limit then equals \((1-\rho(u))c_*/\zeta(2)\), strictly between zero and \(c_*/\zeta(2)\) for every \(u>1\).
For \(0<u\le1\) the sum in these two cases is identically zero once \(n\ge3\), since each tested order already divides \(D_Y\).
For \(c=2\) the graph contributes \(\log((1+\sqrt5)/2)\), the logarithmic Mahler measure of \(x^2-x-1\).
It exceeds \(c_*\), since \(\log^+|1+x|\le\log2\) and is positive on only two thirds of the circle, whereas the cube of the golden ratio is \(2+\sqrt5>4\).
Thus the logarithmic-power cutoff on genuine units can give limits both below and above the torus value, according to the fixed shift of the exponent.

<a id="threshold"></a>
## Universal Haar mass at and above fixed powers of the logarithm

Let \(n\to\infty\) run through any sequence of positive integers and let \(M=M(n)\) be real with \(\log M/\log\log n\to\infty\).
Then \(\nu_{n,M}\to h_2/\zeta(2)\) weakly, and the [fixed-polynomial resultant limit](Yin_C_G0147_v7.md#resultants) holds for every Laurent polynomial satisfying its torus and nonvanishing hypotheses.
To see this fix a nontrivial character \((a,b)\) and put \(h=a+bn\), which is eventually nonzero and satisfies \(\log(2+|h|)\ll_{a,b}\log n\).
Fix \(U>1\) and put \(y=\lfloor M^{1/U}\rfloor\).
Every positive divisor \(m\le M\) of \(h\) either has all its prime factors at most \(y\) or is a multiple of a prime \(p>y\) dividing \(h\).
Thus for all sufficiently large \(n\),
\[
 \frac{D_M(h)}{M}
 \le \frac{\Psi(M,y)}{M}+
            \sum_{\substack{p\mid h\\p>y}}\frac{1}{p}
 \le \frac{\Psi(M,y)}{M}+\frac{\log(2+|h|)}{y\log y}.
\]
The second term tends to zero because \(y/\log n\to\infty\) for this fixed \(U\).
The first tends to \(\rho(U)\) by the [fixed-parameter smooth count](#smooth), since \(\log M/\log y\to U\).
The integral equation gives \(U\rho(U)=\int_{U-1}^{U}\rho(t)\,dt\le1\).
Letting \(U\to\infty\) now gives \(D_M(h)=o(M)\), as required by the [sampling criterion](Yin_C_G0147_v7.md#sampling).
Conversely, for every fixed \(u>0\) the [least-common-multiple sequence](#limit) has \(M\sim(\log n)^u\) and a nonzero graph component, so no single fixed logarithmic power suffices for all exponent sequences.

Now suppose \(\log M/\log\log n\to u\) with \(0<u<\infty\), still for arbitrary \(n\to\infty\).
Put \(y=\lfloor\log n\rfloor\) and write \(\lambda_{n,M}\) for the restriction of \(\nu_{n,M}\) to those orders \(m\) having at least one prime factor greater than \(y\).
Then
\[
                 \lambda_{n,M}\longrightarrow
                 \frac{1-\rho(u)}{\zeta(2)}h_2 .                          \tag{5}
\]
Indeed the complementary mass is \(M^{-1}\sum_{m\le M,\ m\ {\rm smooth}}\varphi(m)/m\), where smoothness is relative to \(y\).
The [totient-weight computation](#smooth) gives its limit \(\rho(u)/\zeta(2)\), since \(\log(M/d)/\log y\to u\) for each fixed \(d\).
This proves (5) on the constant character.
For a fixed nontrivial character put \(h=a+bn\) as above.
The total mass at conductors divisible by some \(p>y\) with \(p\mid h\) is at most
\[
       \sum_{\substack{p\mid h\\p>y}}\frac1p
               \le\frac{\log(2+|h|)}{y\log y}=o(1),
\]
because each conductor has mass at most \(1/M\).
Every remaining conductor in \(\lambda_{n,M}\) has a prime divisor \(p>y\) with \(p\nmid h\), so its normalized character sum satisfies \(|c_m(h)|/m\le1/p\le1/y\) by the prime-power calculation in the [first section](#limit).
Summing with weight \(1/M\) makes the contribution of all such conductors at most \(1/y\).
Trigonometric approximation proves (5).
Every subsequential weak limit of \(\nu_{n,M}\) therefore dominates \((1-\rho(u))h_2/\zeta(2)\) as a measure, and its part singular with respect to \(h_2\) has mass at most \(\rho(u)/\zeta(2)\).
The graph in (1) is Haar-null by its singleton vertical sections, so the least-common-multiple sequence attains both mass bounds.

For \(P_n(z)=z^n-z-1\), restricting to the conductors in (5) gives a normalized logarithmic resultant sum tending to \((1-\rho(u))c_*/\zeta(2)\).
Indeed the [negative logarithmic tail estimate](#resultants) is uniform in \(n\), also for the smaller positive measures \(\lambda_{n,M}\), so one may apply (5) to the truncated logarithm and remove the cutoff.
Each discarded conductor contributes the logarithm of the absolute value of a nonzero integer resultant divided by \(Mm\), which is nonnegative.
Consequently for every such sequence,
\[
 \liminf_{n\to\infty}\frac1M\sum_{m\le M}
          \frac{\log|\operatorname{Res}(P_n,\Phi_m)|}{m}
               \ge \frac{(1-\rho(u))c_*}{\zeta(2)} .                     \tag{6}
\]
This is positive for every \(u>1\), and the [exact limits at shifts zero and one](#resultants) attain (6) for each \(u>0\).

## Assessment history

### Decision dickman-cutoffs

| Field | Value |
| --- | --- |
| date | 2026-12-10T18:43 |
| status | proved |
| reason | The Dickman mixture and exact Selmer limits hold at the stated shifts. Independent review of the threshold also establishes the universal Haar mass and sharp lower bound at fixed logarithmic powers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Mixed weak limit](#limit) | Mixed weak limit. |
| argument | [Weighted smooth numbers](#smooth) | Weighted smooth numbers. |
| argument | [Selmer logarithmic limit](#resultants) | Selmer logarithmic limit. |
| argument | [Universal logarithmic-power threshold](#threshold) | Universal logarithmic-power threshold. |
| dependency | [Denominator criterion](Yin_C_G0147_v7.md#sampling) | Denominator criterion. |
| dependency | [Primitive resultant and disk count](Yin_C_G0147_v7.md#resultants) | Primitive resultant and disk count. |
| dependency | [Selmer units](Yin_C_G0147_v7.md#trinomial) | Selmer units. |
| dependency | [Prime number theorem](../audits/literature/Ked07/Yin_U001.md#ked07-u001) | Prime number theorem. |
| review | [Independent review of the mixture and resultant limits](../audits/reviews/Yin_R_G1260_v1.md#finding) | Independent review of the mixture and resultant limits. |
| review | [Independent review of the universal threshold](../audits/reviews/Yin_R_G1261_v1.md#finding) | Independent review of the universal threshold. |

## Current assessment

[Selected decision](#decision-dickman-cutoffs)
