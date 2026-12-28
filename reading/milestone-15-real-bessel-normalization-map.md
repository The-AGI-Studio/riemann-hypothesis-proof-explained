# Milestone 15 real Bessel normalization map

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working author source map, 1 December 2026, Toronto. Use one admissible datum and one
system at each infinite place throughout. The quantities in this table carry the
normalizations used in the amplitude and moment arguments.

| Interface | Normalization and source | Consumer |
| --- | --- | --- |
| Real frame | Signed $`\kappa_v=M\Phi_v(\varpi)/(2\pi i)`$. In zero-based indexing use $`s_a=\kappa_v^{\rho-a}/\sqrt N`$, reciprocal scales for $`e_a^*`$, and the identity on $`X_0`$. Thus $`g\mapsto S_v^{-1}\Phi_v(g)S_v`$. [Setup][scale], [root sum][phase]. | The local phase and arguments of both kernels in Step 26. The separate global phase, level and covolume derivation is still owed. |
| Haar and degree | On $`G_1`$, Cayley-chart Haar with density divided by $`{\rm vol}U(r)`$. On $`H=U(k)`$, the compact probability Haar from the same convention. On $`U`$, the Lebesgue-coordinate pushforward. Use $`du\,dh`$ on $`R`$ and the $`du`$-quotient of $`dg`$ for norms. The degree is $`(\int_{G_1}\lvert c_\ell\rvert^2dg)^{-1}`$ and equals the compact Weyl dimension at the half differences of $`\ell=2\varsigma(v)`$. The large gap is on $`\varsigma(v)`$. [Haar][haar], [quotient][quot], [degree definition][deg], [filling construction][fill]. | Full reproduction, stationary normalization, real Schur bounds, and the product degree in Step 16. |
| Value type | Use the orthonormal-model irreducible $`\pi_v`$ of the prescribed column type. In Schur coordinates it is equivalent to $`{\rm Schur}(h^{\mathsf T})^{\mathsf T}`$. The average takes $`\pi_v(h)^{-1}`$; left translation gives $`\pi_v(h)`$. Degree $`D_v`$ and number $`d_v=\lvert I_v\rvert`$ of value coordinates are distinct. [Schur model][type], [average][avg], [coordinate count][dim]. | Step 26 covariance and full Gram identity; Step 16 multiplies the coordinate counts in the source and the degrees in the competing dimension. |
| Stationary period | $`V_x=\operatorname{vol}_R\{s:\lVert x^{-1}s_Gx-1\rVert\le1\}>0`$. With $`\beta=b^3`$, choose $`x`$ of length at most $`b^{5n}`$ with $`V_x\le b^{60(r+k)^2}\lvert P_x\rvert`$. With inner product linear in its second argument, $`P_x=\langle e,W_x(x)\rangle=D_v\lVert W_x\rVert_{U\backslash G_1}^2`$. The squared normalization multiplier is $`d_v D_v/P_x`$. [Liu 24.4][liu44], [stationary point][stat], [norm and period][norm], [positive-mass normalization][cut]. | Nonzero full function and the majorant budget; the period is a squared norm times the degree. |
| Full and cut | Put $`F=(d_v D_v/P_x)^{1/2} W_x`$ with the positive square root. Full right reproduction uses $`D_v\,\overline{c_\ell(a)}`$ when the argument is $`ya`$. Cut by $`\max(0,\min(1,2-2\ell(y)/b^{6n+2}))`$ with the same multiplier. Both have the same type and character. The full squared norm is $`d_v`$ and the cut squared norm is at most $`d_v`$. The squared tail is at most $`d_v b^{-2r^3 f}`$. [Reproduction][repro], [cutoff][cutoff], [cut pair][cut], [Gram][gram]. | Full projector and full identity block. The cut is used for support and local orbital bounds. |
| Majorant and Schur | With $`q=\max(1,\ell(y)/b^{6n})`$, the common majorant $`w\le a`$ dominates $`q^{3r^3f}`$ times either norm and has $`a\int w\le d_v b^{400r^2}`$. Full derivative word length $`j\le 2n^2`$ costs $`P^{2j}d_v/D_v`$ in squared Schur norm, $`P\ge b^5`$. [Liu 24.5][liu45], [majorant][decay], [Schur][schur]. | Step 26's summability and global cut comparison, then open-cell control; local tail alone gives neither global result. |
| Cut orbitals | With the Haar of $`G_1`$ and the tensor $`F^\flat(y)\otimes F^\flat(\gamma^{-1}y)^*`$, retain $`c_G=({\rm vol}U(k)/{\rm vol}U(r))\,2\pi^k/(k-1)!`$ and $`\Theta=\pi^{(2\rho+1)k}{\rm vol}U(k)/{\rm vol}U(r)`$. The local bottom bound is $`(1+b^{-10})/D_v`$. The top uses the normalized tensor and a common last entry. [Orbital normalization][orbital], [Liu 29.17][liu29], [local hypotheses and proof][bands]. | Remaining-orbit bounds and the product of inverse degrees in the main/open-cell sieve for Steps 26 and 16. |
| Global quantities | $`d=\prod_v d_v,\ D=\prod_v D_v,\ D_X=n_Xd,\ D_{\rm id}=\lvert\bar R\rvert D_X,\ D_{\rm main}=D_X^2/(D\,{\rm mass}_r)`$. [Definitions][global], [degree bounds][degreebounds]. | Step 16. The real construction supplies $`d,D`$ and the local constants; the finite mass, amplitude estimates and moment joins retain their own premises. |

The scalar control takes $`D_v=3,\ \lVert W_x\rVert^2=4,\ P_x=12,\ d_v=9`$. It predicts
a multiplier $`3/2`$, normalized squared norm 9, and squared Schur factor 3.
It detects direct division by the period, omission of the degree under the square root,
and use of the degree for the coordinate count. A complex cyclic-group control detects
a conjugated coefficient in the wrong slot. A separate frame control detects an
absolute value used in place of the signed scale. These are normalization models.

[scale]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L218-L230
[phase]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/BesselLevelStructure.lean#L237-L301
[haar]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/Haar/CayleyChart.lean#L347-L379
[quot]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/Bessel/Basic.lean#L616-L650
[deg]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/FlenstedJensen/Defs.lean#L159-L201
[fill]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/FillingData.lean#L339-L418
[type]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/FillingData.lean#L82-L150
[avg]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/Average.lean#L139-L155
[dim]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FillingAdmissible.lean#L153-L202
[liu44]: https://hexagonmath.org/pdf/2611.01236v1#page=164
[stat]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/LargeFunction.lean#L388-L448
[norm]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/LargeFunction.lean#L685-L761
[cut]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/CutTailBound.lean#L411-L461
[repro]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/FillingData.lean#L305-L326
[cutoff]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/CutTailBound.lean#L212-L279
[gram]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/Orthonormality.lean#L68-L128
[liu45]: https://hexagonmath.org/pdf/2611.01236v1#page=165
[decay]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/CutTailBound.lean#L338-L396
[schur]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/SchurBound.lean#L282-L320
[orbital]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/Basic.lean#L838-L949
[liu29]: https://hexagonmath.org/pdf/2611.01236v1#page=246
[bands]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Frames/RealBandLimits.lean#L688-L752
[global]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L454-L491
[degreebounds]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FillingAdmissible.lean#L236-L302
