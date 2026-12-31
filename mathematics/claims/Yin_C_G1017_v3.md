---
author: Yin
---

# Individual rational factors and the reduction of an adjacent word at prime order

<a id="origin"></a>
## Extracting a single copy of a rational factor

On 31 December 2026 UTC I developed this test for Sheng Yin as a delegate on [S81](../strategies/Yin_S_G0081.md#relative) under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [complete product in C1017 v1](Yin_C_G1017_v1.md#height) counts a relative factor once for every embedding of the coefficient field.
The coordinating agent asked which restrictions survive on a single rational factor for equal colors of prime order, pointing to the definite embedding, the abelian intersection and the permutation obtained by reduction.
I use the size of the first coefficient outside the rationals to bound the prime and the discriminant of the powered factor to control the word modulo the square of the prime ideal.
The count below uses only the matrices attained by the given moves.

<a id="statement"></a>
## Necessary conditions and the proportion of finite reductions

Let \(p\) be an odd prime, \(q=\exp(2\pi\mathrm i/p)\), \(K=\mathbb Q(q)\), \(\mathcal O=\mathcal O_K\) and \(\varpi=1-q\).
In [C1017 v1, (1)–(2)](Yin_C_G1017_v1.md#statement) take \(n=N=p\) and all colors equal to \(q\).
Use any finite word in the adjacent matrices \(A_i\) with block \(\left(\begin{smallmatrix}1-q&1\\q&0\end{smallmatrix}\right)\) and their inverses.
Denote by \(M\) its action on the free \(\mathcal O\)-module
\[
 \Lambda=\left\{x\in\mathcal O^p:\sum_i x_i=0\right\}/\mathcal O v,
 \qquad v=(1,q,\ldots,q^{p-1})^{\mathsf T}.
\]
Use any one fixed basis of \(\Lambda\) for matrix reductions.
Write \(F(X)=\det(XI-M)\), \(\sigma_a(q)=q^a\) and \(P=\prod_{a=1}^{p-1}\sigma_a(F)\).
Let \(S\) be the permutation obtained by replacing each letter, of either sign, by the corresponding transposition.
If \(S\) is not a \(p\)-cycle, put \(L=\operatorname{ord}(S)\) and define
\[
 T_M=\frac{M^L-I}{\varpi}\pmod{\varpi},\qquad
 Z_M=\operatorname{ord}_{X=0}\det(XI-T_M).
\]
Thus \(Z_M\) counts zero with algebraic multiplicity, including the full dimensions of nilpotent blocks.

Use natural logarithms and the [Haar probability normalization of Den09 v1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives \(m(G)=\log|b|+\sum_x\log\max(1,|x|)\) for \(G=b\prod_x(X-x)\ne0\), counting multiplicities.

**One factor.**
Suppose \(Q\) is a monic irreducible rational factor of \(P\) of degree \(d\), with \(0<\mu=m(Q)\le1\).
Choose a root \(\alpha\) of \(Q\) occurring in \(F\), and set
\[
 E=\mathbb Q(\alpha)\cap K,\qquad t=[E:\mathbb Q],\qquad
 e=d/t,\qquad H=\operatorname{Gal}(K/E).
\]
Such a choice exists.
The monic minimum \(f\) of \(\alpha\) over \(K\) has degree \(e\le p-2\), its coefficients generate \(E\), and \(t>1\).
All roots of \(f\) have modulus one.
For any coset \(C\) of \(H\) in \(\mathbb F_p^\times\), the common polynomial \(\sigma_a(f)\) for \(a\in C\) has at most \(\min_{a\in C}\min(a-1,p-1-a)\) exterior roots, using representatives in \([1,p-1]\).
At every prime \(\ell\ne p\) and for every primitive \(p\)-th root \(u\) in \(\overline{\mathbb F}_\ell\), write \(F_{u^a}\) for the specialization of \(F\) by \(q\mapsto u^a\).
For each such coset \(C\) one has \(\deg\gcd_{a\in C} F_{u^a}\ge e\) over that field.
Let \(j\) be the least positive index with \([X^{e-j}]f\notin\mathbb Q\).
With absolute implied constants,
\[
 \boxed{\quad p j\ll d\log(2e),\qquad
 t\ll \mu\,\frac{\log^4(2e)}{(\log\log(5e))^3}.\quad}                 \tag{1}
\]

Suppose also that \([\mathbb Q(\alpha^p):\mathbb Q]=d\).
If \(S\) is not a \(p\)-cycle, fix a valuation above \(p\) on a splitting field containing \(K\), normalized by \(v_\varpi(\varpi)=1\).
For \(f(x)=0\) put \(h_x=v_\varpi(x^L-1)\).
Then
\[
 \boxed{\quad
 h_x\ge1,\qquad
 \frac1e\sum_{f(x)=0}\frac1{h_x}\le
 \delta=\frac{1+\log_p d+2p\mu/\log p}{p-1},\qquad
 Z_M\ge e(1-\delta).\quad}                                         \tag{2}
\]
Here \(\log_p d=\log d/\log p\).

**Shrinking records.**
Consider any sequence of these words and factors in which \(Q\) is a [strict record](Yin_C_G0933_v35.md#records) and \(\mu\to0^+\).
This means that \(\mu\) is the least positive total logarithmic measure through degree \(d\) among nonzero integer polynomials and is strictly below the minimum through degree \(d-1\).
Then \(p\to\infty\), eventually \(S\) is not a \(p\)-cycle, and
\[
 \log d\sim\log p,\qquad
 e\gg\frac{p(\log\log p)^3}{\mu\log^5 p},\qquad
 \#\{x:f(x)=0,\ h_x\le\log p\}=o(e),\qquad Z_M\ge(1-o(1))e .       \tag{3}
\]
If \(\alpha=\beta^N\) for an eigenvalue \(\beta\) of any word on the same quotient and an integer \(N\ge1\), then along this sequence
\[
 N\ll\frac{\mu p\log^4 p}{d(\log\log p)^3}
    \ll\frac{\mu\log^5 p}{(\log\log p)^3}.                           \tag{4}
\]

**Finite reductions.**
For any fixed permutation \(S\) other than a \(p\)-cycle, choose uniformly from the set \(\mathcal R_S\) of distinct matrices \(M\bmod\varpi^2\) attained by words with that permutation.
Every such permutation occurs.
For integers \(k\ge48\sqrt p\),
\[
             \Pr_{\mathcal R_S}(Z_M\ge k)
                   \le 2(24\sqrt p/k)^k .                           \tag{5}
\]
Thus a necessary test on the tail of every sequence in (3) is \(Z_M\ge k_p=\lceil p/\log^5p\rceil\).
The fraction passing this test is at most
\[
             \exp\left(-\left(\tfrac12-o(1)\right)
                                     \frac p{\log^4p}\right)         \tag{6}
\]
uniformly in those permutations as \(p\to\infty\).
The count is independent of any choice of a distribution on words.
The [examples below](#powers) have rational factors of positive measure whose roots retain their degree under all powers.
They can have \(T_M=0\) even with arbitrarily deep congruences.

<a id="lattice"></a>
## The integral line and the permutation

The [integer ring and degree in Bel17, pp. 6–7](../audits/literature/Bel17/Yin_U001.md#bel17-u001) give \(\mathcal O=\mathbb Z[q]\) with power basis \(1,q,\ldots,q^{p-2}\).
We use the accepted statements at that scope, including the ring assertion whose original proof was not checked in the source unit.
Setting \(q=1\) gives \(\mathcal O/\varpi=\mathbb F_p\) since \(\Phi_p(1)=p\).
For \(1\le a<p\), \(1-q^a\) is associated to \(\varpi\) by the geometric sum in both directions, using an inverse of \(a\) modulo \(p\).
The product of the \(1-q^a\) is \(\Phi_p(1)=p\), so there is a unique prime above \(p\) and \(v_\varpi(p)=p-1\).
Every \(\sigma_a\) therefore acts trivially on the residue field.

The full moves preserve the sum and fix \(v\) by direct substitution.
The line in [C1017 v1](Yin_C_G1017_v1.md#moves) is generated over \(K\) by \(w=\varpi v\).
On the sum kernel over \(\mathcal O\) the first \(p-1\) coordinates are free, and the first coordinate of \(v\) is one.
Subtracting the first coordinate times \(v\) gives a unique representative with first coordinate zero.
Hence \(\Lambda\) is free of rank \(p-2\), realizes the stated quotient over \(K\), and reduces to
\[
 V_0=\mathbf 1^\perp/\mathbb F_p\mathbf 1
\]
for the dot product on \(\mathbb F_p^p\).
This product induces a nondegenerate symmetric pairing on \(V_0\) since \((\mathbf 1^\perp)^\perp=\mathbb F_p\mathbf 1\) and \(\mathbf 1\in\mathbf 1^\perp\).

Each move and its inverse reduce to the same swap.
Write \(s\) for the action of \(S\) on \(V_0\) and use a tilde for reduction of a polynomial.
For cycle lengths \(l_i\), the flag consisting of the constant line and the sum kernel gives
\[
             \widetilde F=\det(XI-s)
                    =\frac{\prod_i(X^{l_i}-1)}{(X-1)^2}.            \tag{7}
\]
Each cycle contributes its cyclic shift polynomial and the two omitted lines carry the identity.
In particular \(M^L\equiv I\bmod\varpi\) in the definition of \(T_M\), and \(p\nmid L\) since all \(l_i<p\) there.

<a id="pieces"></a>
## The relative factors and the embeddings

Since \(Q\) divides \(P\), pulling back a root of a suitable \(\sigma_a(F)\) by an extension of \(\sigma_a^{-1}\) gives the required \(\alpha\).
All roots of \(P\) are units by [C1017 v1](Yin_C_G1017_v1.md#moves).
The positive measure and irreducibility of \(Q\) exclude torsion roots.
The minimum of \(q\) over \(\mathbb Q(\alpha)\) splits in \(K\), so its coefficients lie in \(E\).
It is therefore the minimum over \(E\) as well.
Comparing degrees in the two towers to \(K(\alpha)\) gives \([K(\alpha):K]=d/t\).
Thus the minimum of \(\alpha\) over \(E\) already equals \(f\), and \(f\mid F\) with integral coefficients in both \(f\) and the monic quotient by integrality of their roots.

The automorphisms of \(K\) are the \(\sigma_a\) by cyclotomic irreducibility.
The group \(\mathbb F_p^\times\) is cyclic.
Indeed in any finite subgroup of the multiplicative group of a field one can realize its exponent by multiplying elements of the maximal prime power orders, obtained by powering individual elements.
These orders are coprime and the elements commute.
Every element solves \(X^m=1\) for the exponent \(m\), so the group has at most \(m\) elements and this product generates it.
Consequently \(E/\mathbb Q\) is cyclic and restriction identifies its group with \(\mathbb F_p^\times/H\).
The product of \(f^\sigma\) over its \(t\) coefficient embeddings from \(E\) is rational of degree \(d\) with root \(\alpha\), hence equals \(Q\).
Separability makes the \(t\) factors distinct and their root sets disjoint.
In particular their coefficient field is exactly \(E\), and
\[
                         \widetilde Q=\widetilde f^{\,t}.           \tag{8}
\]

For our colors \(s_a=a\) in the notation of [C1017 v1, (3)](Yin_C_G1017_v1.md#statement).
The [quotient form](Yin_C_G1017_v1.md#form) has indices \((p-1-a,a-1)\), and the [expansion count](Yin_C_G1017_v1.md#expansion) bounds the same \(f^\sigma\) for every \(a\) in its coset.
For the finite-field test, \(q\mapsto u\) defines a homomorphism on \(\mathcal O=\mathbb Z[X]/(\Phi_p)\) since \((u-1)\Phi_p(u)=u^p-1=0\) and \(u\ne1\).
It sends every \(\sigma_a(F)\) with \(a\in C\) to \(F_{u^a}\) and their common monic divisor \(f^\sigma\) to the same monic polynomial of degree \(e\).
This also works for \(\ell=2\) and permits repeated factors after reduction.
The identity form is definite, so all roots of \(F\) have modulus one.
If \(t=1\), then \(Q=f\) would have measure zero.
For \(p=3\) both forms are definite and there is no \(Q\) of positive measure.

Use the [absolute height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(h(\alpha)=\mu/d\).
The [rational-base bound of AD07](../audits/literature/AD07/Yin_U001.md#rational-base) gives
\[
       e h(\alpha)\gg g(e),\qquad
       g(y)=\frac{(\log\log(5y))^3}{\log^4(2y)}\quad(y\ge1).
\]
The field \(K\) is abelian over \(\mathbb Q\), the relative degree is \(e\) and \(\alpha\) has infinite order.
We use the same [fixed quadratic base estimates](../audits/literature/AD07/Yin_U001.md#fixed-base-estimates) and source limits as [C1017 v1](Yin_C_G1017_v1.md#height), with no new review of the general determinant or ramification argument.
Since \(e h(\alpha)=\mu/t\), this proves the second bound of (1).

<a id="coefficient"></a>
## The first coefficient outside the rationals

Write \(c=[X^{e-j}]f\) and choose a generator \(\tau\) of \(\operatorname{Gal}(E/\mathbb Q)\).
Multiplication of the integral basis above by the unit \(q\) gives the basis \(q,q^2,\ldots,q^{p-1}\).
In this basis the integral coefficients representing \(c\) are constant on the cosets of \(H\), since \(H\) permutes the basis and fixes \(c\).
Write their values as \(z_1,\ldots,z_t\) in cyclic order under a lift of \(\tau\).
They are not all equal since \(\sum_{a=1}^{p-1}q^a=-1\) and \(c\notin\mathbb Q\).

For \(c-\tau c\), the coordinate at exponent zero can be set to zero and the remaining coordinates are successive differences with sum zero.
At frequency zero the Fourier sum thus vanishes.
Summing squared moduli over all \(p\) frequencies multiplies the sum of squared coordinates by \(p\), by the geometric sum of \(q^{a(b-b')}\) over \(a\).
Each nonzero-frequency embedding of \(E\) occurs \(|H|\) times and each successive difference also occurs \(|H|\) times.
It follows, with cyclic indices, that
\[
      \sum_{\sigma:E\hookrightarrow\mathbb C}
             |\sigma(c)-\sigma\tau(c)|^2
             =p\sum_{i=1}^t(z_i-z_{i+1})^2\ge2p .                  \tag{9}
\]
At least two of these integer differences are nonzero.

For each \(\sigma\), write \(m_\sigma=m(f^\sigma)\), \(\rho=\exp(-1/e)\), and let
\[
 b(x)=x/\max(1,|x|)^2,\qquad
 D_\sigma=\sum_{\ell\ge1}\frac{\rho^{2\ell}}{\ell}
                 \left|\sum_{f^\sigma(x)=0}b(x)^\ell\right|^2 .
\]
The [per-polynomial estimate in C345 v628](Yin_C_G0345_v628.md#energy) uses only the distinct roots of the monic polynomial for this step.
It gives
\[
 D_\sigma\le 2(e-1)m_\sigma-\log|\operatorname{disc}f^\sigma|
               +e(e-1)\log(1/\rho)+e\log(1/(1-\rho^2)).
\]
The discriminants have nonzero integer product and \(\sum_\sigma m_\sigma=\mu\).
Since \(1-\rho^2\gg 1/e\), we have \(\sum_\sigma D_\sigma\ll d\log(2e)\).

Fix \(\sigma\) and assign signs \(\epsilon_x=1,-1\) to the roots of \(f^\sigma,f^{\sigma\tau}\), respectively.
Put \(B=m_\sigma+m_{\sigma\tau}\le\mu\) and form
\[
 R(z)=\prod_x(1-xz)^{\epsilon_x},\qquad
 U(z)=\prod_{|x|>1}\frac{1-xz}{1-b(x)z}=\sum_{k\ge0}u_k z^k,
 \qquad A(w)=\frac1j\sum_{k=0}^{j-1}u_k w^{j-k}.
\]
Both reversed polynomials have constant one and agree through index \(j-1\).
Thus the first term of \(R-1\) is \((\sigma(c)-\sigma\tau(c))z^j\).
Comparing the coefficient of degree \(j\) in \(U z R'/R\) gives
\[
                \sigma(c)-\sigma\tau(c)=-\sum_x\epsilon_x A(x).   \tag{10}
\]
This is the [coefficient identity of C967 v3](Yin_C_G0967_v3.md#radial).
Here we move the exterior arguments all the way to \(b(x)\).

For \(|x|>1\), put \(V_x(z)=U(z)(1-b(x)z)/(1-xz)\), with the corresponding factor cancelled.
On the unit circle \(|U|=\exp(B)\) and \(|V_x|=\exp(B)/|x|\), since each removed factor has modulus \(|x|\).
These functions are analytic on a neighborhood of the closed disk.
Subtraction of the two geometric series yields
\[
 A(x)-A(b(x))=\frac{x-b(x)}j[z^{j-1}]\frac{V_x(z)}{(1-b(x)z)^2}.
\]
In computing this coefficient, replace each geometric series by its first \(j\) terms.
Each has mean squared modulus at most \(j\) by orthogonality.
Integrating the modulus of their product gives an upper bound \(j\) by Cauchy–Schwarz.
Hence
\[
       |A(x)-A(b(x))|\le \exp(B)(1-|x|^{-2})
                           \le2\exp(B)\log|x|.
\]
For \(|x|\le1\) the difference vanishes.

For the reflected arguments in the first list, Cauchy–Schwarz gives
\[
 \left|\sum_{f^\sigma(x)=0} A(b(x))\right|
 \le\frac{\sqrt{D_\sigma}}{j}
       \left(\sum_{\ell=1}^j |u_{j-\ell}|^2\ell\rho^{-2\ell}\right)^{1/2}
 \le\exp(B+1)\sqrt{D_\sigma/j}.
\]
Indeed \(j\le e\) and orthogonality on the circle gives \(\sum_k|u_k|^2=\exp(2B)\).
Use the same inequality for the second list with \(D_{\sigma\tau}\).
Equation (10) and the displacement estimate give
\[
 j|\sigma(c)-\sigma\tau(c)|^2
              \ll D_\sigma+D_{\sigma\tau}+j B^2 .
\]
As \(\sigma\) varies the \(B\)'s sum to \(2\mu\), so their squares sum to at most \(4\mu^2\).
Summing and applying (9) proves the first inequality of (1).

<a id="depth"></a>
## The valuation of individual eigenvalues

Let \(b_u\) denote the multiplicity of a geometric root \(u\) of \(\widetilde Q\).
These roots lie in \(\overline{\mathbb F}_p^\times\).
For \(Q\) the minimal polynomial of a nontorsion unit and the \(p\)-th power of degree \(d\), [C901 v260, (1)](Yin_C_G0901_v260.md#statement) at exponent \(p\) gives
\[
       \frac1d\sum_u b_u(b_u-1)\min(p/b_u,1)
                  \le\log_p d+\frac{2p\mu}{\log p}.                 \tag{11}
\]
In particular this uses the multiplicities of the original reduction.

Suppose \(S\) is not a \(p\)-cycle.
For a root \(x\) of \(f\) above \(u\), (7) and divisibility by \(\widetilde f\) give \(u^L=1\).
The [local calculation in C901 v260](Yin_C_G0901_v260.md#discriminant) gives a lift \(\xi_u\) of \(u\) of order prime to \(p\) with \(v_p(x/\xi_u-1)\ge1/b_u\) for \(v_p(p)=1\).
In that calculation the ramification index in the individual local field is bounded by the geometric multiplicity \(b_u\).
Reduction is injective on roots of unity of order prime to \(p\), since the geometric sum for a nontrivial such root reducing to one would reduce to its nonzero order modulo \(p\).
Thus \(\xi_u^L=1\) and \(v_\varpi(x^L-1)\ge(p-1)/b_u\).
Also \((x^L-1)/\varpi\) is an eigenvalue of the integral matrix \((M^L-I)/\varpi\).
It is integral at \(\varpi\), so \(h_x\ge1\), and \(h_x\) is finite since \(x\) is nontorsion.

By (8) exactly \(b_u/t\) roots of \(f\) reduce to \(u\).
Use \(d=et\) and the elementary inequality
\[
   \min(1,b/(p-1))
      \le\frac{1+(b-1)\min(p/b,1)}{p-1}\qquad(b\ge1),
\]
which follows by splitting at \(b=p\).
Consequently
\[
 \frac1e\sum_{f(x)=0}\frac1{h_x}
      \le\frac1d\sum_u b_u\min(1,b_u/(p-1))\le\delta
\]
by (11).
Each \(h_x=1\) contributes one to the sum of reciprocals.
Every \(h_x>1\) supplies a zero of the reduced characteristic polynomial of \((M^L-I)/\varpi\).
Indeed triangularization over the splitting field gives all its eigenvalues with multiplicity, and the linear factors reduce there even when distinct roots coalesce.
This proves (2).

<a id="sequence"></a>
## Consequences on shrinking records

By [C933 v35, (9) and the degree descent](Yin_C_G0933_v35.md#records), \(d\to\infty\) and all positive powers retain degree \(d\).
Since \(d\le(p-1)(p-2)\), also \(p\to\infty\).
By (1), \(t\ll\log^4(2p)\) and \(p\ll d\log(2p)\), while \(d=et\ll p\log^4(2p)\).
These give \(\log d\sim\log p\) and \(\log e\sim\log p\).
Using the full bound for \(t\) in (1) now gives the lower bound for \(e\) in (3).

If \(S\) is a \(p\)-cycle, (7) gives \(\widetilde F=(X-1)^{p-2}\), hence \(\widetilde Q=(X-1)^d\).
The left side of (11) then equals \((1-1/d)\min(p,d)\).
After division by \(\min(p,d)\) the right side tends to zero, since \(p/d\ll\log p\) and \(\mu\to0\).
This excludes \(p\)-cycles eventually.
Now \(\delta\log p\to0\) and (2) bounds the fraction of \(h_x\le\log p\) by \(\delta\log p\).
This proves (3).

In (4), \(\beta\) is nontorsion and its degree \(D\) over \(K\) satisfies \(D\le p-2\).
The absolute height formula gives \(h(\beta)=h(\alpha)/N=\mu/(Nd)\) by taking powers at every place in a common field.
By [C1017 v1, (7) and its height argument](Yin_C_G1017_v1.md#height) we have \(D h(\beta)\gg g(D)\gg g(p)\).
This proves (4) using \(p/d\ll\log p\).

<a id="image"></a>
## Which first-order matrices occur

On the sum kernel, multiply the matrix in [C1017 v1, the Hermitian form](Yin_C_G1017_v1.md#form) at the identity embedding by \(\varpi/\mathrm i\).
The resulting sesquilinear pairing has diagonal entries \(-(1+q)\) and entries \(\varpi,-\varpi\) above and below the diagonal.
It is integral and invariant, and the line of \(v\) pairs to zero with the entire kernel in both orders by the form calculation there.
Thus it descends to \(\Lambda\) with reduction equal to \(-2\) times the induced dot product on \(V_0\).
This scalar is nonzero for every odd \(p\).

Consider words with identity permutation.
Their matrices are \(I+\varpi B\bmod\varpi^2\) for endomorphisms \(B\) of \(V_0\).
Since complex conjugation sends \(\varpi\) to \(-q^{-1}\varpi\) and acts trivially modulo \(\varpi\), invariance to first order says precisely that \(B\) is self-adjoint for the dot product.
Indeed the two linear terms in the pairing reduce after division by \(\varpi\) to the pairings with \(-B\) in the first slot and \(B\) in the second.
The set of attained \(B\)'s is an additive subgroup by multiplication and inversion, hence an \(\mathbb F_p\)-subspace.

For the coordinate vectors \(e_i\) of \(\mathbb F_p^p\), direct squaring of a letter gives
\[
       (A_i^2-I)/\varpi\bmod\varpi
                 =-(e_i-e_{i+1})(e_i-e_{i+1})^{\mathsf T}.
\]
This formula on the full space induces the same formula on \(V_0\).
Adjacent transpositions generate all permutations by moving the required entries successively into place.
Conjugating the squares by words therefore supplies every pair \(i<j\) in this formula.
The corresponding symmetric matrices span all symmetric matrices killing \(\mathbf 1\) on the full space, since their off-diagonal entries can be assigned independently and the zero row sums determine the diagonal.
Every symmetric bilinear form on \(V_0\) extends to such a form on \(\mathbb F_p^p\).
Indeed \(V_0\) is a subspace of \(\mathbb F_p^p/\mathbb F_p\mathbf 1\), where we can extend by zero on a complementary space and then pull back.
Nondegeneracy of the pairing on \(V_0\) identifies these restricted forms with all self-adjoint endomorphisms.
This proves attainability of the whole self-adjoint space.

Fix one word with permutation \(S\) and matrix \(M_0\).
Multiplication on the left by the preceding words gives exactly the distinct reductions \((I+\varpi B)M_0\bmod\varpi^2\), with no duplication as \(B\) varies because \(M_0\) is invertible.
Indeed any other word with permutation \(S\) gives a word of identity permutation after composition with the inverse of the fixed word.
If \(p\nmid L\), taking \(L\)-th powers yields
\[
               T_M=T_{M_0}+\sum_{a=0}^{L-1}s^a B s^{-a}.
\]
The term \(T_{M_0}\) is self-adjoint since \(M_0^L\) comes from an identity permutation, and it commutes with \(s\) since \(M_0\) commutes with its power.
The sum preserves self-adjointness by orthogonality of \(s\), commutes with \(s\), and acts by multiplication by \(L\) on the self-adjoint endomorphisms commuting with \(s\).
It maps onto that space because \(L\) is invertible modulo \(p\).
Every fiber has the same cardinality by linearity.
Thus under the uniform measure on \(\mathcal R_S\), \(T_M\) is uniform on the self-adjoint endomorphisms commuting with \(s\).

<a id="blocks"></a>
## The independent choices over finite fields

Extend \(V_0\) and its symmetric bilinear pairing \(\langle\, ,\,\rangle\) to \(\overline{\mathbb F}_p\).
Write \(\phi\) for entrywise \(p\)-th powering in a basis over \(\mathbb F_p\).
On scalars this is an automorphism since \(p\)-th roots exist uniquely.
Its \(a\)-th iterate fixes the field \(\mathbb F_{p^a}\) of roots of \(X^{p^a}-X\), which is closed under the field operations and has \(p^a\) elements by separability.
All eigenvalues of \(s\) have finite orbits under this map since they are \(L\)-th roots of unity.
The polynomial \(X^L-1\) has simple roots since \(p\nmid L\), so the eigenspaces \(V_\lambda\) give a direct sum.
In fact the interpolation polynomials on the \(L\)-th roots applied to \(s\) are the projections.
Orthogonality gives a perfect pairing of \(V_\lambda\) with \(V_{\lambda^{-1}}\), since it pairs to zero with every other eigenspace and the total pairing is nondegenerate.

Commutation with \(s\) amounts to preserving the eigenspaces.
Descent to \(\mathbb F_p\) means commuting with \(\phi\), since that condition fixes all entries in the original basis.
For a Frobenius orbit of length \(a\), row reduction of \(s-\lambda I\) provides a basis of \(V_\lambda\) with coordinates in \(\mathbb F_{p^a}\).
The matrices on this orbit are precisely the choices of one matrix over that field and its successive Frobenius transforms in the transported bases.
Self-adjointness then gives the following choices on each union of an orbit with its inverse.

* For \(\lambda=\pm1\), take a self-adjoint matrix for the restricted nondegenerate symmetric pairing over \(\mathbb F_p\).
  A zero of algebraic multiplicity \(b\) contributes \(b\) to \(Z_M\).
* For two distinct inverse orbits of length \(a\), take an arbitrary matrix over \(\mathbb F_{p^a}\) on one representative.
  The perfect pairing prescribes its adjoint on the inverse representative, compatibly with Frobenius because the pairing is defined over \(\mathbb F_p\).
  The adjoint is conjugate to the transpose in paired bases, so the contribution is \(2ab\).
* For a single orbit with \(\lambda^{-1}\ne\lambda\) in that orbit, the step carrying \(\lambda\) to its inverse has order two in the cyclic group of shifts.
  Thus the orbit has length \(2a\) and that step is \(a\).
  On the \(\mathbb F_{p^{2a}}\)-space of vectors of \(V_\lambda\) fixed by \(\phi^{2a}\), the form
  \[
                          (x,y)\longmapsto\langle x,\phi^a y\rangle
  \]
  is nondegenerate Hermitian for the involution \(z\mapsto z^{p^a}\).
  Indeed \(\phi^a\) identifies the two paired spaces semilinearly, and applying the involution to the value interchanges \(x,y\) by symmetry and \(\phi^{2a}x=x\).
  The adjoint condition across the two spaces now says exactly that the chosen matrix is self-adjoint for this Hermitian form, since its action on \(\phi^a y\) is the transform by \(\phi^a\) of its action on \(y\).
  The contribution is \(2ab\).

Here \(b\) is always computed on the chosen representative.
Frobenius transformations preserve the multiplicity at zero.
These conditions are sufficient as well, since the listed pairings are all the nonzero ones between eigenspaces.
This gives a bijection with a product of finite sets, so the separate choices are independent and uniform.

<a id="count"></a>
## Counting zero eigenvalues by kernel lines

Let \(r\) be an odd prime power and consider a uniform matrix in any of three spaces in dimension \(n\).
The spaces are all matrices over \(\mathbb F_r\), the self-adjoint matrices for any nondegenerate symmetric form over \(\mathbb F_r\), and the self-adjoint matrices for any nondegenerate Hermitian form over \(\mathbb F_{r^2}\) with involution \(x\mapsto x^r\).
For each integer \(b\ge0\), the probability of zero having algebraic multiplicity at least \(b\) is at most \((4/r)^b\).
We prove this by induction on \(n\), with probability zero for \(b>n\) and one for \(b=0\).

For \(1\le b\le n\) the event requires a kernel line.
In the unrestricted case each line is killed with probability \(r^{-n}\), by choosing a basis beginning with that line.
Conditional on killing the chosen line, the matrix on the quotient is uniform since its entries are still free.
The block triangular determinant shows that the event requires multiplicity at least \(b-1\) on this quotient.
There are \((r^n-1)/(r-1)\le2r^{n-1}\) lines, so the union bound gives the claim.

In the two cases with a form \(D\), self-adjoint matrices \(T\) correspond bijectively to forms of the same symmetry via \(D(Tx,y)\), allowing degeneracy in the new form.
For a fixed line, take its generator first in a basis.
Killing it means making the first row and column of the new form zero.
The probability is \(r^{-n}\) in the symmetric case and \(r^{-(2n-1)}\) in the Hermitian case, since a Hermitian diagonal entry is in \(\mathbb F_r\) and each independent off-diagonal entry is in \(\mathbb F_{r^2}\).
Conditionally the complementary submatrix is uniform among forms of the corresponding symmetry.

For a nonisotropic line the orthogonal complement is nondegenerate and invariant when the line is killed.
The conditional matrix there is uniform by the preceding form description, and its required multiplicity is at least \(b-1\).
The total numbers of lines are at most \(2r^{n-1}\) and \(2r^{2n-2}\), respectively.
Thus the contribution to the union bound is at most \((2/r)(4/r)^{b-1}\).

For an isotropic line \(J\), the image of \(T\) lies in \(J^\perp\) when \(TJ=0\).
The induced original form on \(J^\perp/J\) is nondegenerate since the radical on \(J^\perp\) is \(J\).
In a basis beginning with \(J\), continued through \(J^\perp\) and then completed, the entries on the middle block of the new form remain uniform.
They represent the form of the induced endomorphism on \(J^\perp/J\), which is therefore uniform in the appropriate self-adjoint space.
The two outer quotients of this flag have action zero, so the required middle multiplicity is at least \(b-2\).

The numbers of isotropic lines are at most \(3r^{n-2}\) and \(3r^{2n-3}\), respectively.
Indeed the equation \(D(x,x)=0\) is a nonzero polynomial of degree two over \(\mathbb F_r\), or of degree \(r+1\) over \(\mathbb F_{r^2}\).
In the symmetric case the mixed coefficients are twice the off-diagonal entries, and in the Hermitian case the monomials \(x_i x_j^r\) are distinct for ordered pairs.
I use the [Schwartz–Zippel bound in the form stated by Moshkovitz on page 1](../audits/literature/Mos10/readme.md#zeros), and include the [leading coefficient argument](../audits/literature/Sch80/readme.md#edition) here.
A nonzero polynomial of degree \(d_0\) in \(n\) variables over a field of size \(u\) has at most \(d_0 u^{n-1}\) zeros.
For the induction from the univariate root bound, if its degree in the last variable is \(v_0\), the leading coefficient vanishes at most \((d_0-v_0)u^{n-2}\) times on the first \(n-1\) variables and otherwise there are at most \(v_0\) choices for the last.
This gives at most \((d_0-v_0)u^{n-2}u+u^{n-1}v_0=d_0u^{n-1}\) zeros in total.
Apply the bound to \(D(x,x)\) and divide the count of nonzero solutions by \(r-1\) or \(r^2-1\).
The isotropic contribution is at most \((3/r^2)(4/r)^{b-2}\) for \(b\ge2\), and at most \(3/r^2\) for \(b=1\).
Adding the nonisotropic contribution proves the induction in both cases, using \(r\ge3\).

For each choice in the [eigenspace decomposition](#blocks), the bound just proved is at most \((4/\sqrt p)^z\) for the probability of a given contribution \(z\).
Indeed the first case has \(r=p,\ z=b\), and the other two have \(r=p^a,\ z=2ab\).
There are at most \(p\) independent blocks, since their dimensions sum to \(p-2\).
For total multiplicity \(1\le z\le p-2\), padding by zeros gives at most \(\binom{p+z-1}z\) allocations by inserting \(p-1\) separators among \(z\) units.
Since \(\log(z!)\ge\int_1^z\log u\,du\), this is at most \((2\exp(1)p/z)^z\).
Independence gives
\[
      \Pr(Z_M=z)\le(24\sqrt p/z)^z.
\]
For \(z\ge k\ge48\sqrt p\) we may replace the base by \(24\sqrt p/k\le1/2\) and sum the geometric series, proving (5).
When \(k>p-2\) the event is empty.
By (3), \(e/k_p\to\infty\), while \(k_p/\sqrt p\to\infty\) and \(\log(24\sqrt p/k_p)=-\tfrac12\log p+5\log\log p+O(1)\).
This proves (6).
The argument includes \(p=3\) for the permutations of order prime to three, where (5) has an empty event.

<a id="powers"></a>
## Expanding examples with arbitrarily deep congruences

For any word with \(p\nmid L\) and any integer \(h\ge0\),
\[
                         M^{Lp^h}\equiv I\pmod{\varpi^{h+1}}.        \tag{12}
\]
Indeed \(M^L\equiv I\bmod\varpi\), and raising \(I+\varpi^u B\) with \(u\ge1\) and integral \(B\) to the \(p\)-th power gains at least one factor of \(\varpi\).
The linear term contains \(p\), and all higher terms contain \(\varpi^{2u}\).
There are arbitrarily large \(h\) with \(p^h\equiv1\bmod L\), by finiteness of the unit group when \(L>1\) and trivially when \(L=1\).
Then \(M^{p^h}\) has the original permutation and for \(h\ge1\) its test matrix is zero.

For every \(p\ge5\), use the matrix product \(A_1A_2^{-1}\), applying the inverse first.
It has permutation of order three.
Its first three coordinates have matrix
\[
           \begin{pmatrix}1-q&0&q^{-1}\\ q&0&0\\0&1&1-q^{-1}\end{pmatrix}.
\]
The two-dimensional sum kernel on these coordinates injects into the quotient over \(K\) since \(v\) has nonzero later coordinates.
The difference of the full word from the identity has image in this kernel.
On the kernel the determinant is one and the trace is \(u=1-q-q^{-1}\), by removing the trivial sum quotient from the three-dimensional action.
Consequently \(F=(X-1)^{p-4}(X^2-uX+1)\).

Let \(x\) be either root of the quadratic and \(K^+=\mathbb Q(q+q^{-1})\).
The element \(q\) satisfies a quadratic over this real field and is nonreal, so \([K^+:\mathbb Q]=(p-1)/2\).
The traces at its distinct embeddings are \(1-2\cos(2\pi a/p)\) for \(1\le a\le(p-1)/2\).
They increase strictly from a value in \((-2,2)\) to \(1+2\cos(\pi/p)>2\).
Thus \(x\) has modulus one at the identity and is nontorsion, since any extension of the last embedding sends it off the circle.

For \(N\ge1\), \(u_N=x^N+x^{-N}\) belongs to \(K^+\) by \(u_0=2,\ u_1=u,\ u_{N+1}=u u_N-u_{N-1}\).
Traces in \([-2,2]\) stay in that interval.
For a trace greater than two the larger quadratic root \(y>1\) increases strictly with the trace, and so does \(y^N+y^{-N}\).
The largest image of \(u_N\) thus occurs at a unique embedding.
Since each embedding of \(\mathbb Q(u_N)\) extends to \([K^+:\mathbb Q(u_N)]\) embeddings of \(K^+\), this forces \(\mathbb Q(u_N)=K^+\).
The number \(x^N\) is nonreal at the identity, since a real point on the circle has finite order.
It has degree two over \(K^+\) by its quadratic with trace \(u_N\).
Its rational minimum \(Q_N\) therefore has degree \(p-1\) for every \(N\), and is a factor of the complete product for the powered word.
It has a real root at the largest trace, so \(\mathbb Q(x^N)\) has a real embedding and cannot contain \(K\).
The intersection with \(K\) is exactly \(K^+\), giving \(t=(p-1)/2\) and \(e=2\).

Since the degree is preserved, the full list of powers of the conjugates gives \(m(Q_N)=N m(Q_1)\).
Already the largest trace is at least \(1+2\cos(\pi/5)>2\), giving an absolute positive lower bound for \(m(Q_1)\).
For \(p=5\), \(q+q^{-1}\) satisfies \(Y^2+Y-1=0\) by \(\Phi_5(q)=0\), so the two traces have sum three and product one.
Multiplying the two quadratics gives \(Q_1=X^4-3X^3+3X^2-3X+1\).

<a id="limits"></a>
## What the reduction leaves open

Taking \(N=p^h\) in this example realizes (12) with positive measure and degree preservation.
The relative degrees in this family stay bounded, and (4) excludes such large powers on shrinking records for all sufficiently large \(p\).
The estimate (6) counts distinct reductions for each fixed permutation and gives no upper bound for the proportion of words of a prescribed length without an additional distribution argument.
In particular it allows exceptional reductions at every large prime.
To exclude extraction on arbitrary words one still needs to rule out an actual common irreducible factor of the required degree and small measure in the twists indexed by \(H\) on those exceptional words.
The existence of a shrinking sequence of strict records by itself supplies no word realizing any member of that sequence.

## Assessment history

### Decision prime-reductions

| Field | Value |
| --- | --- |
| date | 2026-12-31T12:43 |
| status | proved |
| reason | I adopt (1) through (6), the descriptions of the relative factors and the examples after R3111 and R3112. I checked the primitive integral line, the first nonrational coefficient, the sign and radial displacement in (10), counting by the geometric multiplicity at the ramified prime, and the whole attainable space before taking powers. I checked the separate isotropic and nonisotropic line counts. Both reviewers verified the attribution inserted for the full-grid bound using Mos10 and the limited comparison with Sch80. The exponential restriction is on distinct reductions at each prescribed permutation. It gives no claim about random words of a chosen length or exclusion of the exceptional words. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1017 v3](#statement) | An extracted rational factor at prime order imposes a bound on its first nonrational relative coefficient, congruences at other primes and a large zero multiplicity in a matrix modulo the ramified prime on shrinking records. The proportion of distinct attainable reductions passing the resulting test is exponentially small at the scale in (6). |
| argument | [Integral quotient](#lattice) | Primitive line and reduction at the ramified prime. |
| argument | [Relative factors](#pieces) | Abelian intersection, definite embedding and common factors after reduction. |
| argument | [First discrepancy](#coefficient) | Orthogonality and the reflected energy. |
| argument | [Valuations](#depth) | Individual eigenvalues and multiplicity after powering. |
| argument | [Strict records](#sequence) | Range of the relative degree and exclusion of large powering. |
| argument | [First-order image](#image) | Self-adjoint centralizer and uniformity. |
| argument | [Finite field factors](#blocks) | Identity, reciprocal pairs and conjugate eigenvalues. |
| argument | [Kernel lines](#count) | Inductive probability bounds including isotropic lines. |
| argument | [Calibration](#powers) | Deep congruence with a genuinely expanding pair. |
| argument | [Scope](#limits) | Exceptional reductions and the remaining realization question. |
| dependency | [C1017 v1](Yin_C_G1017_v1.md#statement) | Word and quotient polynomial. |
| dependency | [C1017 v1](Yin_C_G1017_v1.md#moves) | Invariant line and the two trivial factors. |
| dependency | [C1017 v1](Yin_C_G1017_v1.md#form) | Signature and form. |
| dependency | [C1017 v1](Yin_C_G1017_v1.md#expansion) | Dimension of the expanding space. |
| dependency | [C1017 v1](Yin_C_G1017_v1.md#height) | Full product with repetitions. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records and powering. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Degree and integral basis. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height. |
| dependency | [AD07](../audits/literature/AD07/Yin_U001.md#rational-base) | Relative degree bound. |
| dependency | [AD07](../audits/literature/AD07/Yin_U001.md#fixed-base-estimates) | Quadratic base comparison. |
| dependency | [C345 v628](Yin_C_G0345_v628.md#energy) | Per-polynomial reflected energy. |
| dependency | [C967 v3](Yin_C_G0967_v3.md#radial) | Coefficient identity. |
| dependency | [C901 v260](Yin_C_G0901_v260.md#statement) | Multiplicity estimate at a prime. |
| dependency | [C901 v260](Yin_C_G0901_v260.md#discriminant) | Individual ramification and lifting. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Integral convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Leading coefficient convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula. |
| support | [Mos10](../audits/literature/Mos10/readme.md#zeros) | Schwartz–Zippel bound for a full finite field. |
| support | [Sch80](../audits/literature/Sch80/readme.md#edition) | Leading coefficient method. |
| support | [R3111](../audits/reviews/Yin_R_G3111_v1.md#grid-attribution) | Check of the added attribution. |
| support | [R3112](../audits/reviews/Yin_R_G3112_v1.md#grid-attribution) | Second check of the added attribution. |
| review | [R3111](../audits/reviews/Yin_R_G3111_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3112](../audits/reviews/Yin_R_G3112_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-prime-reductions)
