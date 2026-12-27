---
author: Yin
---

# The asymmetric height estimate in Nguyen-Dang, Theorem 2.1

## Finding

I found the deduction of (2.1) justified for every number field at the stated scope of the two-step Witt input.
The inspected ND26 unit preserves the parameters and supplies a sufficient alternative covering bound.
I found no missing case or required change in its use of §2.
The precise bibliographic attribution of the sharper covering inequality on p. 7 remains unchecked here.

I completed this review for Sheng Yin at 2026-12-27T17:05 UTC as an isolated agent with no role in developing the proof or the source inspection.
I first read §2 of Khai-Hoan Nguyen-Dang, *Schinzel’s factorization conjecture*, Hexagon 2612.05226v1, printed and PDF pp. 5–10, and formed my findings taking the statement on pp. 8–9 as a hypothesis.
I checked the typeset symbols against page images where extraction obscured the notation.
I then compared the hypothesis with Ser26 U001 and G2334 v1 before reading ND26 U001 and the cited passages on the different, covering and prime count.
The following SHA-256 values identify the inspected inputs.

| Input | SHA-256 |
| --- | --- |
| ND26 v1 PDF | `9712d0fcc9d569c512357e4f819a7bf4f7b240ad8be50bbd30ab02fab02d78c7` |
| ND26 Yin U001 | `e9b0227366d71dc555a42e69d8e6743da400ae2a04ee7e2b15bdeee220b64e0e` |
| Ser26 Yin U001 | `aeea24e8c107e9b1e639433bbac6e3b2e7fa8d53d506747e80378cf6445b1f94` |
| Yin R G2334 v1 | `151398ec02b13affb17cc30484f72358f29c601cbb1138d70d08176ad8fcd2cb` |

### Statement and local choices

Let \(d=[F:\mathbb Q]\), \(\mathcal L=1+\log d\), \(\delta_F=d^{-1}\log|\operatorname{Disc}F|\), and take \(x\in F\setminus\{0,1\}\) and an integer \(R\ge4\).
Use natural logarithms, absolute values extending the ordinary ones and weights \([F_v:\mathbb Q_v]/d\) in \(\langle\cdot\rangle\).
Write \(h=h(x)=\langle\log^+|x|_v\rangle\) and put
\[
 \rho=\frac1d\sum_{\operatorname{ord}_{\mathfrak p}x\ne0}\log N\mathfrak p,\qquad
 E=h(x-1)-\frac1d\sum_{\operatorname{ord}_{\mathfrak p}(x-1)>0}\log N\mathfrak p .
\]
Each finite prime in either sum occurs once.
For \(A=32^{18}\) the assertion is
\[
 E\ll h/R+R^3\rho+R^A(\mathcal L^A+\delta_F)
\]
with an absolute constant.
In particular the factor \(R^A\) multiplies the discriminant term as well.
Each finite prime at which \(\prod r_i^{a_i}\) has nonzero order occurs in the support of some \(r_i\), giving \(\rho_F(\prod r_i^{a_i})\le\sum_i\rho_F(r_i)\) for integer exponents and \(r_i\in F^\times\).

Put \(L_v=-\log|x|_v\), \(J_v=\log^+|x-1|_v^{-1}\) and \(\sigma_v=(\log p)/e_v\) over \(p\), zero at infinity.
The weight \(e_vf_v/d\) converts \(\sigma_v\) to \((\log N\mathfrak p)/d\).
The product formula gives \(\langle L_v\rangle=0\), \(\langle(-L_v)_+\rangle=h\), \(\langle|L_v|\rangle=2h\) and \(\langle J_v\rangle=h(x-1)\).
Removing one step at each finite zero gives \(E=\langle(J_v-\sigma_v)_+\rangle\), and \(\rho=\langle\sigma_v\mathbf1_{L_v\ne0}\rangle\).

Set \(B=R^2,\ D=B-1,\ K=2B\).
For \(x=c+U^k w,\ \lambda=U^\nu,\ s=-\log|U|_v\), the two chart bounds are \(s\ge0\) and \(ks\le-\log|x-c|_v\).
The tuples \((c,k,U,\nu)\) in rows \(0,+,-,1\) are
\[
 (0,0,1,0),\quad (0,K,u,-DK+B),\quad
 (0,-K,u,B(K+1)),\quad (1,2,u,-R).
\]
At a finite place with \(L_v\ne0\) one has \(J_v=0\).
Round \(|L_v|/K\) down for row \(+\) at \(L_v>0\) and up for row \(-\) at \(L_v<0\), in steps of \(\sigma_v\).
These directions give \(ks\le L_v\).
At \(L_v=0\) round \(J_v/2\) down for row 1, giving \((J_v-\sigma_v)_+\le2s\le J_v\) by integrality.
Every zero rounding admits row 0 since then \(L_v\ge0\), and it imposes no condition on \(u\).

At infinity \(J_v>2\) implies \(1-e^{-2}<|x|_v<1+e^{-2}\), hence \(|L_v|\le1\).
Row 1 with \(J_v/2-1<s\le J_v/2\) is admissible.
For \(J_v\le2\) use row \(+\) with \(L_v/K-1<s\le L_v/K\) if \(L_v>K\), row \(-\) with \(-L_v/K<s\le-L_v/K+1\) if \(L_v<0\), and row 0 on the closed interval \(0\le L_v\le K\).

The unrounded middle rows give \(\nu s=Q_v=-DL_v+(-L_v)_++(B/K)|L_v|\).
Rounding adds at most \(B(K+1)\sigma_v\) at finite places with \(L_v\ne0\), including the switch to row 0.
At infinity the cost in \(\nu s-Q_v+RJ_v/2\) is at most \(B(K+1)+R\) on the middle rows, \(DK+R\) on row 0 and \(D+R\) on row 1.
Thus \(\nu s-Q_v+R(J_v-\sigma_v)_+/2\) is bounded above by \(10BK(\sigma_v\mathbf1_{L_v\ne0}+\mathbf1_{v\mid\infty})\).
Since \(\langle Q_v\rangle=2h\) and the archimedean weights sum to one, changing sign gives (2.2) in the form \(\langle\log|\lambda|_v\rangle\ge RE/2-2h-10BK(1+\rho)\).

### Simultaneous approximation and the covering constant

For each positive prescribed finite order \(n=s/\sigma_v\), choose a residue in \(\mathfrak p^n\setminus\mathfrak p^{n+1}\) modulo \(\mathfrak p^{n+1}\).
The Chinese remainder theorem gives a translate of \(I=\prod\mathfrak p^{n+1}\) in \(\mathcal O_F\), including \(I=\mathcal O_F\) for the empty product.
Let \(t_v\) be the lower endpoint at infinity and zero in row 0 and at finite places.
At the prescribed primes \(s+\sigma_v\le2s\le2(|L_v|+J_v)\), using discreteness also for the upward rounding.
As \(t_v\le |L_v|+J_v\) and \(h(x-1)\le h+\log 2\), this gives
\[
 A_0=d^{-1}\log NI\le6h+2,\qquad T_0=\langle t_v\rangle\le3h+1,\qquad
 M=\delta_F+A_0+T_0 .
\]

Use the trace inner product \(\operatorname{Tr}(z\bar w)\) and let \(S\) multiply the archimedean components by \(e^{t_v}\).
Since \(I\mathcal O_F=I\), the condition \(\operatorname{Tr}(zI)\subseteq\mathbb Z\) means \(zI\subseteq\mathfrak D_F^{-1}\), or \(z\in\mathfrak D_F^{-1}I^{-1}\).
The trace matrix on an integral basis gives the index of \(\mathcal O_F\) in its trace dual as \(|\operatorname{Disc}F|\), hence \(N\mathfrak D_F=|\operatorname{Disc}F|\) as in Con26g.
Write \(B_p\) for the unit ball of the \(p\)-norm in orthonormal coordinates, \(\lambda_1\) for the first minimum and \(\mu\) for the covering radius in the indicated norm.
The Euclidean dual of \(\Lambda=SI\) is \(S^{-1}\overline{\mathfrak D_F^{-1}I^{-1}}\) with componentwise conjugation.
Before conjugation and scaling, each nonzero element generates an ideal contained in the fractional ideal, so its absolute field norm is at least \(e^{-d(\delta_F+A_0)}\).
Scaling contributes \(e^{-dT_0}\) to the product of moduli with complex places counted twice.
The arithmetic and geometric mean inequality for the \(d\) squared moduli gives \(m=\lambda_1(\Lambda^*,B_2)\ge\sqrt d\,e^{-M}\).

I checked the bound \(\mu(\Lambda,B_2)m\le d/2\) used on p. 7 directly.
For \(d=1\) it follows from the spacing of a lattice and its dual.
For \(d\ge2\) take \(s=\sqrt d/m\) and write
\[
 G_b(y)=\sum_{x\in\Lambda}\exp(-\pi\|x-y\|_2^2/b^2).
\]
Its Fourier coefficient at \(v\in\Lambda^*\) is \(b^d e^{-\pi b^2\|v\|_2^2}/\operatorname{covol}(\Lambda)\), by integrating over a fundamental domain, unfolding and taking the product of one-dimensional Gaussian transforms.
Both the periodization and the Fourier series converge absolutely and uniformly on a compact fundamental domain by Gaussian decay.
Disjoint balls of radius \(m/2\) bound the number of dual vectors in \(jm\le\|v\|_2<(j+1)m\) by \((2j+3)^d\).
Since \(2j+3\le5^j\) for \(j\ge1\), the nonconstant coefficients relative to the constant term have absolute sum at most \(\sum_{j\ge1}(5e^{-\pi})^{dj}\le1/15\) for \(b=s\), and at most \(\sum_{j\ge1}(5e^{-2\pi})^{dj}<1/100\) for \(b=\sqrt2s\).
For \(r=\operatorname{dist}(y,\Lambda)\), termwise comparison gives
\[
 e^{\pi r^2/(2s^2)}
 \le G_{\sqrt2s}(y)/G_s(y)
 \le 2^{d/2}(101/100)(15/14)<e^{\pi d/8},
\]
where the last inequality follows from \(303/140<e^{\pi/4}\) and \(d\ge2\).
Thus \(r\le d/(2m)\), sufficient for every translate and for the paper's threshold \(16\sqrt d\,e^M\).

The alternative in ND26 U001 also works.
In orthonormal coordinates put \(r_0=\sqrt{\log(8d)/\pi}\).
The Ban95 bounds give \(\beta(r_0 B_\infty)\le1/4\) and \(\alpha(4dB_1)\le1/4\) with the unshifted Gaussian mass in the denominator.
If \(\mu(\Lambda,B_\infty)\lambda_1(\Lambda^*,B_1)>4dr_0\), dilate \(\Lambda\) by a factor strictly between \(r_0/\mu(\Lambda,B_\infty)\) and \(\lambda_1(\Lambda^*,B_1)/(4d)\).
A translate missing the cube gives normalized Gaussian mass at most \(1/4\), while dual exclusion gives at least \(1-2\alpha(4dB_1)\ge1/2\).
This is the direction required in Lemma 1.5, correcting the reported reversed comparison on Ban95 p. 222 as checked in G1518.
Consequently \(\mu(\Lambda,B_2)\le\sqrt d\,\mu(\Lambda,B_\infty)\le4dr_0e^M=R_0\) since the dual sum norm dominates its Euclidean norm.

For Ked07 Theorem 4 take modulus one, class one and error exponent two.
Subtracting the prime counts at \(X\) and \(X/2\) gives \(\gg X/\log X\) primes in that interval, since the logarithmic integral difference is at least \(X/(2\log X)\).
Their product exceeds \(NI\) for \(X=C(1+\log NI)\) with an absolute sufficiently large \(C\).
This gives a prime \(p_0\le X\) coprime to \(NI\) even when \(NI=1\), with no effective threshold required.

Take the least power \(b\) of \(p_0\) at least \(8R_0\) for the alternative, or at least the paper's threshold for its Euclidean estimate.
The scaled translate gives \(Sz\) within \(b/8\) of the vector with entries \(2b/3\), since the paper's radius is at most \(d/(2m)\le\sqrt d\,e^M/2\) and the alternative radius is at most \(R_0\).
Each component error is at most \(b/8\), including at complex places.
Hence \(u=z/b\ne0\) satisfies \(e^{-1}<13/24\le e^{t_v}|u|_v\le19/24<1\) at infinity.
The denominator preserves the prescribed orders, and any additional zeros or poles at finite places occur in row 0.
Integrality of \(z\) and the archimedean bounds give \(h(u)\le\log b\).
Both thresholds have logarithm \(O(M+\mathcal L)\), and \(\log p_0\le\log C+\log d+A_0\) since \(1+dA_0\le d e^{A_0}\).
Minimality of the power costs at most \(\log p_0\) beyond the logarithm of the threshold, giving \(h(u)\ll h+\mathcal L+\delta_F\) uniformly.

### The two-step input and the polynomial criterion

With \(Y=R^{32}\), the Ser26 range parameters \((n,s,b,y,\kappa,\Lambda)=(2,2,32,R,A,0)\) require exactly \(H\ge R^A(\mathcal L^A+\delta_F)\) for any \(d\), including equality.
Here \(n+8=10\le32,\ s<32,\ y\ge2,\ \kappa=b^{18}\), and G2334 identifies the number-field instance for the small interpolants.
The original point is \((x,u,u^{-1})\) with \(uu^{-1}=1\) and height bounds \(h(x),h(u)\le H\) on the first two variables.
The full ring with unit modulus permits the approximant zero for finite chart coordinates of modulus at most one.
The converse follows from integrality and the ultrametric inequality.
The zero chart weights give radius one at infinity, and the zero family parameters leave the required mean \(H/Y^2\).
A finite set of nonzero selected multiplier values ensures finite support in the logarithmic average.

Use the four lists \((U,(x-c)U^{-k})\) with multipliers \(U^\nu\) and the two empty lists with multipliers \(1,x\).
The width is \(7+4(2+2)+2(0+2)=27\).
With the inverse treated separately, all degrees are at most \(B(K+1)\le Y\) and each coefficient length is at most \(2\le2^Y\), so the signed products need no extra coefficients.
The second mean can equal \(h(x)\ge H/Y^2\).
If the first mean reaches \(H/Y^2\), the two-step input supplies a prime \(\ell>B(K+1)\) with one Witt point and both sets of pairs fixed before all polynomial tests.
Only existence beyond each cutoff is needed.

The printed field on p. 7 is \(\mathbf k=\overline{\mathbb F}_\ell\).
The input supplies a commutative \(\mathbf k\)-algebra \(S\) and a unital \(\mathbf k\)-algebra map \(\pi:S\to\mathbf k\) splitting the scalar inclusion.
Truncation preserves the inverse and integer evaluation, including \((c,0)\) for \(c=0,1\).
Solving the ghost identities over the integers gives the carry \(C(X,T)=(X^\ell+T^\ell-(X+T)^\ell)/\ell\) and second product coordinate \(X^\ell V+T^\ell Z+\ell ZV\).
The carry has integral coefficients before reduction, and the last product term vanishes after reduction.
The second ghost of the multiplier becomes \(\lambda_0^\ell\).
These operations require no cancellation in \(S\).

At each pair in \(\mathcal V_0\) or \(\mathcal V_1\) the multiplicative nonarchimedean seminorm is trivial on \(\mathbf k\) and \(t\ge0\).
For each of the three vectors the bound is \(\|a\|=\max(|a_0|,|a_1|^{1/\ell})\le e^t\), with weights \(1,\ell\) and test budget \(N=Y^2\ell\).
Exponentiating the least allowed logarithmic radius gives \(M_f=\max(\{1\}\cup\{\|f_j\|\}_j)\) as the radius, including \(M_f=1\) for an empty list.
Thus the test is \(|\lambda_0^\ell g|\le M_f^N\) for each pair and every chart of one family.
Suppose (2.4) gives \(0\ne L(X)=\sum_i A_i(X,Z)G_i(X,Z)\) with \(\operatorname{wt}A_i<N\) and \(\operatorname{wt}G_i\le N\).
At the Witt point \(\boldsymbol x=(\xi_0,\xi_1)\) the reconstructed vector \((c,0)+_W\boldsymbol U^k\cdot_W\boldsymbol w\) equals \(\boldsymbol x\) by the definition of \(\boldsymbol w\).
The multiplier satisfies \(\lambda_0^\ell=U_0^{\ell\nu}\) even for negative \(\nu\), since \(U_0\) is a unit.
By (2.5), \(U_0^{\ell\nu}G_i(\xi_0,\xi_1)\) is a polynomial of weight at most \(N\) in the two chart vectors, so each monomial is bounded by \(M_f^N\) on \(\mathcal V_0\).
The ultrametric inequality gives the same bound on the sum for every chart.
The degree condition on \(G_i\) makes each value an eligible test.
All these tests give the simultaneous upper bound \(e^{-tN}\) on \(\mathcal V_1\).
There \(|A_i(\xi_0,\xi_1)|\le e^{t(N-1)}\) by integral weights and strict inequality in (2.4), hence \(|L(\xi_0)|\le e^{-t}\).
If \(|\xi_0|>1\), then \(t>0\) and the unique leading term forces \(|L(\xi_0)|=|\xi_0|^{\deg L}\ge1\), including constant \(L\).
Thus \(|\xi_0|\le1\) everywhere on \(\mathcal V_1\), also directly at \(t=0\).
The second family passes there for \(g=1\) with left sides \(1,|\xi_0|^\ell\), even if the seminorm kills \(\xi_0\).
The contradiction \(\pi(1)=0\) proves the strict upper bound in Lemma 2.3.

### Construction for every sufficiently large prime

Fix any prime \(\ell>B(K+1)\).
The strip \(D\ell\le i+\ell j\le B\ell\) contributes \(\ell+1\) choices of \(i\ge0\) for each \(0\le j\le D\) and one term \(Z^B\), giving dimension \(B(\ell+1)+1\).
Translation by \((1,0)\) does not increase weight since the carry then has degree at most \(\ell-1\).
The conditions below weight \((R+1)\ell\) number at most \(\sum_{j=0}^R(R+1-j)\ell=(R+1)(R+2)\ell/2<B\ell\), already strict at \(R=4\).
The homogeneous linear conditions therefore admit a nonzero \(P\) supported in the strip.
The carry derivative \(X^{\ell-1}-(X+c)^{\ell-1}\) makes \(\partial=\partial_X-X^{\ell-1}\partial_Z\) commute with translation pullback by the chain rule.
Each surviving derivative lowers weight by one.
For \(P_a=\partial^aP,\ 0\le a\le B\), the lower bounds are \(D\ell-a\) at zero and \((R+1)\ell-a\) after translation by one, with common upper bound \(B\ell\).

The inverse \((U_0^{-1},-U_0^{-2\ell}U_1)\) gives the same power formula for negative exponents.
In the product with \(\boldsymbol w\) the coordinates are \(U_0^kw_0\) and \(U_0^{k\ell}w_1+kU_0^{(k-1)\ell}U_1w_0^\ell\).
For a translated monomial \(X^i Z^j\) put \(t=(i+\ell j)/\ell\).
Choosing the latter summand \(b\le j\le t\) times and multiplying by \(U_0^{\ell\nu}\) gives a scalar multiple of
\[
 U_0^{\ell(\nu+kt-b)}U_1^b w_0^{i+\ell b}w_1^{j-b}.
\]
The lower bounds for the exponent divided by \(\ell\) in rows \(+,-,1\) are \(1-(K-1)a/\ell,\ (K+1)(B-t),\ 1-a/\ell\), respectively.
All are nonnegative, including \(t=B\) in row \(-\).
The total weight divided by \(\ell\) is \(\nu+(k+1)t\), at most \(K+2B,\ B(K+1),\ 3B\) in the same order.
Row 0 needs only \(B\ell\), so (2.5) follows from \(4B(K+2)<Y^2\).

In characteristic \(\ell\) the intermediate binomial coefficients vanish in the Leibniz rule for \(\partial^\ell\).
This derivation kills \(X\) and sends \(Z\) to \(-(\ell-1)!=1\) by inverse pairing, hence equals \(\partial_Z\).
If a common irreducible divisor \(J\) of positive \(Z\)-degree occurs with multiplicity \(e\) in \(P=J^e M\), then \(1\le e\le B<\ell\).
Modulo \(J\) only the terms differentiating every copy once survive in \(P_e\), giving \(0=e!(\partial J)^eM\bmod J\).
Primality gives \(J\mid\partial J\), so its ideal is stable under \(\partial_Z\), impossible since \(0<\deg_Z J<\ell\).
Any common factor of positive degree in \(\mathbf k(X)[Z]\) would have a primitive irreducible factor dividing all \(P_a\) in \(\mathbf k[X,Z]\) by Gauss's lemma.

If \(\deg_Z P=0\), take \(L=P\).
Otherwise each irreducible factor of \(P\) over \(\mathbf k(X)\) excludes a proper linear subspace of scalar combinations since at least one \(P_a\) avoids that factor.
Infinitude of \(\mathbf k\) gives one combination \(Q\) avoiding them all.
The nonzero resultant in \(Z\) has a Bézout expression by the Sylvester adjugate with minors of size at most \(2B-1\) and entry degrees in \(X\) at most \(B\ell\).
The two multipliers have \(Z\)-degrees below the opposite polynomial's degree, so expansion into the \(P_a\) gives weights at most \((2B-1)B\ell+(B-1)\ell=(2B^2-1)\ell<N\).
For \(Q\) constant in \(Z\), take \(Q^{\deg_Z P}\) using multiplier \(Q^{\deg_Z P-1}\) on \(Q\).
Thus (2.4) holds with \(G_a=P_a\) for all primes above the required cutoff.

### Uniformity and evidence limits

Write \(T=R^A(\mathcal L^A+\delta_F)\ge R^A\).
For \(h<T\), including height zero, \(E\le h+\log 2\le2T\).
For \(R\) below any fixed absolute cutoff the same elementary estimate is \(O(h/R+T)\).
Otherwise \(h\ge T\) implies \(\mathcal L+\delta_F\le h\), so an absolute cutoff suffices for \(h(u)\le Rh=H\).
Now \(H\ge T\) and \(H/Y^2=h/R^{63}\le h\).
Combining the two mean bounds and using \(BK=2R^4\) gives
\[
 RE/2-2h-10BK(1+\rho)<H/Y^2\le h,\qquad
 E<6h/R+40R^3(1+\rho).
\]
Absorbing \(40R^3\) in \(O(T)\) proves (2.1) with no restriction on \(d\) or ramification.

I used G2334's independent review of the specialization of Ser26 at `6b1a33c1a32933e35fb9584b09ac00f74f4eea16` only for the two-step input.
Its evidence covers the indicated declarations and selected export comparisons subject to the reported build, export fidelity, correspondence to that release and external checkers with their stated foundations.
The vanishing and range declarations are outside the list of direct challenge targets, and the J218 reference traversal supplies no type check.
I did not repeat the underlying vanishing proof, build, export or kernel checks.
I used the specified Con26g, Ban95 and Ked07 records and the Ban95 passage of G1518 without rereading those originals.
The direct covering calculation verifies the mathematical bound independently of the attribution to `[6, Theorem 2.2]` in ND26.
This finding ends at Theorem 2.1 and covers no subsequent application, project adoption or Task decision.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [ND26 edition](../../literature/pdf/ND26--hexagon-v1.pdf#page=1) | Title, author and Hexagon version identifier. |
| [Finding](#finding) | [ND26 §2](../../literature/pdf/ND26--hexagon-v1.pdf#page=5) | Printed pp. 5–6, absolute values, weights, excess, radical and (2.1). |
| [Finding](#finding) | [ND26 Lemma 2.2](../../literature/pdf/ND26--hexagon-v1.pdf#page=6) | Printed pp. 6–7, all four charts, rounding, exceptional places and (2.2). |
| [Finding](#finding) | [ND26 approximation](../../literature/pdf/ND26--hexagon-v1.pdf#page=7) | Printed p. 7, prescribed orders, dual, covering and height, and the coefficient field of §2.2. |
| [Finding](#finding) | [ND26 two steps](../../literature/pdf/ND26--hexagon-v1.pdf#page=8) | Printed pp. 7–9, Witt formulas, exact two-step hypothesis and (2.3). |
| [Finding](#finding) | [ND26 Lemma 2.3](../../literature/pdf/ND26--hexagon-v1.pdf#page=9) | Printed p. 9, (2.4)–(2.5), both tests and the dimension count. |
| [Finding](#finding) | [ND26 Lemmas 2.4 and 2.5](../../literature/pdf/ND26--hexagon-v1.pdf#page=10) | Printed p. 10, translation, derivatives, pole bounds, elimination and proof of Theorem 2.1. |
| [Finding](#finding) | [ND26 U001](../literature/ND26/Yin_U001.md#nd26-u001) | Lines 7–34, edition, scope and normalized statement. |
| [Finding](#finding) | [Local choices](../literature/ND26/Yin_U001.md#charts) | Lines 36–81, place weights, all rows and loss in (2.2). |
| [Finding](#finding) | [Approximation](../literature/ND26/Yin_U001.md#approximation) | Lines 83–137, lattice, alternative bound, prime and common auxiliary number. |
| [Finding](#finding) | [Witt criterion](../literature/ND26/Yin_U001.md#witt) | Lines 139–173, field, operations, chart sizes and the two tests. |
| [Finding](#finding) | [Auxiliary polynomial](../literature/ND26/Yin_U001.md#auxiliary) | Lines 175–222, existence, clearance and resultant bounds. |
| [Finding](#finding) | [Conclusion](../literature/ND26/Yin_U001.md#conclusion) | Lines 224–240, parameter choices, constants and evidence limits. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#ser26-u001) | Lines 7–15, release and specialization used. |
| [Finding](#finding) | [Ser26 parameters](../literature/Ser26/Yin_U001.md#parameters) | Lines 17–46, absolute height, field error and range. |
| [Finding](#finding) | [Ser26 charts](../literature/Ser26/Yin_U001.md#charts) | Lines 48–72, denominator, size and local hypotheses. |
| [Finding](#finding) | [Ser26 chain](../literature/Ser26/Yin_U001.md#chain) | Lines 74–120, simultaneous point, truncation, tests and decay. |
| [Finding](#finding) | [Ser26 evidence](../literature/Ser26/Yin_U001.md#verification) | Lines 122–152, scope of reported checks and trust assumptions. |
| [Finding](#finding) | [G2334 finding](Yin_R_G2334_v1.md#finding) | Lines 7–18, matched inputs and scope of independent review. |
| [Finding](#finding) | [G2334 relationship](Yin_R_G2334_v1.md#review-relationships) | Lines 152–155, declared independent relationship. |
| [Finding](#finding) | [G2334 bindings](Yin_R_G2334_v1.md#review-bindings) | Lines 157–192, scope of the earlier checks on the two-step input. |
| [Finding](#finding) | [G2334 range](Yin_R_G2334_v1.md#range-and-input-point) | Lines 20–42, arbitrary number field, threshold and point. |
| [Finding](#finding) | [G2334 charts](Yin_R_G2334_v1.md#size-charts-and-local-choices) | Lines 44–61, width, coefficients, modulus and mean. |
| [Finding](#finding) | [G2334 tests](Yin_R_G2334_v1.md#the-two-tests) | Lines 63–107, quantifiers, weights, ghosts, clearing and decay. |
| [Finding](#finding) | [G2334 evidence](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | Lines 109–150, reported checks, export identification and limits. |
| [Finding](#finding) | [Con26g U001](../literature/Con26g/Yin_U001.md#con26g-u001) | Lines 10–12 and 27, Definition 4.1 and Theorem 4.8 on the trace dual and norm. |
| [Finding](#finding) | [Ban95 conventions](../literature/Ban95/Yin_U001.md#lattice-conventions) | Lines 7–21, integral dual and gauges. |
| [Finding](#finding) | [Ban95 cube bound](../literature/Ban95/Yin_U001.md#cube-covering) | Lines 23–46, Lemmas 1.5, 2.6 and 2.10 at the indicated radii. |
| [Finding](#finding) | [Ban95 comparison](../literature/Ban95/Yin_U001.md#comparison-sign) | Lines 48–54, strict comparison for the specialized bound. |
| [Finding](#finding) | [G1518 comparison](Yin_R_G1518_v1.md#lattice-scale-and-joining) | Lines 122–129 only, Gaussian mass denominator, sign and scale for Ban95. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Lines 11–23 and 27–29, Theorem 4 at modulus one and its statement-level evidence. |
