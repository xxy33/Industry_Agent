## Page 1

A signaling game approach of siting conflict mediation for the construction of waste incineration facilities under information asymmetry

Shengfei Jin<sup>a</sup>, Yao Wang<sup>b,c</sup>, Xinwu Qian<sup>d, *</sup>, Jizhi Zhou<sup>a</sup>, Yongyou Nie<sup>a</sup>, Guangren Qian<sup>b</sup>

<sup>a</sup> School of Economics, Shanghai University, 381 Nanchun Road, Shanghai, 200444, PR China  
<sup>b</sup> SHU Center of Green Urban Mining & Industry Ecology, School of Environmental and Chemical Engineering, Shanghai University, 381 Nanchun Road, Shanghai, 200444, PR China  
<sup>c</sup> ShanghaiInstitute of Geological Service, 930 Lingshi Rd, Shanghai, PR China  
<sup>d</sup> Department of Civil, Construction and Environmental Engineering, The University of Alabama, Tuscaloosa, AL, 35487, USA

ARTICLE INFO

Handling Editor: Cecilia Maria Villas Boas de Almeida

Keywords:
Siting conflict  
Water incineration  
Information transparency  
Synergetic intervention

ABSTRACT

One major challenge for the construction of waste incineration facilities (WIF) is the local opposition from the public, which is commonly known as the not-in-my-back-yard (NIMBY) conflict. In this article, we introduce the signaling game model for the first time to understand how information asymmetry will affect the decision of the public and the incineration plant during the construction of WIFs. The results show that, under the signaling game theoretical framework, the pooling equilibrium is the source of NIMBY conflict, and the imbalance in their respective expected returns plays a key role in this process. On the other hand, driving the game from the pooling equilibrium into the separation equilibrium is an effective approach to resolve NIMBY conflicts. We demonstrate the validity of the proposed framework by numerical simulations based on the results of three before-and-after surveys of locating the WIF in Songjiang district, Shanghai. The successful landing and operation of Songjiang’s WIF prove that the effective combination of (1) active pollution reduction by the incinerators, (2) timely information disclosure, and (3) public engagement successfully contributed to the avoidance of the NIMBY conflict. The findings of this study provide insight into the effect of information asymmetry and potential mitigation measures on NIMBY conflicts.

1. Introduction

The near-zero landfilling and energy conversion utilization are common challenges of sustainable municipal solid waste (MSW) management around the world. In the face of the rapid increase in MSW and stricter environmental standards (He and Lin, 2019), waste-to-energy (WTE) incineration is replacing landfill treatment as the mainstream treatment technology. In particular, Japan and Denmark are representatives countries with the highest proportion of domestic waste incineration and recycling, with waste incineration rates as high as 74% in 2018 (Klein, 2021) and 48% in 2019 (Eurostat, 2021), respectively. Similarly, over 65% of MSW in Shanghai underwent incineration facilities for the WTE process in 2020. MSW incineration technology can provide a more productive way of decreasing the landfilled amount of MSW, which can minimize the mass by 70% and volume by 90% (Luo et al., 2019) and can contribute to additional electricity and heat recovery. Despite its practical importance, the location of incinerators is often violently opposed by the general public and even results in substantial public strikes (Pollans, 2019), where the primary cause can be attributed to the rise of the not-in-my-backyard (NIMBY) phenomenon.

Recent decades have witnessed an increasing number of NIMBY conflicts due to the construction of waste incineration facilities. For instance, developed countries began to build waste incineration plants and other neighboring facilities in the 1960s, and the movement against the construction of waste incineration plants as part of the environmental movement started to emerge in Japan in the 1970s and in Ireland in late 1980s (Leonard et al., 2009). Especially, a “waste war” occurred in Tokyo had lasted for nearly three years (Okuda and Thomson, 2007). With Taiwan’s democratization in the mid-1990s, the siting of incinerators has been vigorously opposed by community-based protest movements, which suggests that incineration siting must satisfy the expectation of public participation (Hsu, 2019). China’s waste incineration started at the beginning of this century and entered a rapid growth stage in 2006. Between 2008 and 2009, anti-incinerator campaigns

* Corresponding author.  
  E-mail addresses: wangyaobmp@shu.edu.cn (Y. Wang), xinwu.qian@ua.edu (X. Qian).

https://doi.org/10.1016/j.jclepro.2021.130178  
Received 28 April 2021; Received in revised form 2 December 2021; Accepted 17 December 2021  
Available online 22 December 2021  
0959-6526/© 2021 Elsevier Ltd. All rights reserved.

## Page 2

occurred in over 30 cities in China (The Beijing News, 2010). A lack of effective steps to address local opposition is likely to cause project relocation, indefinite postponement and even cancellation (Li et al., 2012; Lang and Xu, 2013).

To solve possible NIMBY conflict, at present, the compensation or other pollution reduction measures may increase the public's expected benefit to accept the NIMBY facility, the public engagement and democratic decision-making process were found to play more important roles in the decision-making of NIMBY facilities (Harrison, 2019). However, the incinerators have more information about WTE facilities than the public (Achillas et al., 2011), while they typically choose not to disclose real pollution information for minimum cost. In this case, the information asymmetry between the incinerator and the public occurs. To gain insights on the consequences of information asymmetry, Liu verified that the environmental impact assessment increases information transparency and public trust and decreases perceived risk by questionnaire survey (Liu et al., 2021). In addition, Cong found that the critical influencing factors for the site selection failure of WTE projects include insufficient public participation and low information disclosure (Cong et al., 2021). In general, information asymmetry changes the expected returns of the public and affects the public's decision on the construction process for incineration facilities (Goel et al., 2020). Meanwhile, it has also deprived the public of their right to participate in project approval and implementation decisions. The handling of information asymmetry between the incinerator and the public is therefore critical in eliminating NIMBY conflicts and avoiding undesirable outcomes. This asserts an emerging need for building a model that captures the decision-making dynamics for siting the waste incineration facilities with asymmetric information.

In this study, we focus on developing a signaling game model to account for the dynamic interactions between the public's preferences and the siting of waste incineration facilities under the information asymmetry scenario. Under the game-theoretical framework, the major aims of this work are to understand: (1) How does information asymmetry affect the responses of both the public and the incinerator? (2) How do information transparency and public participation improve information asymmetry? (3) What are other measures, besides mitigating information asymmetry, that may contribute to resolving the NIMBY conflict? The validity of the proposed framework is demonstrated through numerical simulations based on the case of locating the WIF in Songjiang district, Shanghai. Our results suggest that the effective combination of active pollution reduction by the incinerators, timely information disclosure, and public engagement successfully contribute to the avoidance of the NIMBY conflict.

2. Literature review

This section provides a brief overview of the NIMBY effect and summarizes existing efforts and research gaps of the game-theoretical framework for modeling the NIMBY effect in the construction of waste incineration facilities.

2.1. Overview of NIMBY effect

NIMBY is a motive for the public to oppose planning an unwanted facility, which is necessary for society and industry but brings many negative externalities to their backyard (Kikuchi and Gerardo, 2009; Johnson and Scicchitano, 2012). The preceding researches have indicated that the NIMBY effect may result from many factors, including the economic, social, environmental, information, and psychology (Luloff et al., 1998). The current studies try to integrate the above factors into one model and explain their dynamic interactions (Yi and Yang, 2021).

McLaughlin used Q methodology to find that public opposition results from environmental hazards, economic factors, public health, climate change impacts, property factors and trust in government (McLaughlin and Cutts, 2018). Wan established that non-transparent processes had deprived the right to participate in decisions about project approval and implementation that affect their vital interests (Wan et al., 2015). When the information on NIMBY facility is positive, the public support increases (Uji et al., 2021). Publicity and education also have distinct influences on the NIMBY crisis transformation process and enhance public support (Liu et al., 2017; Yang et al., 2019a,b). Therefore, the validity of the public engagement process is important for resolving NIMBY conflicts, and decision-makers should focus on public participation (Min et al., 2018). In addition, with an increasing number of real-world NIMBY conflicts, the proper handling of the interaction between public appeals and the profit maximization of the incinerator becomes a topic of concern. Specifically, the level of compensation will affect the local community's willingness to accept or oppose the establishment of unexpected facilities (Pelekasi et al., 2012). Technical alternatives to pollution reduction are also identified as major problem-solving tools to mitigate the NIMBY conflict (Siddiqi et al., 2019).

2.2. Game-theoretical modeling framework

The predicament of the NIMBY conflict primarily originates from the uncoordinated interests among government, market and public, which is the result of the dynamic evolutionary game among stakeholders. To balance economic development and environmental concerns, game theory is an appropriate tool to coordinate the interest of stakeholders and has achieved a great extent in environmental management. Stackelberg games and evolutionary games, as the classic game-theoretical methodologies, have been widely used in the analyses of NIMBY conflicts. For instance, the incinerator may leverage a two-stage Stackelberg dynamic game model to resolve the profit sharing problem for the residents separating their household waste at source (Cao et al., 2010). When a transboundary pollution problem occurs between the industrial firms and their local government, Stackelberg game deduced that the pollution tax rate could limit pollution diffusion (Huang et al., 2016). Evolutionary game methods, including stochastic evolutionary, have also been developed to explore possible mitigations to the NIMBY phenomena, including environmental compensation, pollution mitigation, public participation, and others (Wang et al., 2011; Lyu et al., 2018; Chen et al., 2020). Prisoner's dilemma is a classic case for the evolutionary game model, and Kariv pointed out that public issues such as NIMBY conflict represent a prisoner's dilemma (Kariv, 2004). Eguchi used prisoner's dilemma to dismiss the NIMBY problem when the residents were unfavorable to the NIMBY facility site location (Eguchi, 2020). Tit-for-tat is the best interactive strategy under prisoner's dilemma that carried out through an experiment on the siting of NIMBY facilities (Chiu and Lai, 2009). Note that the Stackelberg game and the evolutionary game explicitly assume the existence of complete and symmetric information. Such an assumption barely holds for constructing incineration facilities in the real world, and it has been well recognized that information asymmetry is one of the main causes of the NIMBY conflict. In most cases, the host of the NIMBY facility has inherently more information about the NIMBY facility than the public.

On the contrary, as a branch of dynamic games with incomplete information, the signaling game model is more suited for delivering a realistic understanding of the dynamic interactions between the incinerator and the public. It has seen several applications for resolving the various conflicts caused by information asymmetry (Berthome and Thomas, 2017; Sigri and Karabacak, 2019) and for modeling the interactions between stakeholders and the public under information asymmetry (Mei et al., 2020; Gao et al., 2020). Pu used signaling game theory to describe the environmental impact assessment process in China and obtained the optimal reaction schema for stakeholders by transforming the equilibrium (Pu et al., 2011). Considering the uncertainties in the pollution loads of dischargers, Abed proposed a new methodology called the N-person iterated signaling game for river quality management by changing penalty functions (Abed-Elmoudst and

## Page 3

Kerachian, 2012). Sengupta, according to signal transmission, studied the incentive to invest in cleaner technology under different levels of regulation (Sengupta, 2012). Despite existing efforts, we note that the signaling game model has been barely applied for exploring the NIMBY conflict triggered by MSW incineration facility construction. To the best of our knowledge, only Hu leveraged the signaling game to conduct the environmental impact assessments of Wuhan incineration plants and revealed that the organization, local governments, and enterprises could easily collude (Hu et al., 2015). The effort may serve the evaluation purpose but can hardly support the decision-making process for mitigating the impacts of NIMBY conflicts. The latter can only be made possible by explicitly modeling the decision-making dynamics between the incineration facility and the public under information asymmetry, which has yet been established in the literature despite its significance.

In light of existing research gaps, the contributions of this study can be summarized from three aspects. First, we bridge the research gap by introducing the modeling framework for the competition between the MSW incineration facility and the public under information asymmetry as a signaling game. Second, based on the proposed model, we further derive analytical solutions for the pooling and separating equilibrium, which provides an explicit understanding of the formation and mitigation of NIMBY conflicts. Finally, we illustrate the effectiveness of the developed model by validating our modeling results with the observations from the real-world construction of an MSW incineration facility in Shanghai, China. The results demonstrate how the combination of mitigation strategies can be developed based on our theoretical model in resolving real-world NIMBY conflicts.

3. Methodology of signaling game applicable for the incinerators vs. the public

3.1. Problem setting: NIMBY conflict under information asymmetry

There are two players, both the incinerator and the public, that are involved in the formation of NIMBY conflicts during the construction phase of an incineration facility. Under a dynamic game process with incomplete information, players' behavior is driven by the processes of information transmission and response. For modeling the NIMBY conflict under the signaling game, the incinerator can be named as the sender and the public (the residents around incineration facilities) can be considered as the receiver of the signaling game.

For simplicity, we consider two types of WIFs. The high pollution incinerators promise high compensation to the public. We also assume that the compensations demanded by the public can be divided into three levels: the high compensation level that will offset the negative impact from the high level of pollution, the low compensation level that will offset the negative impact from the low level of pollution, and the medium compensation level that lies in between the low and high levels. For certain pollution, the psychological bottom line of the public's demand for compensation is often difficult to predict in advance. Assuming medium compensation is the basic strategy for implementing the site selection of WIF, the NIMBY conflict induced by information asymmetry will emerge in one of the two following scenarios:

Scenario I: low pollution incinerators face a disbenefit situation. Obviously, the medium compensation exceeds the expectation of low compensation corresponding to incinerator's low pollution, and they refuse to offer medium compensation beyond what they are willing to afford. The differences in the expectation of compensation level make it difficult to reach an equilibrium state with matching levels of pollution and compensation.

Scenario II: High pollution incinerators face a favorable situation because practical medium compensation is below expected high compensation. High pollution incinerators will agree to afford medium compensation. However, the peace is temporary. After the incinerator project runs for a length of time, the public will realize that the medium compensation is far from sufficient to offset health damages caused by high pollution incinerators. NIMBY conflict will also inevitably erupt.

Fig. 1 depicts the flow chart for two players according to the signaling game theoretical framework. As shown in Fig. 1, the incinerator will first send pollution-related information, and then the public will respond to the incinerator's corresponding compensation requirements. The obtained final payoffs for the two players are jointly dependent on their actions.

Based on the signaling game model, the equilibriums between two players can be classified into the separation equilibrium and the pooling equilibrium. The separating equilibrium is an equilibrium in which all types of senders send different messages, and the pooling equilibrium is an equilibrium in which all types of senders send the same message (Sobel, 2007). Under the separation equilibrium, different types of senders send real-time signals to the receiver, and the receivers can update their beliefs and hope to get corresponding compensation. But under the pooling equilibrium, different types of senders always send the same signal of low pollution with the purpose of paying low compensation, while the receivers cannot update the prior probability of the sender type. In this case, the NIMBY conflict will occur.

3.2. Model assumptions

Table 1 lists the notations in the model. The signaling game hypotheses are summarized as follows:

(a) The model is a repeated game. The game process does not involve the government, but the government can intervene in the results by administrative means.

(b) The types of incinerators can be divided into low pollution level \(\theta_L\) and high pollution level \(\theta_H\). And we further divide the public into neutrals, opposers and supporters, denoted by \(\theta_N\), \(\theta_O\), \(\theta_P\), respectively.

(c) The prior belief of the public is a function of transparency: \(P(\theta_L) = F(t)\), where \(t\) is the degree of transparency and \(F(t)\) is the probability that the public believes the incinerator is of low pollution type. Mutual trust can increase the support for facilities (Bidwell, 2016).

(d) The public risk attitude is assumed to follow the sheep-flock effect (Zhao et al., 2020). It was found that residents' risk attitude is affected by their neighbors' risk attitude, and different risk attitudes will lead to various belief levels regarding different population groups. We define the neutral, opposed, and supportive attitude as the medium, the low, and the high belief degree to the incinerator.

(e) Because of information asymmetry, the public does not have the perfect information of real pollution levels. Instead, they only have access to a perceived pollution level (Giaccaria and Frontuto, 2012). And the public will speculate an expected health loss based on their belief, whose value equals \(e_m\).

(f) Compensation \(C(e)\) is decided by perceived health loss \(H(e)\), which is positively related to the pollution emission level (Johnson, 2013; Glushkov et al., 2018). It is expected that compensation \(C(e)\) could remedy potential public health loss \(H(e)\). Without loss of generality, we consider that \(C(e_L) < C(e_M) < C(e_H)\) and \(e_M = (1 - p)e_H + pe_L\). Because \(H(e_L) < H(e_H)\), \(C(e_H)\) is sufficient to offset the impacts of \(H(e_H)\) and \(H(e_L)\), \(C(e_M)\) and \(C(e_L)\) can only compensate for \(H(e_L)\).

(g) The direct compensation includes price discounts for the resident around the incineration facility, such as cheaper energy rate, water rate, and property fee. The indirect compensation tends to improve public infrastructure, such as adding public green space, building recreational parks, building public roads, etc. Indirect compensation is commonly pushed forward as being more effective than financial benefits (Claro, 2007), which is a strong instrument to negate various impacts generated by waste disposal.

## Page 4

facilities (Giaccaria and Frontuto, 2012) and to benefit the public by amount \(r\).

3.3. Signaling game model construction

Based on aforementioned assumptions and definitions, we formally model the signaling game between the incinerator (player 1, signal sender) and the public (player 2, signal receiver) as a 5-tuple \((N, \Theta, A, P, U)\) where:

\(N = \{\)the public, the incinerator\(\}\) is a set of 2 players.

\(\Theta = \Theta_I \times \Theta_P\), where \(\Theta_I = \{\theta_H, \theta_L\}\) is the set of type space of incinerator, \(\Theta_P = \{\theta_N, \theta_O, \theta_P\}\) is the set of type space of incinerator. We use \(\times\) to denote the Cartesian product of two sets.

\(A = M \times a\), where \(M = \{m_L, m_H\}\) is the set of actions available to the incinerator and \(a = \{a_L, a_H\}\) is the set of actions available to the public.

\(P(\theta_I) \sim [0, 1]\) is a prior probability distribution over types. \((P(\theta_L), P(\theta_H)) = (p, 1 - p)\) where \(p\) denotes the probability of low pollution incinerator \(\theta_L\) and the \(1 - p\) denotes the probability of high pollution incinerator \(\theta_H\).

\(U = \{u_I, u_P\}\) where \(u_I, u_P : A \times \Theta \rightarrow \mathbb{R}\) are the payoff functions for the incinerator and public, respectively.

The sequence of actions between the incinerators vs. the public is shown in Fig. 2. The detailed explanation of the major steps in Fig. 2 is shown in Appendix A.

4. Analyses of the signaling game equilibrium

4.1. Pooling equilibrium and NIMBY conflict

The signal transmission diagram of the pooling equilibrium for the incinerators vs. the public is shown in Fig. 3. As discussed in scenarios I and II, the pooling equilibrium is the basis of the NIMBY conflict. The pooling equilibrium is manifested in that the pollution emission information released by the incinerator is often inconsistent with the actual situation. The public has no trust in the incinerator due to the lack of information channels to obtain the true pollution level. For that, the incinerators will mislead the public, and the public will not cooperate with the incinerator (see Fig. 4).

Proposition 1. 1 When \(C(e_L) + r > C(e_M)\), the pooling equilibrium exists, and the public chooses \(a_L\) to respond to every homogeneous information.

2 When \(C(e_L) + r < C(e_M)\), the pooling equilibrium exists and the public chooses \(a_H\) to respond to every homogeneous information.

At the pooling equilibrium, \(C(e_L) + r\) is the gain from claiming \(a_L\) and \(C(e_M)\) is the gain from claiming \(a_H\). The inconsistent of \(C(e_L) + r\) and \(C(e_M)\) will lead to two different pooling equilibrium (see further details in Appendix B):

\[
\text{action}(m_L) = \begin{cases} a_H & \text{if } C(e_L) + r < C(e_M) \\ a_L & \text{if } C(e_L) + r > C(e_M) \end{cases} \tag{1}
\]

When \(C(e_L) + r < C(e_M)\), the initially low compensation plus indirect

Table 1
Summary of notations in the model.

| Parameters | Descriptions |
|------------|-------------|
| \(e_h\) | High pollution emission |
| \(e_l\) | Low pollution emission |
| \(e_m\) | The public perceived emission |
| \(C(e_L)\) | Low compensation |
| \(C(e_H)\) | High compensation |
| \(C(e_M)\) | Awareness emission compensation |
| \(\theta_H\) | The type of incinerator is one with high pollution |
| \(\theta_L\) | The type of incinerator is one with high pollution |
| \(m_L\) | The message that incinerator claims low pollution |
| \(m_H\) | The message that incinerator claims high pollution |
| \(a_L\) | The action that public claim low compensation |
| \(a_H\) | The action that public claim high compensation |
| \(p, P(\theta_L)\) | Probability of incinerator with low pollution |
| \(1 - p, 1 - P(\theta_L)\) | Probability of incinerator with high pollution |
| \(r\) | The utility of public get from infrastructure |
| \(\pi\) | Normal profit of incinerator |
| \(a\) | The probability that the incinerator-pollution cheating is exposed |
| \(F\) | Penalty of cheating |

## Page 5

Fig. 2. Signal transmission of the game for the incinerators vs. the public.

Fig. 3. Signal transmission diagram of the pooling equilibrium for the incinerators vs. the public.

Fig. 4. Signal transmission of the separation equilibrium for the incinerators vs. the public.

## Page 6

compensation is lower than the public's perceived compensation, and then the public will claim high compensation \(a_H\) by perceived emission \(C(e_M)\). This result inevitably leads to NIMBY conflict with two scenarios: for scenario one, low pollution incinerator is unwilling to allocate compensation \(C(e_M)\) because \(C(e_M)\) is higher than the low pollution incinerator's pollution cost; for scenario two, high pollution incinerator will accept to offer \(C(e_M)\) at first, but the public will eventually realize the truth, and finally, they refuse to accept \(C(e_M)\) as the compensation.

When \(C(e_L) + r > C(e_M)\), the initially low compensation plus indirect compensation is higher than the public's expected compensation, and the public will claim low compensation \(a_L\) by perceived emission \(C(e_L)\). In this case, this equilibrium incents the public by increasing basic low compensation \(C(e_L)\) and indirect compensation \(r\) (Fetanat et al., 2019), then the equilibrium converges to the pooling equilibrium with action \(a_L\). Such a situation is inefficient in reality, as it increases an excess of compensation to satisfy everyone.

4.2. Separation equilibrium

As described above, \(m_H\) will incur a higher compensation cost. Most of the incinerator prefers to choose send \(m_L\) regardless of the real emission levels, which inevitably leads to the pooling equilibrium. To avoid such a situation and to motivate the formation of the separation equilibrium, it is necessary to intervene in this chaotic state with administrative policies (Sheng et al., 2020). Specifically, imposing a penalty cost \(aF\) to the incinerator if the high pollution incinerators deliberately send low pollution message \(m_L\). Here \(a\) denotes the probability of breaking out the NIMBY conflict, and \(F\) indicates the corresponding penalty cost. The penalty will change their eventual payoff results and will affect the incinerator's decision between \(m_L\) and \(m_H\).

Under separation equilibrium, the incinerator will inform the public of real pollution levels and potential health risks. It manifests itself in \(m_L\) when low pollution type and \(m_H\) when high pollution type. The public will update their belief as \(P(\theta_H|m_H) = P(\theta_L|m_L) = 1\) and will claim corresponding compensation, which forms a stable separating equilibrium. If not, the separation equilibrium is unstable. As a result, the NIMBY conflict can be avoided at the separation equilibrium. The new payoff under separation equilibrium is summarized as follows:

**Proposition 2.** In the signaling game for NIMBY conflict, there is a separating equilibrium when \(a > (C(e_H) - C(e_L))/F\) and \(C(e_M) - C(e_L) < r\).

The condition of a stable separating equilibrium is shown in equation (2). (see further details in Appendix B):

\[
\begin{align*}
m_H \text{ if } a > \frac{C(e_H) - C(e_L)}{F} \\
m_L \text{ if } a < \frac{C(e_H) - C(e_L)}{F}
\end{align*}
\]

\(C(e_H) - C(e_L)\) is the incentive for the incinerator to cheat the public, which is decided by compensation and pollution emission. But \(aF\) is a potential penalty for cheating results, which is determined by penalty \(F\) and the exposure probability \(a\). The trade-off between \(C(e_H) - C(e_L)\) and \(aF\) will affect the incinerator's decision.

Fig. 5 shows the relationship curve of belief function \(P(\theta_L) = F(t)\). The gray area in the figure is the stable area where NIMBY conflict does not occur. The intersection point of the gray area and the belief curve is the intersection point of the NIMBY conflict. The red dotted line on the ground is the threshold line for no NIMBY conflict. The value of belief depends on the pollution exposure probability \(a\), which is related to the information transparency \(t\). For the incinerator owner, \((C(e_H) - C(e_L))/F\) determines the relative magnitude of \(a\).

4.3. The payoff matrix for numerical simulation of separation equilibrium

The payoff matrix for numerical simulation can be given by the results of separation equilibrium. As listed in Table 2, we can define the two states \(x\) and \(y\) of the players: the public with \(y\) percentage may accept the incineration, the public with \((1 - y)\) percentage may oppose the incineration. And the high pollution incinerator may cheat with probability \(x\) or reveal the truth with probability \(1 - x\).

The numerical simulation of separation equilibrium can be carried out with MATLAB, taking the result of 0 or 1 as reaching a stable state. If the results are between \((0, 1)\), this state is still unstable. We can get the three different ESS (Evolutionary Stable Strategy) according to the Jacobian determinant and trace (Huang et al., 2016) in Table 3. To resolve the NIMBY conflict, we hope the high pollution incinerator will send \(m_H\) and then the public will accept the incinerator. That means \(x\) and \(y\) should converge to 0 and 1, respectively.

| Table 2 | Payoff matrix under separation equilibrium. |
|----------|---------------------------------------------|
| Payoff matrix | The high pollution incinerator |
|          | \(m_L(x)\) | \(m_H(1 - x)\) |
| The public | Accept \((y)\) | \((C(e_L) - H(e_H) + r, \pi - C(e_L) - C(e_H), \pi - C(e_H), \pi - C(e_L))\) |
|          | Reject \((1 - y)\) | \((C(e_M) - H(e_H), \pi - C(e_M))\) |
|          | \((C(e_M) - H(e_H), \pi - C(e_M))\) | \((C(e_L) - H(e_H), \pi - C(e_L))\) |

| Table 3 | Summary of ESS under different conditions. |
|----------|---------------------------------------------|
| Conditions | ESS |
| \((C(e_M) - C(e_L))^2 + (C(e_M) - C(e_L))r < 0, r < 0\) | (1,0) |
| \(-(C(e_H) - C(e_L) - aF)((C(e_H) - C(e_L)) < 0, -aF < 0\) | (1,1) |
| \(-(C(e_H) - C(e_L) - aF)((C(e_H) - C(e_L)) > 0, -aF < 0\) | (0,1) |

## Page 7

5. Results and discussion

5.1. NIMBY conflict mediation by separation equilibrium

The public is the stakeholder but can only passively accept authenticity information while the incinerator is dominant to provide arbitrary pollution type messages. In the case of information asymmetry, the pooling equilibrium will induce the occurrence of NIMBY conflict. The deduction to the Signaling game model can explain how the expected benefit affects the behavior of both.

It has been established that there will be no NIMBY conflict when the penalty cost is higher than the incentives for cheating, e.g., \(aF > C(e_H) - C(e_L)\). As shown in Fig. 6, the reality is represented by the black dashed line, and the threshold to prevent NIMBY conflict is represented by the red dashed line. When the reality is lower than the threshold, it is a conflict situation.

The transformation may benefit or penalize the incinerator, and the intervene also includes self-driven or enforcement, which constitutes the external intervention and internal intervention. Our analyses are abstracted into moving the different dashed lines in Fig. 6.

As shown in Fig. 6(a), the junction \(b_1\) of the gray area and the belief curve is the intersection point for breaking of NIMBY conflict, and the junction \(a_1\) of the black dashed line and the belief curve is the actual point. If the intersection point \(a_1\) is lower than the intersection point in the gray area, there is a NIMBY conflict, but if the intersection point \(a_1\) is above the intersection point in the gray area, peace is maintained. For Fig. 6(a) case, the distance between the intersection point \(a_1\) and the intersection point \(b_1\) reflects the difficulty of resolving the NIMBY conflict. In Fig. 6(b), (c) and 6(d), we use intervention measures to resolve the NIMBY conflict. The intersection points \(b_1\) and \(b_2\) represent the intersection points before and after the conflict intervention respectively. In Fig. 7, although the belief curve is different, the meaning of the intersection point is the same. The intersection points \(b_3\), \(b_4\), and \(b_5\) with different colors also represent the effectiveness of mediating NIMBY conflict by different interventions.

5.1.1. External intervention: transform pooling equilibrium to separation equilibrium

(a) Mandatory information disclosure

Because information transparency will expose the cheating behavior, it will deter the incinerator from lying about its actual pollution level (Yang and Yang, 2019). In addition, increasing information transparency is an effective measure to mitigate the protest from the public for constructing incineration facilities (Kikuchi and Gerardo, 2009) and will result in greater support for incineration facilities (Bidwell, 2016). In our model, the transparency level corresponds to a specific belief following the belief function \(P(\theta_t) = F(t)\), and the public will take action according to the expected benefit calculated by belief probability.

There are many measures to motivate information transparency, with increasing public participation being one of the most straight forward approaches to build public trust (Teo and Loosemore, 2017). Other measures include public interviews, open conversations, and others (Van Maasakkers and Oh, 2020). They all point toward a better information disclosure scheme.

As we can see from Fig. 6(a), \(T_1\) and the corresponding \((C(e_H) - C(e_L))/F_1\) are lower than \(T_2\) and \((C(e_H) - C(e_L))/F_2\), and it will lead to NIMBY conflict. When the government forces the incinerator to increase transparency from \(T_1\) to \(T_2\) (intersection point \(a_1\) moving to \(b_1\)), the reality moves to the threshold, reaching the No-Conflict gray area. That means the higher transparency could prevent the incinerator from cheating and releasing the NIMBY conflict.

(b) Regulation mediation

NIMBY conflict may still occur even with mandatory disclosure due to the public being unable to identify the reliability of the information. Thus, the government should take external measures to regulate the market further. The pollution tax or pollution penalty is a classical instrument for correcting excess pollution (Saveyn, 2012). In our model, the penalty for environmental emission increases the cheating penalty \(F\). The environment penalty should be high enough to make the incinerator have to send the true pollution type message.

As we can see from scenario Fig. 6(b), the departure between the reality and threshold comes from the difference from \(F_1\) and \(F_2\). Imposing additional environmental penalty \(F\) on \(F_2\), the threshold \((C(e_H) - C(e_L))/F_2\) could be moved to the \((C(e_H) - C(e_L))/(F_2 + F)\), and reach reality \(\frac{C(e_H) - C(e_L)}{F_1}\). Correspondingly, the intersection point \(b_1\) in Fig. 6(b) moves to \(b_2\), and reaches the intersection point \(a_1\). The NIMBY conflict could then be resolved. Note that the instruments of environmental penalty have been generally applied to environmental protection fields. The same logic may also be used in handling the NIMBY conflict.

5.1.2. Internal intervention: transform unstable separation equilibrium to stable separation equilibrium

It is beneficial for the local government to relieve the NIMBY conflict through mandatory information disclosure and regulation mediation. But external interventions are just a basis of separation equilibrium. There is still a chance that the game will turn into the pooling

## Page 8

equilibrium. For the purpose of resolving the NIMBY conflict radically, the incinerator should take necessary internal intervention measures to drive themselves constraint consciousness. The measures should drive active pollution abatement and guide a rational risk attitude.

(a) Active pollution abatement mediation

For the incinerator, the inducement of NIMBY conflict is due to compensation being higher than the level offered. According to the calculation method of the marginal pollution reduction cost of environmental economics, the pollutant discharging compensation of the incinerator needs to be subsidized to the surrounding residents. The costs of all subsidies should be very high. From the perspective of long-term benefits, only through the investment and construction of effective pollution control facilities can the incinerators effectively reduce the amount of emissions subsidies.

As we can see from scenario Fig. 6(c), lower bound \((C(e_H) - C(e_L))/F\) is positively related to high pollution incinerator emission. Once high pollution is reduced from \(e_H\) to \(e_H - e\), the compensation correspond to high pollution is also reduced from \(C(e_H) - C(e_L)\) to \(C(e_H - e) - C(e_L)\). At first, the black dashed line in Fig. 6(c) is lower than the red dashed line at first, and then the lower bound moves from \((C(e_H) - C(e_L))/F_2\) to \((C(e_H) - C(e_L))/F_1\), reaching the black dashed line and making it reach the gray area when pollution \(e\) is reduced. On this case, NIMBY conflict is possibly avoided. Therefore, the pollution abatement for high pollution incinerators is a reasonable way to resolve the NIMBY conflict.

(b) Risk attitude mediation

The intervention aim of public risk attitudes is to guide public opinions towards incineration facility construction and operations and transfer the public's belief function from an opposing sheep-flock effect to a supporting sheep-flock effect (Zhao et al., 2020). In this regard, risk attitude intervention can be combined with other interventions to produce more effective mitigation measures.

As shown in Fig. 7, for the same level of information transparency, the public with a supportive attitude gets the most belief, but those with the opposite attitude get the least belief, which reflect the different intersection points \(b_3\), \(b_4\), and \(b_5\). On the contrary, scenario Fig. 7(e) shows that a supportive public attitude requires the lowest level of information transparency to reach the same level of belief. Those with an opposed attitude need the highest information transparency level. This result suggests that changing the risk attitude of the public, especially when they hold an opposite risk attitude, can significantly reduce the cost for resolving NIMBY conflict. Specifically, when the public is with an opposed attitude, the cost of information transparency is \(T_4 - T_1\). After changing public risk from opposed to supportive, the cost reduces to \(T_2 - T_1\), with the cost difference being \(T_4 - T_2\).

5.2. Numerical simulation of Songjiang case: from the opposite to the supportive for MSW incineration facility construction

Shanghai is the most economically developed megacity in China, and it is also a city representative of the best combination of Eastern and Western cultures in China. Similar to the urban characteristics of Tokyo and Taipei, where many NIMBY conflicts of incineration facilities were documented in history, the high population density and rapid economic growth in Shanghai have caused the difficulty in siting of waste treatment facilities, and the hidden risks of NIMBY conflicts occur from time to time. Since the beginning of this century, Shanghai has laid out a number of waste incineration facilities construction projects to quickly promote the realization of Shanghai's zero-landfill plan for domestic waste. Songjiang, located in the northeast area of Shanghai, ranks 10th in Shanghai's GDP. As a satellite city of Shanghai, Songjiang undertook the functions of industrial transfer and crowd introduction from the central town. In response to the increasing pressure on MSW disposal, the Songjiang government initiated the construction of the MSW incinerator in 2013. The new incinerator with a waste capacity of 500 tons per day took a 250 million investment. The mitigation of the NIMBY conflict in Songjiang MSW incineration facility landing is a valuable demonstration of signaling game model application. We use the questionnaire data (shown in Appendix C) to simulate the equilibrium process of separating equilibrium in MATLAB. The results of the numerical simulation are shown in Fig. 8.

At the first stage of site construction, the situation could be seen as complete information asymmetry. The incinerator remained resilient or provided homogeneous information. Many students around the incinerator said: "skepticism about incinerators is overwhelming, and the current situation is complex, with so little authoritative information from the government, it's no wonder people are opposed." Most residents around the site also worried about the odor and dioxins. This situation is well-aligned with key characteristics of the pooling equilibrium. As listed in Appendix C, the survey in 2013 showed an opposed attitude to this project at first. 82.5% of the respondents do not believe any information from the government or media. 87.8% of the respondents disagree or significantly disagree with the construction of the incinerator. Only 1.8% and 5.7% of the respondents accepted or were favorable of the incinerator. Thus, we choose the interval of \([3\%, 13\%]\) for \(x\) and the interval of \([70\%, 80\%]\) for \(y\) to simulate. Setting parameter value \(C(e_M) = 13, H(e_H) = 15, C(e_L) = 12, F = 6, \alpha = 0.1, r = -4\), the penalty is slight \((\alpha F < C(e_H) - C(e_L))\). As is shown in Fig. 8 (a), the result converges to \((1, 0)\), which indicates that the public will always reject the

## Page 9

MSW incineration facility construction, and the high pollution incinerator will always cheat the public.

At the second stage, the public protest to the incinerator was broken. The government paid attention to the public demands and adopted some combined measures to resolve and avoid the NIMBY conflict. The government tended to increase information transparency, which contributed to forming a separating equilibrium. To get support for the incinerator, the director of Songjiang District Greening and Urban appearance Bureau was interviewed by the public, who assured the public that the state-of-the-art incinerator technology would be adopted. The emission index of flue gas pollutants will be much lower than the EU2000 standard. The government leader encouraged more people to visit adjacent WIF with the most advanced pollution-controlling facilities and learn about the standardized operation process. When the incineration plant was ignited and operated, the residents around the incineration plant discovered that the advanced deodorization, flue gas purification, regional greening, and other pollution controls that were originally promised by the incinerator had been well completed. Apart from advertising the advanced technology, the government pledged to build green forests to beautify waste incinerators and moved the closed residents with extra compensation. The incinerator also agreed to invest more to adopt advanced facilities to prevent possible emissions in the incineration process. In addition, there is a large electronic screen in front of the incinerator showing the pollution concentration in real-time, such as \(CO, NO_x, HCL, SO_2\), the air quality can also be found on the Ministry of Ecology and Environment website, which gave the public the right of supervision. Since then, the second survey showed that 53.7% of respondents believed the information from the government and media. 11.2% and 17.6% of respondents were favorable or accepted the incinerator. In this case, we choose the interval of [20%, 30%] for \(x\) and the interval of [70%, 80%] for \(y\) to simulate. Setting parameter value \(C(e_M) = 15, H(e_H) = 17, C(e_L) = 14, F = 6, \alpha = 0.4, r = 4\), the compensation increase but the penalty is still minor (\(aF < C(e_H) - C(e_L)\)). As shown in Fig. 8 (b), the result converges to (1, 1), which suggests that the public changes to accept the MSW incineration facility construction, but the high pollution incinerator will still cheat the public. That means the public will temporarily accept the incinerator for higher compensation. But in the case when they realize the cheating behavior, the NIMBY conflict will still break out.

In the third stage, the Songjiang district government kept afforesting the areas around the incinerator for the next three years. The infrastructure construction was also on the agenda, which benefited both waste transportation and resident trips. Meanwhile, the Songjiang government took legislation to inspect the pollution emission, increased corresponding penalty \(aF\) for disclosure cheating, and excessive emissions. Some necessary fiscal was used for the above measures. In this case, the third survey in Appendix C showed that a significant amount of people had changed their minds. 81.3% of respondents believed in information from the government and media. 22.3% and 35.6% of respondents were favorable or accepted the incinerator. To verify the effects, the interval of [50%, 60%] for \(x\) and interval of [70%, 80%] for \(y\) are selected. Setting parameter value \(C(e_M) = 15, H(e_H) = 17, C(e_L) = 14, F = 7, \alpha = 0.5, r = 4\), the penalty increase (\(aF > C(e_H) - C(e_L)\)). As is shown in Fig. 8(c), the result will slowly converge to (0, 1), implying that the public accepted the MSW incineration facility construction, and the high pollution incinerator will send the real message \(m_H\). Because the penalty is not tremendous, the incinerator may reach equilibrium over a long period of time. If we increase the penalty to \(F = 10\) and \(\alpha = 0.8\), the convergence process will become much faster, as shown in Fig. 8(d).

## Page 10

5.3. Implication of results: synergetic interventions

The resolution of potential NIMBY problem through entire process from site selection, construction to operation for Songjiang waste incineration facility has experienced a qualitative change from opposition to support. The long-term successful operation of incineration facilities for Osaka in Japan, BALI in Taiwan and SELCHP in UK with acceptance and preference of surrounding residents, has further verified the NIMBY to YIMBY (Yes in my backtard) is possible (SELCHP, 2021, Sensa Networks, 2018; Bali Refuse Incineration Plant, 2021).

Although the original, solutions and measures of the NIMBY problem in incineration facilities around the world are diverse, information asymmetry is considered as one of the crucial factors resulting in the site selection failure of WTE (Cong et al., 2021). Our suggested signaling game model provides a new method for government to handle the NIMBY conflict. In the case of information asymmetry, the pooling equilibrium triggered by information asymmetry is the source for NIMBY conflict. Driving the pooling equilibrium to the separation equilibrium is a major approach to resolving NIMBY conflicts.

As mentioned above, a single intervention can effectively alleviate possible NIMBY conflicts. The external intervention will prompt the incinerator to actively disclose the true emission information and increase the penalty cost for illegal and excessive emissions in order to prevent the incineration plant from cheating effectively. Among the ways of external intervention, public participation can be a reasonable solution for mitigating NIMBY risk (Zhang et al., 2018). Community engagement can effectively enhance the public trust in local government and related to the WTE incineration project (Liu et al., 2018). If the communications are open as early as possible, and information is also transparent and accessible, the relationships between the public and the incinerator would be more positive (Kikuchi and Gerardo, 2009). Internal intervention is an active constraint consciousness. In response to the increasing environmental pressure and the external constraints of stricter emission standards, the incinerators themselves should actively increase investments in environmental protection facilities and technical transformations to promote pollution reduction. The incinerators should also guide the public to a rational risk attitude by strengthening various forms of interactive communication and publicity with local governments and community residents.

More importantly, the NIMBY conflict is a comprehensive result of the superposition of various contradictions. The effective alleviation of the NIMBY phenomenon requires coordinated measures from multiple dimensions of the environment, economy, and society. Yang considered that project location, benefits compensation, publicity and education, public decision, public participation, the rule of law, and multiple governance have distinct influences on the NIMBY crisis transformation process (Yang et al., 2019a,b). Therefore, it would be more beneficial to adopt a combination strategy to manage the NIMBY conflict. As we can see from scenario Fig. 6(d), on the one hand, we aim to move reality to the threshold by increasing transparency. On the other hand, active pollution abatement with the environmental penalty \( F \) can effectively move the threshold to reality. Also, the intervention on developing public risk attitude can produce expected good results. These combination measures will get two-way intervention, making it easier to resolve the NIMBY conflict.

In short, the synergetic intervention measures proposed by the signal game model is to prevent and solve the hidden dangers of NIMBY conflicts that may be induced by information asymmetry through the combination of external intervention and internal intervention. They can be summarized as increasing transparency on the whole process whatever constructing or running, increasing the illegal penalty during facility running, increasing the indirect compensation after the construction, and increasing the interactive communication of the incinerator with the public.

6. Conclusions

NIMBY conflict is a kind of conflict of interest caused by the negative externalities of local facilities. Our signal game model highlights a new method for the government to effectively mediate NIMBY conflicts, and enriches the current literature on solving NIMBY conflicts.

Under the signaling game theoretical framework, the pooling equilibrium triggered by information asymmetry is the source for NIMBY conflict. Driving the pooling equilibrium to the separation equilibrium is a major approach to resolving NIMBY conflicts. To realize the separation equilibrium, the combination of external and internal interventions can effectively prevent and solve information asymmetry.

A high level of information transparency is crucial for preventing information asymmetry. The government must enforce the incinerator to actively disclose accurate information by placing strict regulations and administrative penalties. It is also important to encourage public engagement in the initial state of sitting WIF and help the public develop a rational risk attitude. More importantly, the incinerator should actively reduce pollution emissions through technical advancement and facility retrofitting in addition to necessary eco-compensation to the public.

This research should also emphasize some limitations that future research should address. Although transparency and other mediation are seen as solutions to avoid NIMBY conflicts, the interaction between different mediation methods should not be overlooked. In addition, compensation is an effective means to alleviate the conflicts, and attention should be paid to the public's acceptance of different compensation levels and methods and their pros and cons.

CRediT authorship contribution statement

Shengfei Jin: Methodology, Writing – original draft. Yao Wang: Methodology, Writing – review & editing. Xinwu Qian: Conceptualization, Writing – review & editing. Jizhi Zhou: Resources. Yongyou Nie: Data curation. Guangren Qian: Supervision, Funding acquisition.

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Appendix A. Game steps between the incinerator vs. the public

Step 1. The nature firstly draws the type of incinerator, \(\theta \in \Theta_I\), where \(\theta_I = \{\theta_H, \theta_L\}\) is the type space of incinerator. The incinerator is endowed with private information about his type \(\theta\), which creates an information asymmetry for the public. At this step, the public is not aware of \(\theta\) and their knowledge on the type of the incinerator is based on the prior probability \( p \) of \(\theta_L \).

Step 2. After observing the type \(\theta\), the incinerator chooses to send a signal from their message space \( M = \{m_L, m_H\} \), and declares the corresponding degree of environmental pollution.

Step 3. After observing the message from the incinerator, the public sends the feedback to claim the amount of compensation from their action space \( a = \{a_L, a_H\} \) based on their belief models. \( a_L \) means claiming low or high compensation \( C(e_L) \), to respond to the message. \( a_H \) means claiming high

## Page 11

compensation \(C(e_M)\). To prevent individuals from deliberately claiming a higher compensation for their self-interest (Esaiaason, 2014), we consider that the public will receive additional benefit \(r\) if they claim a lower than expected compensation level. And the incinerator can make use of the saved compensation cost to increase the public's benefit by other means, such as improving road conditions, building recreational facilities and increasing green areas (Giaccaria and Frontuto, 2012; Huang et al., 2015).

Step 4. The action of the incinerator and the public will determine their health risk-benefit payoff. Various combinations of actions lead to different payoff levels, as shown in Fig. 2, and we introduce \(\pi\) that is the normal profit of the incinerator.

Appendix B. Proof for the equilibriums

(1) Proof for Proposition 1.

According to Bayesian rules, the updated public beliefs are \(P(\theta_I|m_L) = p\), \(P(\theta_H|m_L) = 1 - p\) under pooling equilibrium. For the message \(m_L\), the public will choose the corresponding action that could bring the greatest expected benefit: \(action(m_L) = \max((m_L, a_H; p\theta_L + (1 - p)\theta_H), (m_L, a_L; p\theta_L + (1 - p)\theta_H)) = \max(C(e_L) + r, C(e_M))\). When \(C(e_L) + r > C(e_M)\), the public chooses \(a_L\). When \(C(e_L) + r < C(e_M)\), the public chooses \(a_H\).

(2) Proof for Proposition 2.

According to Bayesian rules, the updated public beliefs are \(P(\theta_H|m_H) = P(\theta_L|m_L) = 1\) under separating equilibrium. For the message \(m_L\) and \(m_H\), the actions of the public are: \(action(m_L) = \max((m_L, a_H; \theta_L), (m_L, a_L; \theta_L)) = \max(C(e_M) - H(e_L), C(e_L) - H(e_L) + r)\). When \(C(e_M) - C(e_L) < r\), the public chooses \(a_L\). When \(C(e_M) - C(e_L) > r\), the public chooses \(a_H\).

However, we are necessary to check whether the incinerator has an incentive to send messages honestly. Because the public's action is given \((a_L\) when \(m_L)\), the incinerator may cheat the public and pay low compensation (send message \(m_L\) when high pollution type \(\theta_H\)). For the type \(\theta_H\), the message of the public is: \(message(\theta_H) = \max((m_H, a_H; \theta_H), (m_L, a_L; \theta_H)) = \max(\pi - C(e_H), \pi - C(e_L) - \alpha F)\). When \(\alpha F > C(e_H) - C(e_L)\), the separating equilibrium occurs.

Appendix C. The survey of Songjiang case from the opposite to the supportive for WIF construction

| Questions and options | Before construction | During publicity | After construction |
|------------------------|----------------------|------------------|-------------------|
| Q1: Acceptance with incinerator |                  |                  |                   |
| 1). Very acceptant      | 1.8%                | 11.2%           | 22.3%             |
| 2). Acceptant         | 5.7%                | 17.6%           | 35.6%             |
| 3). It does not matter | 4.7%                | 16.9%           | 27.8%             |
| 4). Disagreed         | 43.6%               | 35.7%           | 8.6%              |
| 5). Very disagreed   | 44.2%               | 18.6%           | 5.7%              |
| Q2: The incinerator will benefit public |                  |                  |                   |
| 1). Acceptant         | 12.5%               | 37.7%           | 46.6%             |
| 2). Indifferent      | 21.7%               | 35.2%           | 40.1%             |
| 3). Disagreed         | 65.8%               | 27.1%           | 13.3%             |
| Q3: Credibility of incineration information |                  |                  |                   |
| 1). Completely distrustful | 46.7%               | 26.1%           | 3.1%              |
| 2). Untrustworthy     | 35.8%               | 27.6%           | 6.7%              |
| 3). Not clear         | 8.1%                | 15.8%           | 8.9%              |
| 4). Credible         | 7.3%                | 18.4%           | 43.2%             |
| 5). Very credible     | 2.1%                | 12.1%           | 38.1%             |
| Q4: Risk attitude distribution |                  |                  |                   |
| 1). Supportive attitude | 7.5%                | 28.8%           | 57.9%             |
| 2). Neutral attitude  | 4.7%                | 16.9%           | 27.8%             |
| 3). Opposed attitude  | 87.8%               | 54.3%           | 14.3%             |

References

Abed-Elmdoust, A., Kerachian, R., 2012. River water quality management under incomplete information: application of an N-person iterated signaling game. Environ. Monit. Assess. 184, 5875-5888. https://doi.org/10.1007/s10661-011-2387-x.

Achillas, C., Vlachokostas, C., Moussiopoulos, N., Banias, G., Kafetzopoulos, G., Karagiannidis, A., 2011. Social acceptance for the development of a waste-to-energy plant in an urban area. Resour. Conserv. Recycl. 55, 857-863. https://doi.org/10.1016/j.resconrec.2011.04.012.

Bali Refuse Incineration Plant, 2021. https://baliplant.epd.ntpc.net.tw/tw/.

Berthome, G.E., Thomas, A., 2017. A context-based procedure for assessing participatory schemes in environmental planning. Ecol. Econ. 132, 113-123. https://doi.org/10.1016/j.ecolecon.2016.10.014.

Bidwell, D., 2016. The effects of information on public attitudes toward renewable energy. Environ. Behav. 48, 743-768. https://doi.org/10.1177/0013916514554696.

Cao, J., Xiong, Z., He, Z., 2010. Incentive mechanism of resident behavior in household waste separation based on revenue sharing contract. Ind. Eng. J. 13, 19-23.

Chen, H., Lu, W., Du, L., 2020. Stochastic evolutionary scenario analysis of risk set clustering NIMBY conflicts events. Chinese J. Manag. Sci. 28, 131-141. https://doi.org/10.16381/j.cnki.issn1003-207x.2020.04.012.

Chiu, C.-P., Lai, S.-K., 2009. An experimental comparison of negotiation strategies for siting NIMBY facilities. Environ. Plann. B. 36, 956-967. https://doi.org/10.1068/b35037.

Claro, E., 2007. Exchange relationships and the environment: the acceptability of compensation in the siting of waste disposal facilities. Environ. Val. 16, 187-208. https://doi.org/10.3197/096327107780474519.

Cong, X.H., Wang, L., Ma, L., Skibniewski, M., 2021. Exploring critical influencing factors for the site selection failure of waste-to-energy projects in China caused by the "not in my back yard" effect. Eng. Construct. Architect. Manag. 28, 1561-1592. https://doi.org/10.1108/ecam-12-2019-0709.

Eguchi, S., 2020. NIMBY (not in my backyard) conflicts: a simple game-theoretic analysis. Asia-Pac. J. Reg. Sci. 4, 821-833. https://doi.org/10.1007/s41685-020-00166-4.

Esaiasson, P., 2014. NIMBYism - a re-examination of the phenomenon. Soc. Sci. Res. 48, 185-195. https://doi.org/10.1016/j.ssresearch.2014.06.005.

Eurostat, 2021. Municipal Waste Treatment 2019. https://www.cewep.eu/municipal-waste-treatment-2019.

## Page 12

Table 1: Summary of the study's findings on the impact of different interventions on various outcomes related to the COVID-19 pandemic.

