---
author: Yin
---

# Independent review of the Gaussian pressures of the Hambleton–Teichner form

<a id="finding"></a>
## Whole-proof finding

**The fixed argument supports (1)–(4) in full, including the strict numerical margin and the conditional limit.**
I found no mathematical gap or unresolved premise at that scope.
This finding supports adoption of the statement and all six argument sections of [C345 v925](../../claims/Yin_C_G0345_v925.md#statement).
It makes no assessment or Task decision.

At 2026-12-13T09:52 UTC I reached this finding as an independent reviewing agent for Sheng Yin.
I inspected lines 1–240, the entire candidate with SHA256 `E0DDEE2E494563CB75DD517727B67292672581C666AE476BAE5800540678DDF1`.
I had no part in development and received the fixed input and review assignment without proposer discussion, defense or a prior verdict on it.
I checked the mathematics and the required premises before comparing the relevant findings in [R1583](Yin_R_G1583_v1.md#finding) and [R1585](Yin_R_G1585_v1.md#finding).
The SHA256 digests of the proof texts through lines 312 of v917 and 252 of v918, including the final newlines, match their respective reviewed inputs.
Those findings agree at the interfaces below and supply no step of my verification.

### Form and determinant

Write \(J\) for the \(2\times2\) all-ones matrix.
The first two columns of \(B\) have first coordinate \(t+1/2\) and last three coordinates \((1,1,1)/2\) and \((-1,-1,1)/2\).
Their Gram block is \(I_2+(t+t^2)J\), their pairings with \(e_1\pm e_2\) give \(I_2+tJ\), and the last Gram block is \(2I_2\).
These entries give \(L\) identically.
The row order \(3,4,1,2\) has four inversions and the diagonal blocks have determinants \(1/2,-2\), so \(\det B=-1\).

Independently, \(J^2=2J\) gives the Schur complement of \(2I_2\) in \(L\) as
\[
 I_2+(t+t^2)J-\tfrac12(I_2+tJ)^2=\tfrac12 I_2.
\]
Thus \(\det L=4/4=1\) and \(L\) is strictly positive for every real \(t\).
On the circle \(t=2\cos\theta+2j\) is real.
Integer \(j\) gives integral coefficients invariant under inversion, and the constant term of \(t^2\) is \(2+4j^2\), giving \(3+2j+4j^2\) in the first entry.

### Gaussian input and interval limits

For v917 (3), write a full lattice in orthonormal coordinates as \(P\mathbb Z^s\).
At frequency \(k\in\mathbb Z^s\) the Fourier transform of \(x\mapsto e^{-\pi t\|Px+d\|^2}\), \(t>0\), is
\[
 \frac{t^{-s/2}}{|\det P|}e^{-\pi\|w\|^2/t}e^{2\pi i\langle w,d\rangle},
 \qquad w=P^{-\mathsf T}k .
\]
For the unit Gaussian, integration by parts gives \(g'(u)=-2\pi u g(u)\) for its transform with \(g(0)=1\).
Scaling, taking products and substituting \(Px+d\) give the displayed coefficient.
Gaussian decay justifies differentiation, unfolding and absolute Fourier inversion.
The phases have modulus one and agree at zero shift.
Applying the positive square root of the metric to both lattice and shift gives the centered maximum for every real positive definite form.
This covers the boundary sum, the duality calculation and the sublattice comparison without an integrality condition on the metric.

Products are respected because \((S^k\otimes A)(S^\ell\otimes B)=S^{k+\ell}\otimes AB\).
The site Fourier basis gives the full set of blocks \(H(\xi)\), \(\xi^N=1\), even when lags coincide modulo \(N\).
The coefficient transpose condition ensures real symmetry on sites and Hermitian values on the circle.
Compactness gives \(c>0\).
For \(N>2b\), leading differences have modulus at most \(N-b-1\), excluding every wrap.
Every shorter section also inherits the bound \(cI\) by choosing a sufficiently large cycle.

With leading block \(A=T_{N-b}(H)\), cross block \(F\) and tail block \(D\), the real minimizer at tail \(u\) is \(-A^{-1}Fu\).
Its energy \(u^\top(D-F^\top A^{-1}F)u\) is at least \(c\|u\|^2\) by the full lower bound.
The zero tail gives the lower bound in (2), and summing the centered upper bound over \(4b\) coordinates gives exactly the factor \(\vartheta(c)^{4b}\).
For \(b=0\) the sums coincide.
This verifies the adaptation of v918 (4) from a signed scalar shift to an ordinary cyclic block shift.

For \(f_n=\log\Theta(T_n(H))\) we have \(0\le f_n\le4n\log\vartheta(c)\).
The two consecutive diagonal blocks are the separate sections, and averaging the two signs of the second vector gives the mixed factor \(\cosh(2\pi x^\top F y)\ge1\) with the corresponding cross block.
Hence \(f_{q\ell+r}\ge q f_\ell\) for \(0\le r<\ell\).
Taking the lower limit of \(f_n/(4n)\) for each fixed block length \(\ell\) gives at least \(f_\ell/(4\ell)\), so the limit equals the supremum of these ratios.
The log cost in (2) divided by \(4N\) vanishes and \((N-b)/N\to1\), always at fixed symbol.

The integer symmetric \(C_N(H_j)\) has determinant one by the product over Fourier blocks.
Its inverse is integral, so the change of variables by this matrix in the sum for \(C_N(H_j^2)=C_N(H_j)^\top C_N(H_j)\) gives \(\vartheta^{4N}\).
Equation (2) with bandwidth four therefore gives \(p_4(H_j^2)=\log\vartheta\).
No identity between a squared interval section and a section of the square is required.

### Image lattice and coset masses

Transposition of a cyclic substitution also inverts the shift.
Here \(t(z^{-1})=t(z)\), so the nonsymmetric factor gives exactly \(\mathcal B_N^\top\mathcal B_N=C_N(H_j)\) and \(\det\mathcal B_N=(-1)^N\).
The Gaussian sum is over its image lattice with multiplicity one.
The first two input coordinates contribute \(m_i s-x_{i,2}(e_2+e_3)\) locally and the shift terms contribute \((m_{i-1}+m_{i+1}+2jm_i)v\).
The other columns lie in \(D\).
Since \(2s,2v\in D\), only \(a_i\) and its neighbor sum modulo two survive, independently of \(j\).
The map from words into cosets of \(D^N\) is additive because the neighbor sum is linear modulo two.
It is injective because differing bits give integral and half-integral coordinates at the same site.
The union is a discrete subgroup of \((\tfrac12\mathbb Z)^{4N}\) in which \(D^N\) has index \(2^N\).
Its covolume is \(2^N/2^N=1\), proving equality in (3) by inclusion.
For \(N=1,2\) the coincident neighbors are counted twice and cancel modulo two.

Pairing with \(2e_i,e_i-e_k\) forces a common residue zero or \(1/2\) modulo one in \(D^*\).
Both suffice by even coordinate sum, giving two integral and two half-integral classes modulo \(D\).
The displayed \(2U\) has mutually orthogonal rows of norm two and is symmetric.
On \(D\) the signed sums are even and the coordinates of \(Ux\) sum to \(2x_1\).
Thus \(U^2=I\) gives equality \(UD=D\), and \(Uv=s\).
Reflection of the first coordinate takes \(s\) to \(s-v\equiv s+v\), proving equality of the three nonzero masses.
At parameter one the dual mass is \(\operatorname{vol}(D)A=2A\).
Hence \(3B_0=A\) and \(A+B_0=\vartheta^4\), giving \(A=3\vartheta^4/4\) and \(B_0=\vartheta^4/4\).

### Transfer and strict margin

The zero class requires middle bit zero and equal outer bits.
After removing \(\vartheta^4/4\) this gives weight three exactly on \(000,101\).
The two allowed successors of \(uv'\) are \(v'0,v'1\), giving the four displayed rows.
Overlap recovers every bit from a rooted closed walk, including words with smaller period.
Conversely each word with site zero distinguished specifies exactly one such walk.
Multiplication of the coset masses in each Cartesian product and summation over words thus give
\[
 \Theta(C_N(H_j))=(\vartheta^4/4)^N\operatorname{tr}(T^N)
\]
with no division by the length.
For instance \(N=1,2\) give traces \(4,16\), as also follows from vanishing neighbor sums.
Direct integer enumeration of the word weights agreed with the traces through \(N=12\) as a finite check.

The image of \(T\) lies in the subspace \(x_{01}=x_{11}\).
In coordinates \(x_{00},x_{01},x_{10}\) the restriction has rows \((3,1,0),(0,1,1),(1,3,0)\), and the quotient map induced by \(T\) is zero.
Thus the characteristic polynomial is
\[
 \lambda\big((\lambda-3)(\lambda^2-\lambda-3)-1\big)
 =\lambda(\lambda-2)(\lambda^2-2\lambda-4).
\]
For \(N\ge1\) the nonzero eigenvalues contribute \(2^N+(1+\sqrt5)^N+(1-\sqrt5)^N\).
Dividing by \((1+\sqrt5)^N\) gives a limit of one since \(\sqrt5-1<2<1+\sqrt5\).
With bandwidth two the log sum per coordinate consequently tends to
\[
 \tfrac14\big(\log(\vartheta^4/4)+\log(1+\sqrt5)\big)
 =\log\vartheta-\delta,\qquad
 \delta=\tfrac14\log\frac4{1+\sqrt5}.
\]
I get \(2.236068^2-5=0.000000100624\), so \(0.190983<(3-\sqrt5)/4<1\).
Positivity of the logarithm series terms and exact rational summation give
\[
 \delta>\tfrac14\sum_{\ell=1}^6\frac{(190983/10^6)^\ell}{\ell}
 =\frac{423867516004108559609263906351538523}{8\cdot10^{36}}
 >0.05298 .
\]

### Multipliers and scalar scope

For every fixed symmetric integral \(Q>0\), \(K\) and its square again satisfy the hypotheses of (2).
Their bandwidths can be taken as \(2h+2,4h+4\) for scalar bandwidth \(h\).
The positive definite symmetric integer matrix \(U_N\) commutes with \(C_N(H_j)\) since its own Fourier blocks are \(Q(\xi)I_4\).
For \(a=1,2\),
\[
 C_N(K^a)=(U_N^a)^\top C_N(H_j^a)U_N^a,\qquad
 [\mathbb Z^{4N}:U_N^a\mathbb Z^{4N}]=I_N^a,\quad
 I_N=\prod_{\xi^N=1}Q(\xi)^4.
\]
The centered sublattice sum is bounded above by inclusion and below by the full sum divided by \(I_N^a\), since each coset has at most the centered mass in the \(C_N(H_j^a)\) metric.
Continuity gives \(\log I_N/(4N)\to\int\log Q\,d\nu=m\ge0\), with nonnegativity also following from \(I_N\ge1\).
Thus \(d_a=p_4(H_j^a)-p_4(K^a)\) lies in \([0,am]\).
The difference is \(\delta-d_2+d_1\), proving both endpoints of (4), including constant \(Q\) and equality at \(Q=1\).

The total measures are zero for \(\det H_j=1\) and \(8m\) for \(\det K=Q^8\).
The bounds squeeze the difference to \(\delta\) if \(m\to0^+\) through such inputs, after taking the pressure for each symbol separately.
No uniform spectral minimum or simultaneous limit is needed.
For scalar coefficients \(g_k\), the entry between sites \(4i+r,4j+r\) is \(g_{4(i-j)}\), independent of \(r\).
Here the diagonal difference \(t^2+t-1\) has coefficient one at lag two and remains nonzero after multiplication by \(Q^2\).
This only excludes direct grouping in that residue basis.

The comparison with v918 is accurate.
Its leading section of \(C\otimes I_r\) has diagonal two and entries \(1,-1\) at lags \(r,3r\) for \(r\ge2\).
For a nonconstant nonnegative integral symmetric extension of mean two with highest lag \(h\) and \(\sigma=\operatorname{sgn} g_h\), averaging over \(z^h=-\sigma\) gives \(2-2|g_h|\).
It must vanish and \(|g_h|=1\).
All \(h\) roots are at least double by angular nonnegativity, exhausting degree \(2h\) after multiplication by \(z^h\).
Only \(2+\sigma(z^h+z^{-h})\) is possible, which has just one positive lag.
A constant has none.

The proposed upper bound \(p(Q^2)-p(Q)\le3/2000\) in v917 concerns a subsequence of scalar symbols with a finite first nonintegral coefficient of the specified formal square root, \(R\to0\) and \(m(Q)\to0^+\).
No scalar defect estimate or dyadic norm theorem enters this proof.
The matrix result leaves that comparison unresolved and constructs no shrinking scalar sequence.
Both alternatives in the [cited unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract) and the [G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) remain undecided by this argument.

### Source completeness and limits

I verified the cited sources at their actual uses.

- I compared all sixteen entries with [HT97, Manuscripta Mathematica 93 (1997), §1, p. 435](https://people.mpim-bonn.mpg.de/teichner/ewExternalFiles/Form-Journal.pdf#page=1) and the [authors' other copy, §1, p. 1](https://math.berkeley.edu/~teichner/Papers/form.pdf#page=1).
  Both display \(t=x+x^{-1}\), hence exactly \(j=0\) after renaming \(x\).
  [Published §2, p. 437](https://people.mpim-bonn.mpg.de/teichner/ewExternalFiles/Form-Journal.pdf#page=3) states \(\det L=1\).
  The citation identifies the example and makes no priority claim.
  The shift, Gram factor, lattice description and pressures are checked locally.
  I neither invoked nor audited the non-extension theorem.
- In the [retained Tao09 lecture of 6 April 2009](../../literature/pdf/Tao09/fourier-transform-20090406.html), §3, Exercises 41 and 54 give the Gaussian transform and Poisson summation on the integer lattice for Schwartz functions.
  The Gaussian has width \(t^{-1/2}\), and the invertible affine substitution preserves the Schwartz class.
  This checks the attribution for v917 (3), including the full periodization formula.
- I verified [Den09, arXiv:0905.0604v1, §1, p. 1](../../literature/pdf/Den09.pdf#page=1) against the stated Haar probability convention.
  The normalized-height issue recorded in [Den09-U001](../literature/Den09/Yin_U001.md#height-normalization-finding) does not enter the total logarithmic integral.
  No finite-section determinant theorem or source proof about singular symbols is needed.

I found no outstanding source issue for these uses and no circular dependence.
This is a mathematical review of the fixed proof, with no claim of proof-assistant verification, coverage of later changes or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v925.md#statement) | All definitions and hypotheses, every integer shift, coefficient, determinant, (1), HT97 attribution, comparisons and scope of the extension. |
| [Finding](#finding) | [Gram factor](../../claims/Yin_C_G0345_v925.md#factor) | All pairings, polynomial identity, determinant sign and positivity for every real parameter. |
| [Finding](#finding) | [Cyclic sections](../../claims/Yin_C_G0345_v925.md#cyclic) | General block symbols, (2), short sections, superadditivity, both limits and pointwise square. |
| [Finding](#finding) | [Binary code](../../claims/Yin_C_G0345_v925.md#code) | Transposition, image, covolume, exact coset equality (3) and all cycle lengths. |
| [Finding](#finding) | [Coset weights](../../claims/Yin_C_G0345_v925.md#weights) | Dual, isometries, Poisson normalization and both masses. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0345_v925.md#transfer) | Rooted words, transition weights, spectrum, trace, per-coordinate limit and exact strict bound. |
| [Finding](#finding) | [Positive measure](../../claims/Yin_C_G0345_v925.md#positive-measure) | Both powers, sublattice indices, (4), total measure, conditional sequence and residue-basis limitation. |
| [Finding](#finding) | [v917 conventions](../../claims/Yin_C_G0345_v917.md#statement) | Gaussian sums, theta parameter, pressure and hypotheses of the scalar comparison only. |
| [Finding](#finding) | [v917 Gaussian formula](../../claims/Yin_C_G0345_v917.md#gaussian) | Proof of (3), duality and centered maximum under arbitrary translations and positive definite metrics. |
| [Finding](#finding) | [v917 comparison](../../claims/Yin_C_G0345_v917.md#constants) | Proposed scalar threshold and sequence quantifiers as context only. |
| [Finding](#finding) | [v918 circulant](../../claims/Yin_C_G0345_v918.md#matrix) | First row supplying the diagonal and two lags. |
| [Finding](#finding) | [v918 sections](../../claims/Yin_C_G0345_v918.md#sections) | Leading section and persistence of both lags. |
| [Finding](#finding) | [v918 mean two](../../claims/Yin_C_G0345_v918.md#mean-two) | Classification and scalar nonextension invoked in the introduction. |
| [Finding](#finding) | [v918 grid](../../claims/Yin_C_G0345_v918.md#grid) | Fixed positive scalar boundary calculation (4) and changes needed for ordinary cyclic block shifts. |
| [Finding](#finding) | [Den09-U001](../literature/Den09/Yin_U001.md#mahler-measure) | Definition and normalization for continuous positive determinants and scalar factors. |
| [Finding](#finding) | [Tao09](../literature/Tao09/readme.md#singular-convolution-model-attribution-20261010) | Gaussian attribution in Exercise 41, with Exercise 54 checked separately in the original. |
| [Finding](#finding) | [R1583](Yin_R_G1583_v1.md#finding) | Proof identity and comparison of the Gaussian and scalar interfaces only. |
| [Finding](#finding) | [R1585](Yin_R_G1585_v1.md#finding) | Proof identity and comparison of the section, mean-two and grid interfaces only. |
