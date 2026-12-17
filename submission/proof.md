# Smaller shields for one-bit locking of two distillation rates

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)

Physics Commons PC-266, 17 December 2026

## 1. Result and attribution

The unrestricted answer to PC-266 is **unbounded loss for both rates**. Priority for the one-classical-bit construction and conclusion belongs to Liu, Yu and Qiao [1], not to this note. Our contribution is a smaller construction, a sharper estimate for its error terms, and a deterministic choice of the encoding. We give the argument through the operational rates, so neither a one-copy bound nor a restriction to separate measurements of different copies is needed.

Let $k\ge1$ be an integer, $d=2^k$, $q=d^2$, $g=3d^2+3d+1$, and $\gamma=79/128$. Logs are base two. Write $D_\leftrightarrow$ for two-way distillable entanglement and $K_D$ for two-way secret key against a purifying adversary, both per input copy.

**Theorem.** For every integer $m\ge1$ there is a state $\Omega_{CAB}$ with one classical bit $C$ held by Alice, $5k+9m$ qubits in $A$ and $k+9m$ in $B$. Before discarding $C$ both rates are $k$. For $\rho=\operatorname{Tr}_C\Omega$ and every $0<\theta<1$,
$$
 D_\leftrightarrow(\rho)\le K_D(\rho)
 \le \frac{(\log g)/3+\log(1+d^4\gamma^{m\theta})}{1-\theta}.        \tag{1}
$$
The same maps work for all block lengths of the distillation protocol and all $\theta$. Their deterministic selection procedure need not be efficient.


**Two comparisons.** Set $\theta=9/50$. The integer inequalities
$$
 2^{401}\gamma^{576}<1,\qquad 2^{250}\gamma^{360}<1
$$
give the following choices. Count the discarded bit on Alice's side.

* For $m=32k$, use $293k+1$ and $289k$ qubits. The logarithmic correction is at most $\log(1+d^{-1/100})$. Thus either loss is at least $(23/123)k-O(1)$, since $2/[3(1-\theta)]=100/123$. Dividing by the larger local qubit count gives liminf at least $23/(123\cdot293)>1/1600$.
* For $m=40k$, use $365k+1$ and $361k$ qubits. The correction is at most $\log(1+1/d)$, reproducing the **same finite-$k$ upper bound** as [1, Theorem 1, (17)] at this $\theta$. That paper specifies $5k+3\lceil32k/\theta\rceil+1$ and $k+3\lceil32k/\theta\rceil$ qubits. The improvement is relative to that stated sufficient size; no claim of optimality or lower bound on alternative implementations is intended.

The two changes behind (1) are a three-limb block over $\mathbb F_8$ with simultaneous local readout within each family (Section 2), and character summation on the Bell labels **before** the absolute-value bound (Section 4). The row/column mixture, intersection state, public verification and auxiliary truncation follow [1]; Sections 3 and 5–6 include those steps to make the use of the new block explicit.

## 2. A three-limb block

Write $E=\mathbb F_2[t]/(t^3+t+1)$ and $\mathrm{tr}(x)=x+x^2+x^4$ for its absolute trace. Each party has one register labelled by $V=E^3$, i.e. nine qubits. For a binary linear $L:V\to V$ put
$$
 U_L|i,j\rangle=|i+L(i+j),j+L(i+j)\rangle .
$$
Since $i+j$ is invariant, $U_L U_M=U_{L+M}$, and the permutations are Hermitian involutions. For $a,b\in E$ take
$$
 L_a(x,y,z)=(0,ax,ay),\qquad R_b(x,y,z)=(bz^2,0,0),
 \qquad S_a=U_{L_a},\quad T_b=U_{R_b}.
$$
Each family is a representation of the additive group of $E$. All these observables commute. Each *family separately* has a common orthonormal product eigenbasis measurable by LOCC. Here a product is across Alice and Bob; they can act jointly on their own qubits.

For $T_b$, measure both third limbs in the computational basis and both first limbs in the additive Fourier basis; the middle limbs may use the computational basis. A translation by $h$ on a Fourier vector of frequency $r$ has sign $(-1)^{\mathrm{tr}(rh)}$. The first-limb translation is determined by the third-limb sum, so these outcomes determine all signs.

For $S_a$, first measure each first limb computationally and each third limb in the Fourier basis. Share the results. Let $x$ be the first-limb sum and $r$ the sum of the two frequencies. On the middle limbs the remaining operator is
$$
 (X_{ax}Z_{ar})\otimes(X_{ax}Z_{ar}),
 \quad X_h|y\rangle=|y+h\rangle,\quad Z_h|y\rangle=(-1)^{\mathrm{tr}(hy)}|y\rangle .
$$
Indeed the phase from the third-limb translations is evaluated on the *old* middle sum. For any $a,c$, $\mathrm{tr}((ar)(cx))=\mathrm{tr}((cr)(ax))$, so all local unitaries in the display commute for the fixed transcript. Measure a common eigenbasis locally. Individual eigenvalues may be imaginary; their product gives the sign of $S_a$. This is a complete orthonormal product basis because the first measurements distinguish orthogonal sectors. The sign lists are characters, hence correspond to three-bit strings in dual coordinates.


**Norm identities.** Let $\Gamma$ denote partial transpose on Bob's registers and $K=(S_aT_b)^\Gamma$. Then
$$
 \frac{\|K\|_1}{2^{18}}=2^{-{\bf1}_{a\ne0,\ b\ne0}},
 \qquad \|(|K|)^\Gamma\|_\infty=1 .                            \tag{2}
$$
To see this let $J=L_a+R_b$. Whenever $I+J$ is invertible, the partially transposed permutation is still a permutation: its row $((I+J)i+Jj,j)$ and column $(i,Ji+(I+J)j)$ each identify $(i,j)$ uniquely. This applies if either parameter vanishes by nilpotence.

Otherwise $J$ cycles the three limbs, and $J^3$ acts on each by $x\mapsto h x^2$ for some nonzero $h$ depending on the limb. Three iterations give $h^7 x^8=x$, so $J^9=I$. A fixed vector satisfies $y=ax,\ z=a^2 x,\ x=ba^4x^2$, with exactly two solutions. This fixed binary line has a $J$-invariant complement: $\sum_{j=0}^8 J^j$ projects onto it, since nine is odd. On the complement $I+J$ is invertible. Use the same binary basis change on each party, a real permutation of its local basis. Then $U_J$ factors as the swap on the fixed qubit pair times the complementary permutation. The swap transposes partially to twice a normalized Bell projector, and the other factor transposes partially to a permutation. Thus $|K|$ is twice the Bell projector tensored with identity, proving both identities. A fixed line without such a complement need not suffice.


## 3. Encoding and the two states

Write $G=\mathbb F_2^{2k}$, with $\chi_u(h)=(-1)^{u\cdot h}$. Use $m$ blocks and two additional $G$ registers at Alice, giving joint shield dimension $D=q^2 2^{18m}$. Choose binary linear maps $A_i,B_i:G\to E$ for $1\le i\le m$ as in Section 4. To avoid ambiguity with Bell labels write the two commuting representations as
$$
 \mathcal S_u=Z(u)\otimes I\otimes\bigotimes_i S_{A_i u},
 \qquad \mathcal T_v=I\otimes Z(v)\otimes\bigotimes_i T_{B_i v},
$$
where $Z(u)|j\rangle=\chi_u(j)|j\rangle$. Let $P_h,R_h$ be the character projectors, e.g. $P_h=q^{-1}\sum_u\chi_u(h)\mathcal S_u$. The two extra registers force $\operatorname{Tr}(\mathcal S_u\mathcal T_v)=D{\bf1}_{u=v=0}$, so
$$
 \operatorname{Tr}P_h=\operatorname{Tr}R_h=D/q,\qquad
 \operatorname{Tr}P_h R_l=D/q^2 .
$$
Each resolution separately has the local readout of Section 2 and a uniform mixture over the appropriate product basis vectors can also be prepared by LOCC. In particular their partial transposes remain positive and sum to identity within each family. No joint LOCC readout is assumed.

Add a $d$-level system at each party. Let $C_h$ be the Bell projector obtained by applying $X^\alpha Z^\beta$ on Bob's side of the maximally entangled vector, with $h=(\alpha,\beta)\in G$ and the standard binary Pauli convention. Put $N=qD$, $\omega=I/N$, and define
$$
 \sigma_0=D^{-1}\sum_h C_h\otimes P_h,\qquad
 \sigma_1=D^{-1}\sum_h C_h\otimes R_h ,
$$
$$
 \Omega=\tfrac12\sum_{j=0}^1 |j\rangle\langle j|_C\otimes\sigma_j,
 \qquad \rho=(\sigma_0+\sigma_1)/2,\qquad
 \tau=(q/D)\sum_h C_h\otimes P_h R_h .
$$
All are normalized states. In particular the intersection projectors are positive since the two resolutions commute. Bit $C$ is i.i.d. across copies, not shared across all copies. With the bit, Alice can announce it publicly, the parties measure the chosen label, and Bob inverts the error, yielding $k$ perfect Bell pairs. This works against any purification: the recovered pure pairs are decoupled. Conversely from those pairs the parties can sample $j,h$ publicly, apply the Pauli, and locally prepare the corresponding product mixture. Thus the flagged state and the pairs are LOCC interconvertible, so both rates equal $k$ (also as in [1, (9)–(10)]). For the upper bound on key from the pairs directly, refine the public protocol by retaining local purifying workspaces; on each public branch the bipartite pure state still has Schmidt rank at most $d^n$. The mutual information between the two final classical outputs conditioned on that branch is at most $n\log d$ by the Holevo bound applied after Alice's measurement. Agreement and uniformity independent of the transcript up to vanishing error force this conditional mutual information to be at least $(1-o(1))\log M_n-o(1)$ by entropy continuity and Fano's inequality for key size $M_n$.


## 4. Character summation and choice of maps

As in [1, (12)] write
$$
 (2\rho-\tau)^\Gamma=\omega-E_0,\qquad
 E_0=\frac{q}{D}\sum_h C_h^\Gamma\otimes
 [(P_h-I/q)(R_h-I/q)]^\Gamma .
$$
The identity follows by expansion and $\sum_h C_h=I$. Expand the characters, **grouping by $(u,v)$ before bounding**:
$$
 E_0=\frac1N\sum_{u,v\ne0} W_{u+v}\otimes K_{uv},\qquad
 W_z=\sum_h\chi_z(h) C_h^\Gamma,\quad
 K_{uv}=(\mathcal S_u\mathcal T_v)^\Gamma .
$$
Here and below both $u$ and $v$ are nonzero; $u+v$ may vanish. If $z=(s,t)$, $P=X^t Z^s$ is a real orthogonal Pauli matrix. The operator $P\otimes P$ fixes the unshifted Bell vector and has eigenvalues $\chi_z(h)$ on the shifted ones by the Pauli commutation rule. Consequently $W_z=P\otimes P^{\mathsf T}$ is a Hermitian unitary, also for $z=0$. Termwise absolute values on the $h$ summands would instead cost $\sum_h|C_h^\Gamma|=dI$.

With $w(u,v)=\#\{i:A_i u\ne0,\ B_i v\ne0\}$, take
$$
 F_0=N^{-1}\sum_{u,v\ne0} I_q\otimes|K_{uv}|.
$$
Then $\pm E_0\preceq F_0$ because each summand is bounded on both sides by its absolute value. From (2) and tensor products,
$$
 \operatorname{Tr} F_0=\sum_{u,v\ne0}2^{-w(u,v)},\qquad
 N\|F_0^\Gamma\|_\infty\le(q-1)^2\le d^4.                   \tag{3}
$$


For independent uniform maps, a given nonzero pair hits a block with probability $(7/8)^2$, independently between blocks. Hence the expectation in (3) is $(q-1)^2\gamma^m$, where $\gamma=1-(7/8)^2/2$. Fix maps giving at most this expectation. For a deterministic rule, fix the three binary rows of each map one at a time. Enumerate the $q$ possible rows and minimize the conditional expectation (break ties lexicographically). For each nonzero input the chance of a nonzero output is one if a fixed row has hit, otherwise $1-2^{-r}$ with $r$ rows free. Multiply the two chances to obtain the hit probability and use one minus half of that product as the block factor. Independence of the free rows justifies multiplying over blocks and summing over pairs. Since the average over the next row equals the previous potential, this finite algorithm gives
$$
 \operatorname{Tr}F_0\le d^4\gamma^m.
$$


## 5. A bound for every collective test

We detail the auxiliary-index argument of [1, (18)–(20) and End Matter A] to specify the required norms and the order of limits. Set $H=\omega+F_0$. Then $\pm(2\rho-\tau)^\Gamma\preceq H$. Also $\pm\rho^\Gamma\preceq d\omega$ by $\pm C_h^\Gamma\preceq I_q/d$ and positivity and completeness of each transposed shield measurement.

In a two-dimensional auxiliary space, let
$$
 u=(\sqrt2,1)^{\mathsf T}/\sqrt3,\quad
 v=(1,-\sqrt2)^{\mathsf T}/\sqrt3,\quad U=uu^*,\quad V=vv^*,\quad
 \mathcal W=U\otimes\rho-V\otimes\tau .
$$
This space is only a proof device, not part of either state. Put $A_0=U-2V$ and $L=\operatorname{diag}(1,g)$. Then
$$
 \pm\mathcal W^\Gamma\preceq L\otimes H.                     \tag{4}
$$
Indeed $L-V\pm dA_0$ have first diagonal entry $2/3$ and determinants $(2/3)(g-1-3d^2\mp3d)$, both nonnegative. Thus $L-V$ dominates both signs of $dA_0$. Tensoring with the bounds on $\rho^\Gamma/d$ gives both signs of $A_0\otimes\rho^\Gamma$ bounded by $(L-V)\otimes H$. To justify this operation, if $\pm X\preceq Y$ and $\pm Z\preceq R$, the sum of $(Y+X)\otimes(R\pm Z)$ and $(Y-X)\otimes(R\mp Z)$ is positive. Now add the $V\otimes(2\rho-\tau)^\Gamma$ term.

For $n$ input copies let $\ell=\min(n,\lfloor n/3+n^{2/3}\rfloor)$. Project $u^{\otimes n}$ onto binary strings of weight at most $\ell$ and normalize, calling the resulting vector $w$. Its squared overlap $b_n$ with the original vector equals $\Pr[\operatorname{Bin}(n,1/3)\le\ell]\to1$. In the auxiliary indices form
$$
 Z_n=\langle w|\mathcal W^{\otimes n}|w\rangle .
$$
In the $u,v$ basis each diagonal block has trace norm one and the all-$u$ block is $\rho^{\otimes n}$ with coefficient $b_n$. Thus $\|Z_n-\rho^{\otimes n}\|_1\le 2(1-b_n)$. On the other hand, tensoring (4) and compressing in the computational basis gives $Z_n^\Gamma\preceq g^\ell H^{\otimes n}$.

Let $0\preceq Q\preceq I$, $0\preceq Q^\Gamma\preceq I$ on all $n$ copies. Put $p_n=\operatorname{Tr}(Q\rho^{\otimes n})$, $t_n=\operatorname{Tr}(Q\omega^{\otimes n})$. It follows that
$$
 p_n\le2(1-b_n)+g^\ell\operatorname{Tr}(Q^\Gamma H^{\otimes n}). \tag{5}
$$


A term $Y$ in the expansion of $H^{\otimes n}$ with $F_0$ on $j$ sites and $\omega$ elsewhere satisfies
$$
 0\le\operatorname{Tr}(Q^\Gamma Y)
 \le\min\{(d^4\gamma^m)^j,\ t_n d^{4j}\}.
$$
For the first bound use $Q^\Gamma\preceq I$ and (3). For the second use $\operatorname{Tr}(QY^\Gamma)\le\|Y^\Gamma\|_\infty\operatorname{Tr}Q$ and $\operatorname{Tr}Q=N^n t_n$. No positivity of $F_0^\Gamma$ is required. Interpolating with respective exponents $\theta$ and $1-\theta$ and summing gives
$$
 p_n\le 2(1-b_n)+g^\ell(1+d^4\gamma^{m\theta})^n t_n^{1-\theta}. \tag{6}
$$
All these inequalities permit arbitrary collective tests; no independence assumption on $Q$ is made.


## 6. From tests to rates

Apply the agreement and predictability test of [1, Lemma 1]. For clarity, take any two-way LOCC key protocol on $n$ copies producing outputs $X,Y$ in a common alphabet of size $M_n$ with public transcript $T$ and security error $\epsilon_n\to0$ against a purifying adversary including the transcript. In particular the classical law is within total variation $\epsilon_n$ of uniform agreeing keys independent of the transcript. Let $P_0$ denote the law on white noise. Test the event
$$
 X=Y=x,\qquad P_0(X=x\mid T)\le(n+1)/M_n.
$$
The conditional law can be chosen arbitrarily on null transcripts; the actual law is absolutely continuous with respect to the white-noise one by full rank. This is classical postprocessing of the LOCC protocol, so both test effects are PPT. Indeed a complete local branch has a product effect and coarse graining preserves PPT, as do limits. The probability on white noise is at most $(n+1)/M_n$: conditional on the public history the initially product white noise leaves the parties independent, and we can condition further on Bob's output. For an ideal key the test rejects at most a fraction $1/(n+1)$ at each transcript by counting the high-probability choices. Therefore $p_n\to1$ while $t_n\le(n+1)/M_n$.

Insert these bounds into (6). As $n\to\infty$ with $k,m,\theta$ and the maps **fixed**, $p_n-2(1-b_n)\to1$ and $\ell/n\to1/3$. Taking logarithms and dividing by $n$ gives (1) for the limsup of every achievable sequence of key yields. Measuring near-perfect Bell pairs gives secret bits against the purifying adversary, hence $D_\leftrightarrow\le K_D$. Only now let $k$ grow. In particular at $m=32k$, $\theta=9/50$ the same single discarded classical bit locks an unbounded number of bits of **both** rates per input. This proves the theorem and the stated comparisons.

We do not claim a larger asymptotic locked fraction than [1] or that the residual is separable. The class-specific converse of Titov [2] and the separable-residual analysis of Rubtsov [3] are not hypotheses of this result.

## References

1. A.-X. Liu, X.-H. Yu and C.-F. Qiao, [Locking Two-Way Distillable Entanglement and the Secret Key Rate with One Classical Bit](https://arxiv.org/abs/2612.26590v1), 16 December 2026. In particular Lemma 1, Theorem 1, Eqs. (8)–(23) and End Matter A–B. The conclusion of general lockability and the collective test method are theirs.
2. D. Titov, [Physics Commons #133](https://github.com/OpenRSI-Foundation/physics-commons/issues/133), [pinned note](https://github.com/DTitovAI/physics-commons-266-677/blob/10497bf987a4c2a4091d93de1c7aa7b820e84604/pc-266/README.md).
3. G. I. Rubtsov, [Physics Commons #923](https://github.com/OpenRSI-Foundation/physics-commons/issues/923), [pinned paper](https://github.com/rgbeast/pc266-projection-bound/blob/1c7f98ab166c16f4c3157a918877e9958e1e9d7e/paper.tex). The literature pointer was posted [on this issue](https://github.com/OpenRSI-Foundation/physics-commons/issues/923#issuecomment-7811318399).
