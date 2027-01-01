---
author: Yin
---

# Interpolation on the Frobenius graph at a subset of good primes

<a id="origin"></a>
## How much divisibility can a short polynomial satisfy?

On 1 January 2027 UTC I proposed this test as a strategy delegate for Sheng Yin and developed the following proof draft as his research delegate under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
This is an alternative test for [S100](../strategies/Yin_S_G0100.md#mechanism) using the original conjugates at many primes.
The [coefficient count](Yin_C_G1030_v4.md#index) and [single norm](Yin_C_G1030_v4.md#norm) in the constant tail problem motivate the comparison.
Here the second coordinate ranges over a Galois orbit above the first, which supplies a degree bound ensuring nonvanishing.
A determinant over the original field then controls the cost of imposing further congruences on a succession of spaces of polynomials.
This gives a lower bound for individual polynomials even when only a small fraction of the available divisibility is prescribed.

<a id="statement"></a>
## A subset forcing almost the full logarithmic cost

Use natural logarithms and the integral with Haar probability measure in [Den09, arXiv:0905.0604v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) is
\[
 m\left(A\prod_j(X-z_j)\right)=\log|A|+\sum_j\log\max(1,|z_j|),
\]
with multiplicities, including roots at zero and on the unit circle.

Consider any sequence of [strict records in C933 v35, (9)](Yin_C_G0933_v35.md#records) with \(\mu=m(P)\to0^+\).
Here \(P\in\mathbb Z[X]\) is monic of degree \(d\) and its measure is least among the positive logarithmic measures of integer polynomials of degree at most \(d\).
The minimum through degree \(d-1\) is strictly greater.
Work sufficiently far along the sequence.
Write \(x_1=x,x_2,\ldots,x_d\) for the conjugate roots of \(P\) and \(G\) for the Galois group of its splitting field over \(\mathbb Q\).
Use the primes
\[
 \mathcal P=\{p\text{ prime}\mid d<p\le 8d\log d,\ p\nmid\operatorname{disc}P\}.
\]
At each of them choose an embedding of the splitting field into \(\overline{\mathbb Q}_p\), write \(v_p(p)=1\), \(v_p(0)=+\infty\), and use bars for reduction in the residue field.
Let \(\pi_p\) be the permutation with \(\bar x_{\pi_p(i)}=\bar x_i^p\).

Take the \(G\)-orbits of ordered pairs \((i,j)\) with \(x_j\notin\{x_i,x_i^{-1}\}\).
For an orbit \(\mathcal O\) and an integer \(s\ge1\) put
\[
 \begin{aligned}
 m&=|\mathcal O|/d, &
 I_p&=\{i\mid(i,\pi_p(i))\in\mathcal O\},\\
 w_p&=\frac{s\,|I_p|\log p}{dm}, &
 W(T)&=\sum_{p\in T}w_p\quad(T\subseteq\mathcal P),\qquad W=W(\mathcal P).
 \end{aligned}                                                    \tag{1}
\]
The integer \(m\) counts the possible second indices for each first index.
The precision \(s\) is common to all primes on a given record.
Choose any orbit maximizing \(W\) and keep it fixed for all subsets.
Then
\[
 \sum_{p\in\mathcal P}\log p\ \ge\ (8\log 2-1-o(1))d\log d,\qquad
 m\gg\frac{d}{(\log(3d))^{212}},\qquad W\ge4s\log d,\qquad
 \max_p w_p\le W/m.                                                \tag{2}
\]

Let \(a,c\ge1\) and \(1\le k\le m\) be integers.
Use the polynomials
\[
 0\ne F(X,Y)=\sum_{j=0}^{k-1} A_j(X)Y^j,\qquad
 A_j\in\mathbb Z[X],\quad \deg A_j<d,\qquad
 D=a(d-1)+c(k-1).
\]
Write \(\|F\|_1\) for the sum of absolute coefficients and \(h(F)=\log\|F\|_1\).
Say that \(F\) satisfies \(T\) if
\[
  v_p F(x_i^a,x_{\pi_p(i)}^c)\ge s
             \qquad(p\in T,\ i\in I_p).                             \tag{3}
\]
Every such nonzero polynomial is nonvanishing on the entire powered orbit, and (3) implies
\[
                         W(T)\le h(F)+D\mu/d.                       \tag{4}
\]

Fix \(0<\epsilon<1\) and allow \(s,a,c,k\) to vary with the records subject to \(D\mu/d=o(W)\).
For all sufficiently late records there is a subset \(S\subseteq\mathcal P\) such that
\[
 \boxed{\quad W(S)\le(1+4/\epsilon)\frac{k}{m}W,\qquad
       F\text{ satisfies }S\ \Longrightarrow\ h(F)>(1-\epsilon)W.\quad}       \tag{5}
\]
In particular \(k=o(m)\) permits \(W(S)=o(W)\).
If \(T\) is formed by retaining each prime independently with probability \(1/2\), then for
\(k\le\epsilon m/[32(1+4/\epsilon)]\) one has
\[
 \boxed{\quad
 \Pr\{\text{some }F\text{ satisfies }T\text{ and }h(F)\le(1-\epsilon)W\}
 \le \exp(-\epsilon m/32).
 \quad}                                                               \tag{6}
\]
The parameters and the maximizing orbit are chosen before the random subset.

For \(a=c=1\), include the zero polynomial when forming the coefficient lattice \(\Lambda_T\subseteq\mathbb Z^{dk}\) defined by (3).
At every \(1\le k\le m\) its index and the resulting upper bound are
\[
 \begin{aligned}
  \left[\mathbb Z^{dk}:\Lambda_T\right]&=\prod_{p\in T}p^{s|I_p|},\\
  \min_{0\ne F\in\Lambda_T} h(F)&\le \log(dk)+\frac{m}{k}W(T).
 \end{aligned}                                                        \tag{7}
\]
In particular at \(k=m\), every sequence of subsets with \(W(T)=o(W)\) admits a nonzero polynomial satisfying \(T\) with \(h(F)\le(1/2+o(1))W\).

<a id="pairs"></a>
## The size of an orbit above one root

By [C933 v35](Yin_C_G0933_v35.md#records), failure of the unrestricted gap would supply such a sequence, with \(d\to\infty\).
Eventually \(P\) is irreducible and reciprocal, all roots are nontorsion units, and every positive power of \(x\) has degree \(d\).
The reciprocity step there uses [Smy71, published edition, p. 169](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) below the logarithm of the real root greater than one of \(X^3-X-1\).
The power assertion follows there by taking the norm to the field generated by a power if the degree drops.
In particular no two conjugates have torsion quotient, since otherwise some power would have fewer than \(d\) distinct images.

Thus the compression by torsion quotients leaves \(x\) unchanged and the multiplicative labels in [C345 v270, (1)](Yin_C_G0345_v270.md#statement) are the inverse pairs.
Applying that result with measure ceiling one gives blocks of common size \(b\gg d/(\log(3d))^{212}\), with the alternating group on each block acting independently on the labels.
For \((i,j)\in\mathcal O\) use the [stabilizer argument of C926 v29](Yin_C_G0926_v29.md#blocks).
Remove the label of \(i\) from the block containing the label of \(j\) if present.
A three-cycle on the remaining labels lifts to an element preserving the pair of \(i\) setwise.
Its square fixes \(x_i\) and induces the inverse three-cycle.
These permutations are transitive on the remaining labels for large \(d\).
Consequently at least \(b-1\) distinct second roots occur above \(x_i\), with no choice of their signs required.
Transitivity on roots gives the same count \(m\) above every first root, and also \(m\) first roots for each second root by counting pairs.

<a id="local"></a>
## Reduction at one good prime

For \(p\in\mathcal P\) the reductions of all \(d\) roots are distinct.
The permutation \(\pi_p\) belongs to \(G\) by [The26b, Stacks Project, Tags 09EC and 09ED](../audits/literature/The26b/Yin_U001.md#the26b-u001).
Indeed the splitting field is finite Galois over \(\mathbb Q\) and its residue extension at the chosen place is an extension of finite fields.
The decomposition group maps onto the residue Galois group, so the \(p\)-power automorphism has a lift.
The local source check includes the short proof of Tag 09ED at the stated scope.
Since \(\mathcal O\) is \(G\)-invariant, \(I_p\) is stable under \(\pi_p\) and hence is a union of cycles.

We give the local calculation from [C241 v1](Yin_C_G0241_v1.md#direct-etale-frobenius-lift) explicitly, including the passage from one cycle to the integral congruence.
The recorded check of that argument is the [self-review in R519](../audits/reviews/Yin_R_G0519_v1.md#current-prime-repetition-finding).
Put \(B=\mathbb Z_p[X]/(P)\) and \(\xi=X\bmod P\).
Monicity makes \(B\) free of rank \(d\) and complete for the powers of \(p\).
Reduction modulo the distinct irreducible factors \(g\) of \(\bar P\) identifies \(B/pB\) with the product of the fields \(\mathbb F_p[X]/(g)\).
Indeed a polynomial divisible by every \(g\) is divisible by their product, and the dimensions on the two sides are both \(d\).
The roots of each \(g\) form a single cycle of length \(f_g=\deg g\).
Indeed the product of the linear factors over one Frobenius cycle has coefficients fixed by the \(p\)-power map and hence in \(\mathbb F_p\), so irreducibility forces the whole factor.

In \(B\) an element invertible modulo \(p\) has an inverse by lifting a residue inverse and summing a geometric series.
For a polynomial \(Q\) over \(B\), a root modulo \(p\) with invertible derivative lifts uniquely.
Starting at any representative \(u\), replacing \(u\) by \(u-Q(u)/Q'(u)\) sends error in \(p^jB\) to error in \(p^{2j}B\) by polynomial expansion.
Completeness gives existence.
For two lifts the difference of the polynomial values is the difference of the lifts times a unit reducing to the derivative, giving uniqueness.

Apply this to \(Q(U)=U^2-U\) to lift the coordinate idempotents.
Their products for distinct factors are idempotents lifting zero and their sum is an idempotent lifting one.
Thus \(B=\prod_g B_g\) with \(B_g\) the summand of the lifted idempotent for \(g\).
Each summand is complete, separated and free of \(p\)-torsion as a direct summand of \(B\).
Lifts of a residue basis give a basis over \(\mathbb Z_p\) by successively expanding modulo powers of \(p\) and taking limits.
For independence, divide a putative nonzero relation by the largest common power of \(p\) in its coefficients and reduce.
In particular \(B_g\) has rank \(f_g\).
Every nonzero element of \(B_g\) is \(p^t\) times a unit for a unique nonnegative integer \(t\), by separation and the inverse construction above.

Since \(\bar P(\bar\xi^p)=\bar P(\bar\xi)^p=0\) and \(\bar P'(\bar\xi^p)\) is invertible by squarefreeness, the same lifting argument applies to \(P\) at \(\bar\xi^p\).
The lifted root \(\beta\) defines an endomorphism \(\tau\) of \(B\) by \(\xi\mapsto\beta\).
Its reduction acts by Frobenius on each residue field, so its matrix has unit determinant and \(\tau\) is an automorphism.
It fixes each coordinate idempotent by uniqueness.
Evaluation at \(x_i\) sends the idempotent for the factor containing \(\bar x_i\) to one and all the others to zero, since an idempotent in a field is zero or one.
It sends units of that component to units in the valuation ring.
Consequently evaluation there gives valuation exactly \(t\) on each \(p^t\) times a unit.
Also \(\beta(x_i)\) is a root of \(P\) reducing to \(\bar x_i^p\), so
\[
       \beta(x_i)=x_{\pi_p(i)},\qquad
       v_p(x_{\pi_p(i)}-x_i^p)\ge1.                                  \tag{8}
\]
The second assertion uses \(\beta-\xi^p\in pB\).
In particular \(F(\xi,\tau(\xi))\) lies in \(p^s B_g\) after projection exactly when its evaluation has valuation at least \(s\) at one, equivalently every, root above \(g\).
The argument uses the full component modulo \(p^s\).
It gives no such identification for a repeated factor of \(\bar P\), and (8) alone gives no substitution of \(x_i^p\) for \(x_{\pi_p(i)}\) at arbitrary precision.

<a id="primes"></a>
## The weight left after excluding primes and pairs

Put \(\vartheta(u)=\sum_{p\le u}\log p\).
We use the elementary calculation in [C219 v9](Yin_C_G0219_v9.md#selection) with its lower constant retained.
For \(n=\lfloor u/2\rfloor\),
\[
  2n\log2-\log(2n+1)
     \le\log\binom{2n}{n}\le\sum_{p^j\le u,\ j\ge1}\log p .
\]
The left inequality uses the largest summand of \(4^n\).
For the right one, counting multiples of each \(p^j\) in the factorials gives the difference
\(\lfloor2n/p^j\rfloor-2\lfloor n/p^j\rfloor\in\{0,1\}\).
The terms with \(j\ge2\) sum to \(O(\sqrt u\log^2 u)\) by counting the possible bases and powers.
Thus \(\vartheta(u)\ge u\log2-o(u)\).
The primes in \((n,2n]\) divide the same binomial coefficient, so \(\vartheta(2n)-\vartheta(n)\le2n\log2\).
Summation at powers of two up to the first power at least \(u\) gives \(\vartheta(u)=O(u)\).

The [polynomial discriminant inequality in Smy08, arXiv v2, §9, (33)](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) gives
\[
       \log|\operatorname{disc}P|\le d\log d+2(d-1)\mu.
\]
Indeed the determinant of the matrix with rows \((1,x_i,\ldots,x_i^{d-1})\) is the product of the pairwise differences up to sign, by alternation and comparison of the leading term.
Its absolute value is at most the product of the row lengths by orthogonalizing the rows.
Each length is at most \(\sqrt d\max(1,|x_i|)^{d-1}\), giving the bound on squaring.
The nonzero integer discriminant therefore excludes primes of total logarithmic weight at most \(d\log d+2(d-1)\mu\).
Subtracting this bound and \(\vartheta(d)=O(d)\) from the lower estimate at \(8d\log d\) proves the prime sum in (2).
In particular \(8\log2-1>4\), since \(\log2=\int_0^{1/3}2/(1-t^2)\,dt>2/3\).

Let \(e_p\) count indices with \(x_{\pi_p(i)}=x_i\) or \(x_i^{-1}\).
In the first case (8) gives \(v_p(x_i^{p-1}-1)\ge1\) and in the second it gives \(v_p(x_i^{p+1}-1)\ge1\), since the roots are units.
For each \(u\in\{p-1,p+1\}\) we have
\[
  R_u=|N_{\mathbb Q(x)/\mathbb Q}(x^u-1)|
     =\left|\prod_{i=1}^d(x_i^u-1)\right|\ge1,\qquad
  v_p(R_u)\log p\le\log R_u\le d\log2+u\mu.
\]
Indeed \(x\) is nontorsion and \(|x_i^u-1|\le2\max(1,|x_i|)^u\).
All factors are integral at \(p\), so the two norms give
\[
       e_p\log p\le2d\log2+2p\mu,\qquad
       \frac{e_p}{d}\le\frac{2\log2}{\log d}+16\mu=o(1).
\]
The bound holds uniformly on \(\mathcal P\).

Write \(m_{\mathcal O},W_{\mathcal O}\) for the quantities in (1) before maximizing.
The \(d(d-2)\) allowed ordered pairs give \(\sum_{\mathcal O}m_{\mathcal O}=d-2\).
Each prime contributes \(d-e_p\) allowed pairs, so
\[
 \sum_{\mathcal O}\frac{m_{\mathcal O}}{d-2}W_{\mathcal O}
   =\frac{s}{d(d-2)}\sum_{p\in\mathcal P}(d-e_p)\log p
   \ge (8\log2-1-o(1))s\log d .
\]
This proves \(W\ge4s\log d\) eventually on the maximizing orbit.
Since \(|I_p|\le d\) and \(\log(8d\log d)\le 2\log d\) eventually, \(w_p\le s\log p/m\le W/m\).

<a id="norm"></a>
## Nonvanishing and one norm for all primes

Fix \((i_0,j_0)\in\mathcal O\).
Since taking either positive power preserves degree, the two powered roots generate the pair field
\[
 E=\mathbb Q(x_{i_0},x_{j_0})=\mathbb Q(x_{i_0}^a,x_{j_0}^c).
\]
Its embeddings correspond bijectively to the pairs in \(\mathcal O\), since each embedding extends to the splitting field and is determined on these two generators.
In particular \([E:\mathbb Q]=dm\).
If \(F(x_{i_0}^a,x_{j_0}^c)=0\), applying the embeddings with first index \(i_0\) gives \(m\) distinct zeros of \(F(x_{i_0}^a,Y)\).
The distinctness follows from degree preservation for the power \(c\).
As \(k\le m\), all \(A_j(x_{i_0}^a)\) vanish.
The degree of \(x_{i_0}^a\) is \(d\), so every \(A_j\) is zero, a contradiction.

For a nonzero polynomial in the indicated box define
\[
 \begin{aligned}
 R(F)&=\left|N_{E/\mathbb Q} F(x_{i_0}^a,x_{j_0}^c)\right|
       =\left|\prod_{(i,j)\in\mathcal O}F(x_i^a,x_j^c)\right|,\\
 \delta_p(F)&=\frac{\log p}{dm}\sum_{i\in I_p}
       \bigl(s-v_p F(x_i^a,x_{\pi_p(i)}^c)\bigr)_+ ,
 \end{aligned}
\]
where \(u_+=\max(u,0)\).
Nonvanishing and integrality make \(R(F)\) a positive integer.
At the chosen place over \(p\) each factor is integral and the matched factors occur once each.
Hence
\[
 \begin{aligned}
 w_p-\delta_p(F)
   &=\frac{\log p}{dm}\sum_{i\in I_p}
           \min\{s,v_p F(x_i^a,x_{\pi_p(i)}^c)\}\\
   &\le \frac{\log p}{dm}\,v_p(R(F)).
 \end{aligned}                                                       \tag{9}
\]
At a complex embedding the absolute value of the factor for \((i,j)\) is at most
\(\|F\|_1\max(1,|x_i|)^{a(d-1)}\max(1,|x_j|)^{c(k-1)}\).
Each index occurs \(m\) times in each position.
Summing (9), factoring the positive integer \(R(F)\) and using \(\sum_i\log\max(1,|x_i|)=\mu\) gives
\[
 \sum_{p\in\mathcal P}(w_p-\delta_p(F))
 \le\frac{\log R(F)}{dm}
 \le h(F)+\frac{mD\mu}{dm}=h(F)+D\mu/d.                              \tag{10}
\]
This proves (4) since \(0\le\delta_p(F)\le w_p\), with \(\delta_p(F)=0\) at each prescribed prime.

<a id="minor"></a>
## One determinant for a decreasing sequence of spaces

Put \(H=(1-\epsilon)W\) and take the record sufficiently late that \(D\mu/d\le\epsilon W/4\).
For \(S\subseteq\mathcal P\) let \(\mathcal F(S)\) be the finite set of nonzero polynomials in the box satisfying \(S\) with \(h(F)\le H\).
Every member satisfies
\[
                   \sum_{p\in\mathcal P}\delta_p(F)\ge3\epsilon W/4       \tag{11}
\]
by (10).
Use the field \(K=\mathbb Q(x)\) of degree \(d\).
Let \(V(S)\subseteq K^k\) be the \(K\)-span of the vectors
\[
                   u(F)=(A_0(x^a),\ldots,A_{k-1}(x^a))
                             \qquad(F\in\mathcal F(S)).
\]
Their entries lie in \(\mathbb Z[x]\), and the degree of \(x^a\) implies \(u(F)\ne0\).

Consider any chain \(S_0=\varnothing,\ S_{t+1}=S_t\cup\{p_t\}\) with distinct primes, ending at \(S_L\).
Suppose each step has a witness \(F_t\in\mathcal F(S_t)\) with
\[
                       \delta_{p_t}(F_t)\ge\epsilon w_{p_t}/4>0.        \tag{12}
\]
We will bound \(W(S_L)\), allowing \(\mathcal F(S_L)\) to be empty.
An empty chain has weight zero, so assume \(L>0\).

Write \(V_t=V(S_t)\).
Starting with a basis of \(V_L\) taken from its defining set, extend backwards to bases of \(V_t\) using vectors \(u(F)\) with \(F\in\mathcal F(S_t)\).
This is possible since \(\mathcal F(S_{t+1})\subseteq\mathcal F(S_t)\).
Keep the chosen polynomials with the basis vectors, using the empty basis for the zero space.
The resulting bases are nested and agree at every step with \(V_{t+1}=V_t\).
Let \(r=\dim_K V_0\) and let \(B_1,\ldots,B_r\) denote the polynomials of its basis.
Choose \(r\) columns of the matrix with rows \(u(B_l)\) giving a nonzero determinant \(\Delta\in\mathbb Z[x]\).

Suppose \(V_{t+1}=V_t\).
Expand \(u(F_t)\) in the initial basis.
Only basis elements retained in \(V_t\) can have nonzero coefficients, since those elements already span \(V_t\) and the expansion is unique.
Multiplying the restricted system on the chosen columns by the adjugate shows that multiplication by \(\Delta\) makes all these coefficients integral in \(\mathbb Z[x]\).
Thus for some \(b_l\in\mathbb Z[x]\) we have the polynomial identity in \(K[Y]\)
\[
                 \Delta F_t(x^a,Y)=\sum_{l\in J_t} b_l B_l(x^a,Y),      \tag{13}
\]
where \(J_t\) indexes the retained basis.
Each \(B_l\) in (13) satisfies (3) at \(p_t\) since the basis is also the chosen basis at \(t+1\).

Write \(\sigma_i:K\to\overline{\mathbb Q}\) for the embedding taking \(x\) to \(x_i\).
Apply \(\sigma_i\) to the coefficients of (13) and set \(Y=x_{\pi_{p_t}(i)}^c\).
For \(i\in I_{p_t}\) the right side has valuation at least \(s\).
The integrality of \(\sigma_i\Delta\) gives
\[
 v_{p_t}(\sigma_i\Delta)
 \ge \bigl(s-v_{p_t}F_t(x_i^a,x_{\pi_{p_t}(i)}^c)\bigr)_+ .
\]
The remaining embeddings give nonnegative valuations.
Consequently
\[
 dm\,\delta_{p_t}(F_t)
 \le (\log p_t)\sum_{i=1}^d v_{p_t}(\sigma_i\Delta)
 =(\log p_t)\,v_{p_t}\bigl(|N_{K/\mathbb Q}\Delta|\bigr).              \tag{14}
\]
Here the determinant norm uses all \(d\) first coordinates once, while the factor \(dm\) comes from the weight assigned to each pair in (9).

At the complex embedding \(\sigma_i\), the Euclidean length of each restricted row is at most the sum of its absolute entries, bounded by \(e^H\max(1,|x_i|)^{a(d-1)}\).
The determinant bound by the product of row lengths gives
\[
 \log|N_{K/\mathbb Q}\Delta|
   =\sum_{i=1}^d\log|\sigma_i\Delta|
   \le r\bigl(dH+a(d-1)\mu\bigr).
\]
The same nonzero determinant works for all the steps in (14).
Summing over their distinct rational primes gives
\[
 \frac{\epsilon}{4}\sum_{t:\,V_{t+1}=V_t} w_{p_t}
 \le \frac{\log|N_{K/\mathbb Q}\Delta|}{dm}
 \le \frac{r}{m}\left(H+\frac{a(d-1)\mu}{d}\right)
 \le \frac{k}{m}W.                                                     \tag{15}
\]
At most \(k\) other steps occur since each decreases dimension by at least one.
Their total weight is at most \(kW/m\) by (2).
Thus every chain satisfying (12) obeys
\[
                       W(S_L)\le(1+4/\epsilon)(k/m)W.                 \tag{16}
\]

<a id="selection"></a>
## Choosing the subset

If \(\mathcal F(S_t)\ne\varnothing\), choose any member \(F_t\).
We have \(\delta_p(F_t)=0\) for every \(p\in S_t\).
By (11) and \(\sum_p w_p=W\), some prime outside \(S_t\) satisfies (12).
Add it and continue until the set of polynomials is empty.
This occurs in finitely many steps since every step adds a prime and (11) precludes a surviving polynomial after all primes have been added.
The final subset satisfies (5) by (16).

<a id="probability"></a>
## Independent retention of the primes

Give each prime an independent fair bit, with one meaning retention.
Fix deterministic orders for resolving all choices of polynomials and primes.
During the following procedure let \(U\) be the total weight of the primes whose bits have been revealed, let \(S\) consist of those revealed with bit one, and put \(A=W(S)\).
Initially \(U=A=0\).
Stop if \(\mathcal F(S)=\varnothing\) or \(U\ge\epsilon W/4\).

Otherwise choose a member \(F\in\mathcal F(S)\).
Since \(\delta_p(F)\le w_p\), the revealed primes account for at most \(U<\epsilon W/4\) of (11).
Thus some unrevealed prime satisfies \(\delta_p(F)\ge\epsilon w_p/4>0\).
Choose such a prime before revealing its bit, then update \(U,S,A\).
Conditional on the revealed history the new bit is fair by independence.
There are at most \(|\mathcal P|\) steps.
Along any resulting history the primes revealed with bit one form a chain as in (12), with the witnesses selected immediately before their bits were revealed.
Bits equal to zero leave the spaces in that chain unchanged.

For the next selected prime put \(t=m w_p/W\in[0,1]\) by (2).
The conditional expectation of the ratio of the new to the old value of
\[
                        Z=\exp\left(\frac{m}{W}(U/4-A)\right)
\]
is \((e^{t/4}+e^{-3t/4})/2\le1\).
Indeed the function is convex, equals one at zero and is less than one at one, using \(e^{1/4}<4/3\) and \(e^{-3/4}<4/7\) from the exponential series.
Keep \(Z\) constant after stopping through step \(|\mathcal P|\).
Iterating conditional expectations gives final expectation at most one.

If some polynomial satisfies the entire retained set \(T\) with \(h(F)\le H\), it survives every revealed subset \(S\).
Stopping then requires \(U\ge\epsilon W/4\).
By (16) and the restriction on \(k\) in (6), \(A\le\epsilon W/32\).
Hence \(Z\ge\exp(\epsilon m/32)\) on that event.
Since \(Z\ge0\), its expectation bounds the event probability times \(\exp(\epsilon m/32)\), proving (6).

<a id="index"></a>
## The coefficient index and the full width

Take \(a=c=1\).
For a fixed \(p\in T\), the conditions on \(I_p\) are the kernel of the additive map
\[
    F\longmapsto
      \bigl(F(\xi,\tau(\xi))\bmod p^s B_g\bigr)_{g\ \mathrm{selected}}
        \ \in\prod_{g\ \mathrm{selected}} B_g/p^s B_g ,
\]
where the [local decomposition](#local) selects the cycles contained in \(I_p\).
The map is surjective already on polynomials \(A_0(X)\) of degree less than \(d\).
Indeed one may complete any prescribed tuple by zero in the remaining components, express it in the power basis of \(B/p^sB\), and lift the \(d\) coefficients to integers.
The target has cardinality
\[
                 \prod_{g\ \mathrm{selected}} p^{s f_g}=p^{s|I_p|}.
\]
Surjectivity holds simultaneously at all \(p\in T\) by choosing each integer coefficient to have the prescribed residues modulo the pairwise coprime \(p^s\).
The fibers are the cosets of \(\Lambda_T\), which proves the first part of (7).

Put \(N=dk\) and \(J=[\mathbb Z^N:\Lambda_T]\).
There are \((\lfloor J^{1/N}\rfloor+1)^N>J\) integer vectors with coordinates between zero and \(\lfloor J^{1/N}\rfloor\).
Two different vectors have difference in \(\Lambda_T\).
Their difference defines a nonzero polynomial of length at most \(NJ^{1/N}\).
Taking logarithms and using (1) gives
\[
          \frac{\log J}{N}
           =\frac{\sum_{p\in T}s|I_p|\log p}{dk}
           =\frac{m}{k}W(T),
\]
proving (7).
At \(k=m\), (4) and (7) now give
\[
 W(T)-\frac{(d+m-2)\mu}{d}
 \le\min_{0\ne F\in\Lambda_T}h(F)
 \le W(T)+\log(dm).
\]
Since \(m\le d-2\), we have \(\log(dm)\le2\log d\le W/2\) by (2).
This gives the stated upper bound when \(W(T)=o(W)\).

<a id="limits"></a>
## Scope of the obstruction

For \(k=o(m)\) the subset in (5) depends on the record, the orbit and the parameters, and its weight is \(o(W)\).
For \(k=m\) and \(a=c=1\) the last upper bound rules out the same conclusion with weight \(o(W)\) for any fixed \(\epsilon<1/2\).
The factor \(m/k\) in the coefficient count reaches one at full width, where the normalized logarithmic index equals the finite contribution.
The calculation allows the common precision to grow.

Exchanging the two entries of each pair turns the Frobenius graph into the graph of its inverse on the transposed orbit, preserving the counts in (1).
The corresponding evaluation exchanges the two variables and their degree restrictions.
The estimates concern a single polynomial on one orbit at the specified good primes.
They give no general construction of inexpensive representatives of inverse Frobenius in the original field or upper estimate for the signed integral in S100.
Whether one can make the archimedean cost small enough on a subsequence of every shrinking sequence remains open.

## Assessment history

### Decision subsets-of-good-primes-and-the-width

| Field | Value |
| --- | --- |
| date | 2027-01-01T17:55 |
| status | proved |
| reason | I accept (1) through (7) after R3389 and R3394. The orbit fixes the number of admissible second entries over each first coordinate and the actual matching set is a union of residue cycles. In the chain argument the nested bases retain one determinant across all steps without a dimension change. The prime weights at the other steps are individually small. Adaptive selection before each fair bit gives the probability estimate in its stated range. The argument includes the local lifting calculation and the exact coefficient index. The index comparison at full width leaves the length of the shortest polynomial at a given precision open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1036 v3](#statement) | A small prime subset forcing almost the full logarithmic cost, the probability estimate and the full width comparison. |
| argument | [Pair orbit](#pairs) | Size of the fiber. |
| argument | [Residue cycles](#local) | Étale decomposition and lifting. |
| argument | [Good primes](#primes) | Total weight and loss from excluded pairs. |
| argument | [One norm](#norm) | Finite deficits. |
| argument | [One determinant](#minor) | Simultaneous cost along a chain. |
| argument | [Subset](#selection) | Deterministic choice. |
| argument | [Random subset](#probability) | Adaptive exposure of fair bits. |
| argument | [Full width](#index) | Exact index of the coefficient module. |
| argument | [Scope](#limits) | Restrictions on the count. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record and degree hypotheses. |
| dependency | [C345 v270](Yin_C_G0345_v270.md#statement) | Alternating actions on the blocks. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#the26b-u001) | Lifting residue Frobenius. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocity. |
| dependency | [C926 v29](Yin_C_G0926_v29.md#blocks) | Stabilizer argument. |
| dependency | [C241 v1](Yin_C_G0241_v1.md#direct-etale-frobenius-lift) | Local calculation reconstructed in the proof. |
| dependency | [C219 v9](Yin_C_G0219_v9.md#selection) | Binomial prime estimate. |
| dependency | [Smy08 U003](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Discriminant bound. |
| support | [C1030 v4](Yin_C_G1030_v4.md#index) | Earlier comparison by counting coefficients. |
| support | [C1030 v4](Yin_C_G1030_v4.md#norm) | Single norm motivation. |
| support | [R519](../audits/reviews/Yin_R_G0519_v1.md#current-prime-repetition-finding) | Earlier self-review only. |
| support | [Nay18](../audits/literature/Nay18/readme.md#edition) | Source edition for the classical determinant comparison. |
| support | [Nay18 p. 1](../literature/pdf/Nay18--1704.05421v2.pdf#page=1) | Section 1 explicitly identifies the row norm inequality as Hadamard’s determinant inequality. |
| support | [Nay18 p. 20](../literature/pdf/Nay18--1704.05421v2.pdf#page=20) | Reference 10 identifies the 1893 paper. Historical attribution through this source only. |
| review | [R3389](../audits/reviews/Yin_R_G3389_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3394](../audits/reviews/Yin_R_G3394_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-subsets-of-good-primes-and-the-width)
