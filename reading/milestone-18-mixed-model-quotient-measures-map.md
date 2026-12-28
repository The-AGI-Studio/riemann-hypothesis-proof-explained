# Source map for the mixed model and quotient measures

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

The [chapter](milestone-18-mixed-model-quotient-measures.md) is pinned at
`e10068959ee048d0832ef32dc76cf03835d8071e350c1915daebe038b0c0456a`.
This map traces the inputs to the top coefficient, the one-plane small
constant term and the matched grid. The formal source commit is
`72fead102f663d5c7a407964a13dc0cf9d977207`.

| Audit row and input | Transport or calculation | Consumer |
| --- | --- | --- |
| 1. [Weil data][weil], [slice laws][mixed], [unfolded term][large] | One $`j,\upsilon,\alpha_0`$; rational frame $`x`$, normalized coordinate $`x'=x_T^{-1}x`$, moved normalized slice $`h^{-1}Y`$. Keep the phase $`\psi(\operatorname{tr}(zx^*J_Tx)/2)`$, inverse space character and $`\vert \det q\vert ^{a/2}`$. | Top coefficient and both one-plane terms. |
| 1. [Finite slice][slice], [unfolding bound][bound] | In the dual frame, evaluating on $`(K\mid I)`$ gives the fixed and middle blocks. Fourier orthogonality supplies the finite integral cut and a nonzero vacuum slice constant. A unit minor supplies the moved-frame right inverse. Short-pair decay bounds the phased finite subtotals of the rational sum independently of $`h`$. | Absolute orbit unfolding. Continuity for the matched lifts uses the target-boundedness result in the chapter. |
| 2. [Split action][action], [twisted row invariance][row] | The large test reads $`S`$; the small test reads the transpose through the conjugate places. The inverse transpose transports the selected source action. At integral target points the $`\operatorname{rt}(\nu^{-1},m)`$ action cancels the row substitution character. | Standard finite stabilizer in the top integral; covariance in the grid. |
| 7. [Transport of points][transport] · [Liu 31.20][liu-small] | The rational isometry identifies target quotients by conjugation. When source spaces change, use the common adelic left translate chosen before the character. For one added plane, construct and reindex an adapted hyperbolic sum. | Equal-rank constancy, descent and comparison at the same signs. |
| 12. [Rational orbit][orbit] · [Integral Witt][witt] | The large frame $`(1;0)`$ has rational stabilizer $`U(W_1)(F)`$. The small frame $`1`$ has trivial stabilizer. Self-duality at the test pair lets the finite frame become orthonormal and then move to the leading columns. | Group integral on the small side; support on the block translates of the standard lattice stabilizer on the large side. |
| 12. [Integration in stages][stages] · [Period and scalar][scalar] · [Liu 31.14][liu-top] | The fibre is $`U(V_0)(\mathbb A_F)\times[U(W_1)]`$; the outer measure is induced by product group Haar. The period divides by $`\nu^{\rm bc}(\zeta)\vert \zeta\vert ^{n/2}`$. Both terms vanish off their common integral branch. On that branch take $`\det q/\zeta=d_0\det y\det\mathbf x`$ and keep the finite conjugate character. | $`A_{\rm L}=R\kappa_0\varepsilon\nu^{\rm bc}(d_0) I_0 A_{\rm S}`$, including the case $`I_0 A_{\rm S}=0`$. A nonzero inner coefficient gives integrability and positive mass of the weight; the all-zero case permits a fixed nonzero multiplier. |
| 14. [Radical mean and Fubini][radical] · [Small-side zero term][small] | Central probability mean keeps isotropic columns; compact source lifts and target boundedness justify the order of integration. Conjugate finite support kills each nonzero isotropic column by the invariant multiplier average. | At zero, the lower datum survives with $`\kappa_U`$; normalized line descent uses it alongside the larger-side formula. |
| 21–22. [Same-section covariance][difference] and [Step 27][step27] | Use full rank on each side. Keep $`\vert \det\vert ^{\operatorname{rk}W/2}`$ in the section character before restricting to integral units. A common action factor reaches both lifts. | The bridge to matched functions in the grid. Real period construction, Fourier tests, square and nonzero input are separate premises or consumers. |

The audit (earlier editorial record) is pinned at
`971fda50d6b0ee217a170c9879f86ee8f798a2b1eff0ec82a27fd9fe008d30ed`.
The [normalized line chapter](normalized-line-constant-term.md) is pinned at
`51398169138fc4944a47ac57f343663b1e4c82284b06bf40b4669e03eda74c74`.
[Step 27][step27] is pinned at
`a80147e8725450a4c6d731d9f172645046f2add47a49fb9c898dcae3ba70c844`.
The [local controls](../calculations/reading/check_milestone_18_mixed_model.py) are pinned at
`554a8ed4f7f09f8d82c5bacbbe3d62714ac05bfa016e5a7d4d68055a93ba3d44`.

[weil]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Construction/WeilData.lean#L58-L104
[mixed]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/DualPair/MixedModel.lean#L373-L426
[large]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L140-L221
[slice]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/MixedModel/Slices.lean#L574-L625
[bound]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/DualPair/ThetaIntegrals.lean#L222-L326
[action]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/EquivariantDifference.lean#L80-L182
[row]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean#L86-L117
[transport]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RemovingPlanes.lean#L105-L258
[orbit]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Periods/DescentVanishing.lean#L285-L324
[witt]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/Witt/WittTheorem.lean#L508-L547
[stages]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/QuotientMeasure/UnfoldingInStages.lean#L211-L289
[scalar]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L774-L943
[radical]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/ConstantTerm.lean#L62-L207
[small]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RemovingPlanes.lean#L303-L464
[difference]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/EquivariantDifference.lean#L281-L347
[liu-top]: https://hexagonmath.org/pdf/2611.01236v1#page=271
[liu-small]: https://hexagonmath.org/pdf/2611.01236v1#page=276
[step27]: c-standard-data-exchange.md
