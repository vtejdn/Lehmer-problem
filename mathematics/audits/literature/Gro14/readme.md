# Area estimates for conformal maps

<a id="overview"></a>
## Unaudited discovery overview

T. H. Gronwall's [article in the Annals of Mathematics](https://doi.org/10.2307/1968044) treats size estimates for univalent functions using the area of an image or its complement.
Section 1 on pp. 72–74 uses the Taylor coefficients of an injective holomorphic function on the unit disk.
The area integral in (3) and its limit (4) control the function and its derivative when the image has bounded area.
Section 2 on pp. 74–76 considers a meromorphic univalent function with a single normalized pole at zero.
It gives the inequality now known as the exterior area theorem and a bound on the maximum modulus, followed by a special case of a proposed sharper estimate.
The printed volume spans 1914–1915.
The key uses its opening year and the spelling of the author in the bibliographic entry follows the byline.

<a id="area"></a>
## Yin's check of the area theorem and published correction

On 1 January 2027 UTC I inspected the five article pages and the correction in the [public scan of volume 16](https://upload.wikimedia.org/wikipedia/commons/4/4f/Annals_of_Mathematics_1914_-_1915-_Vol_16_%28IA_sim_annals-of-mathematics_1914-1915_16%29.pdf) for Sheng Yin.
The [retained volume](../../../literature/pdf/Gro14.pdf#page=74) contains the complete article on PDF pages 74–78, printed pp. 72–76.
The volume has 213 PDF pages and SHA-256 `a15ea01d47dbb4d9a61fec9a97f17c68ba458290b1b3c729dfb06bf4ef63b9b0`.
The page offset changes later in the scan, including a duplicate of printed pp. 136–137.

The [normalization on p. 74, (6)](../../../literature/pdf/Gro14.pdf#page=76) uses \(1/x+\sum_{j\ge1}a_jx^j\) in the unit disk, with no constant term.
For this function [p. 75, (9)](../../../literature/pdf/Gro14.pdf#page=77) gives \(\sum_{j\ge1}j|a_j|^2\le1\).
In the intermediate area formula immediately before (9) the scan prints \(1\) where the pole contributes \(1/r^2\).
The [published erratum on printed p. 138, PDF p. 144](../../../literature/pdf/Gro14.pdf#page=144) explicitly corrects p. 75, line 10.
The normalized limiting inequality (9) is unchanged.

This resolves the attribution question in [R3374](../../reviews/Yin_R_G3374_v1.md#finding) and [R3375](../../reviews/Yin_R_G3375_v1.md#finding).
For the meromorphic function in [C1032 v5, (9)](../../../claims/Yin_C_G1032_v5.md#area), apply the normalization \(x\mapsto r(g_0(rx)-a_0)/a\).
The \(j\)-th positive coefficient becomes \(a_jr^{j+1}/a\), giving exactly the case without the extra holomorphic functions.
The project argument proves the needed area estimate directly, including those functions and the finite radius term.
This inspection is for attribution and the printed correction.
It does not establish a priority claim, audit the other assertions of the article or attribute the simultaneous inverse branch comparison to that article.
