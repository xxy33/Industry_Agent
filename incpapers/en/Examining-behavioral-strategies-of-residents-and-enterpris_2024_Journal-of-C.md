## Page 1

Examining behavioral strategies of residents and enterprises in the context of subsidy phase-outs for waste incineration power plants

Xiumei Xu\textsuperscript{a, *}, Qian Wu\textsuperscript{b}, Yicheng Huang\textsuperscript{a}, Caihua Dong\textsuperscript{c}, Chao Feng\textsuperscript{d, **}

\textsuperscript{a} China University of Petroleum (Beijing) at Karamay, Karamay, 834000, China
\textsuperscript{b} School of Economics, Ocean University of China, Qingdao, 266100, China
\textsuperscript{c} Beijing Shangfang Smart Clean Energy Co., Ltd., Beijing, 100124, China
\textsuperscript{d} School of Economics and Business Administration, Chongqing University, Chongqing, 400030, China

A R T I C L E I N F O

Handling Editor: Jian Zuo

Keywords:
Waste incineration power generation
Evolutionary game
Eco-compensation standard
Simulation
Subsidy policy phase-outs
Compensation principles

A B S T R A C T

An evolutionary game model was utilized in this study to simulate logical behaviors for bounded rational players in a market-oriented environment, centered on the phasing out of subsidies for waste incineration power plants. The findings reveal that (1) enterprises are willing to leverage market mechanisms to address operational requirements through environmentally conscious innovations. These include reducing carbon footprint, conserving energy, and strictly monitoring pollution emissions. (2) Residents tend to adopt cooperative strategies in the game over the long term, experiencing reduced waste disposal fees and increased overall benefits. The community’s support notably increases as the company lowers fees to just 40% of the initial rate. (3) Both players demonstrate marked sensitivity to the corporate revenue augmentation factor; when it surpasses a threshold of 1.025, the company can sustain technological advancements and reach equilibrium. (4) The market-oriented ecological compensation bolsters enterprise-community cooperation, effectively reducing public opposition to waste incineration facilities. An innovative ecological compensation model was established in this study, which integrates positive and negative external influences while balancing the principles of compensating victims and ensuring beneficiaries’ contributions.

1. Introduction

China’s municipal solid waste surged from 164 million tons in 2011 to 242 million in 2019 (Wei et al., 2022), marking a 6.2% annual increase (Meng et al., 2021). In response, cities are increasingly turning to waste incineration. This practice not only manages waste but also can generate electricity, reduce landfill usage, and promote resource recovery (Li et al., 2015). At the national level, China is addressing its waste crisis by engaging in public-private partnerships (PPPs) to develop waste-to-energy (WtE) plants. This collaborative strategy enhances waste management and sustainable energy production by combining government oversight with the efficiency of the private sector, showcasing innovative solutions to environmental challenges (Wang et al., 2019).

Recent studies have emphasized the efficacy of PPPs in attracting private investment and easing the financial burden on governments (Li et al., 2023). Private entities play a crucial role in funding and constructing WtE projects to complement public efforts (Cui et al., 2020). Developing nations tend to find PPPs particularly useful for establishing pollution control infrastructure (Jayasena et al., 2021). Since 2014, China has mandated PPPs for public services and environmental projects, including waste disposal (Cai et al., 2020). However, the withdrawal of subsidies in 2020 has posed challenges in terms of supply and funding for these projects (Xu, 2021). This review highlights the need for balanced PPP frameworks to sustain infrastructure without over-reliance on government subsidies.

In the realm of WtE plant research, the externalities of incineration plants are delineated as both beneficial and detrimental. Environmental benefits encompass energy conservation, carbon offsets, and material recycling, while social benefits include job generation and improved ecological conditions of traditional waste-management methods (e.g., Sun et al., 2018; Yao et al., 2019). Economic positives are associated with efficient land use and revenues from affordable electricity (Sjodin, 2002). Conversely, detrimental impacts involve pollutant emissions like

\textsuperscript{*} Corresponding author.
\textsuperscript{**} Corresponding author.
E-mail addresses: 812994739@qq.com (X. Xu), 1145306958@qq.com (Q. Wu), 2659301192@qq.com (Y. Huang), littlefc@126.com (C. Feng).

## Page 2

heavymetals and dioxins (Yan et al., 2018). Moreover, public opposition, often driven by inadequate data transparency and underappreciated benefits, results in “not in my back yard” (NIMBY) phenomena; 12 significant incidents of NIMBYism were recorded in China from 2007 to 2016 (Song et al., 2017).

Much of the literature centers on negative externalities, while factors related to compensating for positive externalities have been largely overlooked. The duality of these externalities in waste incineration power generation necessitates a thorough exploration of ecological compensation. It is very important to alleviate the negative impact on neighborhoods due to lack of understanding of the benefits of plants (Liu et al., 2021a). Ecological compensation typically involves financial incentives or community development efforts that can address local concerns and build trust among stakeholders (Ren et al., 2016). This approach not only facilitates societal acceptance of incineration facilities but also fosters a positive dynamic between these facilities and the communities they serve. Establishing an effective compensation mechanism encourages broader social support and ensures the efficient and sustainable operation of WtE projects (Lu et al., 2023b). Thus, ecological compensation serves as both a mitigative strategy and a proactive measure for promoting environmental justice.

Within academia, the compensation principle is generally termed “compensating the injured” (e.g., Levacher and Meur, 2022; Wan et al., 2022) and has been the primary focus of research on this topic. The “beneficiary pays” principle has received less attention. Current research mainly focuses on government subsidies and transfer payments as compensatory sources for polluted infrastructure (e.g., Zhao et al., 2016; He and Lin, 2019), neglecting market-oriented eco-compensation mechanisms. The phasing-out of subsidies for WtE plants requires WtE projects to rely on their own operations management and technological innovations rather than financial support from the government. Consequently, WtE enterprises must increase efficiency, reduce pollution and emissions, and adopt a market-based compensation mechanism to sustain future development. By balancing the advantages and disadvantages of these facilities, the community’s acceptance of WtE may be improved.

This paper aims to examine the implementation of ecological compensation mechanisms, focusing on market-oriented strategies to address externalities associated with WtE plants. Firstly, an innovative ecological compensation model for WtE plants is proposed, which systematically accounts for the comprehensive effects of positive and negative externalities. Emphasizing “compensating the injured” and “beneficiary pays” principles hold theoretical and practical significance for balanced policies and sound enterprise-level environmental responsibilities. Secondly, by focusing on the market-oriented ecological compensation mechanism, this paper provides a framework for PPP-based WtE projects to shift from relying on government subsidies to using market resources. This economic transformation is of great practical significance for modern public infrastructure projects. Finally, an ecological compensation game model is proposed as a novel tool for understanding the influence of key parameters on the equilibrium state of two players in the market (i.e., enterprises and residents). This model can help policymakers and enterprise managers adjust their strategies to cope with market changes and ensure the sustained, balanced development of economic and environmental goals.

The remainder of this paper is organized as follows. Section 2 reviews the literature related to evolutionary game theory. Section 3 proposes the theoretical hypotheses established in this study. Section 4 describes the proposed models and evolutionary game process. Section 5 presents model simulations. Section 6 provides a brief summary and conclusion.

2. Literature review

Positive externalities of waste incineration power generation, such as emissions reduction, land conservation, energy generation, and resource reuse, have been explored in previous studies (e.g., He and Lin, 2019; Yao et al., 2019; Escamilla-García et al., 2020). However, the key focus of these studies is generally the negative effects of waste incineration. Concerns have been raised regarding significant amounts of acidic gases, organic pollutants, particulate matter, and heavy metals, all of which can severely threaten the environment (e.g., Chu et al., 2022; Lan et al., 2022; Chuai et al., 2022). These threats lead to opposition from residents, commonly referred to as “NIMBY incidents” (e.g., Baxter et al., 2016; Liu et al., 2021b). To mitigate this, transparent communication with the public about the benefits of incineration power generation can shift the public’s mindset from NIMBY to “yes in my backyard” (YIMBY) (e.g., Liu et al., 2018; Liu et al., 2019).

Eco-compensation is a widely used method for balancing public and private interests to prevent NIMBY incidents. Developing a comprehensive compensation mechanism can increase public support for construction projects and facilitate a transition from NIMBY to YIMBY (e.g., Zaal et al., 2014; Kermagoret et al., 2016; Haraldsson et al., 2020). For example, incentives like tax breaks or funding local initiatives can promote sustainable community development and enhance the well-being of residents in affected areas (e.g., Jia et al., 2017). The “compensating the injured” principle has long dominated eco-compensation in WtE projects, however, insufficient research attention has been paid to the positive externalities of these projects.

To ensure an equitable compensation process, elucidating the underlying rationale for the relationships among all the involved parties is essential. Pollution compensation, which lies at the core of the issue, is highly complex given the intertwined interests of the government, enterprises, and residents (Song et al., 2017). Evolutionary game theory (EGT) serves as a valuable research tool for analyzing the dynamics of learning and adaptation in infinitely repeated games played by boundedly rational agents (Szabó and Fáth, 2007). EGT differs from traditional game theory by eliminating the perfect rationality assumption, aligning more closely with real-world conditions. For a bounded rationality analysis, the key elements are modified game players’ strategies and learning processes (Wang et al., 2022b). Smith and Price (1973) proposed the evolutionarily stable strategy (ESS) concept for symmetric population games, marking the origins of EGT. Subsequently, Taylor and Jonker (1978) introduced the idea of replicator dynamics when studying ecological evolution, further advancing EGT.

In power market research, EGT has become an important tool for analyzing the behavior of market participants. For example, Cheng et al. (2020) discussed the competitive strategy and equilibrium state of the power market using an evolutionary game model. Later, Cheng et al. (2021) used a multi-group evolutionary game simulation to observe the profound impact of different participants’ behavioral decisions on market efficiency and stability. In 2022, they further put forward a general two-population \(n\)-strategy evolutionary game model to examine the long-term bidding strategy in the deconstructed electricity market (Cheng et al., 2022). This model not only reflects the influence of market mechanisms, but also captures the specific influence of the market environment on bidding strategies, solidifying EGT’s efficacy in electricity market strategy analysis.

In the waste management field, Wang et al. (2022b) developed an evolutionary game to assess the effectiveness of urban solid waste sorting strategies, involving key stakeholders, i.e., the government, businesses, and citizens. Similarly, Teng et al. (2022) used EGT to evaluate rural waste charging systems, focusing on the behavior of governments and agricultural workers. Shen et al. (2018) investigated the dynamics between contractors and material suppliers in recycling construction waste, while Du et al. (2020) highlighted the necessity of public engagement in this domain through a tripartite game model. Although these studies effectively employed EGT to decipher complex socio-economic behaviors in waste management, few considered the dynamics between polluters and compensators (Yao et al., 2019). Furthermore, there is not sufficient empirical evidence to substantiate the theoretical findings of EGT in the context of phasing out subsidies for

## Page 3

WtE plants. Most applications concentrate on short-term behaviors and immediate outcomes, ignoring the long-term impact of stakeholder decisions on the sustainability of waste eco-compensation efforts.

Given these research gaps, it is essential to consider both positive and negative externalities of WtE plants. EGT was utilized in the present study to explore interactions between residents and WtE plants, emphasizing effective strategies to minimize expenses and enhance benefits for both parties, thereby supporting sustainable waste policy development.

3. Hypotheses and notations

3.1. Evolutionary game process

As China gradually reduces compensation for WtE projects, the conventional reliance on government subsidies becomes impractical. The government's role must adapt in accordance with the withdrawal of subsidy policies, which requires constant adjustments based on the market and residents' reactions (Fang et al., 2018). To ensure the sustainable operation of domestic waste incineration power plants, a market-oriented eco-compensation mechanism should be adopted and domestic waste incineration treatment fees should be adjusted promptly. This paper aims to streamline the PPPs between the government and WtE enterprises by treating them as an integrated entity. Additionally, the costs of renovating obsolete project buildings and project maintenance are factored into waste disposal expenses. The compensation strategy incorporates both "beneficiary pays" and "compensating the injured" principles.

Market-based pricing for domestic waste management is a commonly used waste management strategy internationally. However, despite the implementation of waste charging systems in over 300 cities in China, many residents oppose it. A recent survey in Shanghai revealed that 51.5% respondents are unwilling to pay for waste disposal (Wang et al., 2022a). To encourage residents to actively participate in this scheme, it is essential to promote the benefits of WtE plants, educate the public about the "beneficiary pays" principle, and highlight the positive externalities of WtE plants.

Transparent communication about the positive externalities and updated pollution levels of WtE projects can enhance public awareness of the ecological benefits of incineration plants. The "beneficiary pays" principle can increase residents' willingness to pay for waste disposal and environmental protection services. To meet today's standards, businesses may need to invest more in technical improvements and equipment upgrades, ultimately increasing the efficiency of waste incineration and the electricity supplied to the grid, leading to higher profits. Cheng and Yu (2019) confirmed that technological innovations, such as improving equipment efficiency, properly managing power systems, and utilizing big data analysis, can significantly enhance the overall efficiency of energy systems and promote economic benefits. In turn, these measures allow businesses to reduce waste disposal fees for residents who are willing to pay for positive externalities.

Conversely, enterprises opting out of investments in technological innovation may face fines, reputation damage, and local resistance from the communities they serve. The interactive process between WtE companies and residents involves a reciprocal exchange. Companies charge for waste disposal while providing electricity and other benefits, and residents pay for the services while potentially receiving compensation through reduced fees from environmentally innovative companies.

The principle of "compensating the injured" recognizes the economic and environmental losses faced by residents near these facilities (Qin and Gu, 2020). The process involves residents expressing concerns and demands for compensation, power plants assessing damages, negotiating a fair compensation agreement, and implementing agreed-upon measures. This process aims to address residents' grievances, strike a balance between WtE plants and affected communities, and ensure social harmony. It underscores the importance of fair compensation to mitigate negative impacts and establish a sustainable waste management system. Based on the "compensating the injured" principle, enterprises can mitigate NIMBY contradictions by providing economic compensation to surrounding residents. However, over time, pollution may escalate as residents demand a greater say in protecting their own interests and the NIMBY phenomenon intensifies.

Therefore, WtE companies must invest in technical improvements and equipment upgrades to meet new standards, improve waste incineration efficiency, and boost electricity production for higher profits and positive externalities. Residents benefit from these externalities and may increase their support for WtE projects accordingly. More enthusiastic residents may also be more willing to pay for disposal fees. This paper proposes a financial compensation mechanism to simplify the process. Fig. 1 depicts this process in the form of a game.

3.2. Hypotheses

The following research hypotheses were established based on the above comprehensive analysis.

H1. Dynamic interactions between enterprises and residents occur within a market-driven environment where PPP enterprises and the government act as a unified entity. Enterprises disclose their pollutant emissions information and positive externalities (L) to the public. Costs are incurred by enterprises for information disclosure and promotion of positive externalities (I₂). Both enterprises and residents possess autonomous learning and decision-making capabilities, coupled with bounded rationality.

H2. In an evolutionary game featuring two players adhering to the same compensation principles, enterprises have two strategies at their disposal – green innovation (with a probability of x) and no green innovation (with a probability of 1 - x). Residents have two strategies in relation to WtE projects – support (with a probability of y) and non-support (with a probability of 1 - y).

H3. Once residents have full awareness of the positive externalities (L) associated with WtE plants, they willingly pay waste fees (D₂) to comply with enterprises' requirements for domestic waste disposal. Additionally, residents express willingness to compensate enterprises for the positive externalities they experience, denoted as expenditure (T).

When enterprises adopt a green innovation strategy, the costs (I₁) and incomes (D) of upgrading equipment increase. To mitigate potential negative effects on residents, enterprises allocate a portion of their income (dD₂, where d < 1) as a form of compensation. Conversely, if enterprises choose not to pursue green innovation, the use of inadequate technology that fails to meet new pollutant discharge standards may negatively affect residents' health (H) while leading to fines (I₃) and losses in their business environment (I₄).

H4. In the absence of a green innovation strategy, enterprises will encounter resistance from residents regarding long-term pollution. When NIMBY incidents arise, residents tend to demand compensation (B) from enterprises. The cost incurred by residents when they resort to a boycott strategy is denoted as E. It is important to acknowledge that residents' resistance (or NIMBYism) significantly influences the overall operation of enterprises, resulting in substantial losses (A), greater than the costs of compensation (B).

Adopting a green innovation strategy enables enterprises to improve their reputation among local residents and diminish the need for compensation. By embracing green innovation strategies, enterprises not only alleviate residents' resistance but also reinforce their commitment to environmentally responsible operations. The interplay between residents' opposition and its consequences for enterprises underscores the imperative for proactive measures towards sustainable development.

## Page 4

3.3. Payoff matrix and game parameters notations

Various game strategies, behavioral logic among game players, and principles of ecological compensation were identified based on H1-H4. The payoff matrix in Table 1 illustrates the strategic partnership between enterprises and residents.

This paper discusses a case of a WtE plant with an annual waste disposal capacity of 800 thousand tons, focusing on its economic, environmental, and social impacts. Both positive externalities (e.g., economic benefits) and negative externalities (primarily environmental pollution and adverse health effects) were investigated. Several references were consulted to ensure accuracy and reliability throughout this investigation (e.g., Yao, 2017; Yang, 2021; Zhao et al., 2022; Li, 2017). The data from these references were adjusted and appropriately recalculated to align with the case study. Key game variables and fixed parameters are delineated in Table 2 and Table 3.

4. Models and evolutionary process

4.1. Fitness function between residents and enterprises

The expected benefit when the enterprises implement green innovation (UR₁), the expected benefit when the enterprises do not implement green innovation (UR₀), and the overall expected benefit (UR) can be calculated as follows:

Table 1
Payment matrix between enterprises and residents.

| Enterprise | Resident | Enterprise | Resident |
|------------|----------|------------|----------|
| Green    | Supportive | \(c^*(D_1 + D_2) + \beta^*(L_1 + L_2 + L_3) \cdot (L_1 + L_2 + J)\) | \(a^*(L_1 + L_2 + L_3) \cdot (T + d^*(D_2))\) |
| innovation | Unsupportive | \(c^*(D_1 + D_2) + \beta^*(L_1 + L_2 + L_3) \cdot (L_1 + L_2 + J)\) | \(a^*(L_1 + L_2 + L_3) \cdot (T + d^*(D_2))\) |
| No green  | Supportive | \((D_1 + D_2) + \beta^*(L_1 + L_2 + L_3) \cdot (L_1 + L_2 + J)\) | \(D_2\) |
| innovation | Unsupportive | \((D_1 + D_2) + \beta^*(L_1 + L_2 + L_3) \cdot (T + H + D_2)\) | \(a^*(L_1 + L_2 + L_3) \cdot (T + H + D_2)\) |
|            |            | \((D_1 + D_2) + \beta^*(L_1 + L_2 + L_3) \cdot (A + L_2 + L_3 + J)\) | \(a^*(L_1 + L_2 + L_3) \cdot (A + L_2 + L_3 + J)\) |

Table 2
Definitions of key game variables.

| Variable | Value | Definition |
|-----------|-------|----------|
| \(a\)     | -     | Proportion of positive environmental externalities benefiting residents |
| \(\beta\)     | -     | Proportion of positive environmental externalities benefiting enterprises |
| \(c\)     | \(c > 1\) | Coefficient of increased benefits |
| \(d\)     | \(0 < d < 1\) | Intensity of feedback to residents after enterprises' technological improvement |

\[UR_1 = y[c(D_1 + D_2) + \beta(L_1 + L_2 + L_3) - (I_1 + I_2 + J)]\]

\[+(1 - y)[c(D_1 + D_2) + \beta(L_1 + L_2 + L_3) - (I_1 + I_2 + J)]\]

\[UR_0 = y[D_1 + D_2 + \beta(L_1 + L_2 + L_3) - (I_2 + I_3 + I_4 + J)]\]

\[+(1 - y)[D_1 + D_2 + \beta(L_1 + L_2 + L_3) - (A + I_2 + I_3 + I_4 + J)]\]

\[UR = xUR_1 + (1 - x)UR_0\]

The expected benefit when residents adopt a supportive strategy (UC₁), the expected benefit when residents adopt an unsupportive strategy (UC₀), and the overall expected benefit of residents (UC) can be calculated as:

\[UC_1 = x[a(L_1 + L_2 + L_3) - (T + dD_2)] + (1 - x)[a(L_1 + L_2 + L_3) - (T + H + D_2)]\]

\[+(1 - x)[a(L_1 + L_2 + L_3) - (A + I_2 + I_3 + I_4 + J)]\]

\[UC_0 = x[a(L_1 + L_2 + L_3) - D_2] + (1 - x)[a(L_1 + L_2 + L_3) + (A + H + D_2)]\]

\[+(1 - x)[a(L_1 + L_2 + L_3) + (A + H + D_2)]\]

\[UC = yUC_1 + (1 - y)UC_0\]

(1)

(2)

(3)

(4)

(5)

(6)

## Page 5

Table 3  
Definition and expression of fixed game parameters.  

| Parameter | Expression | Value | Unit | Data source |
|-----------|------------|-------|------|-------------|
| \(L\)     | \(L_1 + L_2 + L_3\) | 60238.65 | 104 CNY | This paper |
| \(L_1\)     | \(L_1 + L_2\) | 23982.46 | 104 CNY | This paper |
| \(L_{11}\)   | \(Q^*q^*P4\) | 20252.05479 | 104 CNY | This paper |
| \(L_{12}\)   | \(Q^*r^*P3\) | 3730.410959 | 104 CNY | This paper |
| \(L_2\)     | —            | 657.53 | 104 CNY | Yao (2017) |
| \(L_3\)     | —            | 35598.66 | 104 CNY | Yao (2017) |
| \(D\)     | \(D_1 + D_2\) | 39986.60096 | 104 CNY | This paper |
| \(D_1\)     | \(e^*Q^*(\bar{S} + S1)\) | 24640 | 104 CNY | This paper |
| \(D_2\)     | \(P2^*Q\) | 17200 | 104 CNY | This paper |
| \(T\)     | \(Q^*P1\) | 10272 | 104 CNY | This paper |
| \(I_1\)     | \(k^*Q\) | 1280 | 104 CNY | This paper |
| \(J\)     | \(C^*Q\) | 14400 | 104 CNY | This paper |
| \(H\)     | \(h^*Q\) | 33984.8 | 104 CNY | This paper |
| \(I_2\)     | —            | 11    | 104 CNY | Yang (2021) |
| \(I_3\)     | —            | 30    | 104 CNY | Yang (2021) |
| \(I_4\)     | —            | 194   | 104 CNY | Yang (2021) |
| \(B\)     | —            | 13200 | 104 CNY | Yang (2021) |
| \(E\)     | —            | 400   | 104 CNY | Yang (2021) |
| \(A\)     | —            | 3000  | 104 CNY | Yang (2021) |
| \(Q\)     | —            | 80    | 104 t  | Yao (2017) |
| \(k\)     | —            | 16    | CNY/t  | Zhao et al. (2022) |
| \(C\)     | —            | 180   | CNY/t  | Yang (2021) |
| \(S\)     | —            | 0.65  | CNY/kWh | Li (2017) |
| \(S_1\)     | —            | 0.45  | CNY/kWh | Li (2017) |
| \(P_1\)     | —            | 128.4 | CNY/t  | Wang et al. (2022a) |
| \(P_2\)     | —            | 215   | CNY/t  | Yang (2021) |
| \(P_3\)     | —            | 92    | CNY/t CO2 | Xu et al. (2022) |
| \(P_4\)     | —            | 1344  | CNY/t  | Yang (2021) |
| \(r\)     | —            | 0.81  | t/t (CO2) | Environmental issues, 2022 |
| \(q\)     | —            | 0.19  | t/t (Standard coal) | Yang (2021) |
| \(e\)     | —            | 280   | KWh/t  | Yang (2021) |
| \(h\)     | —            | 424.81 | CNY/t  | Yang (2021) |

Note: According to the standard data separated from references, the data source obtained through mathematical operation is marked as “this paper”.

4.2. Replicator dynamics equations

The replicator dynamic equations of the enterprise \(F(x)\) and the residents \(F(y)\) are as follows:

\[
F(x) = \frac{dx}{dt} = x(1 - x)(UR_1 - UR_0) \\
= x(1 - x)[(c - 1)(D_1 + D_2) + (1 - y)A + I_3 + I_4 - I_1] \tag{7}
\]

\[
F(y) = \frac{dy}{dt} = y(1 - y)(UC_1 - UC_0) \\
= y(1 - y)[(1 - x)(E - B - T) + x[(1 - d)D_2 - T]] \tag{8}
\]

When \(F(x) = 0, x = 0, x = 1,\) and \(y^* = \frac{(c - 1)D + A + I_3 + I_4 - I_1}{A}\); when \(F(y) = 0, y = 0, y = 1,\) and \(x^* = \frac{B + T - E}{(1 - d)D_2 + B - E}\) five equilibrium points can be calculated as \(E_1 = (1, 1), E_2 = (1, 0), E_3 = (0, 1), E_4 = (0, 0),\) and \(E_5 = (x^*, y^*)\).

A Jacobian matrix can be constructed, as expressed in Formulas (9)-(13).

\[
J = \begin{bmatrix} \frac{\partial F(x)}{\partial x} & \frac{\partial F(x)}{\partial y} \\ \frac{\partial F(y)}{\partial x} & \frac{\partial F(y)}{\partial y} \end{bmatrix} = \begin{bmatrix} j_{11} & j_{12} \\ j_{21} & j_{22} \end{bmatrix} \tag{9}
\]

where

\[
j_{11} = (1 - 2x)[I_3 + I_4 - I_1 + (c - 1)(D_1 + D_2) + (1 - y)A] \tag{10}
\]

\[
j_{12} = Ax(x - 1) \tag{11}
\]

\[
j_{21} = y(1 - y)[B - E + (1 - d)D_2] \tag{12}
\]

\[
j_{22} = (2y - 1)[(x - 1)(E - B - T) - x[(1 - d)D_2 - T]] \tag{13}
\]

4.3. Evolutionarily stable strategy (ESS)

Following Friedman (1991) and Zhao and Bai (2021), the determinant (Det) of a matrix is equal to the product of its eigenvalues, while the trace (Tr) is equal to the sum of the eigenvalues. Hence, the eigenvalues of a matrix can be used to determine if the equilibrium point belongs to the evolutionarily stable strategy (ESS). When Det (J) > 0, and Tr (J) < 0, the equilibrium point is an ESS.

Based on the judging conditions set by ESS and model construction premise, it can be deduced that \(E_5 (x^*, y^*)\) is a saddle point. Therefore, the subsequent analysis focuses on the four strategy situations of \(E_1 (1,1), E_2 (1,0), E_3 (0,1)\) and \(E_4 (0,0)\). These eigenvalues of these four strategies are summarized in Table 4.

4.3.1. Enterprises' eigenvalue (Ee)

When enterprises opt to enhance their technology, the cost of innovation is denoted as \(I_1\). If they choose not to upgrade their technology, it circumvents \(I_1\) but incurs non-operating expenses, \(I_3\), stemming from non-compliance with pollutant discharge standards. These expenses may include government fines. An additional cost, \(I_4\), is associated with the overall negative impact on the business environment of the city. If a NIMBY incident occurs at this time, the enterprise will further incur the cost of loss \(A\) caused by residents' resistance. In general, the cost difference between green innovation and non-green innovation is \(I_1 - I_3 - I_4\) when there is no NIMBY effect, and \(I_1 - I_3 - I_4 - A\) when there is a NIMBY effect.

Based on the hypotheses of this study, when \(c > 1, D_1\) and \(D_2\) denote the income from on-grid electricity generated by waste incineration and the waste disposal fees charged by enterprises, respectively. Consequently, (c-1) in conjunction with \((D_1 + D_2)\) represents significant advantages for enterprises.

Proposition 1. Enterprises' strategic decision-making process is mainly based on comparing the increased revenue generated by green innovation with the additional costs incurred by green innovation.

4.3.2. Residents' eigenvalue (Re)

The expression (1-d) \(D_2\) depicts a scenario wherein an enterprise, undergoing technological upgrading and profitable operations, decides to distribute a portion of its profits towards compensating the residents for the positive external

## Page 6

the evolution process of four types of ESSs.

In addition, based on the criteria of \( \text{Det}(J) = \text{Ee}^* \text{Re} > 0 \) and \( \text{Tr}(J) = \text{Ee} + \text{Re} < 0 \), where \( \text{Re} < 0 \) and \( \text{Ee} < 0 \), the eigenvalues of the four solutions were combined to determine the equilibrium point. The findings of the analysis regarding local stability are described in Table 5.

When the benefits of upgrading technology exceed the costs, and the optimal strategy for the enterprise is to improve their technology, the condition \( I_1-I_3-I_4 < (c-1)(D_1 + D_2) \) must be met. If \( T < (1-d)D_2 \), then the income transferred by the enterprise to the residents is higher than the waste disposal fees they pay; the residents' stable strategy would be to support the operation of the WtE plant, and vice versa.

The inequality \( I_1-I_3-I_4 - A > (c-1)(D_1 + D_2) \) indicates that enterprises are unwilling to engage in green innovation. When \( T < E - B \), the cost of residents choosing to boycott the plant is greater than the positive externalities they receive from waste incineration projects, so the residents' optimal strategy is to support the enterprise. Conversely, if \( T > E - B \), the optimal strategy is to oppose it.

**Proposition 3.** Empowered by market forces, enterprises and residents can be incentivized to cooperate and promote ecological sustainability. Within this market mechanism, the standard for ecological compensation is regularly adapted through gameplay in various scenarios. Additionally, under the comprehensive compensation principles of "compensating the injured" and "beneficiary pays", enterprises and residents' participation in ecological compensation can dynamically evolve.

**Table 5**  
ESSs conditions for equilibrium points.

| Conditions | ESS |
|------------|-----|
| \( I_1-I_3-I_4 < (c-1)(D_1 + D_2) \) and \( T < (1-d)D_2 \) | \( E_1(1,1) \) |
| \( I_1-I_3-I_4 < (c-1)(D_1 + D_2) \) and \( T > (1-d)D_2 \) | \( E_2(1,0) \) |
| \( I_1-I_3-I_4 - A > (c-1)(D_1 + D_2) \) and \( T < E - B \) | \( E_3(0,1) \) |
| \( I_1-I_3-I_4 - A > (c-1)(D_1 + D_2) \) and \( T > E - B \) | \( E_4(0,0) \) |

**5. Simulation**

The proposed model and its parameters were simulated and analyzed using MATLAB software. The reliability of the results was evaluated with a system dynamics (SD) model. To avoid floating-point overflow errors caused by excessively large values, the data of the SD model was reduced by a factor of 10,000 on the basis of Table 3. The results of the simulation model and its parameters are presented in Figs. 3 and 4. The SD model and its results are shown in Figs. 5-7.

**5.1. Simulation model results**

Initially, the decision probability \((x, y)\) on both sides of the game assumes distinct values to describe the gameplay trends for both players. To capture the range of values, the interval for \( x \) and \( y \) was set as (0.1, 0.9), incrementing by 0.1 in sequential steps. When \( x < 0.5 \), enterprises have a lower willingness to improve their technology. Conversely, when \( x > 0.5 \), enterprises demonstrate a stronger willingness to enhance their technology. This same principle applies to residents. Thus, using \((x, y) = (0.5, 0.5)\) as the dividing line, different initial values of \((x, y)\) facilitate categorizing the strategy combinations of enterprises and residents into four distinct scenarios (Fig. 3).

Scenario A occurs when enterprises exhibit a high willingness to improve their technology, while residents have a low willingness. Scenario B represents a situation where both parties demonstrate high willingness. Conversely, Scenario C entails low willingness from both enterprises and residents. Scenario D emerges when enterprises possess a low willingness to improve their technology, while residents display a high willingness. This categorization allows for a comprehensive understanding of the various dynamics at play, highlighting the different scenarios based on their initial values of \((x, y)\).

As illustrated in Fig. 3, as enterprises' willingness to enhance technology increases, there is a corresponding decline in residents' support for these enterprises in the early phase of the game followed by a distinct upward trend. The graphs depict the patterns of technological advancement and public perception of the favorable externalities.

## Page 7

resulting from its implementation and dissemination over time. It takes a considerable amount of time for the community to fully comprehend the benefits of waste incineration power plants. Disseminating relevant data is a lengthy process, and residents need time to fully understand and appreciate the value of WtE plants. Fig. 3 also displays how residents initially hold high expectations for eco-friendly innovation.

The rate of support from residents significantly increases when there is wider acknowledgement of the positive impacts of technologies like flue gas purification and waste heat recycling. The sharp incline in the curve in Fig. 3 indicates that the rate of support steadily progresses towards ESS (1,1) before stabilizing.

**Finding 1:** In the market game, enterprises will choose green innovation when motivated by profits. Based on the analysis of sub-graphs a and b in Fig. 3, technical improvement in waste incineration leads to improved efficiency and increased power supply to the grid, resulting in higher revenue. Additionally, the enterprise shares a portion of the positive economic externalities with local residents through measures like reduced waste disposal fees, which enhances their support. In effect, these externalities accelerate the evolution of the system towards stability, particularly when the initial support rate of residents is high and NIMBY incidents are few.

**Finding 2:** Subgraphs c and d in Fig. 3 demonstrate how residents' opinions towards enterprises shift according to their willingness to adopt eco-friendly innovations. When enterprises resist upgrading their

## Page 8

technology, NIMBY incidents become more likely as residents perceive waste incineration as a potential health threat. However, as WtE plants embrace green innovations and reach positive outcomes, residents begin to recognize the benefits of waste incineration for generating power and creating positive externalities for their communities. Furthermore, residents are more likely to shift towards support for enterprises when they share benefits with them.

5.2. Parameter simulation results

In the discussion above, in addition to the fixed parameters that cannot be changed directly, the two key adjustable parameters, \( c \) (the coefficient of increased benefits) and \( d \) (the intensity of feedback to residents after technological improvement of enterprises), are included in the decision conditions for the convergence of the final stable point. Among them, \( c \) is crucial for determining when the enterprise can be profitable and to what extent, playing a key role in whether the enterprise adopts a green innovation strategy or not. The coefficient \( d \) is related to the degree of residents' preference for enterprises, impacting their support or resistance strategies. The characteristic values of enterprises and residents reveal threshold conditions for coefficients \( c \) and \( d \) in the decision conditions for ESSs.

Consider \( E_1 \) (1,1) as an example. The selection of this stable point can be attributed to several factors. Research on waste incineration power generation has confirmed that it is necessary to upgrade various aspects of current technologies (e.g., AlQattan et al., 2018; Xue et al., 2022; Wang et al., 2022c; Zhang et al., 2022). Public opposition is an important factor in limiting the development of waste incineration power generation projects (Lu et al., 2023a), which the government seeks to avoid to prevent NIMBY incidents. From both theoretical and practical perspectives, \( E_1 \) (1,1) is an ideal and realistic ESS. The influence of the threshold conditions of coefficients \( c \) and \( d \) on the evolution path in this case was investigated accordingly.

According to the determination condition of \( E_1 \) (1,1) stability, \( 1 + \frac{l_1 - l_3 - l_4}{D_1 + D_2} < c, 1 - \frac{T}{D_2} > d \). In pursuing their own interests, enterprises seek to increase their profits after green innovation compared to those without green innovation. Their gains should exceed the cost of the decision \( \frac{l_1 - l_3 - l_4}{D_1 + D_2} \). Residents supporting WtE projects hope to receive preferential treatment from enterprises. The preferential feedback from enterprises should be sufficient to compensate residents for positive external expenditures \( \frac{T}{D_2} \). Assuming a 0.5 probability of residents supporting enterprises and enterprises being willing to undertake green innovation, when \( c = 1.1 \), the corresponding values of \( d \) are 0.1, 0.3, 0.5 and 0.9. When \( d = 0.2 \), \( c \) increases from 1.005 to 1.05 in 0.005 (Fig. 4).

Finding 3: Subgraph a in Fig. 4 indicates a shift in residents' strategy from "supportive" to "unsupportive" when \( d \) increases from 0.3 to 0.5. Subgraph b demonstrates a significant correlation between \( d \) and residents' perception of the compensation standards set by enterprises following technological updates related to waste incineration. When \( d \) exceeds 0.4, residents acknowledge that these standards cannot effectively address the negative externalities from waste incineration. Therefore, they tend to adopt "unsupportive" strategies, indicating that

## Page 9

0.4 serves as a critical threshold for \(d\) in this context.

**Finding 4:** Subgraphs \(c\) and \(d\) in Fig. 4 demonstrate the high sensitivity of both players' strategies to \(c\). When \(c\) falls between 1.005 and 1.025, the game system becomes unstable, indicating an absence of ESS. Although stability is achieved when \(c = 1.025\), the system does not converge to ESS (1,1). Nevertheless, for \(c > 1.025\), technological innovation translates to an increase of over 2.5% in the original profit. This, in turn, drives the enterprise towards green innovation until reaching the stable state. As \(c\) increases, the time needed for enterprises to reach stability becomes shorter.

### 5.3. Verification of model effectiveness

To verify the reliability of the above conclusions, a SD model of the game between enterprises and residents was developed using Vensim Decision Support System software based on the proposed evolutionary game model. Testing extreme conditions can confirm the rationality of SD models (He and Sun, 2022). The comprehensive model used in this study comprises two cross-sectional variables, two rate variables, six intermediate variables, and 20 auxiliary variables. The main parameter data are listed in Table 3. The simulation involved setting the initial state and establishing the initial willingness of residents and enterprises as (0.5, 0.5), with \(c = 1\) and \(d = 1\), indicating that the choice of green innovation by enterprises will not yield any gains and residents will receive no compensation from the enterprises.

**Fig. 6(a)** illustrates the SD model results, indicating that the evolutionary game between the two parties converges to the \(E_2\) (1,0) state. In this state, the stable strategy of the enterprise is green innovation and the residents adopt the unsupportive strategy. Altering the initial intention of the enterprise under these conditions yields the result shown in Fig. 6(b). The enterprise's final decision does not change in this case, implying that this choice does not pursue additional revenue but rather is driven by external factors like fines from substandard emissions and reputational damage. However, residents do not receive any waste fee concessions from the enterprises, and therefore do not support the strategy. These findings are realistic, suggesting that the model passed the extreme condition test.

The sensitivity test reveals how a model's results change when variables shift within a certain range. In general, changes in a given variable cause certain changes in the results but should not alter the overall change trends or graphical representations. The Monte-Carlo sensitivity test method in Vensim Decision Support System was applied to analyze the parameters, except for \(c\) and \(d\), in the eigenvalues to ensure the stability of the findings discussed above. Some parameters, such as \(I_1\), \(I_4\), \(D_1\) and \(A\), change significantly due to individual differences and regional differences. The results are shown in Fig. 7.

**Fig. 7(a)** and (b), both the enterprises and residents appear in the green area at the 75% confidence level and in the blue area at the 95% confidence level. This indicates that parameters, aside from \(c\) and \(d\) in the eigenvalue, have no significant effects on the group's game behavior. The enterprises' and residents' evolutionary trends remain consistent with the previously discussed findings in this case, indicating that the proposed model is effective.

### 5.4. More effective portfolio strategy

According to the eigenvalue analysis, a necessary condition for the cooperation between enterprises and residents is that the preferential feedback of enterprises should be sufficient to offset residents' positive externality expenditure, i.e., \(1 - d > \frac{T}{D_2}\). The value range of \(d\) is from 0 to 1, so the value range of \(\frac{T}{D_2}\) is also clearly limited to 0 to 1. When \(c = 1.1\), \(d\) is 0.1 or 0.5, and \(\frac{T}{D_2}\) values are 1.0 and 1.1, respectively, the results are as shown in Fig. 8.

When \(T\) is greater than \(D_2\) and \(\frac{T}{D_2}\) is greater than 1, the probability of residents choosing the supportive strategy rapidly converges to 0, and the final stability strategy is unsupportive, which is consistent with the above analysis. Thus, residents' expenditure on positive externalities should be bounded by the fees they pay for waste disposal. When the residents' expenditure for positive externalities surpasses the waste disposal fees, regardless of the strength of preferential feedback from the enterprises, residents' expenditure on positive externalities should be constrained by the fees they pay. Ultimately, residents choose the unsupportive strategy in this case.

Considering the impact of key parameters on the long-term stability of the system, a shift from a separate discussion of parameters \(d\), \(T\), and \(D_2\) to a comprehensive analysis of \(d\) and \(\frac{T}{D_2}\) is more conducive to the formulation of relevant policies. This would make the game players achieve an ideal stable state, delivering more practical significance.

To explore more efficient combined strategies of encouraging residents to support waste incineration, two strategy groups were designed for comparative analysis. Strategy 1 involves high preferential feedback and high positive externality expenditure; Strategy 2 involves low preferential feedback and low positive externalities. Evidently, the difference between \(1 - d\) and \(\frac{T}{D_2}\) affects the convergence speed of the system. Three sub-strategies with the same difference were designed for the two groups of strategies to facilitate horizontal comparison (Table 6). The parameters of Strategy 1 were set as \(d = 0.1\) with \(\frac{T}{D_2}\) values of 0.6, 0.7, and 0.8, respectively. For Strategy 2, the parameters were set to \(d = 0.5\) and \(\frac{T}{D_2}\) of 0.2, 0.3, and 0.4, respectively. The results are shown in Fig. 9.

Horizontal comparison of the three sub-strategies' results revealed that with pairs 1 and 4, 2 and 5, 3 and 6, under the same difference value, Strategy 2 exhibits a faster convergence speed than Strategy 1. This would allow residents to swiftly reach a stable state. Strategy 1 and Strategy 2 represent scenarios where residents pay higher and lower positive externality costs at the initial stage, respectively. Enterprises, in turn, provide residents with higher and lower preferential feedback based on their active cooperation. Residents prefer Strategy 2, wherein they incur lower positive externality costs and receive less preferential feedback from enterprises. This preference aligns with common

## Page 10

Fig. 8. Evolutionary game result with \(T/D_2 > 1\).

Table 6
More effective combination strategy selection.

| Combination | Strategy 1 | Strategy 2 | Difference value |
|-------------|------------|------------|------------------|
| ①          | \(d = 0.1, T/D_2 = 0.6\) | \(d = 0.5, T/D_2 = 0.2\) | 0.3 |
| ②          | \(d = 0.1, T/D_2 = 0.7\) | \(d = 0.5, T/D_2 = 0.3\) | 0.2 |
| ③          | \(d = 0.1, T/D_2 = 0.8\) | \(d = 0.5, T/D_2 = 0.4\) | 0.1 |

psychological characteristics related to loss effects, where individuals tend to be more sensitive to losses than gains. Accordingly, residents are inclined to pursue lower expenditure in their initial choice.

In the context of the WtE project, and following the principle of “beneficiary pays”, the initial setting of a lower positive externality payment for residents with lower preferential feedback is an effective approach to expediting residents’ attainment of a stable state.

Finding 5: Residents’ expenditures on positive externalities should be constrained by the waste disposal fees they pay. Initiating lower positive externality expenditure for residents with corresponding lower preferential feedback from enterprises is an effective strategy to promote residents’ support for WtE projects.

5.5. Discussions and policy implications

This study illuminates the collaborative dynamics between waste incineration enterprises and residents within a market-oriented framework, accentuating the potential for economic gains and sustainable waste management practices sans government subsidies. Prevailing research on ecological compensation for WtE projects in China has focused on mitigating the negative environmental externalities associated with such initiatives. For instance, Jia et al. (2023) conducted a simulation experiment in a government-led context, illustrating that higher subsidies and value compensation from the government incentivize both WtE enterprises and the public to adopt positive strategies. In reality, the gradual phasing-out of government subsidies across various industries demands a discourse on market-oriented compensation mechanisms while accounting for the positive externalities of WtE projects.

In this study, simulations were conducted to explore the efficacy of market mechanisms in fostering cooperation between residents and enterprises. This analysis revealed several implications of declining government subsidies and factors that may enable a market-oriented approach to incentivize collaboration. By considering the positive externalities associated with WtE projects, this study delved into compensation mechanisms within the evolving subsidy landscape. The findings highlight the potential of an effective market mechanism to promote cooperation between residents and enterprises, leading to mutually beneficial outcomes for all stakeholders involved. This conclusion aligns with the insights of Shariatzadeh et al. (2015), who emphasized the use of market mechanisms and technological innovation to promote the sustainability of energy systems without relying on government subsidies. Shariatzadeh et al. (2015) mainly focused on the

Fig. 9. More effective combination strategies, illustrated.

## Page 11

energy system, and particularly power consumption, extending the application of market mechanisms to the waste management field. Despite the contextual differences, both studies have indicated that market incentives are an effective tool to encourage environmentally friendly behavior and sustain effective system operations.

The results of this study underscore the ecological significance of WtE plants. While globally recognized as one of the most effective waste disposal methods with inherent environmental benefits (Liu and Feng, 2023), WtE plants are not without limitations that may lead to environmental harm; they are not an entirely eco-friendly solution. However, this waste management approach offers local residents various advantages, including cost-effective energy, efficient waste disposal, job creation, and concurrent pollution and greenhouse gas emissions mitigation. Regrettably, these advantages are often overlooked by residents. To comprehensively acknowledge the ecological value of WtE projects, ecological compensation measures should adhere to both the principles of “beneficiary pays” and “compensating the injured”. Moreover, they should ensure that those who profit financially from the project contribute to the restoration and conservation of the local ecosystem.

To counter the unfavorable opinion about generating electricity from waste incineration, an effective strategy should include providing local residents with accurate and comprehensive information about the process and the measures in place to safeguard their welfare and the natural environment (Zou et al., 2023). This entails sharing details about cutting-edge technologies, efficient pollution control mechanisms, and strict adherence to health and safety regulations. Additionally, engaging residents through public forums, informative documents, online seminars, or incineration plant visits could foster open communication and trust-building. Communicating transparently about the benefits of the technology, such as generating clean energy and reducing waste, may help alleviate concerns and foster solidarity within the community.

To enhance the ecological impact of a WtE plant, it is imperative to adjust compensation standards of ecological damage to incentivize eco-friendly practices. The amount of compensation given should be proportionate to the level of environmental protection offered by the plant. Establishing a comprehensive ecological compensation system is crucial, considering the pollutants the plant emits into air and water sources as well as other potential ecological harm. Furthermore, to bolster environmental protection efforts, the local community should receive compensation. Ensuring transparency and effective implementation of compensation mechanisms is pivotal for promoting sustainability.

It is also important to integrate the PPP model of WtE plants into real-world power market transaction scenarios to align the operations of WtE enterprises with the interests of the community and the requirements of the power grid. Firstly, a framework should be established for WtE plants to actively participate in the energy trading platform, facilitating the efficient distribution of electric power converted from waste. Secondly, fostering enthusiastic cooperation with WtE plants can be achieved by introducing special energy certificates, attracting investment, and enhancing profitability. Lastly, implementing a dynamic pricing model can reflect real-time supply and demand while alleviating issues related to power shortages. For example, local residents can be encouraged to use energy generated by waste incineration during off-peak hours.

6. Conclusions

In this study, an evolutionary game model was established to investigate ecological compensation mechanisms within market-structured WtE plants. The model revealed strategic interactions between PPP entities and communities, accounting for externalities. Systematic simulations yielded the following four key findings, shedding light on the intersection of waste management and community engagement.

(1) Enhanced market-oriented technological advancement: Continuous investment in advanced technology for WtE plants is crucial. For enterprises, this is not only a compliance strategy, but also a necessity for attaining sustainable profitability in a market-driven environment.

(2) Ecological compensation as a market lever: Market-oriented ecological compensation mechanisms can encourage enterprises to pursue profits through sustainable innovation. As a market lever, ecological compensation enables enterprises to adjust and improve their compensation standards for surrounding communities by increasing the profitability of sustainable practices. The empirical data in this paper indicate that reducing residential waste fees by as much as 40% can shift public sentiment from NIMBY to YIMBY, cultivating a symbiotic relationship between the waste incineration plant and its community.

(3) Synergistic gains from cooperative innovation: As companies and residents embrace green innovation in waste incineration power generation, mutual benefits accrue. Once this added value reaches 2.5% growth, it triggers a new wave of innovation centered on sustainable development. This threshold acts as a catalyst, propelling enterprises into a virtuous circle of continuous improvement and environmental friendliness.

(4) Evolutionary game simulation as a policy tool: The modeling method used in this study reveals the long-term effectiveness of ecological compensation mechanisms and their influence on stakeholder behavior. These simulations are effective tools to explore how variables such as pollution severity and compensation standards shape dynamic outcomes. The conclusions derived in this work may offer valuable guidance for stakeholders, including policymakers, in strategically advancing pollution control and ecological compensation.

It is crucial, however, to recognize the limitations of evolutionary game simulations and to exercise careful consideration of the context in which they are applied. Real-world ecological systems are inherently more complex than the simplified models used in simulations. Moreover, EGT assumes that players possess complete information about the game they are playing, which is not always realistic. In this study, attempts were made to address these limitations by simulating the impact of various factors on player behavior, such as the enterprises' disclosure of information and the promotion of positive externalities of WtE plants. This work also included efforts to incorporate standard WtE plant project data to make the simulations more reflective of real-world scenarios and minimize potentially unrealistic assumptions. Despite potential inaccuracies, the findings are expected to provide meaningful insights into the behavior of stakeholders in ecological compensation scenarios.

Ethical approval

Not applicable.

Consent to participate

We confirm that the manuscript has been read and approved by all named authors and that there are no other persons who satisfied the criteria for authorship but are not listed. We further confirm that the order of authors listed in the manuscript has been approved by all of us.

Funding

Not applicable.

Availability of data and materials

The datasets used in this study are available from the corresponding

## Page 12

author on reasonable request.

CRediT authorship contribution statement

Xiumei Xu: Writing – review & editing, Writing – original draft, Validation, Supervision, Methodology, Formal analysis, Data curation, Conceptualization. Qian Wu: Writing – review & editing, Writing – original draft, Visualization, Validation, Software, Methodology, Data curation. Yicheng Huang: Writing – original draft, Validation, Supervision, Software, Methodology, Data curation, Conceptualization. Caihua Dong: Writing – review & editing, Data curation, Conceptualization. Chao Feng: Writing – review & editing, Writing – original draft, Methodology, Formal analysis, Conceptualization.

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Data availability

Data will be made available on request.

Nomenclature

| NIMBY | Not in my back yard |
|-------|---------------------|
| YIMBY | Yes in my back yard |
| PPPs | Public-private partnerships |
| EGT  | Evolutionary game theory |
| ESS   | Evolutionary stability strategy |
| WtE  | Waste-to-energy |
| Det   | Matrix determinant |
| Tr    | Matrix trace |
| Ee    | Enterprises' eigenvalue |
| Re    | Residents' eigenvalue |
| SD    | System dynamics |
| L     | Positive externality of waste incineration plant |
| L1    | Positive externality of environment |
| L11   | Economic value of standard coal saved by waste incineration for power generation |
| L12   | Market value of carbon sink corresponding to carbon emissions reduced by waste incineration for power generation |
| L2    | Positive externalities at social level |
| L3    | Positive externalities at economic level |
| D     | Income of enterprises |
| D1    | Income from on-grid electricity generated by waste incineration |
| D2    | Waste disposal fees collected by enterprises |
| T     | Expenditure of residents on positive externalities of waste incineration |
| J     | Waste disposal costs |
| H     | Impact of waste incineration on residents' health |
| I1    | Green innovation costs of incineration power plant |
| I2    | Cost of disclosing information and promoting positive externalities by enterprises |
| I3    | Non-operating expenses when pollutant discharge of enterprise is not up to standard |
| I4    | Impact of enterprises' reluctance to upgrade technology on the business environment |
| B     | Standard of compensation demanded by residents from enterprises |
| E     | Sunk costs generated by residents in boycotting enterprises |
| A     | Losses incurred by enterprises from residents' resistance |
| Q     | Annual waste disposal capacity of incineration power plants |
| k     | Unit innovation cost of incineration power plant |

| C     | Unit waste disposal cost of incineration power plant |
| S     | Electricity price on grid of waste incineration |
| S1    | Electricity price on grid of standard energy |
| P1    | Environmental protection fees paid by residents when "beneficiary pays" |
| P2    | Unit waste disposal fee charged by enterprises |
| P3    | Carbon price |
| P4    | Price of standard coal |
| r     | Carbon reduction per unit of waste incineration |
| q     | Energy saved by incinerating waste |
| e     | Electricity amount on grid generated by incinerating waste |
| h     | Health loss of residents caused by waste incineration power plant |
| α     | Proportion of positive externalities of environment received by residents |
| β     | Proportion of positive externalities of the environment received by enterprises |
| c     | Coefficient of increased benefits |
| d     | Intensity of feedback to residents after technological improvement of enterprises |

References

AlQattan, N., Acheampong, M., Jaward, F.M., Ertem, F.C., Vijayakumar, N., Bello, T., 2018. Reviewing the potential of Waste-to-Energy (WTE) technologies for Sustainable Development Goal (SDG) numbers seven and eleven. Renew. Energy Focus 27, 97–110. https://doi.org/10.1016/j.ref.2018.09.005.
Baxter, J., Ho, Y., Rollins, Y., Maclaren, V., 2016. Attitudes toward waste to energy facilities and impacts on diversion in Ontario, Canada. Waste Manag. 50, 75–85. https://doi.org/10.1016/j.wasman.2016.02.017.
Cai, J., Lin, J., Yang, Z., Zhou, X., Cheng, Z., 2020. Retro or Renewal: an assessment of PPP management and policy in China since 2014. Publ. Works Manag. Pol. 26 (4), 359–380. https://doi.org/10.1177/1087724X20970955.
Cheng, L., Chen, Y., Liu, G., 2022. 2PnS-EG: a general two-population n-strategy evolutionary game for strategic long-term bidding in a deregulated market under different market clearing mechanisms. Int. J. Electr. Power Energy Syst. 142, 108182 https://doi.org/10.1016/j.ijepes.2022.108182.
Cheng, L., Liu, G., Huang, H., Wang, X., Chen, Y., Zhang, J., Yu, T., 2020. Equilibrium analysis of general N-population multi-strategy games for generation-side long-term bidding: an evolutionary game perspective. J. Clean. Prod. 276, 124123 https://doi.org/10.1016/j.jclepro.2020.124123.
Cheng, L., Yin, L., Wang, J., Shen, T., Chen, Y., Liu, G., Yu, T., 2021. Behavioral decision-making in power demand-side response management: a multi-population evolutionary game dynamics perspective. Int. J. Electr. Power Energy Syst. 129, 106743 https://doi.org/10.1016/j.ijepes.2020.106743.
Cheng, L., Yu, T., 2019. A new generation of AI: a review and perspective on machine learning technologies applied to smart energy and electric power systems. Int. J. Energy Res. 43 (6), 1928–1973. https://doi.org/10.1002/er.4333.
Chu, X., Jin, Y., Chu, Z., 2022. Quantitative evaluation of heavy metal pollution hazards in leachate during fermentation before municipal solid waste incineration. J. Clean. Prod. 335, 130200 https://doi.org/10.1016/j.jclepro.2021.130200.
Chuai, X., Yang, Q., Zhang, T., Zhao, Y., Wang, J., Zhao, G., Zhang, J., 2022. Speciation and leaching characteristics of heavy metals from municipal solid waste incineration fly ash. Fuel 328, 125338. https://doi.org/10.1016/j.fuel.2022.125338.
Cui, C., Liu, Y., Xia, B., Jiang, X., Skitmore, M., 2020. Overview of public-private partnerships in the waste-to-energy incineration industry in China: Status, opportunities, and challenges. Energy Strategy Rev. 32, 100584 https://doi.org/10.1016/j.esr.2020.100584.
Du, L., Feng, Y., Lu, W., Kong, L., Yang, Z., 2020. Evolutionary game analysis of stakeholders' decision-making behaviours in construction and demolition waste management. Environ. Impact Assess. Rev. 84, 106408 https://doi.org/10.1016/j.eiar.2020.106408.
Environmental issues, 2022. How does Shanghai waste sorting reduce carbon? October 10. https://mp.weixin.qq.com/s/63ZTJWd7emAZZjvVTQb8Dg (in Chinese).
Escamilla-García, P.E., Camarillo-López, R.H., Carrasco-Hernández, R., Fernández-Rodríguez, E., Legal-Hernández, J.M., 2020. Technical and economic analysis of energy generation from waste incineration in Mexico. Energy Strategy Rev. 31, 100542 https://doi.org/10.1016/j.esr.2020.100542.
Fang, D., Zhao, C., Yu, Q., 2018. Government regulation of renewable energy generation and transmission in China's electricity market. Renew. Sustain. Energy Rev. 93, 775–793. https://doi.org/10.1016/j.rser.2018.05.039.
Friedman, D., 1991. Evolutionary games in economics. Econometrica 59 (3), 637–666. https://doi.org/10.2307/2938222.
Haraldsson, M., Raoux, A., Riera, F., Hay, J., Dambacher, J.M., Niquil, N., 2020. How to model social-ecological systems? – a case study on the effects of a future offshore wind farm on the local society and ecosystem, and whether social compensation matters. Mar. Pol. 119, 104031 https://doi.org/10.1016/j.marpol.2020.104031.

## Page 13

X. Xu et al.

