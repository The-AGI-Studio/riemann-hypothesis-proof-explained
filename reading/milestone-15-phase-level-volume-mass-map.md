# Milestone 15 phase, level, volume and mass source map

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working author source map, 1 December 2026, Toronto. Package 3 uses the same
admissible datum, class representatives and full and cut vectors as the real
Bessel construction. The symbol $`D`$ below is the product of local degrees.
The discriminant is $`\lvert D_E\rvert`$. Put $`n=\rho+1`$, $`m=2n=r-k+1`$
and $`V_f=\operatorname{vol}(\widehat{\mathcal O}_E)`$.

| Interface | Exact convention or hypothesis | At the use |
| --- | --- | --- |
| Field and sizes | Milestone 02 gives $`E`$, $`f\le x^{12}`$, all split places above $`M,N`$, the imaginary different generator, its pointwise window, $`k,r,m`$, the weights and the level window. The primitive root comes from $`5040\mid q_1`$. The rank and place inequalities are $`k\ge4\rho+12`$ and $`8f\le2^\rho`$. [02][datum] · [Field construction][fields] · [Level and weight window][level-window]. | One-vector mass ratios and summable errors, local lattice theory including at 2, and every size in the filling comparison. |
| Real and finite phases | With $`z=-\sigma/(M\varpi)`$, $`\sigma_v=-2\pi i\Phi_v(z)`$ on the normalized frame, and the real wave is $`\exp(-2\pi i\,2\operatorname{Re}\Phi_v(z))`$. The rational product is $`\overline{\psi_U}`$, as in the proof of Liu 25.2(b) and [the pinned declaration][phase]. The displayed equality at the beginning of Liu 25.2(b) has the opposite sign. [Character][char] · [Liu 25.2][liu25]. | Left translation of both Bessel kernels. The finite character is trivial on the class level, agrees on lifts with identical reduction, and gives the inverse scalar on the first kernel factor. |
| Principal level | $`K`$ preserves the unimodular lattice, $`J=K(M)`$ is the kernel at the chosen places. At a split pair, the other component is the inverse adjoint, with the Gram identifications. Reduction $`1`$ at the chosen place therefore means $`1`$ at both places. Elsewhere $`M`$ is a unit. $`K_0=H(\mathbb A_f)\cap J`$ via the embedding. [Reduction at pairs][both] · [Filling fit][admissible]. | The finite character is trivial on $`U\cap h_cJh_c^{-1}`$. Both places count in the meeting norm in Step 26. |
| At $`N`$ | In the distinguished plane replace $`x_{k_0},z`$ by $`z`$ and $`y=x_{k_0}/\bar\pi+z/N`$, with norm of $`z`$ equal to $`-N`$. For the middle action use $`h-1`$. Divide its distinguished row by $`\pi`$ and its distinguished column by $`\bar\pi`$, with the corner divided by $`N`$. The column follows at the conjugate split place by the inverse transpose of the row condition. [Lattice basis][basis] · [Middle inclusion][middle] · [Special-level index][index]. | Index $`(N^k-1)^f`$ in the standard middle stabilizer. This is separate from principal reduction modulo $`M`$. |
| Reduced groups and classes | $`\bar R_0=\bar U\rtimes\bar H`$, $`\#\bar U=M^{f\rho(2k+2\rho+1)}`$, and $`\bar H=\prod_{i,w\mid p_i\,\mathrm{chosen}}\mathrm{GL}_k(\mathbb F_{p_i})`$. Freeness and the two successive indices give $`n_X=\#\bar H (N^k-1)^f\operatorname{mass}_k`$. [Reduced factors][orders] · [Product and index][red] · [Class count][index]. | One rational $`\bar R_0`$-lift out of every class by unipotent approximation and $`H`$ double cosets. Inversion supplies the unique column in the full Bessel contribution. |
| Real covolume | Free complex entries in row $`a`$ number $`2(\rho-1-a)+k+1`$; there is also one imaginary diagonal per place. The middle finite block has inverse Haar modulus $`N^{-f}`$, independent of $`c`$. It cancels the $`N^{-f}`$ from the real $`z`$-column in each row. With $`q=\rho(\rho+k)`$, $`\nu=\#\bar U\,N^{-kf} V_f^{-q}\lvert D_E\rvert^{\rho/4}/\Lambda`$, where $`\Lambda=\prod_{v,a}s_{v,a}^{2(k+2(\rho-a))}`$. [Finite determinant][det] · [Row covolumes][rowvol] · [Cutoff integral][cut]. | One scalar for every class and every $`y`$, with Lebesgue-coordinate Haar. The raw block is $`\nu M_\gamma`$. The standard operator divides by $`\nu`$ and takes entrywise conjugation. |
| One-vector mass | Use the standard definite genus, probability measure on the unitary quotient before the weighted class sum, self-dual finite vector measure $`V_f=(2/\mathrm{rd}_E)^f`$, and the codifferent of volume 1 in the self-adjoint frequency. Norm-one complements are standard locally. The normalized finite density differs from 1 by at most $`2^{-u-1}`$ under the rank and place hypotheses. [Liu B.30–31][siegel] · [Exact mass identity and density tail][mass]. | Each adjacent log mass ratio has error $`2/2^\rho`$. The same budget, including $`4f/N`$ for the index correction, controls the frame mean. |
| Moments and ratio | $`D_X=n_Xd`$, $`D_{\rm id}=\#\bar R_0D_X`$, $`D_{\rm main}=D_X^2/(D\operatorname{mass}_r)`$. The exact ratio cancels $`\#\bar H`$ once. In logs the $`W_v`$ terms cancel and only $`f\log((k-1)!)`$ survives the factorial subtraction. Formal error $`kf\log b/4`$, with $`M\ge b^{19}`$, gives $`b^{11kf}\le D_{\rm main}/D_{\rm id}\le(M/b^6)^{kf}`$. The sharper author estimate uses $`M\ge b^{20}`$ and its own error derivation. [Definitions][moments] · [Weyl factors][degree] · [Ratio][ratio]. | Step 26 uses the upper endpoint on the one-prime agreement set. The lower endpoint converts errors proportional to $`D_{\rm id}`$ in the later fixer moments. |
| Filling admissibility | Source level, reduction surjectivity, $`\lvert\varpi_v\rvert\le b`$, $`1\le\lvert\kappa_v\rvert\le b^{23}`$, $`N\le b^{60n}`$, both moment comparisons, $`d\le b^{2kf}`$, index at least $`(N^k/b)^f`$, and the scaled Siegel inequality. The two frame means and the scaled Siegel bound use $`1+b^{-9}`$. [Standing hypotheses][standing] · [Frame products][frame] · [Scaled constant][scale-siegel]. | The scaled constant carries $`\nu^2`$ in raw open-cell estimates. The eventual normalized Step 16 factor $`1+9b^{-4}`$ uses additional work. |

The finite split pairs above $`p_0,p_1`$ set the level and character. The
pairs above $`N`$ produce the lattice index. They have different roles.
Use $`\nu^2`$ when taking squared raw block norms. In Step 26 the fitted
Petersson identity also has $`\operatorname{vol}(J)`$, which is absorbed when
the Poincaré map is normalized. The global full-to-cut estimate, orbit bounds
and bad-type estimates have separate proofs. [Step 26][step26] · [Step 16][step16].

[datum]: milestone-02-field-places-levels.md
[fields]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L482-L514
[level-window]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/LevelAndTwists.lean#L194-L235
[phase]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/BesselLevelStructure.lean#L237-L301
[char]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L729-L737
[liu25]: https://hexagonmath.org/pdf/2611.01236v1#page=176
[both]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/BesselLevelStructure.lean#L510-L659
[admissible]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FillingAdmissible.lean#L743-L781
[basis]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/Basic.lean#L605-L652
[middle]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Climbing.lean#L389-L468
[index]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FillingAdmissible.lean#L335-L403
[orders]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/ReducedGroups.lean#L318-L360
[red]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/ReducedGroups.lean#L537-L626
[det]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/CutoffIntegral.lean#L178-L201
[rowvol]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/CutoffIntegral.lean#L387-L422
[cut]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/CutoffIntegral.lean#L645-L745
[siegel]: https://hexagonmath.org/pdf/2611.01236v1#page=472
[mass]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/OneVector/SiegelClassSum.lean#L764-L888
[moments]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L465-L491
[degree]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FillingAdmissible.lean#L153-L316
[ratio]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FillingAdmissible.lean#L604-L722
[standing]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L498-L534
[frame]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FrameMass.lean#L210-L352
[scale-siegel]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FillingAdmissible.lean#L517-L586
[step26]: b-amplitude-identity-defect.md
[step16]: b-near-isometry-second-moment.md
