---
author: Yin
---

# Integral radicals of full powers and exact shifted Hankel valuations

On 2026-12-12 UTC the research delegate for Yin developed this candidate for the [unrestricted Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract) from the coordinating agent's proposed product of distinct dyadic powers.
The integral root criterion is a source specialization.
The Hankel identity and the application to several overlapping dyadic levels are project deductions.
The [earlier synchronized progressions](Yin_C_G0858_v3.md#exact-theorem) concern particular quadratic reductions.
Here the determinant indices may depend on the prime.
The proofs below are proposals without a selected assessment or transfer of an earlier review.

<a id="root-test"></a>
## Integral root test

Let \(b\ge2\) be an integer and \(R=1+\sum_{n\ge1}a_nx^n\in1+x\mathbb Z[[x]]\).
Use the unique root with constant coefficient one over \(\mathbb Q\).
For each prime \(p\mid b\) put \(r=v_p(b)\), \(q=p^r\) and \(C_qR=1+\sum_{n\ge1}a_{qn}x^n\).
Then
\[
 R^{1/b}\in\mathbb Z[[x]]
 \quad\Longleftrightarrow\quad
 R\equiv(C_qR)^q\pmod{p^{r+1}}\quad\text{for every such }q.
 \tag{1}
\]
Equivalently, for each such \(q\) one may use any witness \(G_q\in1+x\mathbb Z_p[[x]]\) with \(R\equiv G_q^q\bmod p^{r+1}\).

This is [Pomerat and Straub, PS24, arXiv:2406.12010v1, Theorem 1.1 and Proposition 1.2, pp. 1–2](https://arxiv.org/pdf/2406.12010v1#page=1).
The public preprint statements were checked for the prime-power modulus, the coefficient extraction and the passage to a composite denominator.
Here is a direct proof of the form used below.

At any prime not dividing an integer \(m\), extraction of an \(m\)-th root of a constant-one integral series is integral by recursion on its coefficients, with divisor \(m\).
Thus at \(p\mid b\) the only question is extraction of the \(q\)-th root.
If \(R=G^q\) locally, then \(R(x)\equiv G(x^q)\bmod p\) over \(\mathbb F_p\), so \(C_qR\equiv G\bmod p\).
Each raising to the \(p\)-th power increases positive congruence depth by at least one, by binomial expansion.
This proves necessity.
Conversely divide by the witness \(G_q^q\) to obtain \(1+p^{r+1}Z\) with \(Z\in x\mathbb Z_p[[x]]\).
For \(k\ge1\),
\[
 v_p\left(p^{(r+1)k}\binom{1/q}{k}\right)
   =k-v_p(k!)\ge1.
\]
Indeed every \(1-iq\) is a unit and \(\sum_{\ell\ge1}\lfloor k/p^\ell\rfloor<k\).
The binomial expansion now gives the required local root.
The coefficients of the formal root over \(\mathbb Q\) are integral at every prime and hence are integers.

<a id="construction"></a>
## Distinct dyadic levels

Let \(P\) be a monic irreducible integer polynomial with unit constant term, degree \(d\), roots \(\alpha\), and positive total logarithmic Mahler measure \(\mu\).
Assume every positive power of a root preserves degree \(d\).
In constant-one reversal convention put
\[
 U_t(x)=\prod_\alpha(1-\alpha^{2^t}x),\qquad t\ge0.
\]
Take \(b=2^j\) with \(j\ge1\), \(j\le J=t_1<t_2<\cdots<t_b\), and \(T>J\).
Define
\[
 F=\prod_{i=1}^b U_{t_i},\qquad
 Y_{\rm prod}=F^{1/b}/U_J,\qquad
 Y_{\rm rat}=(U_T/U_J)^{1/b}.
 \tag{2}
\]
All three series \(F^{1/b},Y_{\rm prod},Y_{\rm rat}\) are integral.
The polynomial \(F\) is squarefree with unit endpoints, and \(U_T,U_J\) are squarefree and coprime.
All three germs are nonrational.
For reciprocal \(P\) of constant term one, all \(U_t\) are monic reciprocal.
The total measures are
\[
 m(F)=\mu\sum_i2^{t_i},\qquad m(U_T)+m(U_J)=(2^T+2^J)\mu.
 \tag{3}
\]

In fact \(U_{t+1}(x^2)=U_t(x)U_t(-x)\).
Each new coefficient is an integer polynomial in the old coefficients, congruent as a polynomial modulo two to the square of the corresponding coefficient.
It fixes integer inputs modulo two and takes congruent inputs modulo \(2^s\), \(s\ge1\), to congruent outputs modulo \(2^{s+1}\).
Iteration gives \(U_{t+1}\equiv U_t\bmod 2^{t+1}\), the dyadic case of [C911, (3)](Yin_C_G0911_v1.md#digits).
The case \(j=1,J=1,T=2\) uses the congruence of Arnold and Smyth in [Dim19, arXiv:1912.12545v1, Lemma 2.1 and Proposition 2.2, pp. 3–4](../literature/pdf/Dim19.pdf#page=3), checked in the local original with the coefficient order reversed.
All selected levels are congruent to \(U_J\) modulo \(2^{J+1}\), hence modulo \(2b\).
In (1) use \(G_b=U_J\) for \(F\) and \(G_b=1\) for both \(F/U_J^b\) and \(U_T/U_J\).
The denominators are integral series units.

Each level consists of one full orbit of \(d\) distinct powers by the degree hypothesis.
An intersection would identify two such orbits, contrary to their different positive measures \(2^t\mu\).
At a zero of a later level the corresponding radicand has order one, impossible for a rational \(b\)-th power.
The measure identities follow by summing positive logarithms over the full orbits.

If the unrestricted infimum of positive total logarithmic measures is zero, one can select such \(P\) with arbitrarily small \(\mu>0\).
Indeed factor a polynomial of measure below \(\log 2\) after removing zero roots.
The leading and constant coefficients of its primitive factors are units, and a positive-measure irreducible factor has no larger measure.
For a root \(\alpha\) losing degree at exponent \(l\), let \(e=[\mathbb Q(\alpha):\mathbb Q(\alpha^l)]\) and \(\gamma=N_{\mathbb Q(\alpha)/\mathbb Q(\alpha^l)}\alpha\).
Then \(\gamma^l=(\alpha^l)^e\), so summing over embeddings gives \(m(\gamma)=m(\alpha)/[\mathbb Q(\alpha^l):\mathbb Q(\gamma)]>0\), with the measure of an algebraic integer taken on its minimum.
The degree strictly decreases.
This is the [C231 all-power descent](Yin_C_G0231_v1.md#all-positive-power-existence-descent).
If reciprocity is required, the [Smy08 nonreciprocal gap](../audits/literature/Smy08/Yin_U002.md#smy08-u002) applies to these nontorsion units once the multiplicative measure is below the real root of \(X^3-X-1\) above one.
For any prescribed dyadic \(b\) take \(J=j,T=j+1,t_i=j+i-1\).
The two multipliers in (3) are \(b(2^b-1)\) and \(3b\).
For a prescribed sequence of orders and positive tolerances select the original \(\mu\) separately below the tolerance divided by the larger multiplier at each step.
This is a conditional reduction from the zero infimum.
A positive floor on the products for even one fixed order would settle the gap.

<a id="hankel"></a>
## A rank identity for a fixed prime

**Definition.**
For \(f=\sum_{i\ge0}a_i x^i\in\mathbb Z_p[[x]]\), put
\[
 H_{h,m}(f)=(a_{i+j+1})_{0\le i<h,\ 0\le j<m},\qquad
 \Delta_h(f)=\det H_{h,h}(f),\qquad \Delta_0=1.
\]
At precision \(s\ge1\) let \(r_s(f)\) be the least rank of the infinite shifted Hankel matrix of a rational series in \(\mathbb Q_p(x)\cap\mathbb Z_p[[x]]\) congruent to \(f\) modulo \(p^s\).
The rank is over \(\mathbb Q_p\), and the minimum of the empty set is \(+\infty\).
Write \(r_0=0\) and \(B_f(h)=\sum_{s\ge1}(h-r_s(f))_+\).
For nonrational \(f\),
\[
 v_p(\Delta_h(f))\ge B_f(h),\qquad
 \liminf_{h\to\infty}\frac{v_p(\Delta_h(f))}{h^2}
 =\liminf_{h\to\infty}\frac{B_f(h)}{h^2},
 \qquad v_p(0)=+\infty.
 \tag{4}
\]
Equality in the first inequality holds at every finite \(h=r_s(f)\).
These assertions concern a single place throughout.

<a id="rank-proof"></a>
### Proof by finite shift modules

A reduced rational series \(U/V\), \(V(0)=1\), has shifted rank \(\max(\deg U,\deg V)\) for a nonconstant series and zero for a constant.
Indeed its denominator gives a recurrence of that length for \((a_{i+1})_{i\ge0}\).
A shorter monic recurrence under the left shift would, by reversing its coefficients, give a denominator and numerator both of smaller degree, contradicting reducedness.
A finite rank implies such a recurrence since the columns are successive shifts of one vector.
For an integral rational series \(U,V\) are integral in this normalization.
A denominator zero of absolute value below one would give a common zero by convergence of the series there.
Factoring the denominator into constant-one linear factors now gives integral coefficients and multiplication gives the same for \(U\).
These are the conventions of [C860 v5](Yin_C_G0860_v5.md#integral-rational-denominator) and [BR10, the formal Hankel rank](../audits/literature/BR10/Yin_U002.md#formal-hankel-rank), with the polynomial part included.

Let \(a=(a_1,a_2,\ldots)\), let \(L\) be the left shift, and let \(M_s\) be the span of \(L^i a\), \(i\ge0\), in the sequence module over \(R_s=\mathbb Z/p^s\mathbb Z\).
A monic annihilator of degree \(k\) modulo \(p^s\) gives a rational approximation of rank at most \(k\) by lifting its recurrence and initial values, retaining \(a_0\).
Conversely an integral rational approximation supplies a monic annihilator by the preceding paragraph.
Thus \(r_s\) is the least degree of such an annihilator.

If \(M_s\) is finitely generated, let \(k=\dim_{\mathbb F_p} M_s/pM_s\).
The first \(k\) shifts span the quotient since a first dependence is preserved by shifting.
They span \(M_s\) itself by iterating \(M_s=M'+pM_s\) to \(p^s=0\), where \(M'\) is their span.
This gives a monic annihilator of degree \(k\), and a shorter one would contradict the dimension of the quotient.
Hence \(k=r_s\).
In the other direction a finite \(r_s\) gives finite generation.
The same annihilator works for every vector of \(M_s\), so its first \(k\) coordinates detect that vector.

For any finite integral matrix use nondecreasing Smith valuations, with infinity allowed.
Over \(\mathbb Z_p\) one obtains the diagonal form by choosing an entry of least valuation, clearing its row and column by integral invertible operations and repeating.
The minimum number of generators of its column image modulo \(p^t\) is the count of exponents below \(t\), by the diagonal form and reduction of the image modulo its own multiple by \(p\).
This is the invariant-factor convention of [Hun74, §IV.6, pp. 218–226](../audits/literature/Hun74/Yin_U005.md#hun74-u005).
An approximation of rank \(r_t\) gives at most \(r_t\) such exponents in \(H_{h,h}\), by diagonalizing the integral approximating matrix.
Summing the counts of exponents at least \(t\) proves the lower bound as in [C858 v1](Yin_C_G0858_v1.md#all-place-hankel-budget).
For \(h=r_s<\infty\), projection to the first \(h\) coordinates identifies the image of \(H_{h,h}\) modulo \(p^t\) with \(M_t\) for \(1\le t\le s\).
Indeed the first \(h\) shifts still span, and the degree-\(h\) annihilator still detects the sequence from these coordinates.
All \(h\) exponents are below \(s\) and the counts below \(t\) equal \(r_t\).
This proves exactness there.

For the field criterion used next, [BNZ22, arXiv:2205.02145v3, §2.2, pp. 4–6, Corollary 2.3](../literature/pdf/BNZ22.pdf#page=6) was checked locally for the arbitrary field hypothesis and indexing.
Its determinant of index \(h-1\) for \((f-f(0))/x\) is our \(\Delta_h(f)\).
Here is a direct verification.
For a sequence over a field let the moment functional \(\ell\) send \(X^i\) to the \(i\)-th term starting at index zero.
Given a nonsingular leading block of size \(k\), possibly zero, solve for a monic polynomial \(Q\) of degree \(k\) with \(\ell(X^iQ)=0\) for \(0\le i<k\).
Unless the sequence satisfies a recurrence there is a least \(j\ge k\) with \(\ell(X^jQ)\ne0\).
In the basis of powers below \(k\) followed by \(Q,XQ,\ldots,X^{j-k}Q\), the cross blocks of the form \(\ell(uv)\) vanish.
The remaining block has zeros before its antidiagonal and the nonzero value \(\ell(X^jQ)\) on that antidiagonal.
Thus a nonrational sequence has arbitrarily large nonsingular leading blocks.

If every \(r_s\) is finite, the nondecreasing ranks are unbounded.
Indeed a uniform bound would make the sum in (4) infinite at every larger size, forcing eventual vanishing and hence rationality over \(\mathbb Q_p\).
Between consecutive distinct positive ranks \(B_f(h)\) is linear of the form \(mh-c\) with \(m,c\ge0\).
The minimum of \((mh-c)/h^2\) on such an interval occurs at an endpoint, by differentiation.
Exactness there gives (4).

Otherwise take the first \(s\) with \(r_s=\infty\).
For \(s=1\) apply the field criterion modulo \(p\) directly.
For \(s>1\) take \(k=r_{s-1}\) and lift a monic degree-\(k\) annihilator \(Q\) modulo \(p^{s-1}\).
The sequence \(p^{1-s}Q(L)^2a\) is integral and nonrational modulo \(p\), since a monic recurrence there would multiply \(Q^2\) into an annihilator modulo \(p^s\).
For \(h=k+t\) use the same triangular basis change through \(X^{t-1}Q\).
Both cross blocks are divisible by \(p^{s-1}\), and the lower block is \(p^{s-1}\) times the leading \(t\)-square matrix of that sequence.
The first block has every Smith valuation at most \(s-2\).
Consequently its Schur correction to the lower block is divisible by \(p^{2(s-1)-(s-2)}=p^s\), also when \(k=0\) with empty correction.
For arbitrarily large \(t\) the field criterion gives
\[
 v_p(\Delta_{k+t})=v_p(\Delta_k)+(s-1)t=B_f(k+t).
\]
Both liminfs in (4) are then zero.

For a fixed rational series \(Z\) with \(Z,Z^{-1}\in\mathbb Z_p[[x]]\), let \(\rho\) be its shifted rank.
Products of rational series have rank at most the sum of the ranks by the degree formula, and \(Z^{-1}\) has rank \(\rho\).
Multiplying and dividing approximations therefore changes the finite \(r_s\) by at most \(\rho\) and preserves infinite ranks.
Hence \(B_f((h-\rho)_+)\le B_{Zf}(h)\le B_f(h+\rho)\), which preserves the quadratic liminf by shifting the integer index.

<a id="dyadic-profile"></a>
## Exact dyadic profile with squarefree reduction

Assume in (2) that \(P\) has squarefree reduction modulo two.
For each distinct residue \(\xi\) of a base \(\alpha\), label the bases at level \(t\) by \(\beta_{t,\xi}\equiv\xi\), so
\(U_t=\prod_\xi(1-\beta_{t,\xi}x)\).
Use the valuation on an unramified splitting field normalized by \(v_2(2)=1\).
Set
\[
 \lambda_\xi=v_2(\beta_{2,\xi}-\beta_{1,\xi}),\qquad
 a_\xi=\lambda_\xi+J-j-2.
 \tag{5}
\]
For either \(Y\) in (2) let \(f_\delta=U_J^\delta Y\) for \(\delta=0,1\).
All \(\lambda_\xi\) are finite integers at least two.
If some \(a_\xi=0\), then
\[
 r_1(f_\delta)=\delta d,\qquad
 r_s(f_\delta)=+\infty\quad(s\ge2),\qquad
 \liminf_h h^{-2}v_2(\Delta_h(f_\delta))=0.
 \tag{6}
\]
If all \(a_\xi>0\), put
\[
 \sigma_\xi(k)=1+a_\xi(2k+1+\delta),\qquad
 k_\xi(s)=\min\{k\ge0:\sigma_\xi(k)\ge s\}.
\]
The complete profile and leading coefficient are
\[
 \begin{split}
 r_s(f_\delta)
 &=\delta d+\sum_\xi k_\xi(s)
 =\delta d+\sum_\xi\max\left(0,
    \left\lceil\frac{s-1-a_\xi(1+\delta)}{2a_\xi}\right\rceil\right),\\
 \liminf_{h\to\infty}h^{-2}v_2(\Delta_h(f_\delta))
 &=\left(\sum_\xi a_\xi^{-1}\right)^{-1}.
 \end{split}                                                     \tag{7}
\]
In both cases the rational approximations can be required to have coefficients in \(\mathbb Q\) at each attainable precision.
For \(J=j\) the normalized profiles are independent of \(j\) and of the gaps between levels for this fixed input.

<a id="local-factors"></a>
### Matched local factors and the first binary digit

Use the simple-root lifting of [C904 v244](Yin_C_G0904_v244.md#statement) and [C860 v8, (CB10)–(CB11)](Yin_C_G0860_v8.md#argument).
Indeed the finite splitting field of \(\overline P\) contains the distinct nonzero residues of all levels, since squaring permutes them.
In the ring of integers \(\mathcal O\) of the corresponding finite unramified extension of \(\mathbb Q_2\), a simple root lifts uniquely by adding one digit at a time using its invertible derivative.
The lifted roots of the monic reversals exhaust their degree.
The Galois action permutes the labels by residue Frobenius, and congruence of two levels modulo \(2^u\) gives the same lifted roots modulo \(2^u\).

The differences at every step starting at \(t=1\) thus have valuation at least two, and are nonzero by disjointness.
We have \(\beta_{t+1,\xi}=\beta_{t,\xi^{1/2}}^2\).
The sum of two units whose difference is divisible by four has valuation one.
For \(t\ge1\) put \(v_{t,\xi}=v_2(\beta_{t+1,\xi}-\beta_{t,\xi})\).
Factoring the difference of the squares gives \(v_{t+1,\xi}=1+v_{t,\xi^{1/2}}=1+v_{t,\xi}\), the last equality by invariance under the lifted Frobenius.
In particular for \(t>J\)
\[
 v_2(\beta_{J,\xi}-\beta_{t,\xi})=\lambda_\xi+J-1=j+1+a_\xi .
\]
After division by that power of two the residue is independent of \(t>J\), since all differences after the first have higher valuation.

Write \(D_\xi=1-\beta_{J,\xi}x\).
Use the later levels \(I=\{t_2,\ldots,t_b\}\) for the product and \(I=\{T\}\) for the ratio.
In either case \(|I|\) is odd.
For \(w_{t,\xi}=(\beta_{J,\xi}-\beta_{t,\xi})/2^{j+1+a_\xi}\), define
\[
 L_\xi(z)=\left(\prod_{t\in I}(1+2b w_{t,\xi}z)\right)^{1/b}
         =1+2H_\xi(z),\qquad
 f_\delta=\prod_\xi D_\xi^\delta L_\xi(2^{a_\xi}x/D_\xi).
 \tag{8}
\]
The identity follows by raising to power \(b\) and comparing constant terms.
The binomial valuation used in (1) gives \(H_\xi\in z\mathcal O[[z]]\).
Let \(c_\xi\ne0\) be the common residue of the \(w_{t,\xi}\), and denote coefficient reduction by bars.
Subtract one from the \(b\)-th power of \(L_\xi\), divide by \(2b\) and reduce.
The linear and quadratic coefficients in \(H_\xi\) are \(1,b-1\).
For \(3\le k\le b\) the valuation of \(2^k\binom bk/(2b)\) is at least \(k-1-v_2(k)\ge1\).
Thus
\[
 \overline H_\xi+\overline H_\xi^2=c_\xi z,\qquad
 \overline H_\xi=\sum_{v\ge0}(c_\xi z)^{2^v}.                      \tag{9}
\]

Modulo two \(f_\delta\) is the degree-\(\delta d\) polynomial \(\overline U_J^\delta\), giving \(r_1=\delta d\) by the rank formula over the residue field and the polynomial lift.
If any \(a_\xi=0\), the reduction of \((Y-1)/2\) has Artin–Schreier image
\[
 \sum_{\xi:a_\xi=0} c_\xi x/(1-\xi x).
\]
Its finite poles are simple and distinct.
A rational function \(v\) with a pole has even pole order there in \(v^2+v\), and a polynomial has no finite pole.
Thus the reduction is nonrational even over the splitting residue field.
A rational approximation to \(f_\delta\) modulo four would give one to \(Y\) by division by \(U_J^\delta\).
Subtracting one and dividing by two would give an integral rational lift of that impossible reduction, using the normalized denominator argument above.
This proves (6) by (4).

<a id="pade"></a>
### Both Padé systems and the common denominator constraint

Assume all depths positive.
For every \(k\ge1\) the matrix
\[
 \big([z^{i+l+1+\delta}]\overline H_\xi\big)_{0\le i,l<k}
\]
is invertible.
After factoring powers of \(c_\xi\) from its rows and columns the entries indicate that \(i+l+1+\delta\) is a power of two.
These two binary determinant evaluations are the cases of [Johann Cigler, *A curious class of Hankel determinants*, arXiv:1803.05164v2, Theorem 1.1, pp. 4–5](https://arxiv.org/pdf/1803.05164v2#page=4) and [Theorem 2.1, p. 6](https://arxiv.org/pdf/1803.05164v2#page=6).
The public preprint was checked for the sequences and the two shifts.
Only invertibility is needed, and the following argument proves it.

Let \(M\) be the largest power of two at most \(2k-1+\delta\).
If \(M=1\) the matrix is \((1)\).
Otherwise \(0\le l_0=M-k-\delta<k\).
In a nonzero permutation term every row index \(i\ge M/2-\delta\) must pair with \(M-1-\delta-i\), since no smaller power is possible.
The same is true of the column indices in this range.
Together these force the reversal of the entire interval \([l_0,k-1]\), because the reflected indices run from \(l_0\) to \(M/2-1\).
The remaining initial block has size \(l_0\).
Induction from the empty block proves uniqueness and existence of a nonzero permutation term.

For \(k\ge0\), solve
\[
 QH_\xi-P=O(z^{2k+1+\delta}),\quad
 Q(0)=1,\quad \deg Q\le k,\quad \deg P\le k+\delta.
\]
The \(k\) equations in degrees \(k+1+\delta,\ldots,2k+\delta\) for the nonconstant coefficients of \(Q\), in reverse order, have precisely the preceding coefficient matrix before reduction.
They have a unique solution over \(\mathcal O\), and the lower coefficients determine \(P\).
The next error coefficient is a unit.
Otherwise the same equations with one extra row would give a kernel vector for the size \(k+1\) reduced matrix, using the reversed coefficients of \(Q\) including its constant one.
This also covers \(k=0\).

Approximate the local factor in (8) by
\[
 \frac{P_{\xi,k}}{Q_{\xi,k}}=
 \frac{D_\xi^{k+\delta}(Q+2P)(2^{a_\xi}x/D_\xi)}
      {D_\xi^k Q(2^{a_\xi}x/D_\xi)} .
\]
The degrees are at most \(k+\delta,k\) and the reductions are \(\overline D_\xi^{k+\delta},\overline D_\xi^k\).
Both constant coefficients are one.
The local error has precision exactly \(\sigma_\xi(k)\), and after division by \(2^{\sigma_\xi(k)}\) its reduction is
\[
 u_{\xi,k}\frac{x^{2k+1+\delta}}{\overline D_\xi^{2k+1}},
 \qquad u_{\xi,k}\ne0.
 \tag{10}
\]
Indeed \(H_\xi-P/Q\) has integral coefficients with unit first nonzero coefficient at index \(2k+1+\delta\).
All later terms acquire at least one further factor two under substitution.
Multiplying the first term by \(2D_\xi^\delta\) leaves denominator power \(2k+1\) and gives the stated depth.
The product with \(k=k_\xi(s)\) gives the stated upper bound.
Uniqueness of the lifted factors and the linear systems makes the polynomial products Galois invariant, so they descend to \(\mathbb Z_2[x]\).
Replacing coefficients by ordinary integer representatives modulo \(2^s\), keeping denominators constant-one, preserves the precision and degree bounds.

For the lower bound take any integral rational approximation \(C/B\) modulo \(2^s\) in reduced integral normalized form.
Fix \(\xi\) with \(k_\xi(s)>0\).
In the product approximant use \(k=k_\xi(s)-1\) at this one place and the prescribed \(k_\eta(s)\) elsewhere.
Call its unreduced numerator and denominator \(P_*,Q_*\).
At \(\sigma=\sigma_\xi(k)<s\) the only surviving error digit comes from (10) times \(\prod_{\eta\ne\xi}\overline D_\eta^\delta\).
The polynomial \((C Q_*-B P_*)/2^\sigma\) is integral by its Taylor expansion.
Its reduction is
\[
 u_{\xi,k}\,
 \frac{\overline B\,x^{2k+1+\delta}
     \prod_{\eta\ne\xi}\overline D_\eta^{k_\eta(s)+\delta}}
      {\overline D_\xi^{k+1}} .
\]
Polynomiality forces \(\overline D_\xi^{k_\xi(s)}\mid\overline B\).
All these constraints hold for the same denominator.
Since \(\overline C=\overline B\,\overline U_J^\delta\), its numerator degree is at least \(\sum_\xi k_\xi(s)+\delta d\).
This adapts the separate comparisons of [C860 v8, (CB5)–(CB7)](Yin_C_G0860_v8.md#argument) to overlapping levels before separating residue points.
It proves the rank formula.
Finally \(r_s=\tfrac12 s\sum_\xi 1/a_\xi+O(1)\) for fixed data.
Summation of the positive parts in (4) gives (7).

<a id="quadratic"></a>
### A quadratic check and limits

For \(P=X^2-3X+1\) the two positive roots are inverse and distinct with all powers distinct, and the reduction is \(X^2+X+1\).
The trace recurrence \(t\mapsto t^2-2\) gives \(U_1=1-7x+x^2\) and \(U_2=1-47x+x^2\).
At a zero of \(U_1\) the value of \(U_2\) is \(-40x\), of valuation three, and the unmatched factor is a unit.
Thus both \(\lambda_\xi=3\).
For \(J=j\) both \(a_\xi=1\).
In (7) the rank rises by two after each precision \(2k+2+\delta\), starting with \(2\delta\).
Exactness at the attained ranks in (4) gives, for \(l\ge1\),
\[
 v_2(\Delta_{2l}(f_0))=2\sum_{k=0}^{l-1}(2k+2)=2l(l+1),\qquad
 v_2(\Delta_{2l}(f_1))=2\sum_{k=0}^{l-2}(2k+3)=2(l^2-1).
\]
This check applies at every dyadic order in (2).
It gives no family approaching measure zero.
The exact profiles use squarefree reduction, whereas the shift-module identity has no such restriction.
Neither (4) nor (7) synchronizes different primes or gives an upper bound on the valuation at every determinant index.

## Assessment history

### Decision integral-dyadic-orders

| Field | Value |
| --- | --- |
| date | 2026-12-12T19:10 |
| status | proved |
| reason | Full power congruences give integral roots of unbounded order. The least recurrence ranks determine the fixed-prime lower limit, and the two local Padé systems realize the exact ranks at squarefree reduction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Root test](#root-test) | Every positive root order covered by (1). Distinct powers, squarefree products and coprime ratios with their total measures. Each fixed prime, shifted ranks, finite and infinite cases. Both shifts and both depth cases. |
| argument | [Root test](#root-test) | Local denominator control and formal binomial expansion. |
| argument | [Construction](#construction) | Congruence, simplicity and permissible order of choices. |
| argument | [Hankel identity](#hankel) | Both directions of the rank comparison. |
| argument | [Shift modules](#rank-proof) | Recurrences, Smith valuations, leading determinants and the residual infinite rank. |
| argument | [Dyadic profile](#dyadic-profile) | Rank and determinant formulas including the two shifts. |
| argument | [Local factors](#local-factors) | Unramified lifting, adjacent differences and zero-depth obstruction. |
| argument | [Padé systems](#pade) | Binary determinants, separate poles, denominator comparison and descent. |
| argument | [Quadratic input](#quadratic) | Exact even-size checks and limits. |
| dependency | [Coefficient congruence](Yin_C_G0911_v1.md#digits) | Dyadic precision and selection of the input. |
| dependency | [Degree descent](Yin_C_G0231_v1.md#all-positive-power-existence-descent) | All positive powers and the original measure. |
| dependency | [Formal rank](../audits/literature/BR10/Yin_U002.md#formal-hankel-rank) | Field convention for the shifted sequence. |
| dependency | [Frobenius](Yin_C_G0241_v1.md#direct-etale-frobenius-lift) | Isometric action in the unramified setting. |
| dependency | [Local comparison](Yin_C_G0860_v8.md#argument) | Separate denominator constraints with both shifts checked here. |
| review | [Independent review](../audits/reviews/Yin_R_G1497_v1.md#finding) | Entire proof and the calibration. |

## Current assessment

[Selected decision](#decision-integral-dyadic-orders)
