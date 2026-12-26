---
author: Yin
---

# Simultaneous congruences and the failure to lift a sparse Taylor equation

<a id="question"></a>
## Can a common congruence force a sparse equation over the complex numbers?

On 2026-12-26T14:16 UTC I tested the [arithmetic choice in S25](../strategies/Yin_S_G0025.md#choice) as agent-S for Sheng Yin under the [individual decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [joint Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
This exploratory calculation is unreviewed.
It assumes a sequence of positive total logarithmic Mahler measures tending to zero.

Starting from any such sequence of unit minima, one can add cyclotomic factors of relative degree tending to zero so that the resulting germ agrees with one through degree \(N-1\) modulo \(2N!\), with \(N\to\infty\).
Yet for every fixed pair of positive integers \(r,S\), eventually no polynomial \(H\in\mathbb C[z,w]\) satisfies
\[
 \deg_w H\le r,\qquad \#\operatorname{supp}H\le S,\qquad
 H(0,w)\not\equiv0,\qquad H(z,G'(z))=O(z^N),                         \tag{1}
\]
where \(G'\) denotes the germ after multiplication of the input polynomial by the chosen factors.
Support counts exponent pairs, with no bound on the exponents of \(z\).
The construction also gives \(NT'b/d'\to\infty\) for the same modified input of degree \(d'\), with \(b,T'\) defined below.
The obstruction concerns an inference from congruences on a class allowing cyclotomic factors.
It leaves the choice of an equation on irreducible records open.

<a id="inputs"></a>
## Full powers and the available degree

Use natural logarithms, probability arclength \(\nu\) on the unit circle and [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(m\).
Let \(P\) be the monic integer minimum of a nontorsion algebraic unit of degree \(d\), with \(\mu=m(P)\to0^+\) along the hypothetical sequence.
For any monic integer polynomial \(A\) with constant term \(\pm1\), put
\[
 F_j(A;z)=\prod_{A(\beta)=0}(1-\beta^jz),\qquad
 G_A=\left(\frac{F_{2b}(A;z)}{F_b(A;z)}\right)^{1/b},\qquad G_A(0)=1,
\]
retaining all multiplicities, including collisions after powering.
Write
\[
 u_A=\frac1b\log\left|\frac{F_{2b}(A;z)}{F_b(A;z)}\right|,
 \qquad T_A=\int |u_A|\,d\nu,\qquad V_A=\frac{2\deg A}{b}.
\]
The boundary logarithm uses moduli almost everywhere and requires no branch on the circle.
The full products are integral by symmetry and have constant term one and measure \(m(F_j(A;z))=j m(A)\) by the root formula.
For the [dyadic choice of C917 v41](../claims/Yin_C_G0917_v41.md#applications), fix \(0<u<(\log 2)/48\) and take the first power of two \(b\) with \(b\mu\ge u\).
Then \(b\to\infty\), eventually \(u\le b\mu<2u\), and the sum of the two measures for \(P\) is \(3b\mu<6u<(\log 2)/8\).

Put \(G=G_P\) and \(D=d/b\).
By [C917 v25, (16) and the integral root calculation](../claims/Yin_C_G0917_v25.md#mixed), the quotient for \(P\) is one modulo \(2b\) and \(G\in1+2z\mathbb Z[[z]]\).
Indeed the inverse of the integral root in that calculation is integral, and the term of order \(j\ge1\) in the binomial expansion in the increment \(2bZ\), \(Z\in z\mathbb Z[[z]]\), has scalar factor of valuation \(j-v_2(j!)\ge1\) for \(b\ge2\).
Every exterior base of \(F_b(P;z)\) squares to a base of \(F_{2b}(P;z)\).
The difference \(b\mu>0\) of their measures ensures that the quotient has a surviving nontorsion zero or pole.
Thus [C917 v96, (1)–(3)](../claims/Yin_C_G0917_v96.md#statement) with the additional list empty gives \(2D=V_P\to\infty\).

<a id="congruences"></a>
## Prescribing a residue after division by the modulus

Choose \(N\) tending to infinity so slowly that, with \(q=N!\),
\[
                              q^2N^3\le D .                           \tag{2}
\]
The extra factor of \(q\) in this choice will pay for the odd primes in the later change of the boundary logarithm.
All congruences modulo \((m_0,z^N)\) below concern the coefficients of degrees \(0,\ldots,N-1\) modulo the indicated integer \(m_0\).

For \(1\le n<N\), let \(B_n(x)=x^{2bn}+1\).
Its \(b\)-th powers of roots give the roots of \(x^{2n}+1\) each \(b\) times, and its \(2b\)-th powers give the roots of \(x^n+1\) each \(2b\) times.
Consequently
\[
 F_b(B_n;z)=(1+z^{2n})^b,\qquad F_{2b}(B_n;z)=(1+z^n)^{2b},
 \qquad C_n=G_{B_n}=\frac{(1+z^n)^2}{1+z^{2n}}
                   =1+\frac{2z^n}{1+z^{2n}} .                       \tag{3}
\]
Multiplication of inputs multiplies their germs by the normalization at zero.
This adapts the successive coefficient choices of [C923 v1](../claims/Yin_C_G0923_v1.md#completion) to the quotient of full powers.

Put \(n_i=2^{2^i}\) for \(i\ge0\) and \(W=\sum_{n_i<N}z^{n_i}\).
Choose integers \(0\le e_n<2q\) in increasing order of \(n\) and put
\[
 P_1=P\prod_{1\le n<N}B_n^{e_n},\qquad
 G_1=G_{P_1}=G\prod_{1\le n<N}C_n^{e_n},\qquad
             (G_1-1)/2\equiv qW\pmod{(2q,z^N)} .                    \tag{4}
\]
Indeed if \(J\) is the current germ, multiplying it by \(C_n^{e_n}\) adds exactly \(e_n\) to the coefficient of degree \(n\) in \((J-1)/2\) and leaves all earlier coefficients unchanged.
This follows from \(J(0)=1\) and \(C_n^{e_n}=1+2e_n z^n+O(z^{2n})\).
Hence there is a unique allowed choice at each step.
The added degree is \(2b\sum_{n<N}n e_n=O(bqN^2)=o(d)\) by (2), and every added root has modulus one.

<a id="scale"></a>
## Increasing the boundary norm while preserving the residues

We need an exponent \(K\sim D/\sqrt N\) for which \(C_1^K\equiv1\pmod{(4q,z^N)}\).
The initial choice of a multiple of \(2q\) overlooked the loss of odd prime factors in \(2^j\binom Kj\).
For instance \(2^3\binom{6}{3}=160\) is not divisible by \(12\).
Write
\[
 q=2^s h,\qquad h\ \text{odd},\qquad L=2^{s+1},\qquad
 K=Lh^2\left\lfloor\frac{D}{Lh^2\sqrt N}\right\rfloor .
\]
Since \(Lh^2=2qh\le2q^2\), (2) gives \(K\sim D/\sqrt N\).

For the power of two \(L\), each \(2^j\binom Lj\) with \(j>0\) is divisible by \(2L\).
For \(1\le j\le L\), the identity \(j\binom Lj=L\binom{L-1}{j-1}\) gives
\[
 v_2\left(2^j\binom Lj\right)\ge v_2(L)+j-v_2(j)\ge v_2(L)+1
\]
because \(v_2(j)\le j-1\), and for \(j>L\) the term vanishes.
With \(C_1=1+2Z_1\), \(Z_1=z/(1+z^2)\), this gives \(C_1^L\equiv1\bmod 2L\) in the full integral series ring, hence the same for \(C_1^K\).
For each odd prime \(p\mid h\) and \(1\le j<N\), we have \(j\mid q\) and eventually \(K\ge N\), so
\[
 v_p\left(2^j\binom Kj\right)\ge v_p(K)-v_p(j)
                         \ge 2v_p(h)-v_p(j)\ge v_p(h).
\]
Terms with \(j\ge N\) vanish modulo \(z^N\) since \(Z_1\) has order one.
Combining the two coprime moduli \(2L\) and \(h\) gives the required congruence modulo \((4q,z^N)\).

For \(t=0,1\), the polynomial \(P_1B_1^{tK}\) has boundary logarithm \(u_{P_1}+tK\log|C_1|\).
The constant \(c=\int|\log|C_1||\,d\nu\) is finite by integrability of the logarithmic singularities and positive since \(C_1(1)=2\).
The two logarithms differ by a function of norm \(Kc\), so one has norm at least \(Kc/2\).
The same argument with \(t=1,2\) ensures that both candidates are reducible.
Use this latter pair and choose \(P'=P_1B_1^{tK}\) with the larger norm.
Write \(d'=\deg P'\), \(G'=G_{P'}\), \(T'=T_{P'}\).
Then
\[
 \begin{split}
 d'&=d+O(bqN^2+bK)=d+o(d),\qquad m(P')=\mu,\\
 m(F_{2b}(P';z))+m(F_b(P';z))&=3b\mu,\qquad V_{P'}=2d'/b,\\
 T'&\ge Kc/2,\qquad NT'b/d'\gg\sqrt N\longrightarrow\infty .
 \end{split}                                                         \tag{5}
\]
In particular the dyadic choice of \(b\) is unchanged.
By (4) and the congruence for \(C_1^K\),
\[
 G'\equiv1+2qW\pmod{(4q,z^N)},\qquad
 G'\equiv1\pmod{(2q,z^N)} .                                          \tag{6}
\]
Thus the single equation \(w-1\) works modulo every prime through \(N\) on this interval, with precision tending to infinity at every fixed prime.

<a id="independence"></a>
## Independence of the surviving columns over the complex numbers

Let \(U\in\mathbb Z[z]\) of degree less than \(N\) be the truncation of \(G'-1\) below \(N\) divided by \(2q\).
Equation (6) gives \(U\equiv W\bmod2\).
Suppose (1) holds and set \(A(z,y)=H(z,1+2qy)\).
This invertible affine substitution in \(w\) preserves the set of occupied exponents of \(z\), since it acts invertibly on each coefficient polynomial in \(w\).
There are at most \(S\) such exponents, including zero, and \(\deg_y A\le r\).
We have \(A(z,U)=O(z^N)\).

For all large \(N\) there are more than \(S\) disjoint intervals \([n_i,n_{i+1})\) with \(n_i>r+1\) and \(n_{i+1}\le N\).
Choose one containing no occupied exponent.
Modulo \(z^{n_{i+1}}\) only terms \(z^a y^k\) with \(0\le a<n_i\) and \(0\le k\le r\) can contribute.
At least one such term has a nonzero coefficient since \(A(0,y)\not\equiv0\).
The columns of coefficients of \(z^a U^k\) below \(n_{i+1}\) are integral.
Their reductions modulo two are represented by
\[
                   z^a\left(\sum_{\ell=0}^i z^{n_\ell}\right)^k .
\]
Their leading degrees \(a+kn_i\) are pairwise distinct and at most \((r+1)n_i-1<n_i^2=n_{i+1}\).
Thus no leading term is truncated and the reduced columns are linearly independent over \(\mathbb F_2\).
A square minor of full column size is odd, so the original columns are independent over \(\mathbb C\).
This contradicts the surviving nonzero coefficients of \(A\).
Only the integer columns were reduced modulo two, and the complex coefficients of \(H\) were unrestricted.

<a id="limits"></a>
## What the congruences leave undetermined

The comparison in [C917 v92](../claims/Yin_C_G0917_v92.md#statement) concerns rational approximations to a logarithmic derivative modulo primes with measure sum tending to zero and weighted degree \(o(N)\).
Here the measure sum stays bounded away from zero and \(N=o(V_{P'})\).
The [integral list in C917 v111](../claims/Yin_C_G0917_v111.md#identity) describes logarithmic coefficients with the indicated prime substitutions.
The calculation here prescribes a residue of the germ itself after division by the simultaneous modulus.
It uses the equation format of [C917 v100](../claims/Yin_C_G0917_v100.md#statement).
For comparison, (5) puts this example beyond the scale \(T'=O(1+V_{P'}/N)\) in [C917 v236, (3)](../claims/Yin_C_G0917_v236.md#statement).
The column argument proves the failure of (1) directly without invoking that estimate.

The extra factors can increase the boundary norm and destroy irreducibility while leaving the total logarithmic measure unchanged.
The construction gives no shrinking sequence without the initial hypothesis and no obstruction specific to strict irreducible records.
It also leaves open a separate choice of a rational multiplier of bounded joint height.
To lift the congruence \(G\equiv1\) on an unmodified record, one would need further arithmetic information, for example an absolute bound strictly below the modulus for every nonconstant coefficient on the same interval.
The simultaneous congruence alone leaves room for the independent columns above.
