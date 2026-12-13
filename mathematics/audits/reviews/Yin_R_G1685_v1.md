---
author: Yin
---
# Independent review of the two bases and the simultaneous obstruction in C928 v15

<a id="finding"></a>
## Whole-proof finding

**The proof supports adoption of [C928 v15](../../claims/Yin_C_G0928_v15.md#statement) at its stated scope.**
I found no mathematical gap in (1)–(12), either example or the transfer of the two error bounds and the signed height estimate.
The slice criterion and the two examples require no packet hypothesis or small-measure bound.
Only the packet application assumes the inputs of v14, and the quoted numerical signed saving uses \(\mu=m(F)\le 1/6\).
This finding makes no Claim or Task decision.

At 2026-12-13T08:03 UTC I reached this finding for Sheng Yin as an independent Codex reviewer outside proof development.
I reviewed all 388 lines of the working candidate, SHA-256 `F5CACD341DB57AA602E8D47F3AF82E20F6E10BE3E199302DF3DA4C0FE575B4DB`, with no proposer discussion or defense.
I formed my findings from the fixed text, the mathematical dependency passages and the original packet and placement formulas before consulting earlier review conclusions.
I then compared the relevant findings, bindings and source evidence.
This is a mathematical proof review without proof-assistant verification.

### Arithmetic and the exact slice criterion

I used a monic reciprocal \(F\in\mathbb Z[z]\) of degree \(d\ge1\) without roots of unity and the full root list with multiplicity.
I took \(s_0=6,s_2=7,s_3=8\), the schedule in v2 (3), integer \(t\ge1\) and targets \(2\le i\le N\).
Each powered coefficient is an integral symmetric polynomial in the roots, so on this input the first maximum-denominator coefficient is the leading one.
Thus \(B_{ba}=1\) in v2 (4), and \(\det V_{ba}=R_{ba}\ne0\) since no root is torsion.

For \(\ell=2,3\) the coefficient map for powering by \(\ell\) has components \(c_j^\ell+\ell P_j(c)\) with integral \(P_j\), by reduction in the formal roots with signs.
It fixes residues and gains one digit on differences divisible by \(\ell^u\) for \(u\ge1\).
The linear binomial term gains the factor \(\ell\), higher terms contain \(\ell^{2u}\), and the correction already has the factor \(\ell\).
This includes \(\ell=2,u=1\).
Taking the negative next-to-leading coefficient in C911 (3) at exponent \(\ell^{H_b-1}\) gives \(\ell^{H_b}\mid T_{\ell^{H_b}}-T_{\ell^{H_b-1}}\).
The positive representative lies between \(\ell^{H_b}\) and \(\ell^{2H_b}\), with the upper endpoint used for the zero class.
This proves the valuation interval in (1) and the ordinary size bounds needed in the second example.

Monicity and constant term one make every root a local unit.
Its reduction has degree \(f\le d\), so its order divides \(\ell^f-1\), hence \(L_d\).
The quotient of \(1-\alpha^{s_aH_b}\) by \(1-\alpha^{s_aL_d}\) reduces to \(H_b/L_d\), a unit at both primes.
Multiplying with multiplicity proves (1) even for repeated reductions.
Only this equality from v2 (12) and v13 (6) is used.
The bound \(0.4H_b\) in v2 and the small-measure restriction in v3 are unnecessary here.

At \(M\) the transport row and probe column vary independently.
The input copy is injective because \(x\) remains at \(L\), and each row has a single output tuple at \(T\).
For a column combination \(v\), the zeroth block is \(z=\rho_t(V_{b0})v\).
The other block is \(-\rho_t(u_{b\ell}V_{b\ell})\rho_t(V_{b0})^{-1}z\).
This verifies the sign, order and full domain in (2), including linear combinations of rows within one label.
The distinct stack tags at \(M\) make the two sets of variables independent.
Vanishing in \(E_2\) and \(E_3\) imposes exactly the two separate constraints (3), leaving \(Z_2+Z_3\) in the zeroth block.
The target spans \(L_i\otimes E_0\) there, proving both directions of (4).

Different tuples give disjoint coordinates at \(T\).
A map at \(M\) takes arbitrary linear combinations of old slices, one row per desired slice, including the zero padding.
Using that map in each position among identities and stacking the outputs with the position tag at \(M\) gives one map to \(X_m\), as in v3 (6).
For fixed rational data one can compare the ranks before and after adjoining target columns at each tuple.
Nonzero witness minors survive outside finitely many primes, while all identically zero minors stay zero.
This also covers failure of inclusion, and the tagged construction uses no division by the insertion length.

### Both changes of basis and the local tests

For a fixed arithmetic prime write \(D_B=\operatorname{diag}_s D_{b_s\ell}\) and \(D_C=\operatorname{diag}_s D_{c_s\ell}\).
The column maps \(B,C\) are isomorphisms onto \(L\), so the inverse coordinates are taken on \(L\) even for a rectangular ambient matrix.
Writing \(\widehat B=B\otimes I_r\) and likewise for \(C,Q\), I get
\[
 K_B=\widehat B D_B\widehat B^{-1},\qquad
 K_C=\widehat C D_C\widehat C^{-1},\qquad
 \widehat B^{-1}(K_B-K_C)\widehat B=D_B-\widehat Q D_C\widehat Q^{-1}.
\]
Repeated labels within a basis keep independent first coordinates.
Summing the two negative graphs at \(y,x-y\) yields \((x,0)\) exactly for \((K_B-K_C)y=-K_Cx\).
Since \(K_C\) is onto, solvability for all \(x\) is equivalent to invertibility of the difference.
Its kernel parametrizes the intersection of the graphs, each of dimension \(d_0r\), proving the full-span equivalence as well.

For \(R=R_{b\ell}/R_{b0}\), direct multiplication gives columns \((1,A_{b\ell}-RA_{b0})^{\mathsf T},(0,R)^{\mathsf T}\) before the scalar \(u_{b\ell}\).
In the ordinary symmetric algebra the image of monomial \(j\) has only exponents \(\ge j\), with coefficient \(u_{b\ell}^t R^j\) at \(j\).
In particular row zero has only its initial entry.
Regrouping both sides by the same exponent permutation introduces no sign and gives diagonal blocks \(B_j-QC_jQ^{-1}=B_j(I-M_j)\).
This proves the determinant factorization and (5), including \(j=0,t\) and \(d_0=1\).

Put \(c=c_{\ell\ell}-c_{\ell0}\).
The two diagonal norms contribute log base \(\ell\) exponents \(t\max_s e_{b_s\ell}+jc\) and \(-t\min_s e_{c_s\ell}-jc\) for \(B_j^{-1}\) and \(C_j\), respectively.
The opposite \(jc\) terms cancel for either sign of \(c\).
Spacing gives \(\Delta_\ell>0\), and the ultrametric entry maximum incurs no dimension factor in either product.
Thus (6) makes \(\|M_j\|_\ell<1\), so \(\det(I-M_j)\) is a unit.
Summing \(t\sum_s e_{b_s\ell}+d_0jc\) over all \(j\) gives exactly (7).
Only one such prime and one choice of bases per tuple are needed for (4).
The arithmetic prime witnessing nonvanishing need not be a good reduction prime.

### Minors and the strict endpoint

In (8), selection of columns \(S\) from \(-M_j\) fixes all other indices and leaves the sign \((-1)^{|S|}\).
Expanding through intermediate indices \(T\) gives the product of the \(S,T\) and \(T,S\) minors in that order.
The diagonal weights divide by the first basis product and multiply by the second.
For diagonal rescalings \(B\mapsto BP,\ C\mapsto CD\) one has \(Q\mapsto P^{-1}QD\) and \(Q^{-1}\mapsto D^{-1}Q^{-1}P\).
The factors in the two minors cancel, also preserving zero products.
This invariance concerns \(\theta_\ell\), whereas \(\chi_\ell\) can depend on the scaling.

The \(jc\) contributions cancel for equal set sizes, so (9) is exactly positive valuation of each nonconstant term, allowing \(+\infty\).
It yields the same unit conclusion as (6).
For size \(k'\), the two minor valuations sum to at least \(-k'\chi_\ell(Q)\), and the trace contribution is at least \(k't\Delta_\ell\).
This verifies the implication from (6).

After primitive integral scaling, choose a minimizing row set separately for each basis.
Factoring the square submatrix of \(B\) from the column replacement determinant leaves identity columns outside \(S\) and \(Q[:,T]\) in the other positions.
Thus \(v_\ell\det Q[S,T]\ge-a_\ell(B)\).
Interchanging \(B,C\) and \(S,T\) gives the inverse bound with \(-a_\ell(C)\).
Each minimizing determinant is nonzero and has ordinary modulus at least \(\ell^{a_\ell}\) for its own minimum.
Orthogonalizing the restricted columns preserves the determinant modulus and bounds it by the product of the original lengths.
This proves (10).
If (5) fails, some pair violates (9), so \(a_\ell(B)+a_\ell(C)\ge k't\Delta_\ell\ge t\Delta_\ell\).
The combined logarithmic cost is therefore at least \(t\Delta_\ell\log\ell\).
Bounding it above by \(2d_0H\) uses the actual primitive vectors, including any combinations formed before clearing denominators.

For the four labels, the valuations of \(a,b,c,d\) in the example are strictly increasing.
Every difference has the smaller valuation, so \(x\) is a unit and
\[
 x-1=\frac{(a-b)(d-c)}{(a-c)(b-d)},\qquad
 v_\ell(x-1)=v_\ell(c)-v_\ell(b)=t\Delta_\ell .
\]
Thus \(\|Q\|_\ell=1\) and the adjugate gives \(\|Q^{-1}\|_\ell=\ell^{t\Delta_\ell}\).
The rows of \(B_0Q-QC_0\) are \((a-c,a-d)\) and \((b-c,(b-d)x)\), so its determinant vanishes with precisely the stated sign.
This disproves sufficiency at equality for the selected graphs without controlling the height of \(x\).
It also illustrates why a failed selection need not obstruct (4).
For example, complete each indicated row to an invertible two-row transport and put both rows under one output symbol, with a constant input mask.
Then \(L_1=L_2=\mathbb Q^2\), so using the coordinate basis twice, first wholly at label one and then wholly at label two, gives \(Q=I\) and (6) for target five.

### Simultaneous failure at the seventh label

Writing \(u_{b2}=2^{H_b}h_b\) gives \(1\le h_b\le2^{H_b}\), hence \(0\le v_3(u_{b2})\le H_b\log_3 2\).
The stated intervals for \(v_3(u_{b3}/u_{b2})\) are disjoint since \(1-\log_3 2>1/3\) and \(H_{b+1}\ge100H_b\).
Multiplication by \(t\) preserves the separation for \(V_b/U_b\).
For \(b<c<d\), expansion at the top entry of column \(d\) gives the contribution \(U_b^{-1}V_c^{-1}-V_b^{-1}U_c^{-1}\), a nonzero integer divided by \(U_bV_bU_cV_c\).
Its modulus is at least \(6^{-2t(H_b+H_c)}\ge6^{-4tH_c}>2^{-11tH_c}\).
The other four terms together have modulus at most \(4\cdot2^{-tH_d}<2^{-11tH_c}\).
Thus every triple is independent, in particular both consecutive triples.

By multilinearity the three replacement determinants for label \(b\) are the coordinates of \((\det A)A^{-1}\eta_b\).
Each determinant has six terms of modulus at most one.
The common clearing product is at most \(6^{8tH_6}\) and contains every required denominator.
The three resulting integer vectors are nonzero and independent, since their images under \(A\) are nonzero multiples of \(\eta_4,\eta_5,\eta_6\).
The displayed \(m\) satisfies \(2^{m-1}>6\cdot6^{8tH_6}\) and \(m\le27tH_6\).
Ordinary binary digits multiplied by the entry sign suffice, including for zero.

The coordinate bases of the first three spaces together give the standard basis of \(\mathbb Q^{3m}\).
For the second triple, the \(3(m-1)\) consecutive differences are killed by \(\Psi\) because \(2\cdot2^h=2^{h+1}\).
Reading from the first coordinate in each block proves independence, and rank three of \(\Psi\) gives its entire kernel.
The digit vectors map to the three independent images just checked.
This proves both direct sums in (11) and the dimension \(m\) of each space, with \(L_7=L_1\).
Coordinate rows span every remaining quotient, giving completions invertible over \(\mathbb Q\) with entries of modulus at most two.
The three equal output fibres and constant input mask work in one channel for this algebraic example.
The differences are primitive of length \(\sqrt5\), and each digit vector has a unit entry and length at most \(\sqrt{3m}\).
Together with the orthonormal first basis these give the upper bound \(\tfrac32(m-1)\log5+\tfrac32\log(3m)\) on the log cost.

For \(b\le6\), \(\Psi(L_b)=\mathbb Q\eta_b\), so \(x=u_{b\ell}^{t}y_\ell\) on \(L_b\) for both primes.
Testing only exponent zero with coefficients \(x,y_2,y_3\) therefore pairs with (2) as \((x(w)-u_{b\ell}^t y_\ell(w))z_0\).
The same functional kills the entire stack for this tuple and gives one on \(e_{1,0}\) tensored with the first zeroth-block vector at the target.
This establishes failure of (4) jointly, hence also failure of (5) for each prime on the two indicated bases.
The lower bound from (10) consequently applies separately at both primes despite bounded transport entries.
The rational witness and its nonzero evaluation persist at all sufficiently large primes.

### What the packet application assumes

I checked the interfaces of [v14](../../claims/Yin_C_G0928_v14.md#inputs) against OpenAI, [Ope26l, 11 December 2026](../literature/Ope26l/readme.md), [§§6.1–6.2](../../literature/pdf/Ope26l.pdf#page=28), [§§7.1–7.2](../../literature/pdf/Ope26l.pdf#page=32) and [§8](../../literature/pdf/Ope26l.pdf#page=37).
Here \(s\ge2,\ P=p^{s-1},\ L_0=4s^2,\ W_0=\binom{s+2}{3},\ 0<a<1/2\).
The \(w\) slots at step \(w\) have weights \(wp^j,p^j\), so the small-weight tests through \(aqP\) fit the ambient cutoff \(L_0qP\).
The integer central translation uses the Witt image, and its output symbol remains the untranslated \(\delta\).

* From Lemma 6.2 the construction uses the common projection and sections onto the actual packets, the common invertible left action on packet spaces and \(\dim V/b_{\rm pkt}\le C_{\rm dim}\).
  The source growth condition on \(\dim V\) is at fixed \(q,s\).
* Lemma 7.1 is assumed for the fixed paths, with uniform lists, rational invertibility, polynomial length in \(q\), both row heights \(\le C(L)qL'\) and leakage \(\le e^{-L/(64s)}\) for all sufficiently large \(p\) after fixing the maps.
* The full v14 hypotheses also include the enlarged-packet ratio and Lemma 7.2 on the elementary line.
  Neither is needed separately once the box expansion is granted.
  The v14 Hermite modification, simultaneous independence, sign moment conditions and decoding identity (8.6) supply no premise here.

For v14 (2), applying the common projection to a transported input in the output packet sum forces its coordinates to be \((R\otimes I_{b_{\rm pkt}})x\).
Thus the discrepancy kernel measures the intersection, giving invariance of leakage under inversion and simultaneous left translation.
This argument needs no equivariance of the projection.
Matched positions contribute their entire packet dimension.
Inserting the intermediate section gives (3) with a plus sign between the two discrepancies, so leakages are subadditive and identical repetitions preserve the bound.

With \(J=1000,\ 0<\beta\le1,\ \gamma>0,\ \kappa=10J/\beta,\ \lambda=1/(128sW_0)\), the two initial scales satisfy
\[
 L_-/(64s)=\lambda B,\qquad L_+/(64s)=v\lambda B\ge(\kappa+1)B .
\]
The box count gives \(\log m_-\le B,\ \log m_+\le vB\) for \(B\ge2s^2\log3\).
A single step-one coordinate gives \(m_+\ge 2\lfloor e^{L_+}\rfloor+1\ge e^{L_+}\), enough for both parts of (12) with \(B\) large before \(k,n\) or the list.
The order in v14 allows \(C_{\rm tot}/(\gamma k)\le\zeta/8\), then the tuple bound and \(n\ge\log3\), then \(N=\lceil e^{JnB}\rceil\ge7,\ m_*=\lceil e^{100nB}\rceil\).
With \(\zeta=1/2\), the ratio \(1+128m_*\) suffices for v2 (3).
All initial thresholds can be imposed on \(H_1\) and its successors using arbitrarily large multipliers coprime to six.

Write \(\mathcal H_b=5H_b/4\).
The sign sum is bounded by \(F_0 e^{2\mathcal H_b/k}\le e^{3\mathcal H_b/k}\).
For the small-measure encoding, the single-probe bound below at \(t=1\) gives entries below \(e^{3.6H_b}\), so \(4k+1\) signed digits per entry in base \(\lceil e^{H_b/k}\rceil\) suffice.
The base and digits meet the tuple bound, and the digits of the twelve entries plus the base use at most \(1+12(4k+1)\) coordinates in this encoding.
Only the tuple size and magnitude bounds enter the initial maps.
The first allowed scale satisfies \(10\mathcal H_b/k\le L_b^{\rm box}\le10r_0\mathcal H_b/k\) since \(L_+\le\mathcal H_b/k\), where \(L_b^{\rm box}\) denotes the scale of v14, distinct from a row space.
Central translation moves only one coordinate, so the unmatched fraction is at most \(e^{-(10s-3)\mathcal H_b/k}\le e^{-(\kappa+1)B}/2\).
Together with forward and reversed expansions this yields
\[
 \ell(Q_{bj})\le(5/2)e^{-(\kappa+1)B}\le e^{-\kappa B}/2
 \quad(B\ge\log5),\qquad \ell(P_0)\le e^{-\lambda B}.
\]
The row height is at most \(q(C(L_-)L_++2C(L_+)L_b^{\rm box})\le C_{\rm tot}q\mathcal H_b/k\) since \(\mathcal H_b/k\ge1\).
Repeating the finitely many fixed paths to a common length and ordering by identical symbols preserves polynomial growth for this list and gives the same \(P_0\) in every channel.

### The changed rows and the two errors

Now \(m\) denotes the binary dimension in (11).
Each original output multiplicity \(D/m_+\) is a positive integer, so \(g=mD/m_+\ge m\) and \(D''\ge3g\ge g+2m\).
The prescribed \(g\) rows are independent, including when \(g=m\).
The map from the span of the \(D''-g\) old outside rows to the quotient by the prescribed span has kernel of dimension **at most** \(g\), since that kernel is the intersection with the prescribed span.
The ambient quotient map has kernel of dimension exactly \(g\).
Keeping a basis of the image and completing by coordinate rows therefore changes at most \(g\) further positions outside the prescribed mask.
This verifies the \(2g\) bound with unchanged ordered fibres, including for labels beyond seven.

The common first-channel summand is used once per triple, and tensoring both resulting bases with a fixed basis of the other channels gives bases of the same space containing the target row space.
The triples of enlarged spaces need only span it.
Extend the previous witness by zero off the first \(3m\) coordinates, tensor with a functional nonzero on the common remaining factor, and use only the chosen output tuple.
The injective input copy permits this extension on actual slices.
At target seven its nonzero evaluation survives while every earlier slice is killed.
At any positive insertion length a fixed tag selects the offending factor and allows nonzero earlier slices at all other positions.
Contraction there kills every input product and leaves a nonzero output, including the scalar evaluation at length one.
This excludes a map at \(M\) alone for every such length.

Write \(b_*=b_{\rm pkt}\) and use repeated maps throughout.
The old common part \((Q_{bj}\otimes I_V)\Delta(P_0)\) still vanishes on \(\ker\Delta(P_0)\) of codimension at most \(e^{-\lambda B}D''b_*\).
The old individual part \(\Delta(Q_{bj})(P_0\otimes I_{b_*})\) has rank at most \(e^{-\kappa B}D''b_*/2\).
A matrix change \(Z\) of rank at most \(2g\) adds
\[
 (Z\otimes I_V)F^- -F^+_{bj}(Z\otimes I_{b_*})
\]
to the individual part.
Its rank divided by \(D''b_*\) is at most \(2(1+C_{\rm dim})/m_+\le e^{-\kappa B}/2\).
This gives both bounds in (8.5) without summing individual ranks over labels.
The unsplit block is still the new entry times the input section minus the same entry times the output section, as in [source (12.2)](../../literature/pdf/Ope26l.pdf#page=54).
It projects to zero.
All rational data and scalings precede reduction.
The rational rank tests exclude finitely many bad primes for each fixed choice, and the packet assertions additionally require the stated range of \(p\) for the sections and paths.

### Local heights and the signed sum

Only the positive part of the maximum entry log norm is charged.
The new rows add nothing at finite places and at most \(\log2\) per matrix at infinity before normalization.
Summing and dividing by \(t\mathcal H_b\) gives at most
\[
 \frac{C_{\rm tot}}{\gamma k}+\frac{\log2}{\gamma q\mathcal H_1}
 \le\zeta/4
\]
for sufficiently large \(q\), since \(t\ge\gamma nq\).
The upper bound \(t\le2\gamma nq\) makes \(m=O(q)\) for the fixed list, hence \(n\log D''=O(\log q)\le0.01tH_1\) eventually.
These thresholds need not be uniform in the degree or list.

Clearing denominators and dividing by content preserves the sum of untruncated log maxima by prime factorization.
For primitive integral matrices that sum equals the infinite log maximum and is bounded by the previous height.
Nonzero scalar multiplication preserves the row spaces and scales both discrepancy parts, preserving their ranks and kernels at good primes.
Each finite maximum is now one, even at primes of singular reduction.
In [source (11.3)](../../literature/pdf/Ope26l.pdf#page=50) each entry product occurs once.
Thus \(F_\ell(W_b)=1\) and the Euclidean conversion costs at most \(n\log D''\) from \((D'')^2\) entries per matrix.
This gives v14 (14) with coefficient \((\zeta/4)(5/4)+0.01=5/32+0.01\).

Use \(u\) now for insertion length, \(1\le u\le m_*\), and \(h=tH_i\).
At finite places each probe has norm \(|u_{ba}|_\ell^t\) by integrality before the scalar and the pure upper-left power.
The earlier stack has norm one by the distinguished unit and disjoint supports.
The tags of [source (11.6)](../../literature/pdf/Ope26l.pdf#page=52) give a maximum at finite places and a factor \(\sqrt u\) at infinity.
With \(E_v\) using alternative \(\ell\) above \(\ell=2,3\) and zero-index alternative elsewhere, the signed sum is exactly
\[
 D_\infty-t(e_{i2}\log2+e_{i3}\log3),\qquad
 D_\infty=(u-1)\log F_\infty(U)+\log F_\infty(C_0)+\tfrac12\log u .
\]
Each rational place has total weight one over \(\mathbb Q(\mathrm i)\), including ramified two.
The positive sums for \(E_v,Y_v\) are \(D_\infty,0\) by finite integrality, nonzero integral factors at infinity and \(Y_\infty=0\).

For \(\mu\le1/6\) the powered coefficient one-norm and \(|R_{ba}|\) are at most \(2^d e^{s_aH_b\mu}\) by multiplication of linear factors.
The original matrix costs at most twice this before the scalar.
Using products of \(t\) column forms and \(t+1\le2^t\), the logarithmic overhead is at most \(t(d+3)\log2\le0.01tH_b\).
The distinguished bound is \((6\mu+0.01)tH_b\).
Both \(7/6+2\log2+0.01\) and \(8/6+2\log3+0.01\) are below \(3.6\).
Hence
\[
 \log F_\infty(U)\le(3.6+5/32+0.01)tH_{i-1}+\tfrac12\log(4N)<4tH_{i-1}
\]
by the initial threshold, counting the distinguished block twice.
The earlier factors cost at most \(0.04h\) by spacing, and the tag costs at most \(0.01h\).
Adding the target cost gives \(D_\infty\le(6\mu+0.22625)h\).
Thus the stated \(0.23\) allowance works even at the upper endpoint, where \(\log6-1-0.23>0.56\).
This checks the use of v14 (15) for every target in its range independently of the obstruction specific to seven.

### Source completeness and prior evidence

I found the source identifications adequate with the following checks and attributions.
For the integral coefficient step I checked and accept [Milne, Fields and Galois Theory, Kea Books, 2022, Theorem 5.36 and Remark 5.37(b), pp. 100–101](../../literature/pdf/Mil22.pdf#page=110) over \(\mathbb Z\) and the prime field.
The highest monomials of distinct products of elementary symmetric polynomials have distinct exponent lists of successive tail sums, so the reduction to coefficient coordinates is unique.
The trace congruence agrees with [Mazur and Petrenko, MP10, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) for the integral companion matrix at exponent parameter \(H_b\).
Their [Theorem 2.5 and Proposition 2.6, p. 187](../../literature/pdf/MP10.pdf#page=5) give the digit gain and initial congruence.
These match the calculation above with \(I=\ell^u\mathbb Z_\ell\) and \(\ell I+I^2=\ell^{u+1}\mathbb Z_\ell\).

For (8) I used the source identification in [R1620](Yin_R_G1620_v1.md#source-completeness-and-evidence-used) for Knill, Kni14, arXiv:1306.0062v3, Corollary 8, p. 16.
In the Cauchy–Binet expansion of \(\det(I+zF^{\mathsf T}G)\), take \(F^{\mathsf T}=B_j^{-1}Q,\ G=C_jQ^{-1},\ z=-1\), including the empty minor.
For (10) the positive definite column Gram matrices of the minimizing square submatrices meet Hadamard's inequality in Nayak, Nay18, arXiv:1704.05421v2, §1, Theorem 1.1, pp. 1–2, as checked in [R1622](Yin_R_G1622_v1.md#dependency-checks-and-source-attribution).
These are attributions for the local determinant arguments.
I checked the substitutions without relying on an external proof of either estimate.

The retained Ope26l has SHA-256 `6397398788D164CF8F11348445AFE31452E764741F75AA04069867F339F36DBF`.
I checked the passages cited above, Figure 2 and the assembly on pp. 39–40, the norms on p. 41 and the placement and block conventions on pp. 50–54.
The [source unit](../literature/Ope26l/Yin_U001.md#ope26l-u001) has limited coverage of these sections.
I checked the assumed packet statements and their use without auditing the entire source proofs.
No theorem on a geometric functional is needed.

After my initial checks I compared [R1672](Yin_R_G1672_v1.md#finding), [R1673](Yin_R_G1673_v1.md#finding), [R1683](Yin_R_G1683_v1.md#finding) and [R1684](Yin_R_G1684_v1.md#finding) at the interfaces bound below.
The pre-assessment proofs of v2, v3 and v13 reproduce their recorded digests with one terminal LF after omitting only the two later bold definition labels in v2 and the one in v3.
The full v14 digest matches R1684, `31DC018D124CE18921355CBDDFD243DEFFEF685F6ACF4725D78C950CFABD1EDA`.
The earlier findings agree on these inputs.
I checked the v14 initial estimates directly under their hypotheses, without assuming adoption of v14 or using its later rank conclusions.

The one-channel example tests masked rational matrices, while the packet construction uses the larger prescribed \(n\).
In the latter, a whole output fibre per channel is prescribed and the conclusion concerns one tuple and target seven.
No assertion selects seven by the geometric criterion (11.5), forces failure at every tuple, excludes operations at other sites or supplies a lower bound for a geometric functional.
Neither an unrestricted decoder result nor either alternative of the [common Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract) follows.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Slice test](../../claims/Yin_C_G0928_v15.md#statement) | Complete statement, graph proof (1)–(4), separate prime constraints, tuples, extraction, reductions and scope of both examples. |
| [Finding](#finding) | [Two bases](../../claims/Yin_C_G0928_v15.md#bases) | Repeated labels, both conjugations, signs, equivalences, all diagonal blocks and constants in (5)–(7). |
| [Finding](#finding) | [Minor tests](../../claims/Yin_C_G0928_v15.md#minors) | All terms of (8), scaling, (9), both minimizing row sets in (10), primitive lengths and necessary cost. |
| [Finding](#finding) | [Strict endpoint](../../claims/Yin_C_G0928_v15.md#equality) | Realization of the four rows, valuations, adjugate, singular block and limit of the failed selection. |
| [Finding](#finding) | [Simultaneous obstruction](../../claims/Yin_C_G0928_v15.md#two-primes) | All of (11), residue sizes, six vectors, determinant and digit bounds, both bases, completions, length cost, common separator and reductions. |
| [Finding](#finding) | [Packet modification](../../claims/Yin_C_G0928_v15.md#rare) | All of (12), order of choices, repeated fibres, row replacement, two spanning groups, every positive insertion length, both discrepancy bounds, scaling and signed heights. |
| [Finding](#finding) | [Provenance and limits](../../claims/Yin_C_G0928_v15.md#scope) | Exact comparisons with v3, v14 and Ope26l, conditional scope and absence of a general decoding or gap conclusion. |
| [Finding](#finding) | [v2 conventions](../../claims/Yin_C_G0928_v2.md#statement) | Full monic reciprocal root list, traces, total measure and range of targets. |
| [Finding](#finding) | [v2 schedule](../../claims/Yin_C_G0928_v2.md#parameters) | (3), both residue exponents, prime-to-six multipliers, lower thresholds and spacing. |
| [Finding](#finding) | [v2 probes](../../claims/Yin_C_G0928_v2.md#probes) | (4), integral coefficient choices, positive trace representatives, symmetric powers and block order. |
| [Finding](#finding) | [v2 insertion](../../claims/Yin_C_G0928_v2.md#tensors) | Earlier stack, target padding and (5) with the transport replaced. |
| [Finding](#finding) | [v2 valuations](../../claims/Yin_C_G0928_v2.md#height) | (8), extreme columns, local conventions and tag norms for integral inputs. |
| [Finding](#finding) | [v2 resultants](../../claims/Yin_C_G0928_v2.md#torsion) | Nontorsion invertibility and the geometric sum identity in the proof of (12) only. |
| [Finding](#finding) | [v2 sizes](../../claims/Yin_C_G0928_v2.md#archimedean) | Single-probe bound (10), both prime constants and the distinguished bound. |
| [Finding](#finding) | [v2 digits](../../claims/Yin_C_G0928_v2.md#order) | Encoding of twelve entries at power one for the small-measure comparison. |
| [Finding](#finding) | [C911 powering](../../claims/Yin_C_G0911_v1.md#digits) | (3) for the preceding prime power and the negative trace coefficient. |
| [Finding](#finding) | [C904 contraction](../../claims/Yin_C_G0904_v244.md#digits) | First digit and gain under powering at both primes with arbitrary multiplicities. |
| [Finding](#finding) | [C910 residues](../../claims/Yin_C_G0910_v8.md#finite-primes) | Residue degree and multiplicative exponent of local units only. |
| [Finding](#finding) | [v3 graphs](../../claims/Yin_C_G0928_v3.md#graphs) | (3)–(4), columns, negative graphs and coordinate maps used in the generalization. |
| [Finding](#finding) | [v3 comparison](../../claims/Yin_C_G0928_v3.md#separation) | Role of (5) for the original bases and distinction from the new exponent-wise comparison. |
| [Finding](#finding) | [v3 insertion map](../../claims/Yin_C_G0928_v3.md#extraction) | Slice inclusion and the single tagged map (6), without using the special ranks. |
| [Finding](#finding) | [v13 arithmetic](../../claims/Yin_C_G0928_v13.md#arithmetic) | (6) at both primes independent of the measure. |
| [Finding](#finding) | [v13 packet notation](../../claims/Yin_C_G0928_v13.md#packets) | Normal slots, weights, ambient space, packets and common tests only. |
| [Finding](#finding) | [v14 comparison](../../claims/Yin_C_G0928_v14.md#statement) | Conditional transport and signed height ranges only, excluding the Hermite rank conclusions. |
| [Finding](#finding) | [v14 hypotheses](../../claims/Yin_C_G0928_v14.md#inputs) | Packet sections, translation, dimension bound and distinction from the unused line input. |
| [Finding](#finding) | [v14 discrepancy](../../claims/Yin_C_G0928_v14.md#discrepancy) | (2)–(3), projected blocks, inversion, matching, translation and repetition. |
| [Finding](#finding) | [v14 norms](../../claims/Yin_C_G0928_v14.md#transport-height) | Positive-part maximum and row heights under composition and repetition. |
| [Finding](#finding) | [v14 box hypothesis](../../claims/Yin_C_G0928_v14.md#expansion) | Both fixed paths, uniform lists, height, leakage, growth and prime quantifiers. |
| [Finding](#finding) | [v14 parameters](../../claims/Yin_C_G0928_v14.md#choices) | Scale and mask constants, thresholds, tuples, spacing and choice order. |
| [Finding](#finding) | [v14 initial maps](../../claims/Yin_C_G0928_v14.md#initial) | Common expansion, translated match, reverse map, polynomial common length and slack in (4). |
| [Finding](#finding) | [v14 error format](../../claims/Yin_C_G0928_v14.md#errors) | Common and individual requirements (10) and the unsplit block formula only. |
| [Finding](#finding) | [v14 normalization](../../claims/Yin_C_G0928_v14.md#height) | Budget (12) recovered for the new matrices by the new estimate, primitive scaling and dimension cost. |
| [Finding](#finding) | [v14 placement](../../claims/Yin_C_G0928_v14.md#placement) | (13)–(14), mask copies, finite maxima and complex norm conversion. |
| [Finding](#finding) | [v14 slices](../../claims/Yin_C_G0928_v14.md#slices) | Stack, row and column coordinates, padding and position tags only. |
| [Finding](#finding) | [v14 signed sum](../../claims/Yin_C_G0928_v14.md#lehmer) | (15), positive parts, all targets and capped lengths with the new dimension and the stated measure bound. |
| [Finding](#finding) | [Ope26l scope](../literature/Ope26l/Yin_U001.md#ope26l-u001) | Recorded inspection limits supplemented by the original definitions, assumptions and formulas specified above. |
| [Finding](#finding) | [Ope26k conventions](../literature/Ope26k/Yin_U001.md#ope26k-u001) | Normalized absolute values, weights and entry norms only. |
| [Finding](#finding) | [Ope26l packets](../../literature/pdf/Ope26l.pdf#page=28) | §§6.1–6.2 and 7.1–7.2, pp. 28–33, definitions and statements of the assumed packet and expansion inputs. |
| [Finding](#finding) | [Ope26l transport](../../literature/pdf/Ope26l.pdf#page=37) | Definition 8.1, Figure 2 and §8.2, pp. 37–40, comparison of the parameters, initial assembly and required split, with the norms on p. 41. |
| [Finding](#finding) | [Ope26l placement](../../literature/pdf/Ope26l.pdf#page=50) | (11.3), (11.6) and (12.2), pp. 50–54, index placement, tags and unsplit section identity. |
| [Finding](#finding) | [Symmetric polynomials](../../literature/pdf/Mil22.pdf#page=110) | Kea Books 2022, Theorem 5.36 and Remark 5.37(b), integral representation and uniqueness under reduction. |
| [Finding](#finding) | [Prime powers](../../literature/pdf/MP10.pdf#page=2) | Theorem 1.1(ii), Theorem 2.5 and Proposition 2.6, pp. 184–187, identification of the locally checked congruences. |
