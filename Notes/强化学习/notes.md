## Lec2

Some terminology:
- Markov property
- episode


### Markov Reward Process

为马尔科夫过程添加reward，就形成了Markov Reward Process(MRP)

在MRP中，有两类收益：一步收益(immediate reward)、长期收益(return)

关于reward function: $R_s = E\[R_{t+1} \| S_t = s\]$。先说下$R_{t+1}$的含义，$R_{t+1}$表示从时间$t$到$t+1$的这一步获得的reward，注意这个reward可能不只于前后状态有关，即使$S_t, S_{t+1}$都相同，$R_{t+1}$也可以有多种可能，因此$R_{t+1}$是一个随机变量。公式$R_s = E\[R_{t+1} \| S_t = s\]$说的不是不同状态的$R_s$间的关系，而是说: $R_s$是指当前状态为$s$时，期望（因为单步收益是随机变量，所以考虑它的期望）的一步收益

### Markov Decision Process

为MRP添加action，形成Markov Decision Process(MDP)

Policy: 给定当前状态时，action的分布，是一个条件概率（可视为从 状态 到 action分布 的映射）

在给定Policy时，MDP可以退化为MRP

v function $v_{\pi}(s)$: 给定policy $\pi$时，当前状态为$s$，一直采取policy $\pi$ 的期望长期收益(return)

q function $q_{\pi}(s, a)$: 给定policy $\pi$时，当前状态为$s$，当前一步做action $a$，之后一直采取policy $\pi$的期望长期收益(return)


截至到37页


## D2L

如何理解tensor的axie，axie 0对应最高维还是最低维，依据不同的axie拼接时的行为？