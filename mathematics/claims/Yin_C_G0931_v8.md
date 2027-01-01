---
author: Yin
---

# Small cyclotomic resultants with simultaneous local realizations and congruences on dyadic grids

<a id="origin"></a>
## The finite contribution on a signed grid

On 1 January 2027 UTC I developed this candidate argument for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [the common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
I proposed the valuation construction as a strategy delegate for [the determinant question in S18](../strategies/Yin_S_G0018.md#rational-grid).
The coordinating researcher suggested using a further split prime to impose congruences with all the smaller local determinants.
The interval for this last prime will also control the relative error in the logarithmic weight.

For a nonzero integer polynomial \(P(X)=a\prod_{i=1}^d(X-\alpha_i)\) put
\[
 m(P)=\log|a|+\sum_i\log\max(1,|\alpha_i|),\qquad
 D_N(P)=|\operatorname{Res}(P,X^N+1)|.
\]
All logarithms are natural.
The [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) uses the integral normalization of Den09 v1, §1, pp. 1–2 and the deduction from Hay59, Part I, §1.2, pp. 3–4.
The [resultant product formula](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) gives, whenever the determinant is nonzero,
\[
                 0\le \frac{\log D_N(P)}{N}
                     \le m(P)+\frac dN\log 2 .                         \tag{1}
\]
Indeed each root contributes at most \(2\max(1,|\alpha_i|)^N\) and the leading coefficient contributes \(|a|^N\).
For a primitive input with \(N\ge2\) and \(N>d\), the interpretation of the middle term as the supremum of the finite-place precision in [C931 v6, (3)–(4)](Yin_C_G0931_v6.md#statement) assumes the specified price laws, including the one-place implication on the chosen extension.
The arithmetic argument below uses (1) independently of those laws.

On a [shrinking sequence of strict records](Yin_C_G0933_v35.md#records) all sufficiently late polynomials are monic irreducible reciprocal units with every positive power of a root retaining its degree.
A positive absolute lower bound in (1) at a dyadic \(N\) with \(N/d\) tending to infinity would exclude such a sequence.
We test the information retained by constructing the integer on each grid from prime valuations, requiring simultaneous realization on every finite set of primes and checking its residue at all primes up to a fixed multiple of its logarithmic size.

<a id="statement"></a>
## Valuations at all orders and agreement at the smaller primes

Write \(\Phi_n\) for the [cyclotomic polynomial of order \(n\)](../audits/literature/Bel17/Yin_U001.md#bel17-u001), of degree \(\varphi(n)\), and \(v_p(p)=1\).
Call \(2^k\) dyadic for every integer \(k\ge0\).
There are absolute constants \(c_0,C>0\) with the following property.
Take any sufficiently large \(d=2g\) with \(g\) even and put \(\lambda=1/\log d\).

One can choose simultaneously for all rational primes \(p\) a family of monic irreducible reciprocal polynomials \(P_p\in\mathbb Z[X]\) of degree \(d\) with constant term one and squarefree reduction at \(p\).
Each \(P_p\) has a root of modulus greater than two and every positive power of each root has degree \(d\).
Set
\[
 a_{p,n}=v_p(\operatorname{Res}(P_p,\Phi_n)),\qquad
 A_n=\prod_p p^{a_{p,n}}\quad(n\ge1).
\]
Each product has finite support.
For any finite set \(S\) of primes and any integers \(k_p\ge2\) for \(p\in S\), there is a single monic irreducible reciprocal \(P\in\mathbb Z[X]\) with the same degree, constant term and power degrees satisfying
\[
 P\equiv P_p\pmod {p^{k_p}},\qquad
 v_p(\operatorname{Res}(P,\Phi_n))=a_{p,n}
                         \quad(p\in S,\ n\ge1).                         \tag{2}
\]
The largest modulus of a root of \(P\) can be arbitrarily large.

We have \(A_n=1\) for \(n<d\), and for all \(n\ge d\) we have
\[
 \lambda\varphi(n)-n^{1/3}-C\log n
        \le \log A_n\le \lambda\varphi(n).                              \tag{3}
\]
In particular \(\log A_n/(\lambda\varphi(n))\to1\) uniformly for \(n\ge d\) as \(d\to\infty\).

For every dyadic \(n=2N\ge d\), one has
\[
 \begin{split}
 A_{2N}&=\left(\prod_{p\in U_{2N}}p\right)^2,\qquad
                p\equiv1\pmod{8N}\quad(p\in U_{2N}),\\
 A_{2N}&\equiv \operatorname{Res}(P_\ell,X^N+1)\not\equiv0\pmod\ell
            \qquad\text{for every prime }\ell\le c_0\lambda N .
 \end{split}                                                            \tag{4}
\]
The sets \(U_{2N}\) are nonempty and pairwise disjoint.
For each \(p\in U_{2N}\) exactly one inverse pair of roots of \(\overline{P_p}\) has order \(2N\).
Both roots lie in \(\mathbb F_p\) and each contributes valuation one.
The congruences in (4) hold for the same family \((P_\ell)_\ell\) throughout the tower.

For a monic polynomial \(F\) let \(F_{[b]}\) be the monic polynomial obtained by raising every root to its \(b\)-th power with multiplicity.
For all \(b,N\ge1\) and \(\epsilon=\pm1\), put
\[
 B^\epsilon_{b,N}=\prod_p p^{v_p(\operatorname{Res}((P_p)_{[b]},X^N-\epsilon))}.
\]
Then
\[
 B^+_{b,N}=\prod_{n\mid bN} A_n,\qquad
 B^-_{b,N}=\prod_{\substack{n\mid 2bN\\n\nmid bN}} A_n,\qquad
 0\le\log B^\epsilon_{b,N}\le\lambda bN.                                \tag{5}
\]
The polynomial in (2) realizes the valuations in both products at every \(p\in S\), for all \(b,N\) at once.

No single monic integer polynomial with constant term a unit realizes all the \(a_{p,n}\).
One can further arrange that for every fixed nonzero \(H\in\mathbb Z[X]\),
\[
         A_{2N}\ne D_N(H)
            \quad\text{for all sufficiently large dyadic }N .          \tag{6}
\]
The onset in (6) may depend on \(H\) and \(d\).

<a id="blocks"></a>
## The orders at each prime

We will select disjoint finite sets \(U_n\) for all integers \(n\ge d\), with
\[
                   p>4n^4,\qquad p\equiv1\pmod{4n}
                         \quad(p\in U_n).                               \tag{7}
\]
First describe the prescription at a prime once its membership has been decided.

Use [C536, §3](Yin_C_G0536_v1.md#fixed-prime-invisibility-proof) with the [finite fields and Frobenius of Hun74, Chapter V, §5, pp. 279–281](../audits/literature/Hun74/Yin_U006.md#hun74-u006).
For \(h\ge2\), the field of size \(p^{2h}\) contains an element of order \(r=p^h+1\) by the multiplicative group argument there.
Its degree is \(2h\), since a proper divisor of \(2h\) is at most \(h\) and \(r>p^h-1\).
Its \(p^h\)-th power is its inverse.
Its minimal polynomial over \(\mathbb F_p\) is therefore separable and reciprocal with constant term one.

Call a prime assigned if it belongs to one of the \(U_n\).
At an unassigned prime take this polynomial with \(h=g\).
At \(p\in U_n\) take the product of the polynomial with \(h=g-1\) and the two linear factors for \(u,u^{-1}\in\mathbb F_p^\times\) of order \(n\).
These elements exist by (7), are distinct since \(n>2\), and are disjoint from the other roots by degree.
Write \(\bar F\) for the specified reduction at \(p\).
The prime two is unassigned.
For odd unassigned \(p\), evenness of \(g\) gives \(p^g+1\equiv2\bmod4\).
For assigned \(p\), (7) gives \(p^{g-1}+1\equiv2\bmod4\).
Both orders exceed two, and \(2^g+1\) is odd and greater than one.
Thus none of the irreducible factors of degree at least two supplies a dyadic order, even after multiplying that order by a power of its residue characteristic.

<a id="lifts"></a>
## Prescribing the first valuation at every root

We choose the coefficients modulo \(p^2\) so that each lifted root \(\beta\) with reduction \(a\) of order \(r\) satisfies
\[
        v_p(\beta^r-1)=1,\qquad
        v_2(\beta^r+1)=1\quad\text{if }p=2 .                            \tag{8}
\]
Here is a common ring for the calculation.
Lift the monic irreducible factor of degree \(2h\) above to a monic polynomial \(G\) over \(\mathbb Z_p\).
The ring \(\mathcal O=\mathbb Z_p[Z]/(G)\) is complete and free over \(\mathbb Z_p\) in the power basis, with residue field \(\mathbb F_{p^{2h}}\).
Every element of nonzero reduction is a unit by lifting a residue inverse and summing a geometric series.
Every nonzero element is therefore a power of \(p\) times a unit, by taking the smallest valuation of its coordinates.
This makes \(\mathcal O\) a discrete valuation ring with complete fraction field, since each Cauchy sequence in the field becomes integral after multiplication by a fixed power of \(p\).

By the [simple-root case of Con26e, Theorem 9.1, p. 18](../audits/literature/Con26e/Yin_U001.md#con26e-u001), every root of \(\bar F\) lifts uniquely to a root in \(\mathcal O\) of any monic integral lift of \(\bar F\).
All derivatives at the residual roots are units.
The same argument for \(G\) lifts the \(p\)-th power of the residue of \(Z\) to a root of \(G\).
Sending \(Z\) to this root gives an endomorphism of \(\mathcal O\) reducing to Frobenius.
Its matrix has unit determinant, so it is an automorphism and preserves valuations.
Consequently a valuation test at one lifted root holds throughout its Frobenius orbit.
For reciprocal lifts, inversion also preserves both tests in (8).

Start with a monic reciprocal integer lift \(F_0\) of \(\bar F\) of degree \(2g\).
For \(H\in\mathbb Z[T]\) of degree less than \(g\) use
\[
             F_H(X)=F_0(X)+pX^g H(X+X^{-1}).
\]
The perturbation has exponents between \(1\) and \(2g-1\).
Let \(\beta_H,\beta_0\) lift the same root \(a\) for the corresponding polynomials.
Expanding \(F_H(\beta_H)=0\) modulo \(p^2\) gives
\[
 \begin{aligned}
 \frac{\beta_H-\beta_0}{p}&\equiv
      -\frac{a^g H(a+a^{-1})}{\bar F'(a)}\pmod p,\\
 \frac{\beta_H^r-1}{p}&\equiv\frac{\beta_0^r-1}{p}
      -\frac{r a^{r-1+g}}{\bar F'(a)}H(a+a^{-1})\pmod p .
 \end{aligned}                                                          \tag{9}
\]
The last multiplier is nonzero since \(p\nmid r\).
For odd \(p\) a constant \(H\) has at most one forbidden residue for the irreducible factor and at most one for the linear pair.
Since \(p\ge3\), some residue remains.

At two the only orbit has degree \(2g\).
Its trace \(a+a^{-1}\) lies in \(\mathbb F_{2^g}\) by inversion under the \(2^g\)-th power.
Its degree is at least \(g\) because \(a\) satisfies a quadratic over the trace field.
The values \(H(a+a^{-1})\) therefore run through \(2^g\) distinct elements.
In (9) avoid zero and one for the residue of \((\beta_H^r-1)/2\).
This gives both assertions in (8).
The same expansions show that the chosen residue polynomial modulo \(p^2\) suffices for (8) under every further lift.

For \(m\ge1\) it follows that
\[
                 v_p(\beta^{rm}-1)=1+v_p(m).                            \tag{10}
\]
Raising a unit congruent to one to an exponent prime to \(p\) preserves the valuation of its difference from one by the geometric sum.
For odd \(p\) and \(v_p(w)\ge1\), the term \(pw\) has uniquely lowest valuation in the binomial expansion of \((1+w)^p-1\).
At two, the first squaring gives valuation two by (8), and every subsequent squaring increases the valuation by one because the other factor then has valuation one.
This is the initial-depth calculation for the [local cyclic norm formulas in C256](Yin_C_G0256_v1.md#fixed-prime-actual-growth).

If \(r\nmid m\), the difference \(\beta^m-1\) is a unit.
Thus the contribution of this root to \(v_p(\Phi_j(\beta))\) is one exactly at
\[
                         j=rp^i\qquad(i\ge0),                           \tag{11}
\]
and zero elsewhere.
Indeed summing these proposed contributions over \(j\mid m\) gives exactly the valuation of \(\beta^m-1\) in both cases, which determines the contributions successively by the [factorization of \(X^m-1\)](../audits/literature/Bel17/Yin_U001.md#bel17-u001).
All roots occur in \(\mathcal O\), so summing (11) over the roots gives \(a_{p,j}\) with no further residue degree factor.

<a id="realization"></a>
## One polynomial at any finite set of primes

First impose the chosen residues modulo \(p^2\) at finitely many primes, including two.
More generally we may prescribe any monic reciprocal refinements modulo \(p^{k_p}\), \(k_p\ge2\), with the same constant term.
As in [the coefficient construction of C536](Yin_C_G0536_v1.md#fixed-prime-invisibility-proof), take a simultaneous integer lift \(F\) by the Chinese remainder theorem on the \(g\) free coefficients.
Let \(M\) be the product of the moduli and vary the polynomial through
\[
                     F(X)+tM(X+X^{d-1}),\qquad t\in\mathbb Z .
\]
The irreducible reduction at two gives irreducibility over \(\mathbb Q\), since [Gauss's lemma, Hun74, III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products) would turn a factorization into monic integer factors of positive degree.

For any fixed \(R>2\), on \(|z|=R\) we have \(|z+z^{d-1}|\ge R^{d-1}-R>0\).
For sufficiently large \(|t|\), the varying term strictly dominates \(F\) there.
By [Rouché's theorem, Sha23, Corollary 7.44, p. 83](../audits/literature/Sha23/Yin_U001.md#rouche-disk), the sum has exactly \(d-1\) roots inside the disk, counting multiplicity, since \(X+X^{d-1}\) has one root at zero and the rest on the unit circle.
There is exactly one root outside and no root on the boundary.
As in [C147 v12](Yin_C_G0147_v12.md#salem), the fiber of the power map on the conjugates over the power of that largest root is a singleton.
Every fiber has the same size, since automorphisms of the splitting field act transitively on the roots and commute with taking powers.
All positive powers consequently have degree \(d\).
Irreducibility and the exterior root exclude torsion roots.

For each \(p\), apply this construction to \(\{2,p\}\) to choose \(P_p\) once its prescription is fixed.
For (2), repeat it with the requested refinements from these \(P_p\), adding the original prescription at two if necessary.
Equations (8)–(11) establish (2) simultaneously at all orders.
The choice of \(R\) gives the assertion about the maximum root modulus.

<a id="primes"></a>
## A prime in a specified interval and residue class

We use absolute constants \(\eta>0\) and \(x_0\) such that whenever
\[
           x\ge x_0,\qquad 2\le q\le x^\eta,\qquad (a,q)=1,
\]
there are at least \(x^{9/10}\) primes in \((x/2,x]\) congruent to \(a\bmod q\).
This follows from [Thorner and Zaman, TZ24, arXiv v2, Theorem 1.1, p. 1](../literature/pdf/TZ24--arxiv-v2.pdf#page=1) and [p. 2, (1.2), (1.4) and (1.7)](../literature/pdf/TZ24--arxiv-v2.pdf#page=2).
I checked these statements and use them as established inputs without reviewing their original proofs.
The modulus here includes odd primes, so we keep the possible real zero in the estimate.

In their notation take \(h=x/2\), \(\varepsilon=1/50\) and denote their factor \(\lambda\) by \(\Lambda\).
Without an exceptional zero \(\Lambda=1\).
Otherwise (1.2) with exponent \(1/2\) gives \(1-\beta_1\gg q^{-1/2}\), and (1.7) gives
\[
             \Lambda\ge\tfrac18\min(1,(1-\beta_1)\log x)
                              \gg q^{-1/2}.
\]
For \(0<\eta\le1/100\) we have
\[
 \frac{\Lambda h}{\varphi(q)}
          \gg x^{1-3\eta/2}\ge x^{197/200}.
\]
This exceeds \(x^{\theta+\varepsilon}\) for large \(x\) in both cases \(\theta=7/12,32/37\).
The relative error is bounded by
\[
     C_1\exp\left(-\frac{c_1\log x}{\log q+o(\log x)}\right)
\]
with absolute positive constants for the fixed \(\varepsilon\), since \(x/h=2\) in (1.4).
The additional denominator terms are independent of \(q\) and are \(o(\log x)\).
Fix \(0<\eta\le1/100\) small enough that \(C_1\exp(-c_1/(2\eta))<1/2\).
Then take \(x_0\) large enough for the denominator to be at most \(2\eta\log x\) and \(h\ge4\).
The lower bound for the sum of \(\log p\), divided by \(\log x\), proves the stated prime count after enlarging \(x_0\).

<a id="selection"></a>
## Increasing the order and fixing the smaller primes

Fix \(c_0=\eta/100\) and enumerate the nonzero integer polynomials as \(H_1,H_2,\ldots\).
Process \(n=d,d+1,\ldots\) in increasing order.
Before processing \(n\), give every still undecided prime at most \(n\) the unassigned prescription.
Whenever a prime is selected into a set \(U_n\), give it its assigned prescription at once.
In both cases fix the lift \(P_p\) as above, using the same chosen residue modulo four at two.
These choices are permanent.
The lower bound on \(p\) in (7) ensures that all smaller primes whose determinants are needed at this step have their final polynomials.

Put
\[
 L_n=\lambda\varphi(n)-n^{1/3},\qquad
 T_n=\begin{cases}
           3L_n/4 & n\text{ dyadic},\\
           L_n & \text{otherwise}.
      \end{cases}
\]
The bound \(\varphi(n)\ge\sqrt{n/2}\) follows by multiplying \(\varphi(p^a)^2/p^a=p^{a-2}(p-1)^2\) over the exact prime powers in \(n\).
Only the factor for \(2^1\) is less than one.
In particular \(n^{1/3}+\log n=o(\lambda\varphi(n))\) uniformly for \(n\ge d\) as \(d\to\infty\), using \(\log d\le\log n\).
All targets are positive for sufficiently large \(d\).

Choose first from the \(n^3\) residue classes
\[
                1+4nt\pmod{4n^5},\qquad n^3\le t<2n^3 .
\]
They are distinct and coprime to \(4n^5\), and the displayed representatives are greater than \(4n^4\) and less than the modulus.
By [Xylouris, Xyl11, Theorem 1.1, p. 66](../audits/literature/Xyl11/Yin_U001.md#xyl11-u001), the least prime in each class is at most \(C_2(4n^5)^{5.18}\) for an absolute \(C_2\).
I use the previously inspected statement and rechecked [the theorem in the publisher edition](../literature/pdf/Xyl11.pdf#page=2), without auditing its proof.
The primes so obtained are distinct, satisfy (7) and have logarithms \(O(\log n)\).

At earlier stages \(m<n\) we use at most \(m\) primes each, so fewer than \(n^2\) of these candidates have been assigned.
The remaining primes suffice to exceed \(T_n\le n\) in the sum of twice their logarithms.
Take an initial segment in increasing order, stopping just before the first excess, and let \(V_n\) denote the chosen set.
Then
\[
             w_n=2\sum_{p\in V_n}\log p,\qquad
             0\le T_n-w_n\le C_3\log n                                \tag{12}
\]
for an absolute \(C_3\).
Each cost exceeds two, so even with one more prime the count is at most \(n\), as used in the induction.
For nondyadic \(n\) take \(U_n=V_n\).
For dyadic \(n\) we choose one further prime.

<a id="correction"></a>
## The simultaneous congruences on a negative grid

Suppose \(n=2N\) is dyadic and \(n\ge d\).
Let \(Y=c_0\lambda N\) and \(v=\prod_{p\in V_n}p\).
Every prime \(\ell\le Y<n\) already has its final prescription.
No root of \(\overline{P_\ell}\) has order \(n\).
Indeed the factors of degree greater than one have orders with an odd divisor greater than one, and an assigned linear pair at \(\ell\) would have been chosen at an earlier order.
At two the only root of \(X^N+1\) after reduction is one, which is absent from \(\overline{P_2}\).
Thus \(\operatorname{Res}(P_\ell,X^N+1)\) is a unit at \(\ell\).

For odd \(\ell\le Y\) write
\[
              \overline{P_\ell}(X)=X^g Q_\ell(X+X^{-1})
                    \quad\text{over }\mathbb F_\ell .
\]
This follows by grouping the opposite powers after division by \(X^g\) and using the recurrence for \(X^j+X^{-j}\) in \(X+X^{-1}\).
The roots of \(X^N+1\) are the distinct primitive \(n\)-th roots in this characteristic.
They form inverse pairs without fixed points.
The product of the values of \(\overline{P_\ell}\) at one pair \(z,z^{-1}\) equals \(Q_\ell(z+z^{-1})^2\).
Frobenius permutes the pairs, so we obtain
\[
 t_\ell=\prod_{\{z,z^{-1}\}} Q_\ell(z+z^{-1})\in\mathbb F_\ell^\times,
 \qquad t_\ell^2\equiv\operatorname{Res}(P_\ell,X^N+1)\pmod\ell .
\]
The sign from interchanging the polynomials is positive because \(d\) is even.

Choose the reduced residue class \(a\) modulo \(q\) determined by
\[
 q=4n\prod_{\substack{\ell\le Y\\\ell\text{ odd prime}}}\ell,\qquad
 a\equiv1\pmod{4n},\qquad
 a\equiv t_\ell v^{-1}\pmod\ell\quad(2<\ell\le Y,\ \ell\text{ prime}).
\]
The moduli are pairwise coprime, and \(v\) is a unit at these primes by (7).
For the primorial we use the [factorial estimate of C901 v618](Yin_C_G0901_v618.md#sum), with [Dus10, p. 4](../audits/literature/Dus10/readme.md#prime-powers) for attribution of the classical bound.
For every positive integer \(j\) the primes in \((j,2j]\) divide \(\binom{2j}{j}\le 2^{2j}\).
Summing at successive powers of two up to the first dyadic endpoint at least \(Y\) gives
\[
                   \log q\le \log(4n)+4Y\log 2 .                       \tag{13}
\]

Set \(x_n=\exp((L_n-w_n)/2)\).
Since \(\varphi(2N)=N\), (12) gives
\[
           \log x_n=\tfrac18\lambda N+O(n^{1/3}+\log n),\qquad
           \tfrac1{10}\lambda N\le\log x_n\le\tfrac16\lambda N          \tag{14}
\]
uniformly for sufficiently large \(d\).
Now \(\log(4n)=o(\lambda N)\) uniformly, and \(4c_0\log 2<\eta/10\).
Equations (13)–(14) give \(q\le x_n^\eta\), and \(x_n/2>4n^4\).
The intervals \((x_n/2,x_n]\) are strictly ordered along the dyadic sequence since \(2/10>1/6\) and \(\lambda N\) tends uniformly to infinity.

By the [interval estimate](#primes), at least \(x_n^{9/10}\) primes in this interval lie in the prescribed class.
Discard all previously assigned primes and the members of \(V_n\).
Also discard any candidate \(p\) for which
\[
                      (vp)^2=D_N(H_i)\quad\text{for some }1\le i\le n .
\]
At most one prime is discarded per polynomial.
The total exclusions are at most \(n^2+2n\), smaller than the available count by (14).
Choose a remaining prime \(p_n\) and set \(U_n=V_n\cup\{p_n\}\).
Then
\[
            L_n-2\log 2<2\sum_{p\in U_n}\log p\le L_n .                \tag{15}
\]
The square \((vp_n)^2\) has all the required residues, including the odd residue at two.
Every prime eventually receives a prescription, since it is decided at the latest when the increasing order reaches it or at the first step if it is smaller than \(d\).

<a id="bounds"></a>
## Contributions at all cyclotomic orders

At order \(n\), (11) gives the contribution \(2\sum_{p\in U_n}\log p\) to \(\log A_n\) from the pairs of order \(n\), with \(U_n\) empty for \(n<d\).
A linear pair from an earlier order \(m\) can contribute only if \(n=mp^j\) for its own prime \(p\) and \(j\ge1\).
Each prime is assigned once, so all these further contributions together are at most \(2\sum_{p\mid n}\log p\le2\log n\).

A root of a factor of degree \(2h\), with \(h=g\) or \(g-1\), contributes only at \(n=(p^h+1)p^j\) for \(j\ge0\).
Thus \(p\le n^{1/(g-1)}\) and \(n\ge2^{g-1}+1\).
The total from these factors is at most \(d n^{1/(g-1)}\log n\) in this range and vanishes below it.
In particular each product defining \(A_n\) is finite.
For \(n<d\) there is no contribution of any kind once \(d\) is large enough.
For \(n\ge2^{g-1}+1\) and \(g\ge7\), we have
\[
  \frac{d n^{1/(g-1)}\log n}{n^{1/3}}
       \le \frac{d\log n}{n^{1/6}}
       \le \frac{2g(g-1)\log 2}{2^{(g-1)/6}}=o(1)
\]
for sufficiently large \(g\), by monotonicity of \((\log x)x^{-1/6}\) beyond \(e^6\).
Also \(2\log n=o(n^{1/3})\) uniformly for \(n\ge d\).
The reserved \(n^{1/3}\) therefore covers the entire additional weight.
Together with (12) and (15) this proves (3) with \(C=\max(C_3,2)\).
The uniform ratio follows from the lower bound on \(\varphi(n)\) used in [the selection of primes](#selection).

For dyadic \(n=2N\) the extra contributions all vanish.
The linear pairs have odd residue characteristic and the other orders were checked in [the construction of the factors](#blocks).
It follows that \(A_{2N}=(vp_n)^2\) for \(2N\ge d\), proving (4).
For each \(H_i\) the exclusions in [the choice of the final prime](#correction) apply as soon as \(2N\ge\max(d,i)\), proving (6).

<a id="powers"></a>
## Multiplicativity and powering

The coefficients of \(F_{[b]}\) are integral for monic integer \(F\), for example by taking the characteristic polynomial of the \(b\)-th power of its companion matrix.
At every prime we have the exact identities
\[
 \operatorname{Res}((P_p)_{[b]},X^N-\epsilon)
                  =\operatorname{Res}(P_p,X^{bN}-\epsilon),\qquad
 (P_p)_{[2b]}(X^2)=(P_p)_{[b]}(X)(P_p)_{[b]}(-X).
\]
The first follows by multiplying the evaluations over all the original roots and the second by pairing the two signs, since \(d\) is even.
In particular the latter identity gives the norm under the substitution \(X\mapsto X^2\), as in [C933 v11, (9)](Yin_C_G0933_v11.md#norm) before removal of the monomial factors.
Each \(P_p\) and each polynomial realizing (2) has \(d\) distinct roots after every powering.

Factor \(X^{bN}-1\) into the \(\Phi_n\) with \(n\mid bN\).
For \(X^{bN}+1\) divide the factorization at \(2bN\) by that at \(bN\).
Multiplicativity of the resultant and (2) give the products and the finite realization in (5).
For either sign the sum of the degrees of the factors is \(bN\), so (3) and the initial unit values give the last bound in (5).
In particular \(B^-_{1,N}=A_{2N}\) on the dyadic grids.
For any finite list of these grids one can include every prime tested in (4) in \(S\).
The same polynomial in (2) then gives the residues on the entire list, by reduction of the resultant modulo each such prime.

<a id="splitting"></a>
## An obstruction from splitting at a single prime

There is also a reason for failure of simultaneous realization at all orders which is independent of the exclusions in (6).
Suppose a monic integer polynomial \(H\) with unit constant term realizes all \(a_{p,n}\).
It has no torsion root, since the corresponding resultant would vanish.
The prime two has a positive valuation at \(r=2^g+1\) by (11).
Thus some irreducible monic integer factor \(F\) of \(H\) has a common root with \(\Phi_r\) modulo two.
Since \(r\) is odd, \(X^r-1\) is separable there and the factorization over the divisors of \(r\) gives exact order \(r\) for this root.
Its degree is \(2g\) by the [finite field calculation](#blocks), so \(\deg F\ge d\).
The factor \(F\) has unit constant term and is the minimal polynomial of a nontorsion algebraic unit.

The [elementary splitting argument of C938 v2](Yin_C_G0938_v2.md#universality) gives an odd prime \(p\) at which \(F\) splits into distinct nonzero linear factors.
It uses an integral generator of the splitting field and prime divisors of its polynomial values, with the attributions to [Mil22, Theorem 5.1 and Remark 5.2](../audits/literature/Mil22/readme.md#simple-extension) and [Wal05, §4, Propositions 1–2](../audits/literature/Wal05/readme.md#splitting).
Then \(\bar F\) divides \(X^{p-1}-1\).
In the integral power basis modulo \(F\), multiplication by \(X^{p-1}-1\) has every entry divisible by \(p\).
Its determinant is the resultant by evaluation at the distinct complex roots of \(F\).
Consequently
\[
              v_p(\operatorname{Res}(H,X^{p-1}-1))\ge\deg F\ge d .
\]
For \(P_p\) the factors of degree \(2h\) have order \(p^h+1>p-1\).
Only the possible linear pair contributes at \(p-1\), with valuation one per root by (10).
Thus \(\sum_{n\mid p-1}a_{p,n}\le2\), contradicting the preceding inequality.
This obstruction uses all orders to test a common polynomial, while (6) already separates its values on the negative dyadic grids.

<a id="limits"></a>
## Scope of the obstruction

The normalized finite weight in (4) is at most \(1/\log d\) on every dyadic grid with \(N>d\).
It has this upper bound even with all the recursions in (5), the simultaneous congruences and the finite realizations at the original degree.
The local determinants in the congruences come from the full polynomials \(P_\ell\).
No bound on the measure of the polynomial realizing a finite set is imposed.
In particular the construction supplies no sequence of positive Mahler measures tending to zero.

For a genuine input the coefficients at every prime and the archimedean root product must come from the same polynomial.
The [one-prime denominator control](Yin_C_G0931_v1.md#denominator) has a common scale removed by relative precision, and [the specified cyclotomic padding](Yin_C_G0931_v1.md#padding) contributes units on dyadic grids.
Here each finite realization is monic integral and irreducible, and the loss \(d\log 2/N\) in (1) tends to zero when \(N/d\) tends to infinity.
The construction leaves open a lower bound using the common integer coefficients and strict record minimality.

## Assessment history

### Decision local-valuation-countertest

| Field | Value |
| --- | --- |
| date | 2027-01-01T05:45 |
| status | proved |
| reason | I accept the construction and both nonrealization statements after R3180 and R3186. The correction primes chosen at each dyadic level keep every previously determined local prescription. The valuation at the first return fixes the later layers including at two. The estimates reserve space for all the unintended layers. The finite realizations have no small-measure guarantee and the formal product at all primes cannot be treated as the determinant of their common global polynomial. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C931 v8](#statement) | A simultaneous valuation table with a growing residue cutoff, full power degrees in every finite realization and no global realization. |
| argument | [Local orders](#blocks) | The two possible large orbits and the extra inverse pair. |
| argument | [First valuations](#lifts) | Lifting at the odd primes and at two. |
| argument | [Finite sets of primes](#realization) | The common irreducible lift preserving the degrees of powers. |
| argument | [Prime sizes](#primes) | Available progressions and the extra prime for correcting residues. |
| argument | [Order of choices](#selection) | Which local data have been fixed at an earlier level. |
| argument | [Simultaneous correction](#correction) | The complete list of primes through the growing cutoff and the exclusions of fixed polynomials. |
| argument | [All orders](#bounds) | Weight of the assigned primes and of the additional layers. |
| argument | [Power identities](#powers) | Every sign and every exponent. |
| argument | [Global obstruction](#splitting) | The incompatible value at a completely split prime. |
| argument | [Scope](#limits) | The lack of a common small polynomial and the controls. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | One-variable convention. |
| dependency | [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) | The root product convention for the resultant. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic degrees and factorization. |
| dependency | [C536 v1](Yin_C_G0536_v1.md#fixed-prime-invisibility-proof) | The prescribed finite-field blocks and simultaneous coefficient construction. |
| dependency | [Hun74 U006](../audits/literature/Hun74/Yin_U006.md#hun74-u006) | Finite fields and Frobenius. |
| dependency | [Con26e](../audits/literature/Con26e/Yin_U001.md#con26e-u001) | Simple-root lifting. |
| dependency | [C256 v1](Yin_C_G0256_v1.md#fixed-prime-actual-growth) | The contribution at a first local order. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors and monic division. |
| dependency | [Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | The comparison on the chosen circle. |
| dependency | [C147 v12](Yin_C_G0147_v12.md#salem) | Degree preservation from a singleton fiber. |
| dependency | [Xyl11](../audits/literature/Xyl11/Yin_U001.md#xyl11-u001) | Uniform bound on the least prime in a reduced class. |
| dependency | [C901 v618](Yin_C_G0901_v618.md#sum) | The factorial estimate on the primorial. |
| dependency | [C933 v11](Yin_C_G0933_v11.md#norm) | Norm under squaring. |
| dependency | [C938 v2](Yin_C_G0938_v2.md#universality) | Existence of a split prime in the prescribed application. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record hypotheses. |
| support | [Dus10](../audits/literature/Dus10/readme.md#prime-powers) | Attribution for the elementary prime estimate. |
| support | [Mil22](../audits/literature/Mil22/readme.md#simple-extension) | The primitive element in the earlier splitting argument. |
| support | [Wal05](../audits/literature/Wal05/readme.md#splitting) | The prime divisors used in that argument. |
| support | [C931 v6](Yin_C_G0931_v6.md#statement) | The separate conditional interpretation by tensor precision. |
| support | [C931 v1](Yin_C_G0931_v1.md#denominator) | The cost of clearing the common scalar. |
| support | [C931 v1](Yin_C_G0931_v1.md#padding) | Units contributed by the specified padding. |
| review | [R3180](../audits/reviews/Yin_R_G3180_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3186](../audits/reviews/Yin_R_G3186_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-local-valuation-countertest)
