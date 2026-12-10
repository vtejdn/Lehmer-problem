---
author: Yin
---

# Uniform gaps for individual exterior eigenvalues of paths attached to a finite matrix

<a id="edges"></a>
## The finite matrix deciding the number of outliers

Fix a real symmetric \(b\times b\) matrix \(A\) with \(b\ge1\) and \(s\) pairs of real column vectors \(u_i,v_i\in\mathbb R^b\).
Attach \(s\) disjoint paths of arbitrary lengths \(n_i\ge1\), where length here counts internal vertices.
Each path has zero diagonal and unit off-diagonal entries, and its first and last vertices couple to the original matrix by \(u_i,v_i\).
When \(n_i=1\) both columns couple to the same vertex and add.
All other entries outside the indicated blocks are zero, and all couplings are symmetric.
Write \(H\) for the resulting matrix.

There exists \(\eta>0\), depending only on the fixed data, such that every real eigenvalue of every \(H\) outside \([-2,2]\) has absolute value at least \(2\cosh\eta\).
The statement controls each eigenvalue even when other exterior eigenvalues occur.
In particular, any monic reciprocal factor of the lift \(z^{\dim H}\det((z+z^{-1})I-H)\) with positive archimedean logarithmic Mahler measure has measure at least \(\eta\).
This includes integer factors of rational lifts.
For integral symmetric matrices the [McKee–Smyth theorem](../audits/literature/MS12/Yin_U001.md#ms12-u001) gives an absolute sharp gap for the Mahler measure of the entire lift.
Here the core and its endpoint couplings can have arbitrary fixed real entries.

Set \(U_i=[u_i\ v_i]\), \(w_i=u_i-v_i\), and
\[
 B_\infty=2I-A-\sum_i U_iU_i^{\mathsf t},\qquad
 B_{\boldsymbol n}=B_\infty+\sum_i\frac{w_iw_i^{\mathsf t}}{n_i+1}.
                                                               \tag{1}
\]
The number of eigenvalues of \(H\) strictly greater than two, with multiplicity, is exactly the number of strictly negative eigenvalues of \(B_{\boldsymbol n}\).
The multiplicity of two is the nullity of \(B_{\boldsymbol n}\).
Indeed the internal path matrices \(J_n\) have all eigenvalues strictly between \(-2\) and two by the sine eigenbasis.
For \(t\ge2\), put \(G_n(t)=[e_1\ e_n]^{\mathsf t}(tI-J_n)^{-1}[e_1\ e_n]\) with the two columns equal when \(n=1\).
Elimination of the positive definite path blocks in \(tI-H\) leaves
\[
             L_{\boldsymbol n}(t)=tI-A-\sum_i U_iG_{n_i}(t)U_i^{\mathsf t}.
\]
The unit path recurrence, also used in the [graph path determinant](Yin_C_G0918_v3.md#graph), gives
\[
 G_n(2)=I_2-\frac1{n+1}
                         \begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
\]
For instance the column of \((2I-J_n)^{-1}\) with source at vertex one has entries \((n+1-j)/(n+1)\) at vertex \(j\), by the linear difference equation with zero boundary values.
Thus \(L_{\boldsymbol n}(2)=B_{\boldsymbol n}\), proving both counts by inertia.

<a id="gap"></a>
## Why a negative eigenvalue cannot approach zero as paths lengthen

For the matrices in (1) there exists a constant \(\gamma>0\) such that each negative eigenvalue is at most \(-\gamma\).
Otherwise choose a sequence on which a negative eigenvalue increases to zero in the sense of convergence from below.
After extraction its ordered eigenvalue index is fixed, and each of the finitely many lengths is either constant or tends to infinity.
Let \(B_*\) retain just the constant-length terms in (1).
Then \(B_{\boldsymbol n}\to B_*\) and \(B_{\boldsymbol n}\succeq B_*\) in the positive semidefinite order.
The corresponding eigenvalue of \(B_*\) is zero by continuity, and monotonicity of ordered eigenvalues forces the eigenvalue on the sequence to be nonnegative.

For a uniform comparison away from the endpoint, put \(t=2\cosh a\), \(a>0\).
The two eigenvalues of \(G_n(t)\), in its fixed symmetric and antisymmetric endpoint directions, are
\[
 \frac{\cosh((n-1)a/2)}{\cosh((n+1)a/2)},\qquad
 \frac{\sinh((n-1)a/2)}{\sinh((n+1)a/2)} .
\]
Indeed the boundary column of the inverse now has entries \(\sinh((n+1-j)a)/\sinh((n+1)a)\), which solves the same recurrence at \(t\).
At \(a=0\) the two ratios are \(1\) and \((n-1)/(n+1)\) by continuity.
The functions \(\log\cosh x\) and \(\log(\sinh x/x)\) have derivatives between zero and one for \(x>0\), since \(\coth x-1=2/(e^{2x}-1)<1/x\) and \(x\cosh x\ge\sinh x\).
Resolvent monotonicity and the ratio formulas consequently give
\[
 e^{-a}G_n(2)\preceq G_n(2\cosh a)\preceq G_n(2)\preceq I_2 .
\]
The zero antisymmetric eigenvalue at \(n=1\) also satisfies these inequalities.
With \(K=\|\sum_i U_iU_i^{\mathsf t}\|\) it follows that
\[
 (2\cosh a-2)I\ \preceq\ L_{\boldsymbol n}(2\cosh a)-B_{\boldsymbol n}\
 \preceq\bigl(2\cosh a-2+K(1-e^{-a})\bigr)I .                     \tag{2}
\]
For a positive \(a\) so small that the last scalar is below \(\gamma\), negative ordered eigenvalues at the endpoint stay negative and all nonnegative ones become positive.
The Schur complement is therefore nonsingular, proving the gap at two.
For the other endpoint apply the argument to \(-H\).
Alternating coordinate signs on each path restore its internal off-diagonals to one, and the modified core and endpoint columns have only finitely many possibilities, distinguished by the parities of the path lengths.
Taking the smaller of the finitely many positive constants gives the assertion about both endpoints.

<a id="effective"></a>
## A bound computable from rational core data

For rational data choose an integer \(D\ge1\) clearing the denominators of \(B_\infty\) and of every \(w_iw_i^{\mathsf t}\).
Let \(W=\sum_i\|w_i\|^2\), \(H_0=\|B_\infty\|+W\), and put
\[
       C=D\max(1,DH_0)^{b-1},\qquad J=\max(2,2C(W+1)).
\]
One can use \(\gamma=(2C J^{\,2^s-1})^{-1}\) at the positive endpoint.
Indeed, fix any subcollection of the lengths and write \(M\) for the product of their \(n_i+1\), using \(M=1\) for the empty product.
In the characteristic polynomial of \(D\) times the partially filled matrix in (1), every coefficient has denominator dividing \(M\).
This follows by determinant multilinearity, because a rank-one update contributes degree at most one in its individual scalar to \(\det(xI-D B)\).
The absolute product of the nonzero eigenvalues of \(D B\) is at least \(1/M\) if any such eigenvalues exist, and each has modulus at most \(D H_0\).
Thus each negative eigenvalue of \(B\) is at most \(-1/(CM)\).
If all remaining lengths satisfy \(n_i+1\ge JM\), the total omitted positive perturbation has norm at most \(W/(JM)<1/(2CM)\).
No further eigenvalue can become negative, and all negative eigenvalues in the completed matrix have absolute value at least \(1/(2CM)\).
Otherwise fix any remaining length with \(n_i+1<JM\) and repeat.
The new product is at most \(J M^2\), so after at most \(s\) steps the product used in the bound is at most \(J^{2^s-1}\).
The same argument when no negative eigenvalue is present uses only positivity of the remaining perturbation.
Inserting the resulting \(\gamma\) in (2) and repeating for the finite sign choices gives an effective gap.

For example this gives a uniform gap for a bounded number of rows and columns attached to any disjoint collection of cycles of unit edge weights, with core entries in a fixed finite set and coupling coefficients in \(Q^{-1}\mathbb Z\) for a fixed positive integer \(Q\), provided the full symmetric matrices have bounded operator norm.
Indeed each new column has bounded Euclidean norm, so the number of its nonzero couplings and the list of their possible values are bounded.
Retain all the marked vertices and the attached core, ignore unmarked cycles with spectrum in \([-2,2]\), and absorb adjacent marked edges into the finite core.
The intervening runs of unmarked vertices are precisely the paths above, including paths returning to the same marked vertex.
This reduction includes length-one and length-two cycles in the convention \(S+S^{-1}\) for a cyclic permutation \(S\), by absorbing their bounded blocks into the core when marked.
The estimate does not require a bound on the degrees of the factors in the lift.

## Assessment history

### Decision individual-path-endpoints

| Field | Value |
| --- | --- |
| date | 2026-12-10T18:25 |
| status | proved |
| reason | Endpoint inertia, a two-sided uniform gap for each exterior eigenvalue, and computable rational constants hold for the fixed core and path data, including the stated reduction for cycles. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Endpoint inertia](#edges) | Endpoint inertia. |
| argument | [Uniform gap](#gap) | Uniform gap. |
| argument | [Rational constants](#effective) | Rational constants. |
| dependency | [Graph path determinant](Yin_C_G0918_v3.md#graph) | Graph path determinant. |
| dependency | [McKee–Smyth integer-matrix gap](../audits/literature/MS12/Yin_U001.md#ms12-u001) | McKee–Smyth integer-matrix gap. |
| review | [Independent review of the endpoint gap](../audits/reviews/Yin_R_G1251_v1.md#finding) | Independent review of the endpoint gap. |

## Current assessment

[Selected decision](#decision-individual-path-endpoints)
