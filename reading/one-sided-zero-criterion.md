# A one-sided prime bound and the zeros of Dirichlet \(L\)-functions

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

## Abstract

Vincent Liu’s preprint proves the one-sided zero criterion by the same route in Theorem 5.7. This expanded account shows how an upper bound on a weighted prime-power remainder excludes zeros of Dirichlet $`L`$-functions to the right of a given line. We compute the transform and its residues, then choose an auxiliary prime so that the twisted functions cannot cancel the residue of a proposed zero. The sign on the real axis makes the positive Laplace transform extend across any putative real boundary of convergence. The final corollary deduces the zeta statement from a separate arithmetic prime bound used by citation. [Liu, §5.3](https://hexagonmath.org/pdf/2611.01236v1#page=20)

This exposition was written with AI assistance for The Million Dollar AI Studio Ltd. It gives a written proof of a criterion in Levent Alpöge’s argument developed with Claude. The final corollary assumes the arithmetic bound. No human mathematician has reviewed this exposition.

## 1. Definitions and statement

The transform and residues appear in Liu’s Lemma 4.5 and Proposition 4.9, the prime selection in Theorem 5.6 and Appendix B.6, and the positive-transform argument in Proposition 5.5. Rubinstein gives the one-sided argument and prime selection in Theorems 3.2 and 4.1 of his shorter outline. We follow this route and give the intermediate calculations. [Liu’s preprint](https://hexagonmath.org/pdf/2611.01236v1#page=17) · [Rubinstein’s outline](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf)

Let $`q\ge1`$ be an integer and $`d`$ an odd prime not dividing it. Write $`\varphi(q)`$ for the number of units modulo $`q`$, $`\chi_d(n)=(n/d)`$ for the Legendre symbol, and $`\Lambda(n)=\log p`$ for $`n=p^k`$, $`k\ge1`$, with value zero at other positive integers. A Dirichlet character is a character of the group of units, extended by zero on nonunits. The principal character has value one on every unit. For a character $`\xi`$ put

```math
E_\xi(s)=
 \begin{cases}
 (s-1)L(s,\xi),&\xi\text{ principal},\\
 L(s,\xi),&\xi\text{ nonprincipal}.
 \end{cases}
```

Each $`E_\xi`$ is holomorphic for $`\operatorname{Re}s>0`$ and nonzero for $`\operatorname{Re}s>1`$ by the Euler product. At $`s=1`$ its analytic value for the principal character modulo $`Q`$ is $`\prod_{p\mid Q}(1-p^{-1})=\varphi(Q)/Q`$, since the residue of $`\zeta(s)`$ there is one. For a nonprincipal character, $`E_\xi(1)\ne0`$ by Dirichlet’s nonvanishing theorem. View the twist $`\xi\chi_d`$ as a character modulo $`qd`$. To see it is nonprincipal, choose an integer that is 1 modulo $`q`$ and a nonsquare unit modulo $`d`$, using the Chinese remainder theorem.

For $`\xi\bmod q`$, use $`E_{\xi\chi_d}`$ at modulus $`qd`$. Write

```math
G_{q,d}(s)=\frac{1}{\varphi(q)}
 \left(\sum_{\xi\bmod q}
 \left(\frac{E'_{\xi\chi_d}(s)}{E_{\xi\chi_d}(s)}
       -\frac{E'_\xi(s)}{E_\xi(s)}\right)-1\right).
```

The value $`c_{q,d}=G_{q,d}(1)`$ is real. Indeed, for real $`s`$ near 1 the characters $`\xi,\bar\xi`$ pair conjugate terms, and the twist character is real. Define

```math
\lambda_{q,d}(n)=\mathbf 1_{n\equiv1\bmod q}\Lambda(n)(1-\chi_d(n)),\qquad
 R_{q,d}(x)=\sum_{n\le x}\lambda_{q,d}(n)(1/n-1/x)
             -\frac{\log x}{\varphi(q)}-c_{q,d}.
```

The weighted prime number theorem identifies $`c_{q,d}`$ as the unique constant that makes $`R_{q,d}(x)\to0`$. Our proof of the criterion uses the formula $`c_{q,d}=G_{q,d}(1)`$; it does not require a decay conclusion from the prime number theorem. Coprimality is important: if $`d\mid q`$, every integer congruent to 1 modulo $`q`$ is a square unit modulo $`d`$, so the weights are all zero and no finite constant makes the remainder tend to zero. [Definitions of the weight, logarithmic-derivative mean and centre](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L44-L67) · [Liu, Lemma 4.6](https://hexagonmath.org/pdf/2611.01236v1#page=17) · [Liu, Theorem 6.6](https://hexagonmath.org/pdf/2611.01236v1#page=23)

**Theorem 1 (one-sided criterion).** Let $`8\mid q`$, and let $`a_0`$ be an invertible class modulo $`q`$ with $`a_0\equiv7\bmod8`$. Let $`\beta>1/2`$. Suppose that for every prime $`d\equiv a_0\bmod q`$ there is a threshold $`X_d`$ such that

```math
R_{q,d}(x)\le x^{\beta-1}\qquad(x\ge X_d). \tag{1}
```

Then $`L(\rho,\psi)\ne0`$ for every $`\psi\bmod q`$ and every $`\rho\ne1`$ with $`\operatorname{Re}\rho>\beta`$.

Every prime in the class is odd since $`8\mid q`$ and $`a_0\equiv7\bmod8`$. Each is coprime to $`q`$ since $`a_0`$ is a unit, so the remainder in (1) is defined.

The proof has three parts. We compute the transform, choose a prime for the proposed zero, and use the sign of the residues to get a contradiction. Each $`X_d`$ may depend on $`d`$. A bound on $`\lvert R_{q,d}\rvert`$ would also suffice.

## 2. The transform and its residues

**Lemma 2.** In $`\operatorname{Re}s>2`$, the transform below converges absolutely and is given by

```math
\Phi(s)=\int_0^\infty R_{q,d}(e^v)e^{(1-s)v}\,dv
        =\frac{G_{q,d}(s)/s-c_{q,d}}{s-1}. \tag{2}
```

The expression on the right is meromorphic in $`\operatorname{Re}s>0`$, with at most simple poles. At $`s=1`$ it is holomorphic. At $`z\ne1`$ in this half-plane, the residue is

```math
r(z)=\frac{\sum_{\xi\bmod q}
       \big(\operatorname{ord}_z E_\xi-\operatorname{ord}_z E_{\xi\chi_d}\big)}
            {\varphi(q)\,z(1-z)}, \tag{3}
```

where $`\operatorname{ord}_z`$ is zero if the function has no zero there.

**Proof.** In $`\operatorname{Re}s>1`$, differentiation of the absolutely convergent Euler products gives $`-L'(s,\xi)/L(s,\xi)=\sum_{n\ge1}\Lambda(n)\xi(n)n^{-s}`$. Orthogonality of the characters modulo $`q`$, applied to the difference with its twist, gives

```math
A(s):=\sum_{n\ge1}\lambda_{q,d}(n)n^{-s}
 = G_{q,d}(s)+\frac{1+(s-1)^{-1}}{\varphi(q)}
 = G_{q,d}(s)+\frac{s}{\varphi(q)(s-1)}.
```

The average selects the class $`1\bmod q`$, where the character weights in orthogonality are all one. This is why the untwisted orders in (3) have equal sign. The derivative of $`\log(s-1)`$ for the principal character gives the positive pole term $`(s-1)^{-1}/\varphi(q)`$ in $`A(s)`$. The $`1/\varphi(q)`$ term comes from the constant $`-1`$ in $`G_{q,d}`$.

For each $`n\ge1`$, the kernel from $`v\ge\log n`$ integrates to

```math
\int_{\log n}^\infty (1/n-e^{-v})e^{(1-s)v}\,dv
 =\frac{n^{-s}}{s-1}-\frac{n^{-s}}s
 =\frac{n^{-s}}{s(s-1)}.
```

For $`\sigma=\operatorname{Re}s>2`$, the absolute sum of the corresponding integrals is bounded by a constant depending on $`\sigma`$ times $`\sum_n (1+\log n)n^{-\sigma}`$, since $`0\le\lambda_{q,d}(n)\le2\log n`$. This justifies exchanging integral and sum. The transforms of $`v/\varphi(q)`$ and $`c_{q,d}`$ are $`1/(\varphi(q)(s-1)^2)`$ and $`c_{q,d}/(s-1)`$. The first cancels the pole term of $`A(s)/(s(s-1))`$ and gives (2). The terms in the original remainder are continuous for $`x\ge1`$, because each summand is zero at the point where it enters the sum. The elementary bound $`\sum_{n\le x}(\log n)/n\le(\log x)(1+\log x)`$ for $`x\ge1`$ also gives $`\lvert R_{q,d}(e^v)\rvert=O(e^v)`$ on $`v\ge0`$.

If a holomorphic function $`E`$ has a zero of order $`k`$ at $`z`$, then $`E(s)=(s-z)^kU(s)`$ with $`U(z)\ne0`$. Thus $`E'/E=k/(s-z)+U'/U`$. Insert this into $`G_{q,d}`$ and divide by $`s(s-1)`$ to obtain (3). The change from $`z-1`$ to $`1-z`$ reverses the order of the two terms in its numerator. At 1 the logarithmic derivatives are holomorphic and the numerator of (2) vanishes, so (2) is holomorphic there. $`\square`$

## 3. A prime for which the twists cannot cancel a zero

**Lemma 3.** Under the hypotheses on $`q,a_0,\beta`$ in Theorem 1, for any $`H\ge0`$ there is a prime $`d\equiv a_0\bmod q`$ for which every $`L(s,\xi\chi_d)`$, $`\xi\bmod q`$, is nonzero throughout

```math
\operatorname{Re}s\ge\beta,\qquad |\operatorname{Im}s|\le H. \tag{4}
```

**Proof.** It suffices to take $`1/2<\beta<1`$, since one can enlarge the region by lowering $`\beta`$ if necessary. Write $`\beta=1/2+9\delta`$ with $`\delta>0`$. Call a prime in the class bad if at least one twist has a zero in (4). We bound their number up to $`X`$ by $`O_{q,\delta,H}(X^{1-\delta/2})`$.

For $`j=0,1`$, let $`w_j(t)=t^j e^{-\pi t^2}`$. For a sequence $`c=(c_n)_{n\ge1}`$ with $`|c_n|\le1`$ and $`u>0`$, set

```math
\theta_c(u)=\sqrt u\sum_{n\ge1}c_n w_j(nu),\qquad
 J(c,T)=\int_{1/T}^\infty
          (|\theta_c(u)|+|\theta_{\mu c}(u)|)\frac{du}{u},
 \qquad T\ge1,
```

where $`\mu`$ is the Möbius function. Its value at a squarefree integer with $`r`$ prime factors is $`(-1)^r`$, and it is zero on integers divisible by a prime square. Gaussian decay gives absolute convergence. The Mellin factor of $`w_j`$ is

```math
\gamma_j(s)=\int_0^\infty w_j(t)t^s\frac{dt}{t}
            =\tfrac12\pi^{-(s+j)/2}\Gamma((s+j)/2).
```

For $`\operatorname{Re}s>1`$, termwise integration and $`t=nu`$ give

```math
\begin{split}
 \int_0^\infty\theta_\xi(u)u^{s-1/2}\frac{du}{u}&=\gamma_j(s)L(s,\xi),\\
 \int_0^\infty\theta_{\mu\xi}(u)u^{s-1/2}\frac{du}{u}&=\gamma_j(s)/L(s,\xi).
 \end{split} \tag{5}
```

For the second equation the Euler product gives the reciprocal through the coefficients $`\mu(n)\xi(n)`$. Absolute convergence follows by integrating the absolute values term by term, yielding a constant times $`\sum n^{-\operatorname{Re}s}`$.

**A zero costs a large integral.** Let $`\eta`$ be primitive and nonprincipal of conductor $`k\le T^2`$, and take $`j`$ with $`\eta(-1)=(-1)^j`$. The primitive theta relation in absolute value is

```math
|\theta_\eta(u)|=|\theta_\eta(1/(ku))|. \tag{6}
```

To see the normalization, apply Poisson summation in each class modulo $`k`$ to $`w_j(nu)`$, using $`\widehat w_j(t)=(-i)^j w_j(t)`$ for the Fourier convention $`e^{-2\pi ixt}`$. On summing over the classes with coefficient $`\eta`$, the finite Fourier sum at frequency $`h`$ is $`\overline{\eta}(h)\tau(\eta)`$. For unit $`h`$ this follows by the substitution $`a\mapsto h^{-1}a`$. For nonunit $`h`$ it is zero: the additive phase is constant on multiplication by the units congruent to 1 modulo $`k/\gcd(h,k)`$, and primitivity says that $`\eta`$ is nontrivial on this subgroup. Orthogonality of the finite Fourier transform gives $`\varphi(k)|\tau(\eta)|^2=k\varphi(k)`$. The sum over all integers is twice the sum over positive integers by the choice of parity, and the constant term vanishes. This produces the multiplier $`\tau(\eta)(-i)^j/(ku)`$ for the unnormalized sum at $`1/(ku)`$. Multiplying by $`\sqrt u`$, using $`\lvert\tau(\eta)\rvert=\sqrt k`$ and complex conjugation of the coefficients gives (6).

For this character the first integral of (5) is holomorphic on a neighbourhood of the strip $`1/2\le\operatorname{Re}s\le2`$: (6) turns exponential decay at infinity into rapid decay at zero. It therefore represents $`\gamma_j L`$ there. On $`\operatorname{Re}s=1/2`$, splitting at $`1/\sqrt k`$ and using (6) and $`du/u`$ gives

```math
|\gamma_j(s)L(s,\eta)|\le 2\int_{1/\sqrt k}^\infty|\theta_\eta(u)|\,du/u\le2J(\eta,T).
```

Let $`M_T(s)`$ be the integral on the second line of (5) restricted to $`u\ge1/T`$, and let

```math
P_T(s)=\gamma_j(s)L(s,\eta)M_T(s)-\gamma_j(s)^2.
```

On $`\operatorname{Re}s=1/2`$ we have $`|M_T(s)|\le J(\eta,T)`$. On $`\operatorname{Re}s=2`$, the omitted part of the second integral in (5) has absolute value $`O(T^{-1})`$, uniformly in $`\eta`$ and $`\operatorname{Im}s`$. Indeed $`\lvert w_j(t)\rvert\le C e^{-t}`$ for $`t\ge0`$, so $`|\theta_{\mu\eta}(u)|\le C\sqrt u/(e^u-1)\le C u^{-1/2}`$. Multiplication by $`u^{2-1/2}du/u`$ leaves $`C\,du`$. Also $`\gamma_j L`$ is bounded on the line 2 by its absolutely convergent series and the Mellin bound. Thus $`|P_T(s)|\ll T^{-1}`$ there.

Suppose $`J(\eta,T)\le T^{2\delta}`$. The left boundary bound is then $`O(T^{4\delta})`$: the Mellin integral defining $`\gamma_j`$ gives a uniform bound on the strip. The function $`P_T`$ is bounded on the strip for each fixed $`\eta,T`$, by the absolute integrals at the two edges. The three-lines theorem applies. At real part $`\sigma\ge1/2+9\delta`$ in the strip, the weight of the right boundary is $`\omega=(\sigma-1/2)/(3/2)\ge6\delta`$. The exponent in the bound is $`4\delta(1-\omega)-\omega\le-2\delta`$. At a zero in (4), $`P_T(s)=-\gamma_j(s)^2`$. The Euler product excludes zeros for $`\sigma>1`$, so the zero lies in the compact rectangle $`1/2\le\sigma\le1,\ |\operatorname{Im}s|\le H`$. The gamma factor is continuous and nonzero there, so it has a positive lower bound, uniform also over the two choices of parity. The left boundary bound is $`2T^{4\delta}+\gamma_j(1/2)^2`$ and the right boundary bound is $`C_j/T`$, with $`C_j`$ independent of the character and conductor. Taking the larger constant over the two parities gives a common threshold $`T_0(\delta,H)`$. For $`T\ge T_0(\delta,H)`$, a zero of any primitive nonprincipal character of conductor at most $`T^2`$ in (4) therefore forces $`J(\eta,T)>T^{2\delta}`$.

**The sum of these costs is bounded.** Write $`n_o=n/2^{v_2(n)}`$ for the odd part, and take any sequence $`|b_n|\le1`$. For integer $`1\le v\le T^2`$ put $`c_v(n)=b_n(-v/n_o)`$, with the Jacobi symbol in the odd denominator and value 1 for denominator 1. Expanding $`\sum_{v\le T^2}|\theta_{c_v}(u)|^2`$ gives the weight
$`u\,w_j(nu)w_j(mu)`$ times a coefficient of magnitude at most $`\big|\sum_{v\le T^2}(-v/(nm)_o)\big|`$.
If $`(nm)_o`$ is a square, bound that sum by $`T^2`$. Use
$`\lvert w_j(t)\rvert\ll_\delta t^{-1/2-\delta}`$ to bound the total from those pairs by

```math
C T^2 u^{-2\delta}\sum_{(nm)_o\ {\rm square}}(nm)^{-1/2-\delta}.
```

The sum is finite: for some $`e\in\{1,2\}`$, $`enm`$ is a square, so $`en=AB^2`$ and $`m=AC^2`$ with $`A`$ squarefree. For each $`e`$, the bound is a constant times $`\sum_{A,B,C}(ABC)^{-1-2\delta}`$.

Otherwise put $`h=(nm)_o`$. Then $`(-v/h)=(-1/h)(v/h)`$, where $`v\mapsto(v/h)`$ is a Dirichlet character modulo $`h`$ and $`(-1/h)`$ is a constant sign. Some prime divides $`h`$ to an odd power. The Chinese remainder theorem gives a $`v`$ that is a nonsquare unit at that prime and 1 modulo every other prime dividing $`h`$. Its character value is $`-1`$, so the character is nonprincipal. Pólya–Vinogradov for all nonprincipal characters, including imprimitive ones, bounds the partial sum by $`O(\sqrt h\log(2h))`$. Since $`h\le nm`$, this is $`O_\delta((nm)^{1/2+\delta/2})`$. [Montgomery–Vaughan, Theorem 9.18](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI.html)

Use $`\lvert w_j(t)\rvert\ll_\delta t^{-3/2-\delta}`$. The weight for each pair is $`O_\delta(u^{-2-2\delta}(nm)^{-1-\delta/2})`$. This sum is finite, and $`u^{-2}\le T^2`$ for $`u\ge1/T`$. Both parts give an upper bound $`C_\delta T^2u^{-2\delta}`$ for the sum of squares. Cauchy–Schwarz gives $`\sum_v|\theta_{c_v}(u)|\ll_\delta T^2u^{-\delta}`$. Integration from $`1/T`$ gives $`O_\delta(T^{2+\delta})`$. The bound holds with $`\mu(n)b_n`$ as well, so

```math
\sum_{1\le v\le T^2}J(c_v,T)\ll_\delta T^{2+\delta}. \tag{7}
```

**There are too few bad primes to fill the class.** For each character modulo $`q`$ take the primitive character $`\psi`$ of conductor $`M\mid q`$ inducing it. The twist $`\eta=\psi\chi_d`$ is primitive of conductor $`Md`$ by coprimality. Passing to modulus $`qd`$ multiplies $`L(s,\eta)`$ by the factors $`1-\eta(p)p^{-s}`$ for $`p\mid qd`$ with $`p\nmid Md`$. They are nonzero for $`\operatorname{Re}s>0`$, since $`|\eta(p)p^{-s}|<1`$. Thus a bad prime gives a zero for at least one primitive twist. For fixed $`\psi`$, the parity of $`\psi\chi_d`$ is the same for all $`d`$ in the class because $`\chi_d(-1)=-1`$. For odd $`n`$, Jacobi reciprocity with $`d\equiv3\bmod4`$ gives $`(n/d)=(-1)^{(n-1)/2}(d/n)=(-d/n)`$. For $`n=2^u n_o`$, the factor $`(2/d)^u`$ is one because $`d\equiv7\bmod8`$. Thus $`(n/d)=(-d/n_o)`$, with both sides zero if $`d\mid n`$. Equation (7) applies with $`b_n=\psi(n)`$.

Take $`T=\sqrt{qX}`$ with $`X\ge\max(1,T_0(\delta,H)^2/q)`$. Every $`d\le X`$ then has $`Md\le T^2`$, with the same choice of threshold for all twists. Divide (7) by $`T^{2\delta}`$, the cost of each bad prime for this character. There are $`O(T^{2-\delta})`$ such primes per $`\psi`$, and summing over the finitely many characters gives the claimed $`O(X^{1-\delta/2})`$ bound. In dyadic intervals $`2^h\le d<2^{h+1}`$, the contribution of bad primes to $`\sum_d(\log d)/d`$ is $`O((h+1)2^{-h\delta/2})`$, which is summable. In contrast, the sum over all primes of the invertible class diverges. For completeness, character orthogonality in the logarithms of the Euler products gives

```math
\sum_{d\equiv a_0\bmod q\atop d\ {\rm prime}}d^{-\sigma}
 =\frac1{\varphi(q)}\log\frac1{\sigma-1}+O_q(1)\quad(\sigma\downarrow1).
```

The terms of prime-power degree at least two are bounded uniformly by a convergent series, and the logs of the nonprincipal $`L`$-functions are bounded along the real interval by their nonzero analytic values at 1. The principal logarithm contributes the displayed divergence. By monotone convergence the sum of $`1/d`$, and therefore of $`(\log d)/d`$, diverges. Some prime is good. This argument uses existence and gives no numerical bound for the first such prime. $`\square`$

## 4. The real boundary of a positive Laplace transform

**Lemma 4 (Landau’s argument with residues).** Let $`R(e^v)`$ be continuous for $`v\ge0`$, of size $`O(e^v)`$, and let its transform $`\Phi(s)=\int_0^\infty R(e^v)e^{(1-s)v}\,dv`$, initially defined for $`\operatorname{Re}s>2`$, continue meromorphically to $`\operatorname{Re}s>0`$ with at most simple poles. Suppose that $`\beta>0`$, that $`R(e^v)\le e^{(\beta-1)v}`$ for all sufficiently large $`v`$, and that all residues at real points $`t>\beta`$ are nonnegative, using residue zero at regular points. Then $`\Phi`$ has no pole in $`\operatorname{Re}s>\beta`$.

**Proof.** Choose a constant $`K\ge1`$ so large that

```math
f(v)=K e^{\beta v}-e^v R(e^v)\ge0\qquad(v\ge0).
```

The eventual inequality allows $`K=1`$ beyond some finite $`v`$; on the remaining compact interval continuity gives a finite maximum for $`e^{(1-\beta)v}R(e^v)`$. The Laplace transform of $`f`$ agrees sufficiently far to the right with $`\Psi(s)=K/(s-\beta)-\Phi(s)`$.

Let $`a`$ be the larger of $`\beta`$ and the real abscissa of convergence of $`\int_0^\infty f(v)e^{-sv}\,dv`$, with the abscissa allowed to be $`-\infty`$. It is bounded above because $`f(v)=O(e^{\beta v}+e^{2v})`$. The integral is holomorphic in $`\operatorname{Re}s>a`$: on compact subsets an integrable weight at a slightly smaller real argument dominates all the derivative integrands. The identity theorem makes it equal to $`\Psi`$ throughout this half-plane, with poles there removable.

Suppose $`a>\beta`$. For real $`s>a`$, the integral is nonnegative, so
$`\operatorname{Res}_{s=a}\Psi(s)=\lim_{s\downarrow a}(s-a)\Psi(s)\ge0`$. By the hypothesis on $`\Phi`$ this residue is also $`\le0`$. Since there is at most a simple pole, $`\Psi`$ is holomorphic at $`a`$. Choose a radius $`r>0`$ so the disc about $`a`$ lies in $`\operatorname{Re}s>0`$ and $`\Psi`$ is holomorphic on it, let $`b=a+r/4`$, and take $`t=3r/8`$. Its Taylor series about $`b`$ converges at $`b-t<a`$, because the disc of radius $`r/2`$ about $`b`$ is contained in the disc of radius $`r`$ about $`a`$. By differentiating at $`b`$ and using positivity,

```math
\begin{split}
 \Psi(b-t)
 &= \sum_{n\ge0}\frac{t^n}{n!}\int_0^\infty v^n f(v)e^{-bv}\,dv\\
 &=\int_0^\infty f(v)e^{-(b-t)v}\,dv .
 \end{split}
```

The interchange is monotone convergence of the nonnegative Taylor terms. The left side is finite, contradicting the abscissa $`a`$. This proves $`a=\beta`$, hence $`\Psi`$, and then $`\Phi`$, is holomorphic on $`\operatorname{Re}s>\beta`$. $`\square`$

The sign cannot be omitted. Take real $`a>\beta>0`$ with $`a<1`$, and let $`R(e^v)=-e^{(a-1)v}`$. The upper bound holds for every $`v\ge0`$, but $`\Phi(s)=-1/(s-a)`$ has a negative residue and a pole to the right of $`\beta`$.

## 5. Finish the criterion

**Proof of Theorem 1.** Fix $`\rho\ne1`$ with $`\operatorname{Re}\rho>\beta`$. Apply Lemma 3 at $`H=|\operatorname{Im}\rho|`$. The chosen $`d`$ belongs to the class in (1), so the eventual bound holds for this $`d`$. At every real $`t>\beta`$ with $`t<1`$, the twisted orders in (3) are zero, and the untwisted orders are nonnegative integers. The denominator $`\varphi(q)t(1-t)`$ is positive. A real zero of an untwisted function contributes with the required nonnegative sign. At 1 the transform is regular. For $`t>1`$ all orders vanish by the Euler product. Lemma 4 rules out poles throughout the half-plane. Formula (3) at $`\rho`$ now reads

```math
0=r(\rho)=
 \frac{\sum_{\xi\bmod q}\operatorname{ord}_\rho E_\xi}
 {\varphi(q)\rho(1-\rho)}.
```

The denominator is nonzero, so every order in the numerator is zero. In particular $`E_\psi(\rho)\ne0`$, hence $`L(\rho,\psi)\ne0`$. The role of the auxiliary prime is to remove the terms with the opposite sign in the residue. $`\square`$

For a small example of the weights, take $`q=8,\ d=7`$. The prime power 17 is 1 modulo 8 and is 3 modulo 7, a nonsquare, so its weight is $`2\log17`$. The prime 113 is 1 modulo both 8 and 7, so it contributes zero. The sign argument concerns the transform of the centred remainder. It does not require the remainder itself to have one sign.

## 6. The consequence for zeta

**Arithmetic prime bound used by citation.** For every positive multiple $`q`$ of $`18480`$, every prime $`d\equiv q/2-1\bmod q`$, and every $`\varepsilon>0`$, there is a threshold beyond which

```math
R_{q,d}(x)\le x^{-1/2+\varepsilon}. \tag{8}
```

This is Theorem 9.6 of Liu’s preprint, and the readable machine-checked development states it as New.eventually_primeRemainder_le_rpow. It depends on the three large arithmetic results of Alpöge’s argument. The present note takes it as an input. [Liu, Theorem 9.6](https://hexagonmath.org/pdf/2611.01236v1#page=37) · [Readable statement](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L197-L238)

**Corollary 5 (proved from (8), Theorem 1 and the classical zeta identities).** If $`\zeta(\rho)=0`$ and $`\rho\notin\{1,-2,-4,\ldots\}`$, then $`\operatorname{Re}\rho=1/2`$.

**Proof.** Take $`q=18480=8\cdot2310`$ and $`a_0=q/2-1=9239=8\cdot1154+7`$. Any common divisor of $`9239`$ and $`18480`$ divides $`18480-2\cdot9239=2`$, and $`9239`$ is odd. If $`\operatorname{Re}\rho>1/2`$ and $`\rho\ne1`$, choose $`1/2<\beta<\operatorname{Re}\rho`$, and use (8) with $`\varepsilon=\beta-1/2`$. For example, if $`\operatorname{Re}\rho=3/4`$, take $`\beta=5/8,\varepsilon=1/8`$ and the exponent $`\beta-1=-3/8`$. Theorem 1 applies to the principal character modulo $`q`$. Its $`L`$-function is $`\zeta(s)\prod_{p\mid q}(1-p^{-s})`$, by the Euler product and continuation. The factors are finite at $`\rho`$, so a zeta zero would give the excluded principal-character zero. Thus there is no zeta zero to the right of the line.

It remains to cross the line by reflection. We have $`\zeta(0)=-1/2`$. At any proposed zero outside the exclusions, the factor $`\pi^{-s/2}\Gamma(s/2)`$ is finite and nonzero at $`s=\rho`$ and $`s=1-\rho`$. A pole at $`\rho`$ would require $`0,-2,-4,\ldots`$; a pole at $`1-\rho`$ would require $`\rho\in\{1,3,5,\ldots\}`$. The statement excludes $`1`$, and the preceding right-half-plane result excludes the other positive odd integers as zeros. Thus the functional equation for the completed zeta function makes $`1-\rho`$ a zero too. The right-side bound applied to both zeros gives $`\operatorname{Re}\rho\le1/2`$ and $`1-\operatorname{Re}\rho\le1/2`$. $`\square`$

## 7. References and exact correspondence

The proof follows Alpöge’s analytic route. Liu, *The Rhythm of Primes*, §§4–5 and Appendix B.6, gives earlier written proofs of the transform, the positive-measure step and the twist selection. Michael Rubinstein’s shorter exposition traces the same upper-bound-to-zero argument. These references also give analytic background. The classical inputs used above are character orthogonality and Euler products, holomorphy for $`\operatorname{Re}s>0`$ and nonvanishing for $`\operatorname{Re}s>1`$ and at $`s=1`$ for pole-removed Dirichlet $`L`$-functions, quadratic reciprocity, Poisson summation, Pólya–Vinogradov, the three-lines theorem, and the zeta functional equation and value at zero. The calculation in §3 supplies the estimates that turn those inputs into the simultaneous prime choice. [Liu, §§4–5 and Appendix B.6](https://hexagonmath.org/pdf/2611.01236v1) · [Rubinstein, shorter outline](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf) · [Riemann, 1859 memoir, Wilkins translation pp. 2–4](https://www.maths.tcd.ie/pub/HistMath/People/Riemann/Zeta/EZeta.pdf#page=3) · [DLMF §25.6, special values](https://dlmf.nist.gov/25.6)

For textbook proofs of the classical analytic background see Hugh L. Montgomery and Robert C. Vaughan, *Multiplicative Number Theory I: Classical Theory* (2007), Theorem 4.8 and formula (4.25) for continuation and logarithmic differentiation, Theorem 4.9 for nonvanishing at 1, Corollary 4.10 for divergence over a unit class, Theorem 9.2 and Lemma 9.3 for conductors of characters, Theorem 9.7 for Gauss sums, Theorem 9.18 for Pólya–Vinogradov, Corollary 10.3 for zeta’s functional equation and Lemma 15.1 for Landau’s argument. [Book and numbered chapters](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI.html)

The pinned readable edition gives the [criterion](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L31-L91), [Dirichlet series identity](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L260-L289), [transform and residues](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L291-L442), [positive-measure argument](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/Landau.lean#L160-L261), [Pólya–Vinogradov input](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/PolyaVinogradov.lean#L182-L203), [three-lines bound](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/QuadraticTwist.lean#L198-L296), [averaged theta estimate](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/QuadraticTwist.lean#L479-L624), [choice of prime](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/QuadraticTwist.lean#L626-L835), [arithmetic bound and change of modulus](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L197-L267), and [zeta reflection](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L44-L65). Andrew Sutherland reports checks of the readable and compact editions, and separately of the original archive. The studio replayed one published export of the compact edition. The pinned rewrite reports that its proof has passed machine checks and that no mathematician has read it through. These accounts concern formal statements and do not certify this exposition. [Shorter-edition checks](https://math.mit.edu/~drew/shortgrh/) · [Original checks](https://math.mit.edu/~drew/grh/) · [Studio replay](https://github.com/The-AGI-Studio/riemann-hypothesis-proof-explained/tree/70c896f81e01067e61ea2e141f2077d846e0a841/replay)
