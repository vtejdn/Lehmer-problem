---
author: Yin
---

# Review of the power-law tail on each input of a type IV witness

At 2026-12-10T12:54 UTC a reviewer outside the development of \(G0914\), physical version 7, independently checked both fixed sections and their cited interfaces.
The reviewer had previously reviewed the complete interlacing and fixed cubic results in physical versions 4 and 5, and separately checked the crossing rows in \(G0909\), physical version 5.
The reviewer received the fixed proof and its dependencies without development dialogue or a prior finding for physical version 7.

<a id="finding"></a>
## Transfer of the rows, sparse representations and the variable cubic family

The absolute tail and quadratic bounds apply to either exterior minimum and allow separate signed cyclotomic corrections.
The sparse hypothesis on just one input suffices for the stated lower bound on the output.
In the explicit family the number of terms stays bounded as both input degrees, both exterior input roots and the output degree grow.

### The transfer in \(L^2\)

The complete output and either complete input factor as \(F=C_FR\) and \(J=C_JH\), with their respective single simple positive exterior roots and the reciprocal roots in the same minima.
With input correction \(D\), the output correction \(D'=D C_F/C_J\) makes \(RD'/(HD)=F/J\).
Centering separately gives exactly the displayed difference of logs.
The previous complete arc estimate gives a mean-zero primitive of the projected signed counts of \(F\) minus \(J\) bounded in supremum norm by an absolute constant.
The projected off-circle pairs both give two atoms at angle zero.
For a signed angular counting measure its nonconstant Fourier coefficients are \(2\pi ik\) times those of its centered primitive in turns.
The log kernel multiplies these coefficients by \(-1/(2|k|)\), so the projected log difference has norm \(\pi\) times that of the primitive.
These formulas also accommodate the difference of degrees via the separate subtraction of each uniform mass.

For the off-circle pair \(r,r^{-1}\) of a complete polynomial, the centered log of the pair is \(2\log|1-r^{-1}e^{it}|\), whereas the projection gives \(2\log|1-e^{it}|\).
Their difference has Fourier coefficients at \(\pm j\) of modulus \((1-r^{-j})/j\) for \(j>0\), hence squared norm at most \(2\sum j^{-2}\) uniformly in \(r>1\).
Together these estimates give the claimed absolute \(L^2\) bound \(C_2\) independently of the input radius and the corrections.

The Salem output has logarithmic house \(b=\mu\), so the selected crossing rows have cardinality \(\gg1/\mu\), common \(L^1\) operator bound and individual signal \(\ge1/16\) on \(f_R\).
The sum of their squared tests on \(f_R-f_H\) is at most \(C_1^2C_2^2\), eliminating at most \((32C_1C_2)^2\) rows at threshold \(1/32\).
The remaining \(\gg1/\mu\) rows give signals \(\ge1/32\) on \(f_H\).
Their joint bound first gives \(\|f_H\|_2\gg\mu^{-1/2}\).
If truncation removes sufficiently small absolute first moment, every one of these rows retains at least \(1/64\).
This forces squared truncated norm \(\gg1/\mu\), contradicted by \(K^2\) or \(K\|f_H\|_1\), using the corresponding branch of the maximum in (1).
The surviving rows ensure \(\|f_H\|_1>0\).

### Sparse inputs

Removing scalar and monomial factors leaves the same centered logs and discards only any zero roots before angular projection.
The sparse sector estimate applied to a polynomial and complemented arcs gives an absolute centered count error bounded by a constant times its term count.
Subtracting the counts for \(A,B\) bounds the supremum norm of their mean-zero primitive by \(O(s)\), even with cancellations.
The rational identity identifies their signed projected divisor with that of \(HD\).
The angular Hilbert identity bounds the projected log norm by \(O(s)\), and only the single positive reciprocal pair of \(H\) contributes to the radial error, already bounded independently of its radius.
Comparison with the lower estimate proves \(\mu\gg(1+s)^{-2}\) for small \(\mu\), and \(\mu\ge\mu_0\) is covered by decreasing the absolute constant.
The complete sparse multiple for a bounded graph Salem number, or for a Salem number arising from the specified bounded graph Pisot seed construction, gives the required signed cyclotomic representation at the scope of those results.

### The actual witnesses for unbounded input size

For \(f=X^3-AX^2-X+1\), \(A\ge2\), the values at \(-1,0,1\) are \(1-A,1,1-A\), and those at \(A,A+1\) are \(1-A,A^2+A+1\).
There are three roots in the three stated disjoint intervals, and neither possible integer unit root occurs, proving irreducibility.
Writing \(b\) for the positive compact root and \(c\) for the negative compact root gives \(\theta b|c|=1\), hence \(1/\theta<b\) and \(f^*(\theta)=\theta^3f(1/\theta)>0\).
The irreducible cubics \(f\) and \(f^*\) are distinct monic polynomials, as their coefficients show for \(A\ge2\).

The consecutive Pisot interlacing result applies for fixed \(A\), with the exterior roots of \(T_j\) above \(\theta\) for the relevant consecutive indices.
The difference \(T_{n+1}-T_n=X^nf\) precludes a common zero off one because \(T_n(0)=1\) and \(f,f^*\) are coprime.
The additional root one of \(Q\) is excluded by \(T_{n+1}(1)=(n+1)(1-A)+f'(1)-(f^*)'(1)\ne0\) for large \(n\).
The sign at \(\theta\) is negative for \(T_{n+1}\), while its value at \(\beta_n>\theta\) equals \(\beta_n^n f(\beta_n)>0\).
Thus \(\theta<\beta_{n+1}<\beta_n\), putting the larger exterior root in \(Q\) as required.
The two monic inputs have equal degree with opposite reciprocity signs, and direct expansion gives \(2(X-1)P-(X+1)Q=(X-1)(X^n f+f^*)\).

For fixed \(A\), \(f/f^*\) has no circle zeros or poles and has winding number one because its numerator and denominator have respectively two and one disk zeros.
Its angular derivative is bounded in absolute value on the circle.
The map \(X^nf/f^*\) is therefore a positive covering of degree \(n+1\) for large \(n\), yielding exactly \(n+1\) simple circle roots of the plus polynomial.
At \(\theta\) that polynomial is positive and at each fixed \(t\in(1,\theta)\) it is negative for sufficiently large \(n\), since \(f(t)<0\).
Its unique positive exterior root accordingly approaches \(\theta\) from below, with its inverse accounting for the last root by reciprocity.
It cannot be a pole of the defining quotient at that exterior value, since a common zero of the plus polynomial and either input there would force a common zero of \(f,f^*\).
For the minus polynomial, evaluating at any fixed \(t>\theta\) bounds its exterior root from above for sufficiently large \(n\), giving convergence from above.

Two different delays of the same sign cannot share a root \(z>1\), since subtraction forces \(f(z)=0\) and then \(f^*(z)=0\).
For fixed \(A\), bounded houses and bounded degrees allow only finitely many monic integral minima, by the elementary symmetric coefficient bounds.
Hence both consecutive input degrees and the output degree tend to infinity with \(n\).
Each such minimum includes the unique reciprocal partner of the exterior root, by its unit norm and the other available moduli, and all remaining conjugates are on the circle.
For sufficiently large \(n\) these are Salem numbers, with all other factors of the complete polynomials cyclotomic.
For each \(A\) one may thus choose \(n\) large enough for all three degrees to exceed \(A\) and for all three exterior roots to have distance less than one from \(\theta>A\).
The two minus numerators have at most eight terms each and precisely one noncyclotomic factor with multiplicity one.
Using the constant polynomial as denominator gives combined term count at most nine in (2).
This realizes the claimed unbounded input regime and has output measure bounded away from zero.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Input tail](../../claims/Yin_C_G0914_v7.md#input-tail) | Signed correction, absolute projected and radial bounds, surviving rows and both truncation scales. |
| [Finding](#finding) | [Sparse inputs](../../claims/Yin_C_G0914_v7.md#sparse-inputs) | Sector estimate, graph examples and complete check of the growing cubic family and its quantifiers. |
| [Finding](#finding) | [Type IV complete factors](../../claims/Yin_C_G0914_v4.md#core-moments) | Factorization, simplicity and reciprocal pairs of the output and each input. |
| [Finding](#finding) | [Complete counting primitive](../../claims/Yin_C_G0914_v5.md#transfer) | Previously reviewed arc bound for complete projected counts. |
| [Finding](#finding) | [Angular Hilbert identity](../../claims/Yin_C_G0917_v2.md#angular) | Multiplier and normalization in turns for the centered signed primitive. |
| [Finding](#finding) | [Real crossing rows](../../claims/Yin_C_G0909_v5.md#real-rows) | Cardinality, individual signal and operator bounds for the corrected Salem output. |
| [Finding](#finding) | [Sparse sector estimate](../../claims/Yin_C_G0879_v1.md#angular-count) | Term count on arbitrary arcs for a complex polynomial after discarding roots at zero. |
| [Finding](#finding) | [Sparse Salem output bound](../../claims/Yin_C_G0904_v223.md#statement) | Scope of the prior bound using sparsity of the output. |
| [Finding](#finding) | [Graph Salem polynomial](../../claims/Yin_C_G0918_v3.md#graph) | Complete sparse multiple for a bounded graph Salem number. |
| [Finding](#finding) | [Graph Pisot construction](../../claims/Yin_C_G0918_v3.md#limit) | Complete multiple for a Salem output arising from a bounded graph Pisot seed. |
| [Finding](#finding) | [Consecutive Pisot interlacing](../literature/MS12b/Yin_U002.md#ms12b-u002) | Theorem 6.3 at the indicated positive reciprocal sign and the type IV ordering. |
| [Finding](#finding) | [Earlier fixed cubic](../../claims/Yin_C_G0914_v5.md#actual-family) | Cleared output, placement of the exterior roots and extension to varying \(A\). |
