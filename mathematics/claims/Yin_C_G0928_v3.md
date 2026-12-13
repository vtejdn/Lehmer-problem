---
author: Yin
---

# Four earlier labels suffice to extract the distinguished probe at one site

<a id="statement"></a>
## The insertion tensor and its rank across the distinguished site

Use the [parameters](Yin_C_G0928_v2.md#parameters), [three matrices](Yin_C_G0928_v2.md#probes) and [four-site tensors](Yin_C_G0928_v2.md#tensors) of C928 v2.
Assume that \(P\) is monic reciprocal integral of degree \(d\ge1\), has no roots of unity and has total logarithmic Mahler measure \(\mu\le1/6\).
In particular the [degree-ten example](Yin_C_G0928_v2.md#example) is allowed.
Fix \(t\ge1,\ r=t+1,\ 5\le i\le N\), and put \(U=U_{i-1}\), \(C=C_0\).
For a tensor \(Z\) let \(\mathcal R(Z)\) denote the span of its slices obtained by fixing the full index at \(M\), in the tensor product of the other three spaces.
Its dimension \(r_M(Z)\) is the matrix rank across \(M\mid A,L,T\).

For every \(4\le j\le N\) one has
\[
 \mathcal R(U_j)=
 \operatorname{span}\{e_0^A\otimes e_0^L,e_1^A\otimes e_1^L\}
                     \otimes\mathbb Q^2_T\otimes\mathbb Q^{3r}_T
                  =:\mathcal D .                                    \tag{1}
\]
Every \(C_a\) can be obtained from \(U\) by a map at \(M\) alone.
For \(1\le m\le m_*\), the entire \(X_m\) is obtained from \(U^{\otimes m}\) by one map at \(M\), with
\[
       r_M(U)=12r,\qquad r_M(C_a)=2r,\qquad
       r_M(X_m)=(12r)^m-(10r)^m .                                   \tag{2}
\]
These statements hold over \(\mathbb Q\) and after reduction at every sufficiently large prime for the fixed data.
They imply an [obstruction to exact position matching](#rank) even with auxiliary wires between \(A\) and \(T\), and a [separate bound on two decoding errors](#errors) for functionals with the stated restriction and sum rules.

<a id="graphs"></a>
## The slices for one prime and one row

Write \(E_a=\mathbb Q^r\) for the probe row block indexed by \(a=0,2,3\) at \(T\).
For \(1\le b\le N,\ p=2,3\) let
\[
        D_{bp}=\rho_t\bigl(u_{bp} V_{bp} V_{b0}^{-1}\bigr)
                   \colon E_0\longrightarrow E_p
\]
in the ordered monomial bases of v2.
All the matrices are invertible by the absence of torsion and the nonzero representative convention.
The image of \(S_{b0}-S_{bp}\) in \(E_0\oplus E_p\) is exactly
\[
                         \{(z,-D_{bp}z): z\in E_0\}.                  \tag{3}
\]
Indeed a column combination with vector \(v\) has first component \(z=\rho_t(V_{b0})v\).
Solving for \(v\) and using multiplicativity of \(\rho_t\) gives the other component.

Fix \(y\in\{0,1\}\) and write
\[
 w_{by}=\sum_{x=0}^1(J_b)_{yx}\, e_x^A\otimes e_x^L,\qquad
 J_b=\begin{pmatrix}1&b\\ b&b^2+1\end{pmatrix}.
\]
In the tag \((b,p)\) at \(M\), fixing \(y\) on the transport row leaves the same \(y\) at \(T\).
Suppressing that fixed coordinate, the span as the probe column varies is \(w_{by}\) tensored with (3).
In the two-dimensional diagonal space on \(A,L\), let \(B_{12}\) have columns \(w_{1y},w_{2y}\), and \(B_{34}\) have columns \(w_{3y},w_{4y}\).
For \(y=0\) the determinants are both one.
For \(y=1\) the determinant on columns \(b,c\) is \((c-b)(bc-1)\), giving one and eleven.
Thus each basis matrix and its inverse are integral at both two and three.

For either pair \(b,c\) the two families of slices together form the graph of \(-K_{bc}\), where
\[
 K_{bc}=(B_{bc}\otimes I_r)
          \operatorname{diag}(D_{bp},D_{cp})(B_{bc}^{-1}\otimes I_r).
                                                                    \tag{4}
\]
Indeed the first components are \(w_{by}\otimes z_b+w_{cy}\otimes z_c\), with both \(z_b,z_c\) free.
The rightmost factor \(B_{bc}^{-1}\otimes I_r\) in (4) recovers them in this order.
The second components follow by applying the two maps in (3) and returning to the original basis.

<a id="separation"></a>
## The two graphs are complementary

Use the maximum entry norm \(\|\cdot\|_p\), which is submultiplicative by the ultrametric inequality.
The [Frobenius valuations (8)](Yin_C_G0928_v2.md#height) and [determinant estimate (12)](Yin_C_G0928_v2.md#torsion) give
\[
 H_b\le v_p(u_{bp})\le2H_b,\qquad
 \|V_{ba}\|_p=1,\qquad
 \|V_{ba}^{-1}\|_p\le p^{v_p(R_{ba})}<p^{0.4H_b}.
\]
The inverse estimate uses the integral adjugate and \(\det V_{ba}=R_{ba}\).
All valuations here are normalized at the very prime \(p\) used in (3).
In particular the denominator \(\log p\) in the estimate of \(v_p(R_{ba})\) in v2 is bounded below by \(\log2\) at both primes.
Taking symmetric powers raises the maximum norm to power \(t\), by the pure powers in the extreme columns.
For the forward map use \(V_{b0}^{-1}\), and for the inverse use \(V_{bp}^{-1}\).
This gives
\[
 \|D_{bp}\|_p\le p^{-0.6tH_b},\qquad
 \|D_{bp}^{-1}\|_p\le p^{2.4tH_b}.
\]
Consequently
\[
        \|K_{12}^{-1}K_{34}\|_p
          \le p^{t(2.4H_2-0.6H_3)}<1,                              \tag{5}
\]
since \(H_3\ge100m_*H_2\).
The matrix \(I-K_{12}^{-1}K_{34}\) reduces to the identity at \(p\).
Its determinant is nonzero over \(\mathbb Q_p\), hence over \(\mathbb Q\) since all entries are rational.
Thus \(K_{12}-K_{34}\) is invertible.
The graphs in (4) have zero intersection, and each has dimension \(2r\) inside a space of dimension \(4r\).

For the fixed \(y\), applying this first at two gives all diagonal \(A,L\) coordinates tensored with \(E_0\oplus E_2\).
Applying it at three gives the same assertion with \(E_0\oplus E_3\).
Both conclusions hold over \(\mathbb Q\), so their sum uses all three row blocks.
The two \(y\) coordinates at \(T\) are disjoint.
This proves (1) for \(U_4\), and every additional slice still belongs to \(\mathcal D\).
In particular the upper endpoint \(i=N\) needs only \(U_{N-1}\), and the first target covered by this argument is \(i=5\).

<a id="extraction"></a>
## A single map for every position

If two tensors have identical spaces away from \(M\), a linear map at \(M\) takes the first to the second exactly when every slice of the second is in the span of the slices of the first.
The coefficients expressing each desired slice give one row of the map.
In particular (1) gives a rational map \(D_M\) at \(M\) taking \(U\) to \(C\).
The padding of \(C\) in v2 allows \(D_M\) to be an endomorphism of dimension \(4(i-1)r\).
The same criterion gives maps in both directions between \(U\) and \(U_i\).
On the \(m\) copies of the \(M\)-space of \(U\), apply
\[
    v\longmapsto
      \sum_{k=1}^m e_k^M\otimes
      (I^{\otimes(k-1)}\otimes D_M\otimes I^{\otimes(m-k)})v .        \tag{6}
\]
This single map has input dimension \((4(i-1)r)^m\) and output dimension \(m(4(i-1)r)^m\).
Its output on \(U^{\otimes m}\) with the other sites fixed is exactly [v2, (5)](Yin_C_G0928_v2.md#tensors) with \(Z=C\).
For every functional \(H\) additive on tensor products and nonincreasing under local restrictions it follows directly that
\[
                          H(X_m)\le mH(U).                         \tag{7}
\]
No estimate for a sum of \(m\) separately extracted tensors is used.

Each \(C_a\) has \(r\) independent slices in each of the two \(y\) coordinates, by invertibility of its nonzero probe block and \(w_{iy}\ne0\).
Thus \(\mathcal C=\mathcal R(C)\) has dimension \(2r\) in \(\mathcal D\).
Products of slices span the tensor product of their spans.
Since the position is tagged only at \(M\), the slice space of \(X_m\) is the sum
\[
         \sum_{k=1}^m
          \mathcal D^{\otimes(k-1)}\otimes\mathcal C
                    \otimes\mathcal D^{\otimes(m-k)} .
\]
Extend a basis of \(\mathcal C\) to one of \(\mathcal D\).
The sum contains exactly the span of basis words with at least one letter from the first \(2r\) basis vectors.
The \(10r\) remaining letters account for the omitted words, proving (2).
The same argument applies to \(E_v\), and to \(Y_v\) when the selected prime is two or three, since each difference has rank \(r\) by projection to block zero.
In particular these formulas include \(m=1\) and both lengths \(m,m-1\) when \(m\ge2\).

After fixing the data and the finitely many lengths, omit primes dividing denominators of the maps or nonzero minors witnessing the ranks.
All identities and ranks persist in the remaining residue characteristics, since larger minors vanish identically.
The primes used to establish (5) need not be certificate primes.

<a id="equalizer"></a>
## A common value of a formal decoder

There is a separate obstruction if two labels have to use the same matrix value.
For \(1\le b<c\le N\) and either \(p\), the same estimates give
\(\|D_{bp}^{-1}D_{cp}\|_p\le p^{t(2.4H_b-0.6H_c)}<1\).
Thus (3) at these two labels spans \(E_0\oplus E_p\), without the transport factors.
Using both primes, any matrix annihilating the four differences \(S_{a0}-S_{ap}\) for \(a=b,c\) and \(p=2,3\) must vanish.
This remains true after reduction outside a finite set of primes by the nonzero determinants just obtained.
For example, if the target and one other label coincide as input tuples in Ope26l, (2.2), the constant terms of their formal jets require the same matrix value to annihilate these differences and recover the identity at the target.
That is impossible even at order zero.
This argument alone imposes no such equality at distinct tuples.

<a id="rank"></a>
## Exact position matching with auxiliary wires

**Definition.**
Work over \(\mathbb Q\) or any of the residue fields just described.
Write \(I_{ab}(D)=\sum_{j=1}^D e_j^a\otimes e_j^b\) for an auxiliary wire of positive integer dimension \(D\) between two sites.
Allow both \(I_{AT}(m)\) to guess a position and \(I_{AT}(D)\) to perform a test.
At a matched position consider the ideal output
\[
             C_{\rm id}=W_i\otimes I_{MT}(r)\otimes I_{AT}(b),
             \qquad b\ge1,                                         \tag{8}
\]
using the fixed padding at \(M\).
Its \(M\)-rank is \(2r\) because the two rows of \(W_i\) have distinct copies of \(y\) at \(T\).
The ideal sum has \(m\) terms, with \(C_{\rm id}\) at position \(j\), \(U\) in the other \(m-1\) slots, and the same new tag \(j\) at \(A,M,T\).
In order \(A,L,M,T\), with \(s=4(i-1)r\), the dimensions before and after the proposed test are
\[
 \begin{split}
 X_m\otimes I_{AT}(m)\otimes I_{AT}(D)&:\quad
       (2^m mD,\,2^m,\,ms^m,\,(6r)^m mD),\\
 \text{ideal sum}&:\quad
       (2^m mb,\,2^m,\,ms^m,\,(6r)^{m-1}2rmb).
 \end{split}
\]
Here the tested packet at the endpoints occupies a fixed output leg and the other probe rows retain their order.
The tags are disjoint on both sides of the \(M\)-cut, so its rank is \(m(2r)(12r)^{m-1}\).
The same is true with the tag also at \(L\).
Local reorderings in each tagged block on the two sides of the cut preserve these ranks.

Both input wires and the output \(AT\) wire have rank one across this cut.
Consequently a restriction of the augmented \(X_m\) to the ideal sum requires
\[
             \frac m6\le 1-(5/6)^m
                     =\frac16\sum_{j=0}^{m-1}(5/6)^j .               \tag{9}
\]
Using only (6) and \(r_M(U^{\otimes m})=(12r)^m\) would give \(m\le6\).
The overlaps counted in (2) exclude every \(m\ge2\).
More generally, if independent additional input and output wires crossing this cut have products of dimensions \(d_{\rm in}\) and \(d_{\rm out}\), respectively, the necessary condition becomes
\[
            d_{\rm out}\,m/6\le d_{\rm in}\bigl(1-(5/6)^m\bigr).
\]
These are statements about a literal restriction.
An estimate of a functional on an ideal comparison tensor alone does not require that restriction.

<a id="errors"></a>
## Two errors in a test of one factor

Let \(\mathcal A\) append a fixed auxiliary tensor and apply fixed local linear maps away from the original \(M\)-space, leaving that space intact.
Use the same operation on \(U\) and on the padded \(C\).
In particular one may append \(I_{AT}(D)\), allow the endpoints to use their respective masks and apply a decoder at \(T\), as in the one-factor test of Ope26l, §12.1, p. 54.
Neither the maps nor \(D\) need be independent of the target or residue characteristic.
What matters is that the maps at this fixed target are the same in both tests and commute with the extraction at \(M\).
With the map \(D_M\) in (6), this gives
\[
        \mathcal A(C)=(D_M\otimes I)\mathcal A(U).                   \tag{10}
\]
In particular an exact annihilation of \(U\) also annihilates \(C\).
For any nonzero ideal output \(Z\) in the common format, the identity
\[
                 Z=\mathcal A(C)-(\mathcal A(C)-Z)
\]
and (10) imply \(r_M(Z)\le r_M(\mathcal A(U))+r_M(\mathcal A(C)-Z)\).
With (8) at least one error has \(M\)-rank at least \(r\).

For the geometric comparison suppose a functional \(H\) is nonincreasing under restrictions, is invariant under nonzero scalar multiplication and satisfies
\[
       H(B+B')\le\max(H(B),H(B'))+w\log2,\qquad H(0)=-\infty,
\]
where \(w\) is the half-perimeter of the hull of the four sites.
Applying these rules to the same identity gives
\[
    \max\{H(\mathcal A(U)),\,H(\mathcal A(C)-Z)\}
                       \ge H(Z)-w\log2 .                            \tag{11}
\]
If these rules have additive errors \(o(1)\) for a fixed number of operations, the right side is weakened by \(o(1)\).
Thus estimates placing both errors at most \(P_{\rm id}-\eta+o(1)\) and the ideal value at least \(P_{\rm id}-\epsilon-o(1)\) are incompatible when \(\eta-\epsilon>w\log2\) by a fixed positive margin.
This tests the form of the comparison in Ope26l, Lemma 12.1 and §12.2, pp. 54–57.
It does not assume that the hypotheses of that lemma hold for the matrices \(J_i\).

For clarity, the usual test on \(X_m\) appends the two \(AT\) wires of dimensions \(m,D\) once.
The first selects a common test position \(j\) at \(A,T\), independently of the insertion position \(k\) at \(M\).
At fixed \(j\) the matched error is, up to placement of the tags and reordering,
\[
              U^{\otimes(m-1)}\otimes(\mathcal A(C)-C_{\rm id}).
\]
For \(m\ge2\) the sum of the mismatches for this \(j\) is
\[
                     X_{m-1}\otimes\mathcal A(U).
\]
Indeed deleting position \(j\) leaves the \(m-1\) possible positions of \(C\) among \(m-2\) copies of \(U\).
Relabel the surviving tag at \(M\) by the increasing bijection onto the complement of \(j\).
For \(m=1\) there is no mismatch.
This explains the two factors in (11) and the use of both lengths in the source's (12.5).
Inequality (11) does not rule out a different estimate on the combined error using cancellation.

<a id="wires"></a>
## Accounting for the additional indices

Suppose in addition that \(H\) is additive on tensor products and assigns a shared index of dimension \(a\) at a set \(I\) the value \(W(I)\log a\), where \(W(I)\) is its hull half-perimeter.
For two sites \(W(\{A,T\})=|AT|\).
By (1) the tensor \(U\) and the product of a shared binary index on \(A,L,M\) with \(I_{MT}(6r)\) have the same slice space away from \(M\).
Thus each is obtained from the other by a map there, giving
\[
 \begin{split}
 H(U)&=W(\{A,L,M\})\log2+|MT|\log(6r),\\
 H(C_{\rm id})&=H(W_i)+|MT|\log r+|AT|\log b .
 \end{split}
\]
For the actual tested tensor, (7) gives the upper bound
\[
               mH(U)+|AT|(\log m+\log D).
\]
In particular the output \(AT\) wire in (8) recovers \(|AT|\log b\) of the auxiliary cost.
The common guess still costs \(|AT|\log m\).
If a tag shared on \(A,M,T\) can be copied to \(L\) with increase at most \((|AL|+|LM|-|AM|)\log m\), and the direct sum rule on all four sites holds, the resulting lower bound for the ideal sum is
\[
 (m-1)H(U)+H(C_{\rm id})
             +\bigl(w-|AL|-|LM|+|AM|\bigr)\log m .
\]
Here one uses the direct sum rule after copying and subtracts the copying upper bound.
The coefficient left after charging the guess is \(w-|AT|-|AL|-|LM|+|AM|\).
The copying premise is the bound in Ope26l, Lemma 10.2 and Corollary 10.3, pp. 48–49.
This comparison is conditional and concerns the ideal sum.
Even a positive coefficient does not identify that sum with the actual test output or supply the two small errors.

<a id="scope"></a>
## Origin and scope of the obstruction

This proof draft is a project deduction by Yin's research delegate on 2026-12-13 UTC for [S14](../strategies/Yin_S_G0014.md#placewise-adelic-gluing) and its [S15 decoding question](../strategies/Yin_S_G0015.md#target-and-mechanism).
The argument uses the explicit construction and estimates of [C928 v2](Yin_C_G0928_v2.md#statement).
The separately developed [matrix comparisons of v1](Yin_C_G0928_v1.md#statement) motivate counting the extra indices, but no conclusion of v1 is invoked.
In this example even the distinguished probe admits the same type of extraction as the differences.
This gives (7) directly, without using the placewise height inequality to bound \(H(X_m)\).

The test and its ideal output adapt OpenAI, [Ope26l, 11 December 2026 edition](../audits/literature/Ope26l/readme.md), §§11–12, printed pp. 49–57, in particular (11.6) and (12.3)–(12.5).
The dimensions \(D,b\) above stand for the full input and output packet dimensions \(d_V^n,b_{\rm source}^n\) in that test.
The [Ope26l-U001 inspection](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001) checks the proofs of Lemma 9.2 and Propositions 9.3–9.4 conditional on Theorem 9.1, with statement and mechanism reading in §§10–13.
The rules (9.2)–(9.3) there are on p. 42.
The existence assertion in [Ope26k, Theorem A.1](../audits/literature/Ope26k/Yin_U001.md#ope26k-u001) remains unaudited here.
All uses of a geometric functional above are implications from the indicated rules.
For the residue-field interpretation of (11) via Proposition 9.4, fix the characteristic-zero tensors, lengths and placements first.
Use unramified degree-one places over certificate primes tending to infinity with fixed bounds on width and polynomial growth in the prime of all formats used in the test.
Only a fixed number of operations is needed after fixing \(m\).
The slice identities and rank obstructions require no functional existence or approximation theorem.

The conclusion for approximate decoding uses the untouched original \(M\)-space in (10).
It imposes no general bound on polynomial Witt jets at moving labels in the absence of such a test.
For other transports the decisive issue in this proof is whether earlier transport vectors give two bases of the same space with enough control of their changes of basis for (5).
No such hypothesis is inferred for the source's Hermite transports or for arbitrary alternatives.
The [unrestricted Mahler gap](../tasks/Yin_T_G0002_v1.md#contract) remains unresolved.

## Assessment history

### Decision one-site-extraction

| Field | Value |
| --- | --- |
| date | 2026-12-13T06:27 |
| status | proved |
| reason | The two pairs of earlier labels give complementary graphs at both primes. I accept the resulting exact extraction, the insertion ranks and the obstruction for this specified transport. The bounds involving geometric functionals remain conditional on the specified rules. The two error terms require the common test with its stated action at M. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Four-label extraction](#statement) | All asserted ranks, exact matching comparison, reductions and conditional consequences at the stated choices of probes and transport. |
| argument | [Two graphs](#graphs) | Ordered monomial action, tensor slices, two bases and changes of coordinates. |
| argument | [Valuations](#separation) | Separation at two and three, complementarity and filling both output indices. |
| argument | [Restriction](#extraction) | Padded maps, rank across the distinguished site, all insertion lengths and reductions. |
| argument | [Constant decoder](#equalizer) | Coincident labels and the rank obstruction at weight zero. |
| argument | [Ideal matching](#rank) | Tags, extra wires, exact dimensions, crossing ranks and exclusion for every allowed length at least two. |
| argument | [Common test](#errors) | Two separate error terms, comparison under the given sum rules and retention of the original site. |
| argument | [Geometric costs](#wires) | Additional indices, copying, restricted comparison and limits of the formula. |
| dependency | [C928 v2](Yin_C_G0928_v2.md#parameters) | Full probe construction, chosen heights, residue conventions, symmetric powers, ranks and insertion tensors. |
| dependency | [C928 v2 valuations](Yin_C_G0928_v2.md#torsion) | Exact powering convention and local valuation bound. |
| support | [Origins and scope](#scope) | Actual versus ideal tests in Ope26l and functional conventions as checked in R1673. |
| review | [R1673](../audits/reviews/Yin_R_G1673_v1.md#finding) | Independent whole proof including input assumptions, all auxiliary wires, ranks and functional qualifications. |

## Current assessment

[Selected decision](#decision-one-site-extraction)
