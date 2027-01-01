---
author: Yin
---

# Products of the two points in a cycle of a rational map

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Construct integral polynomials from the product of two points in an orbit and control the total measure of the output and of individual factors. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test whether cancellation of radial displacements survives the arithmetic of the two equations with the same product. |

<a id="mechanism"></a>
## A product invariant under rotations

On 1 January 2027 UTC I selected a proposal from a strategy delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
Choose a rational function \(G\) over the integers and take \(f(z)=G(z^r)/z\).
The symmetry \(f(\zeta z)=\zeta^{-1}f(z)\) for \(\zeta^r=1\) preserves the product \(u=zw\) when \(f(z)=w,\ f(w)=z\).
The corresponding points \(X=z^r,\ Y=w^r\) satisfy
\[
                        G(X)=G(Y)=u,\qquad XY=u^r.
\]
Use unordered distinct positions in the fiber to form an integer polynomial of the products.
This operation differs from [taking all fixed points of a composition](Yin_S_G0083.md) or [eliminating coupled trace equations on a cycle](Yin_S_G0085.md).
It keeps one number per pair after the rotational symmetry is removed.

Choose \(G(X)=X^{b+1}B(X)/B^*(X)\), where \(B\) is monic of degree \(b\) and \(B^*(X)=X^bB(1/X)\).
The test must verify primitivity and leading coefficient after removing any factor at zero, identify the role of repeated fibers and exclude a spurious gain from torsion.
On the archimedean side the two moduli could displace in opposite directions and make their product much closer to the unit circle.
The issue is whether the average positive logarithm is small enough compared with the reciprocal degree of an actual factor.
An estimate only for the largest modulus does not decide this.

The initial tests use \(B=X^b-3\) and a variable correction \(B=X^b-A(X)\) of smaller degree.
A scalar congruence in the first case motivates a choice with nonmonomial reduction at every prime in the second.
If the resulting elimination leaves monomials whose heights are not known to tend to zero, test whether the original two equations force that additional conclusion.
A positive factor gap in the tested class would end that construction unless a change of exponents or coefficients breaks its actual obstruction.
