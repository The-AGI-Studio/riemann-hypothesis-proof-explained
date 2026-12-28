# Milestone 20. The height of the inverse lift determinant ratio

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Author draft, 1 December 2026, Toronto. The argument is due to Levent Alpöge working with Claude. Vincent Liu gives the corresponding results in Theorems 36.2 and 36.4 and Proposition 36.5. The proof below starts from the named inputs, including the formal test-form and signed ramified-ratio results. [Liu, §§36.1–36.3][liu36]

## Statement

For every fixed parameter pair $`P`$ and every admissible datum $`D`$ for $`P`$ as specified below, there is a regular family $`(\theta_\iota)_\iota`$ of $`m`$-fold twists. Here $`\iota`$ specifies a rational prime $`\ell`$ and an isomorphism $`\mathbb C\to\overline{\mathbb Q}_\ell`$. Each twist is a weight-zero character of $`U(1)(\mathbb A)`$ with tame part supported on a finite set $`Q`$ disjoint from its conjugate, of norm prime to $`\ell MN`$. Each of its first $`m`$ powers has nontrivial tame part at every place in $`Q`$. Regularity requires that for each stage $`j`$, ramified critical pair $`p`$, and sign $`\varepsilon=\pm1`$, the family $`R_p(\theta_\iota^j,\varepsilon)^{-1}`$ has height at most $`x_1`$. It also requires the two projection estimates of step 2 with a common prime allowance whose finite sums are at most $`\mathcal B`$. The definition permits an allowance sequence per stage. The construction gives the same sequence at every stage. [Tame character and modulus][tame] · [First $`m`$ powers][powers]

The same family satisfies both bounds

```math
h\left(\left(\frac{Z_j(1)}{Z_j(\theta_\iota^j)}\right)_\iota\right)
 \le d_T\left(\frac{faL^4}{m}-kD_{\rm dir}\right)\quad(1\le j\le m),
 \qquad
 h\left(\left(\frac{Z(1)}{Z(\theta_\iota)}\right)_\iota\right)
 \le d_T\left(b+faL^4-mkD_{\rm dir}\right).
```

The assertion $`h((y_\iota)_\iota)\le C`$ means that a single $`H\ne0`$, a real number $`\alpha`$, and nonnegative logarithmic allowances $`u_\ell`$ satisfy $`|\sigma H|\le e^\alpha`$ for every field automorphism $`\sigma`$ of $`\mathbb C`$, $`|Hy_\iota|_\iota\le e^{u_\ell}`$ for every $`\iota`$ over $`\ell`$, and $`\alpha+\sum_{\ell\in T}u_\ell\le C`$ for every finite set $`T`$ of rational primes, including the empty set. This uses the source’s height definition with its finite valuation allowances multiplied by $`\log\ell`$. Multiplying families multiplies their fixed multipliers and adds the bounds. [Height definition and product rule][height] · [Formal family][family] · [Formal stage and chain statements][long]

## Notation

| Here | Meaning across the arguments |
| --- | --- |
| $`x,x_1,b,L,a,f`$ | Prime-sum length, larger cutoff, weight scale, $`L=\log b`$, long order $`a=xb`$, and number of infinite places of $`E`$. Natural and real casts of the scales agree. $`L(z,\chi)`$ denotes a Hecke value. |
| $`m,r,k,t,d_T`$ | Number of stages, rank of the Hermitian space $`W_j`$ of stage good forms, rank $`k=r+1-m`$ of the initial space of the chain, $`t=5r`$, and the complex dimension of the chain source of target forms. Each good-form space and each injective good-lift range also has dimension $`d_T`$. The field parameter $`d`$ is a prime and the rank $`2z`$ of a main-pair lift is a separate number. |
| $`v=\theta_\iota^j,\ \mathcal N(v)`$ | Stage power and norm of its auxiliary modulus. The formal one-lift determinant takes the full twist and $`j`$ as arguments and applies the power itself. Stages start at 1. Interstage quotient blocks use $`j-i`$. |
| $`\Gamma_j(v),\rho_j(v),R_p(v,\varepsilon),R_*(v)`$ | $`\rho_j(v)=\Gamma_j(v)/\Gamma_j(1)`$ compares full stage Hecke products. For $`p=(\nu,z)`$, $`R_p(v,\varepsilon)=\lvert L(z,(\nu v^\varepsilon)^{-1})\rvert/\lvert L(z,\nu^{-1})\rvert`$, with ordinary complex moduli before applying $`\iota`$. Chosen places and their conjugates are omitted on both sides. Auxiliary places and their conjugates are also omitted from the numerator. $`R_*(v)=R_{p_*}(v,+1)`$ uses the rank-four auxiliary pair called $`q_2`$ in the test-form argument. Here $`q_2`$ denotes the field-level modulus. |
| $`Z_j(v),Z(\theta),\Delta_j(v),P_{j,v},\mathscr C_{j,\iota}`$ | The first two are Gram determinants $`\det(u^*u)`$ for the good one-lift and the whole chain. They are the squares of the formal norm determinants. $`P_{j,v}`$ projects onto the good-lift range and $`\Delta_j(v)`$ is the determinant of the compressed operator there. $`P_\phi`$ projects onto a rank-one lift line. $`\mathscr C_{j,\iota}`$ is the full-space clearing operator, denoted $`\Lambda`$ in the joined chapter; here $`\Lambda(n)`$ denotes von Mangoldt’s function. |
| $`\phi_v,a_M,V,J_0`$ | Normalized rank-one lift, complex image of $`\pi_M=\overline{D.\mathrm{piMBar}}`$, vacuum scale, and jet scale. The joined chapter calls $`D.\mathrm{piMBar}`$ itself $`\pi_M`$ and then bars it. Use $`a_M`$ in both the Taylor scalar and the normalized lift. The Hermitian product is conjugate linear in its first slot and $`\Vert u\Vert ^2=\langle u,u\rangle`$. |
| $`\iota,\iota^c,\sigma,\sigma^\#`$ | $`\vert z\vert _\iota=\ell^{-v_\ell(\iota z)}`$, with $`v_\ell(\ell)=1`$. For local testing use $`\iota`$ or $`\iota^c=\iota\circ c`$, followed by the isometric inclusion into $`\mathbb C_\ell`$, with $`c`$ complex conjugation. For a complex automorphism $`\sigma`$, read the first Hermitian slot at $`\sigma^\#=c\circ\sigma\circ c`$, the second at $`\sigma`$. Output conjugation $`c\circ\sigma`$ for reducing to an automorphism fixing $`K`$ is a separate operation. |
| $`A,\mathcal B,e'_\ell,\beta_\ell,\gamma_\ell`$ | $`A=fmbL^2,\ \mathcal B=faL^3/(mk)`$. The twist error $`e'_\ell`$, raw clearing exponent $`\beta_\ell`$, and rank-one class valuation $`v_\ell(H_1)`$ are in valuation units. $`\gamma_\ell=(\beta_\ell+v_\ell(H_1))\log\ell`$ is logarithmic. |
| $`I_\infty,I_{\rm fin},S_\ell,D_{\rm dir}`$ | $`I_\infty=\sum_\tau s_\infty(\kappa(\tau))`$, $`I_{\rm fin}=\sum_\tau s_{\rm fin}(\kappa(\tau),\tau)`$, $`S_\ell=\mathrm{localPrimeSumTotal}(\ell)`$, and $`D_{\rm dir}=I_\infty-I_{\rm fin}`$. The chain’s main amount is $`mkD_{\rm dir}`$. These sums use reference weight $`\kappa`$, while the lift character uses stage weight $`\kappa_j`$. |

The jet size is $`s_\infty(h)=\log(h!)+h\log(M/\Omega)`$ for the period constant $`\Omega`$ of the datum. The finite sum is

```math
s_{\rm fin}(y,\tau)=\sum_{1\le n\le a}
 \Lambda(n)(1-\chi_K(n))\bigl(y/n-\kappa(\operatorname{placeOfInt}(-n)\tau)\bigr)_+ .
```

Here $`\Lambda`$ is von Mangoldt’s function, $`\chi_K`$ the quadratic character of $`K`$, and $`u_+=\max(u,0)`$. The action uses the class of $`-n`$, with the identity place used when $`n`$ is not prime to $`q_1`$. [Jet and finite-prime definitions][jet] · [Stage powers][powers] · [Gram determinants][gram] · [Hecke ratio][ratio]

## Common admissible data

Fix a positive multiple $`q_0`$ of $`18480`$ and a prime $`d\equiv q_0/2-1\pmod{q_0}`$, giving $`P=(q_0,d)`$ and $`K=\mathbb Q(\sqrt{-d})`$. The hypotheses are the full data conditions of the pinned source. [Parameters][parameters] · [Data clauses and sparsity][data] · [Liu, Definition 8.7][liu-data]

- The positive integers $`x,x_1,b`$ agree with the exponentials of their real logarithms. For the parameter constant $`C_P`$, require $`\log L\ge10^{12}C_P,\ L^{100}\le x,\ x^{10^6}\le x_1,\ x_1^{10^6}\le b,\ (\log x_1)^6\le L`$. The constant is the sum of the bound for the vacuum conjugates, $`2d+6+q_0`$, the absolute Chowla–Selberg constant and the sum of the absolute logarithms of the moduli of the $`q_0`$-cyclotomic derivative at primitive roots.
- The positive-exponent powers $`m`$ of 2 and $`r`$ of 3 lie in $`[\sqrt x,2\sqrt x]`$ and $`[x^5,3x^5]`$. The tower exponent $`s`$ satisfies $`2^s=m^{22}`$ and $`s\le32\log x`$. Write $`T(s)=3l_0(s)2^s`$, with $`l_0(s)`$ the least power of 3 strictly above $`27s`$, $`q_1=q_0T(s)`$, $`q_2=(q_0d)^{s+6}`$, and $`E=K(\zeta_{q_1})`$. Require $`q_1x_1\mid b`$.
- The set $`\Phi_b`$ contains infinite places of class $`-1`$ modulo $`q_0`$, with $`\#\Phi_b\,L\ge T(s)`$. For each prime $`\ell\le kt`$ and $`0<i<j<l_0(s)`$, no three members $`\xi,\tau,\eta`$ of $`\Phi_b`$, with repetitions permitted, have $`\tau/\xi\equiv\pm\ell^i`$ and $`\eta/\xi\equiv\pm\ell^j`$ modulo the part of $`q_1`$ prime to $`\ell`$. The signs are independent. Set $`\kappa=b`$ on $`\Phi_b`$, $`\kappa=a/x_1`$ off it, and $`\kappa_j=\kappa+(j+\tfrac12)2r^8`$.
- The principal level is $`M=p_0p_1`$, with distinct primes $`p_0,p_1`$ in $`[b^{10},b^{11}]`$ congruent to 1 modulo $`q_2^2`$. The datum includes $`\overline{\pi_M}\in\mathcal O_K`$ with $`\overline{\pi_M}\pi_M=M`$. The prime $`N\equiv1\pmod{q_2^2}`$ satisfies $`\log N_-\le\log N\le\log N_-+\sqrt L`$, where $`N_-=\bar\kappa^m(M\,\mathrm{rd}_E/(2\pi))^{m-1}b^{-15/2}`$, $`\bar\kappa`$ is the geometric mean of the weights, and $`\mathrm{rd}_E`$ is the root discriminant. The datum includes $`\pi_N\in\mathcal O_E`$ with $`\pi_N\overline{\pi_N}=N`$.

Constructing a datum with the exact-scale choices belongs to milestone 02. All the spaces, level places, characters and eligible pairs below come from this one fixed $`D`$. A critical pair $`(\nu,z)`$ has $`1\le z\le t`$, negative-weight magnitudes $`w_\nu(\tau)`$ in $`[z,4b]`$, and tame part supported on the chosen places, the prime divisors of $`\pi_M`$ in $`E`$. It is ramified when the tame part is nontrivial at every chosen place. A main pair additionally carries the rank-$`2z`$ witness with blocks $`12,4,4,2z-20`$ and $`z\ge2`$, has $`m<z\le r`$, has tame part $`\omega^j`$ for the prescribed chosen-level residue characters $`\omega`$, and satisfies $`\kappa_j+r-t\le w_\nu\le\kappa_j`$ at each infinite place. The stage counts use the resulting positive even $`m,k`$. [Exact-scale construction][existence] · [Chosen places][chosen] · [Pair predicates][pairs] · [Stage pair count][partition]

## The nine steps

**1. Choose the twist at each identification.** Fix $`\iota`$ over $`\ell`$. Choose untwisted main summands for the finite families indexed by stage and good eigensystem, and by stage and main pair. The simultaneous twisting theorem uses both lists and both signed Stickelberger systems. Its finite Selmer length is strictly below the length of the coefficient ring modulo the common torsion cutoff. Finite coefficients identify with the corresponding torsion of the divisible-coefficient module. An element of larger order would give a cyclic submodule of length equal to the cutoff in that torsion. Transferring the twisted lattices and local conditions yields the required divisible Selmer bound for both lists. This gives one $`\theta_\iota`$ whose auxiliary places avoid the places over $`\ell MN`$ and whose first $`m`$ powers are nontrivial at every auxiliary place. Hence each $`v=\theta_\iota^j`$ has the same modulus norm, a unit at $`\iota`$. Fix these choices before using either projection or either sign. [Simultaneous choice][twist] · [Torsion passage][torsion] · [One-place construction][choice] · [Regular-twist existence trace](c-regular-twist-existence-trace.md)

**2. Clear both projections at that power.** For each $`j,\iota`$, full-space clearing supplies a single operator $`\mathscr C=\mathscr C_{j,\iota}`$ on the good-lift range with $`|\det\mathscr C|_\iota\ge\ell^{-d_T r\beta_\ell}`$. Then $`\mathscr C P_{j,v}u`$ is integral at $`\iota`$ for every input $`u`$ integral there and perpendicular to false lifts at every split $`w`$ outside the conjugate level closure. The false-lift space is the intersection of the $`e_0`$-action image, the kernel of the Hecke polynomial evaluated at the descent pair’s lift root at $`w`$, and the perpendicular complement of the good-lift range. Rank-one clearing uses the trivial eigensystem and the $`X-1`$ idempotent. Each test form is integral at every embedding over $`\ell`$ and perpendicular, at each eligible $`w`$, to the analogous intersection with the kernel of normalized descent. The inverse central class sum, using trivial chosen-level $`U(1)`$ stabilizers, supplies the separate line-perpendicular test and multiplies the projection by the class count $`H_1`$. Division by that count gives $`|\langle P_\phi\Xi,P_\phi\Xi'\rangle|_\iota\le e^{\gamma_\ell}`$ on the unscaled lift line for every pair of test forms. With the same enlarged allowance the full-space determinant is at least $`e^{-d_T r\gamma_\ell}`$. Both bounds concern $`v`$, with their respective integral domains. [Projection hypotheses][denominators] · [Exact test predicates][tests] · [Clearing results][clearing] · [Class sum][central] · [Clearing operator](c-regular-twist-clearing-operator.md)

**3. Sum the allowance over rational primes.** The raw exponent is $`\beta_\ell=\lambda_\ell+(1+2t)e'_\ell+e_\ell+v_\ell(G)`$, with crystalline defect bound $`\lambda_\ell`$, denominator error $`e_\ell`$, chosen group order $`G`$, and $`e'_\ell=(4f+3)r\,v_\ell(G)+2^{-\ell}`$. All the exponents are determined by $`D,\ell`$, and $`H_1`$ by $`D`$. For every positive integer $`n`$, $`\sum_{\ell\in T}v_\ell(n)\log\ell\le\log n`$ on a finite set of distinct primes. The other term satisfies $`\sum_{\ell\in T}2^{-\ell}\log\ell\le\sum_{u\ge1}u2^{-u}=2`$. The formal budget applies those bounds to exactly $`(\beta_\ell+v_\ell(H_1))\log\ell`$, with the scale $`\mathcal B=faL^3/(mk)`$. In the joined calculation the defect contributes less than $`\mathcal B/2`$, and the remaining terms total at most $`6x^{4000}<\mathcal B/2`$. Each rational prime is counted once even if the twist varies among its identifications. This gives the denominator part of regularity. Step 6 supplies the small-ratio part for the same family. [Raw exponents][exponents] · [Prime budget][budget] · [Regularity definition][regular] · [Joined budget](c-regular-family-height.md#add-the-allowances-over-rational-primes)

**4. Compress the comparison operator.** For the good lift $`u_v`$, the comparison theorem gives $`\rho_j(v)\ne0`$ and $`u_v^*U_vu_v=\rho_j(v)U_j^\circ`$, with $`U_j^\circ`$ positive definite and independent of $`v`$. The gluing argument obtains nonvanishing of its common-map scalar from spanning before division. Since $`\ell\nmid\mathcal N(v)`$, $`U_v`$ preserves integrality at $`\iota`$, and its image on the good-lift range is perpendicular to the full-space false lifts in step 2. Thus $`\mathscr C P_{j,v}U_v`$ preserves integral lifts. Maximal integral scaling of each eigenvector puts its eigenvalue in the unit ball, yielding $`|\Delta_j(v)|_\iota\le e^{d_T r\gamma_\ell}`$ by dividing the determinant bound by $`|\det\mathscr C|_\iota`$. At twist 1 the cited conjugated projection bound and the operator bound $`e^{6A}`$ for squared norms give $`|\sigma\Delta_j(1)|\le e^{3d_T A}`$. In the operator estimate the mixed Cauchy–Schwarz bound uses the product of the first norm at $`\sigma^\#`$ and the second at $`\sigma`$. Taking determinants gives $`Z_j(v)\Delta_j(v)=\det(U_j^\circ)\rho_j(v)^{d_T}`$. Both compressions are nonzero, and

```math
\frac{Z_j(1)}{Z_j(v)}=\frac{\Delta_j(v)}{\Delta_j(1)}\,\rho_j(v)^{-d_T}.
```

The compression quotient has multiplier $`\Delta_j(1)`$ and height at most $`d_T(3A+r\mathcal B)`$. The remaining factor is the inverse Hecke product to the power $`d_T`$. [Comparison properties][comparison] · [Mixed norm estimate][mixed] · [Compression lemmas][compression] · [Comparison operator](c-regular-twist-comparison-operator.md)

**5. Take the untwisted squared norm for one main pair.** Fix $`j,p=(\nu,z)`$ and its rank witness before varying $`\iota`$. The normalized untwisted squared norm $`P_1=\|\phi_1\|^2`$ is a constant family. In the formal theorem the empty-row norm $`Q_1`$ is taken at the same rank and at the same complex automorphism fixing $`K`$, so the rank constant cancels. The multiplier $`N_qQ_1/P_1`$, with $`N_q=G\,\mathrm{denomBound}(q)^2`$ for the empty-row pair $`q`$, leaves $`N_qQ_1`$ integral at every $`\iota`$. The scale bound $`x^{33}+8f\le\mathcal B`$ gives the archimedean bound $`\mathcal B-I_\infty`$ on its log modulus, extended to every $`\sigma`$ by output conjugation. Pass this squared norm, with zero finite cost and its negative jet term, to step 7. [Untwisted norm theorem][untwisted] · [All-place integrality][integrality] · [Untwisted squared norm](c-untwisted-squared-norm.md)

**6. Use the signed ramified reciprocals.** For fixed $`j,p,\varepsilon`$ with $`p`$ ramified, apply the formal signed estimate from step 1 at every $`\iota`$ to $`R_p(v,\varepsilon)^{-1}`$. With $`H=1,\alpha=0`$, the local bounds $`e^{e'_\ell\log\ell}`$ give height at most $`x_1`$ by their finite prime sum. This completes regularity. The three ramified exchange blocks have lengths $`7m/2,m,m/2`$ and signs $`+1,+1,-1`$. The squared reciprocal product costs $`(7m+2m+m)x_1=10mx_1`$. The formal empty-row construction at rank four with the chosen-level character gives the ramified pair $`p_*`$. Its $`R_*^{-2}`$ costs $`2x_1`$ inside each main pair in step 7. Every rational power of $`\mathcal N(v)`$ has local norm one because raising to the denominator of the exponent gives an integer power of a unit. [Signed estimate and finite sum][family] · [Exchanges][exchanges] · [Rank-four input][main] · [Stage partition][partition]

**7. Apply the two tests to the same lift line.** For $`j,p,p_*`$ the formal test theorem first fixes $`c_0\ne0`$ with $`|\sigma c_0|\le e^\mathcal B`$ after the scale bound. At each $`\iota`$ choose separate test witnesses $`\Xi,\Xi'`$ by applying it at $`\iota`$ and $`\iota^c`$ to the same $`v=\theta_\iota^j`$. Both have the all-embedding and all-split-place properties of step 2. Hermitian symmetry and the reality of $`R_*(v)`$ give, for $`J_v=\langle\Xi,\phi_v\rangle\langle\phi_v,\Xi'\rangle`$,

```math
|J_v|_\iota\ge |c_0\overline{c_0}R_*(v)^2|_\iota\,\ell^{-2S_\ell}>0 .
```

The normalized lift is the unscaled lift with the same rank witness and $`v`$ multiplied by $`V^{2z}(a_MJ_0)^{\sum_\tau(p.\mathrm{negWeight}(\tau)-z)}`$. Nonvanishing makes their lines equal. The projection pairing is $`J_v/\|\phi_v\|^2`$, so the formal Hecke identity becomes

```math
R_p(v,+1)^{-1}=\mathcal N(v)^{2z-1}\,
 \|\phi_1\|^2\,\frac{J_v}{\|\phi_v\|^2}\,R_*(v)^{-2}\,\frac{R_*(v)^2}{J_v}.
```

After the modulus unit, the four height costs are $`\mathcal B-I_\infty,\ \mathcal B,\ 2x_1,\ 2\mathcal B+I_{\rm fin}`$. The last uses $`H=c_0\overline{c_0}`$, the bound on $`c_0`$ at both $`\sigma`$ and $`\sigma\circ c`$, and $`\sum_{\ell\in T}2S_\ell\log\ell\le I_{\rm fin}`$. The sum is $`4\mathcal B+2x_1-D_{\rm dir}\le6\mathcal B-D_{\rm dir}`$, since $`x_1\le\mathcal B`$. This is the cost of one main reciprocal before squaring. [Formal test theorem][test-bound] · [Lift normalization][normalization] · [Prime-sum comparison][prime-sum] · [Formal main-pair ratio theorem][main]

**8. Multiply the inverse stage factors.** With $`j`$ fixed, the formal factorization fixes the pairs, signs and modulus exponent before $`v`$ varies. The ordinary main block occupies $`7m/2<z\le7m/2+k/2`$. Inverting $`\rho_j(v)`$ gives a modulus unit times the product of $`k/2`$ squared main reciprocals and $`5m`$ squared ramified reciprocals, of height at most $`k(6\mathcal B-D_{\rm dir})+10mx_1`$. Raise to $`d_T`$ and add the compression cost. The result is

```math
d_T\bigl(3A+(r+6k)\mathcal B+10mx_1-kD_{\rm dir}\bigr)
 \le d_T\bigl(faL^4/m-kD_{\rm dir}\bigr).
```

Dividing the three positive costs by $`kL\mathcal B=faL^4/m`$ bounds them by $`12/L^2,\ 8/L,\ 40/L^4`$, using $`m^2\le4x,\ r\le2k,\ x_1\le b,\ f\ge1`$. Their sum is less than one for $`L\ge16`$. This supplies the stage assertion at the original family for every $`j`$. [Stage factorization][partition] · [One-lift height][stage] · [Liu, Theorem 36.4][liu36]

**9. Multiply the $`m`$ stages and the interstage quotients.** The formal chain identity supplies positive Gram determinants and an integer $`e`$ independent of the twist. Its inverse form is

```math
\frac{Z(1)}{Z(\theta_\iota)}=
 \left(\mathcal N(\theta_\iota)^{e/2}
       \prod_{1\le i<j\le m}\mathrm{quotientRatio}_{i,j}(\theta_\iota)\right)^{-d_T}
 \prod_{j=1}^m \frac{Z_j(1)}{Z_j(\theta_\iota^j)} .
```

For each $`i<j`$, the untwisted character quotient is the $`j`$-th over the $`i`$-th. Its $`t`$ Hecke ratios are ramified at the permissible power $`\theta_\iota^{j-i}`$. The reciprocal scalar inside the power $`d_T`$ costs at most $`m^2t x_1\le b`$, with zero cost for the modulus. The $`m`$ stages give $`d_T(faL^4-mkD_{\rm dir})`$, and adding $`d_Tb`$ proves the chain assertion. Theorem C uses this inverse quotient. The later basis completion uses turn ratios on $`0\le i,j<m`$ with the separate squared cost $`2m^2t x_1\le b`$. [Quotient character and power][quotient] · [Chain determinant identity][chain] · [Inverse height and completion][long] · [Liu, Proposition 36.5][liu-chain]

## One local calculation

Take $`\ell=2,\ m=2,\ r=27,\ k=26,\ d_T=2,\ t=135`$. This is a model with prescribed rational scalars. A tame character of order four on $`\mathbb F_5^\times`$ has first and second powers of orders four and two, both with odd modulus norm 5. This illustrates the power and modulus check of step 1. The construction of admissible global data, the Selmer length, actual Hecke values and global height bounds lie outside the example.

In steps 2–4 take $`\gamma_2=\log2`$ for both stages and both identification labels. Set $`\mathscr C=2^{27}I_2`$ and the twisted compression to $`2^{-27}I_2`$. Their product is $`I_2`$, $`|\det\mathscr C|_2=2^{-54}=e^{-d_T r\gamma_2}`$, and $`|\Delta_j(v)|_2=2^{54}`$. On the rank-one line a projected pairing $`1/2`$ has norm 2. Its product with a class count $`H_1=2`$ has norm one. Counting the rational prime once gives $`\log2`$ in the finite sum. With $`\Delta_j(1)=2`$, the multiplier for the compression quotient recovers $`\Delta_j(v)=2^{-54}`$.

In steps 5–7 put $`\|\phi_1\|^2=12`$, with multiplier $`3/4`$ giving integral product 9. Take $`\|\phi_v\|^2=2,\ J_v=1,\ c_0=1,\ S_2=1,\ R_*(v)=1/2`$. The two-test lower bound is $`4/4=1`$, and the projection pairing is $`J_v/\|\phi_v\|^2=1/2`$ as above. The auxiliary square is $`R_*^{-2}=4`$. At the point $`z=11`$ in the main block, the four factors give $`12\cdot(1/2)\cdot4\cdot(1/4)=6`$, so the main reciprocal is $`6\cdot5^{21}`$ after the modulus factor.

In step 8 give the other twelve main reciprocals value 1. Use nine positive ramified reciprocals equal to 1 and one negative ramified reciprocal equal to 2 at each stage. The negative factor passes the local allowance $`2^{1/4}`$ because $`|2|_2=1/2`$. The direct modulus exponent is $`20^2+2^2+1^2=405`$ from the three exchange endpoints. The inverse Hecke product is $`5^{-405}(6\cdot5^{21}\cdot2)^2=144/5^{363}`$. Thus the inverse Gram quotient is $`2^{-55}(144/5^{363})^2=81/(2^{47}5^{726})`$, of norm $`2^{47}`$. For step 9 use the first power in the single interstage block, with one of the 135 reciprocals equal to 2 and the rest equal to 1. At chain modulus exponent zero, the inverse chain quotient is $`4(81/(2^{47}5^{726}))^2`$, of norm $`2^{92}`$.

Reverse just the negative-stage reciprocal to $`1/2`$. Its local norm becomes $`2>2^{1/4}`$. The inverse stage Hecke product becomes $`9/5^{363}`$, and the inverse Gram quotient becomes $`81/(2^{55}5^{726})`$, of norm $`2^{55}`$. The other inputs have the same values in both calculations.

[pairs]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/FitTwists.lean#L97-L147
[chosen]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Field/ChosenPlaces.lean#L60-L68
[parameters]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L58-L74
[data]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L42-L165
[existence]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L552-L647
[jet]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L218-L259
[gram]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/NormOfChain.lean#L71-L112
[ratio]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/FitTwists.lean#L55-L80
[tame]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/LevelAndTwists.lean#L255-L283
[powers]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/LevelAndTwists.lean#L331-L389
[height]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/Heights.lean#L38-L168
[twist]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/Selmer/TwistingTheorem.lean#L370-L449
[torsion]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/Selmer/Line.lean#L62-L94
[choice]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L475-L512
[family]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L514-L535
[denominators]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/FitTwists.lean#L153-L204
[tests]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/TestedForms.lean#L369-L400
[clearing]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L415-L464
[central]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/CentralAction.lean#L263-L344
[exponents]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/TraceRelations.lean#L66-L155
[budget]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L65-L256
[regular]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/FitTwists.lean#L214-L231
[comparison]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L554-L586
[mixed]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L485-L512
[compression]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L599-L714
[untwisted]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/AlgebraicPartSize.lean#L461-L521
[integrality]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/AlgebraicPartIntegrality.lean#L222-L259
[exchanges]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ThreeExchanges.lean#L86-L174
[test-bound]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L690-L718
[normalization]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/CharacterLiftNorm.lean#L70-L108
[main]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L860-L964
[prime-sum]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/Estimates.lean#L148-L169
[partition]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L1025-L1087
[stage]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L729-L779
[quotient]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/Moduli.lean#L287-L318
[chain]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/NormOfChain.lean#L392-L446
[long]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L108-L204
[liu-data]: https://hexagonmath.org/pdf/2611.01236v1#page=30
[liu36]: https://hexagonmath.org/pdf/2611.01236v1#page=356
[liu-chain]: https://hexagonmath.org/pdf/2611.01236v1#page=357
