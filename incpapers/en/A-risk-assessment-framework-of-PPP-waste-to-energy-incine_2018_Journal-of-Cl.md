## Page 1

A risk assessment framework of PPP waste-to-energy incineration projects in China under 2-dimension linguistic environment

Yunna Wu a,b, Chuanbo Xu a,b,*, Lingwenying Li a,b, Yang Wang a,b, Kaifeng Chen a,b, Ruhang Xu a,b

a School of Economics and Management, North China Electric Power University, Beijing, People's Republic of China
b Beijing Key Laboratory of New Energy and Low-Carbon Development (North China Electric Power University), Changping Beijing, 102206, People's Republic of China

ABSTRACT

Risk assessment is critical to insuring the success of waste-to-energy (WTE) projects under public-private partnership (PPP) model as risks are accompanied with the life-cycle of the projects. Uncertainty composed of fuzziness and randomness is an important issue in the risk assessment under increasingly complex environments. The 2-dimension linguistic information is a powerful tool to express the fuzziness of information, and meanwhile, the cloud model perfectly depicts the randomness of information with three numerical characteristics. Combining them together, this paper puts forward a risk assessment framework of PPP WTE incineration projects. Firstly, an evaluation index system for risk assessment of China's PPP WTE incineration projects is constructed, which includes 14 criteria involved in four dimensions of construction and operation risk, macro-economic risk, legal and socio-political risk, and government risk; secondly, a conversion model between 2-dimension linguistic variables and clouds is developed; thirdly, the cloud Choquet integral (CCI) operator is utilized to handle the correlations among risk factors; fourthly, a risk assessment framework is established to assess the overall risk level of several China's PPP WTE incineration projects. From the empirical demonstration and comparison analysis, the proposed framework can effectively deal with such a complicated problem and lead to an outstanding result.

1. Introduction

A huge amount of municipal solid waste (MSW) generated each year has become a serious obstacle to the sustainable development of China (Zhang et al., 2010). Fig. 1 shows the trends in the amounts of MSW collected and the amounts of MSW treated by incineration and landfill in China in the last decade. MSW generation has been increasing at an annual rate of 8–10% (Nie, 2008), with over 190 million tons of MSW being produced in 2015, and this figure will increase to 480 million tons in 2030 (Xu and Ge, 2011). Landfill is the dominant form of waste disposal in China, and more than 60% of MSW is treated in this way (Song et al., 2017). However, landfills occupy large quantities of land and significantly affect the surrounding environment (Dong et al., 2014; Xu et al., 2015). Waste incineration, by contrast, is a more prospective disposal way to taking care of the waste for it can not only significantly reduces the volume, but also reduces wasteland fills and makes waste harmless (Cucchiella et al., 2017). Thus, the amount of MSW being incinerated has risen sharply in recent years, and incineration will gradually replace landfill to become the most important means of MSW management in the future.

At the present stage, the PPP financing model has been widely applied in implementing WTE incineration projects in China in order to make up for the deficiencies of public finances and make full use of the advanced production experience and management systems of the private sector, (Arbulu et al., 2017; Song et al., 2013; Xu et al., 2015). There are numerous cases of the implementation of WTE incineration projects under the PPP model, such as China's first WTE incineration plant completed in 2005: Chongqing Tongxing WTE incineration plant.

With the unremitting effort of scholars, numerous studies concerned with PPP WTE incineration projects have been carried

## Page 2

out, mainly focusing on economic and environmental problems (Fernándezgonzález et al., 2017; Song et al., 2017), technological problem (Khan et al., 2017) and life cycle assessment (Ayodele et al., 2017). By comparison, valid research on risk management of PPP WTE incineration projects is insufficient. However, due to the large amount of investments, long payback period, complex contractual relationship, and imperfect law and regulation, many uncertain risk factors that affect the implementation of PPP projects are inherent in the whole life cycle (Xu et al., 2015). At the same time, quite a lot of PPP projects failed owing to poor risk management, such as Guangdong Huizhou WTE incineration project (Wan et al., 2015). Thus, risk management, as a key factor to ensure the success of PPP projects, should be worthier of our attention.

Up to now, only two studies have investigated the risk management of PPP WTE projects. Xu et al. (2015) identified the critical risk factors (CRFs) that affect the construction and operation of PPP WTE incineration plants and drew lessons for the effective management of these CRFs through a case study of a completed PPP WTE incineration plant in Shanghai. Song et al. (2013) identified the key risks in the development, operation and management of PPP WTE incineration projects in China and formulated corresponding strategies for each risk in order to progressively foster the renewable energy based power generation. Even though, they did not give a method to assess the risk level of PPP WTE incineration projects. Risk assessment is one of the key elements of risk management (Liu et al., 2010). Previous researches indicated that an objective, reliable and practical risk assessment method is necessary for the success of PPP projects (Jin and Doloi, 2008). To date, many methods are available to be adopted for assessing risk under various environments. Among them, four classical quantitative risk assessment methods have been extensively used: Monte Carlo simulation (Jiang et al., 2013), fault tree analysis (Gierczak, 2014), fuzzy synthetic evaluation (Wu et al., 2017a) and sensitivity analysis (Al et al., 2017). However, these methods have certain deficiencies or limitations. The Monte Carlo simulation method cannot determine the probability distribution of risk variables, and it always requires a combination of other methods. The sensitivity analysis method can obtain the impact of risk factors, but fails to acquire the probability of occurrence. For the fault tree analysis method, the failure probability of the basic event which is imprecise, deficient or vague (Khakzad et al., 2011) must be known and considered as an accurate value (Guo et al., 2016). For the fuzzy synthetic evaluation method, the use of membership function has been questioned that by using the membership function through artificial hypothesis, the fuzzy number is replaced by the exact numerical value, so that the fuzziness cannot be well reflected in the traditional fuzzy synthetic evaluation method (Li et al., 1995). After analyzing the above-mentioned methods, a conclusion can be drawn that these classical methods are not suitable for assessing the risk of PPP WTE incineration projects and a more effective method is urgent to be developed.

As a well-known branch of decision-making, multi-criteria decision making (MCDM) aims to find the most suitable solution from a set of projects under multiple criteria conditions. Risk assessment has been defined as a MCDM problem in many researches (Okoro et al., 2017; Papapostolou et al., 2017). Difficulties related to PPP WTE incineration projects risk assessment mainly result from the uncertainty of decision information, which is caused by the two following reasons: 1) project risk assessment is carried out in the early stage of the project based on ex-ante estimates about what the future value will be, so the resulting value is uncertain; 2) the judgment of some decision information involved in risk assessment generally depends on experts' experiences, however, experts cannot express their opinions as accurately as machines when describing a complex object, and vagueness always exists in the thinking mode. Thus, the PPP WTE incineration projects risk assessment is a tough process under an uncertain environment.

The concept of uncertainty has the characteristics of fuzziness, randomness, incompleteness and instability, etc. Among them, fuzziness and randomness are the most important and fundamental issues (Li, 2004). Linguistic variable, introduced by (Zadeh, 1975), emerges as a powerful tool to deal with the fuzziness since it is much more closer to humans' thinking and knowledge. For example, when evaluating the quality of a car, which is qualitative in nature, the evaluations are usually expressed as linguistic variables, such as "poor", "fair", and "good". Recently, inspired by the linguistic variable, Zhu et al. (2009) introduced a 2-dimension linguistic variable, which includes two common linguistic variables, to precisely assess objects with linguistic information. One dimension is used for describing the evaluation result of objects provided by the expert, and the other is used for describing the self-assessment on the reliability of the given evaluation result by the expert. Obviously, employing the 2-dimension linguistic variable can improve the reliability of the evaluation on objects. Nevertheless, it needs to be pointed out that the 2-dimension linguistic variable is able to solve the fuzziness of qualitative concepts but fail to characterize their randomness. Fortunately, the cloud model, which is a quantitative and qualitative uncertainty conversion model proposed by Li et al. (1995), can overcome the above defect and make decisions more realistic. The cloud model depicts the fuzziness and randomness of a qualitative concept with three numerical characteristics, making objective and interchangeable transformation between qualitative concepts and quantitative values becomes possible. Regarding the significant advantages of 2-dimension linguistic variable and cloud model, it is meaningful to combine them together to deal with MCDM problems, which will contribute to more high-quality and reasonable decisions.

The originality of this paper comes from three-folds: 1) an evaluation index system of China's PPP WTE incineration projects risk assessment is established via literature review, case study analysis and questionnaire survey; 2) a new model for converting the 2-dimension linguistic variables into clouds is proposed, which considers the reliability of the given evaluation result and can better deal with the fuzziness and randomness simultaneously; 3) a risk assessment framework of PPP WTE incineration projects, which combines the ideas of management to improve management efficiency and quality in practice, is established.

The rest of the paper is organized as follows. Section 2 introduces the fundamental conceptions of cloud model, 2-

## Page 3

dimension linguistic variables, CCI operator as well as the model of converting 2-dimension linguistic variables into clouds. Section 3 constructs an evaluation index system for the risk assessment of PPP WTE incineration projects in China. Section 4 establishes a risk assessment framework of PPP WTE incineration projects. Section 5 assesses and compares the risk of several PPP WTE incineration projects in China. Section 6 makes a comparison between the proposed method and the existing method. Section 7 draws the conclusions, contributions, limitations and outlooks.

2. Methodology

2.1. 2-Dimension linguistic variable

Most factors for the risk assessment of PPP WTE incineration projects are qualitative rather than quantitative. A common practice is to ask several authoritative experts to express their opinions based on their knowledge and experience. Compared with the linguistic variable, the 2-dimension linguistic variable is more suitable for the problem of PPP WTE incineration projects risk assessment. The linguistic variable assumes that all the experts are fully confident with their results. However, some experts may not be very sure about the results given by themselves since PPP WTE incineration projects risk assessment is conducted in an uncertain environment. Clearly it will lead to information distortion and loss if the reliability of the given evaluation result is ignored. The 2-dimension linguistic variable add an additional information, which describes the self-assessment of the expert on the reliability of the given evaluation result, based on the linguistic variable. There is no doubt that the application of 2-dimension linguistic variable can increase the reliability and accuracy of the risk assessment on PPP WTE incineration projects. Usage of the 2-dimension linguistic variable in MCDM is very popular (Liu et al., 2016; Wu et al., 2017b). The concept of 2-dimension linguistic variable is as follows:

**Definition 1** (Liu, 2012). Let \(\hat{s} = (s_i, h_j)\), where \(s_i\) is \(I\) class linguistic information that represents expert's judgment to an evaluated object, and \(s_i\) is the element from pre-defined linguistic assessment set \(S_i = (s_{-I}, \dots, 0, \dots, s_I)\), while \(h_j\) is \(II\) class linguistic information that represents the subjective evaluation on the reliability of their given results, and \(h_j\) is the element from pre-defined linguistic assessment set \(H_{II} = (h_{-I}, \dots, 0, \dots, h_I)\), then \(\hat{s}\) is called a 2-dimension linguistic variable.

**Example 1** The 2-dimension linguistic variable \(\hat{s} = (s_1, h_1)\) is adopted by an expert to evaluate a PPP WTE incineration project on a certain criterion. The pre-defined linguistic assessment sets are \(S_I = (s_{-2} = \text{very high}; s_{-1} = \text{high}; s_0 = \text{fair}; s_1 = \text{low}; s_2 = \text{very low})\) and. Thus, the \(I\) class linguistic information "very high" represents the risk level of the PPP WTE incineration project on the criterion, and the "partial confident" reflects the evaluation on the reliability of the expert's given risk level.

2.2. Cloud model and CCI operator

Using the 2-dimension linguistic variable to reflect the expert's preferences is one way to depict the fuzziness and increase the evaluation quality, and the other one to improve the reasonability of risk assessment is to characterize the randomness of uncertainty. As mentioned earlier, the risk assessment of PPP WTE incineration projects is conducted under the uncertain environment. Randomness is an important property of uncertainty due to the fact that conditions cannot determine outcomes sometimes. Fortunately, the cloud model can characterize the randomness effectively, which makes the risk assessment of PPP WTE incineration projects more realistic. With the rapid development of the cloud model theory, successful applications have been carried out in various fields, such as intelligent control (Javed et al., 2017), algorithm improvement (Wu et al., 2015), edge detection (Zhao et al., 2017) and water eutrophication assessment (Yan et al., 2017), etc. In particular, after (Wang and Feng, 2005) introduced the conversion between linguistic variables and clouds, the cloud model has also been applied to the field of MCDM (Peng and Wang, 2017; Wu et al., 2016a, 2016b). The concept of cloud model is as follows:

**Definition 2** (Li et al., 2009) Let \(U\) be the universe of discourse and \(T\) a linguistic variable in \(U\). If \(x(x \in U)\) is a random instantiation of linguistic variable \(T\), which satisfies \(En' \sim N(En, He^2)x \sim N(Ex, En^2)\) and the certainty degree of \(x\) belonging to linguistic variable \(T\) satisfies \(\mu = e^{-\frac{(x - Ex)^2}{2(En')^2}}\).

Then the distribution of \(x\) in the universe \(U\) is called a normal cloud. The cloud model can effectively integrate the randomness and fuzziness of concepts and describe the overall quantitative property of a concept by the three numerical characteristics as follows:

- **Expectation** \(Ex\) is the mathematical expectation of the cloud drops belonging to a linguistic variable in the universe and is the most representative and typical sample of the linguistic variable;
- **Entropy** \(En\) represents the fuzziness measurement of a linguistic variable, which is determined by both the randomness and the fuzziness of the linguistic variable;
- **Hyper entropy** \(He\) is the uncertain degree of entropy \(En\), which reflects the dispersion of the cloud drops.

As for aggregating the clouds, how to select a properly aggregation operator is a key problem. Most of the existing operators for aggregating the decision information of each criterion, such as weighted averaging (WA) operator, ordered weighted averaging (OWA) operator, and ordered weighted geometric averaging (OWGA) operator, are based on the classical additive measure of linear aggregation operators, assuming that the decision criteria are independent and uncorrelated. As a matter of fact, there are surely some correlations among the decision criteria involved in PPP MSW incineration projects risk assessment. For instance, mistakes in government decision-making may lead to improper project location, which in turn may worsen surrounding environment and cause severe opposition from local residents (Song et al., 2013). Thus, Choquet integral with respect to 2-order additive fuzzy measure is a powerful tool for it can effectively reduce computing complexity and describe the correlations among the criteria. Recently, a CCI operator, which combines the cloud model and Choquet integral with respect to the 2-order additive fuzzy measure, is proposed by Wu et al. (2016a). Accordingly, the CCI operator is utilized to model the correlations among decision criteria involved in PPP WTE incineration projects risk assessment, which is presented as follows:

**Definition 3** (Wu et al., 2016a). Let \(Y_i = (Ex_i, En_i, He_i)\) be a collection of clouds, and \(\mu\) is the fuzzy measure on \(Y = \{Y_1, Y_2, \dots, Y_n\}\). The mapping \(CCI_{\mu} : Y^n \to Y\) is defined as a \(CCI_{\mu}\) operator:

\[CCI_{\mu}(Y_{\alpha_1}, Y_{\alpha_2}, \dots, Y_{\alpha_n}) = \sum_{i=1}^{n} \left( Y_{(\alpha_i)} - Y_{(\alpha_{i-1})} \right) \mu \left( A_{(i)} \right) \quad (1)\]

where \((\cdot)\) indicates a permutation on \(Y\) such that \(Y_{(\alpha_1)} \leq Y_{(\alpha_2)} \leq \dots \leq Y_{(\alpha_n)}\) and \(A(i) = \{Y_{(\alpha_i)}, \dots, Y_{(\alpha_n)}\}\).

**Example 2.** Assuming that the performances of a PPP WTE

## Page 4

incineration project on three specific criteria \((c_1, c_2, c_3)\) are transformed into the clouds \(Y_1 = (60, 3, 0.1)\), \(Y_2 = (55, 4, 0.1)\), \(Y_3 = (50, 5, 0.2)\). The ascending order of them are \(Y_3 < Y_2 < Y_1\), \(\mu(c_1, c_2, c_3) = 1\); \(\mu(c_1, c_2) = 0.75\); \(\mu(c_1, c_3) = 0.8\); \(\mu(c_2, c_3) = 0.6\); \(\mu(c_1) = 0.2\); \(\mu(c_2) = 0.3\); \(\mu(c_3) = 0.25\) is the fuzzy measure on the three criteria. Then, the \(CCI_\mu\) can be calculated as:

\[
CCI_\mu(Y_{\alpha_1}, Y_{\alpha_2}, \dots Y_{\alpha_n}) = \left(50 \times 1 + (55 - 50) \times 0.75 + (60 - 55) \times 0.2, \sqrt{52 \times 1 + (42 + 52) \times 0.75 + (32 + 42) \times 0.2}, \sqrt{0.22 \times 1 + (0.22 + 0.12) \times 0.75 + (0.12 + 0.12) \times 0.2}\right) = (56.25, 7.79, 0.29)
\]

2.3. A new model for transforming 2-dimension linguistic variables into clouds

The classical model proposed by (Wang and Feng, 2005) has made a great contribution to the application of cloud model. However, it cannot deal with the linguistic variables with the form of 2-dimension linguistic information. In this section, we define a new model for converting the 2-dimension linguistic variable set into a series of adjacent clouds. Because the Entropy \((En)\) and Hyper entropy \((He)\) of a cloud are determined by both the randomness and the fuzziness of the linguistic variable expressed by experts, this conversion is deduced by the principle that the higher the reliability of the results \((h_j)\) given by experts, the smaller the Entropy \((En)\) and Hyper entropy \((He)\) are.

Generally, there are two ways in generating clouds. One is on the basis of the \(3\sigma\) principle of the normal cloud, and the other utilizes the golden ratio which originates from Fibonacci series (Liu and Liu, 2016). The application of the former one is limited since the determination of parameters requires abundant experiments or some subjective methods. By comparison, the latter method is more objective and convenient to operate. Since it plays an important role in transformation between linguistic terms and clouds, the golden ratio has been widely applied in the decision-making field (Wang et al., 2014b, 2015). Then, applying the golden ratio, the new model is defined as follows:

**Definition 4.** Let \(\hat{s} = (s_i, h_j)\) be a 2-dimension linguistic variable, \(s_i\) and \(h_j\) are the element from linguistic assessment set \(S_i = (s_{-l}, \dots, 0, \dots s_l)\) and \(H_{ll} = (h_{-t}, \dots, 0, \dots h_t)\), respectively. The corresponding three numerical characters of \(2l + 1\) clouds are calculated as follows:

\[
En_1 = En_1 = \frac{0.191(X_{\max} - X_{\min})}{j + t + 1},
\]
\[
En_0 = 0.618En_{-1}, En_{-i} = En_i = \frac{En_{i-1}}{0.618}, (2 \leq i \leq l).
\]

(ii) Calculate \(He\):

\[
\text{ki} \text{ given before} He_0 = \frac{3k}{j+t+1}, \text{ and} He_{-i} = He_i = He_{i-1}/0.618, 1 \leq i \leq l.
\]

To show the superiority of the new model, a comparison between the proposed model and the classical model proposed by (Wang and Feng, 2005) is made. In this comparison, three 2-dimension linguistic variables \(\hat{s}_1 = (s_1, h_{-1}) = (high, partial \text{ confident}), \hat{s}_2 = (s_1, h_0) = (high, confident)\) and \(\hat{s}_3 = (s_1, h_1) = (high, fully \text{ confident})\) are transformed by the new model while a linguistic variables \(s_1 = high\) is converted by the classical model (Wang and Feng, 2005). The four corresponding clouds \(Y_1, Y_2, Y_3\) and \(Y_4\) are calculated as follows:

\[
Y_1 = (69.1, 19.1, 4.85); \quad Y_2 = (69.1, 9.55, 2.43); \quad Y_3 = Y_4 = (69.1, 6.37, 1.62).
\]

The linguistic variable implies that the experts are fully confident about their given results, thus the cloud \(Y_3\), transformed by 2-dimension linguistic variable \(\hat{s}_3 = (s_1, h_1) = (high, fully \text{ confident})\), is the same as the cloud converted by the linguistic variables \(s_1 = high\) in the case of \(t = 1\).

A graphical representation of the comparison result is shown in Fig. 2.

It is clear from the graph that the coverage and discrete degree of these clouds has obvious difference. Since \(Ex_1 = Ex_2 = Ex_3 = Ex_4\), \(En_1 > En_2 > En_3 = En_4\) and \(He_1 > He_2 > He_3 = He_4\), obviously, the ranking result of these clouds is \(Y_3 = Y_4 > Y_1 > Y_2\), which is in line with the cognition that the same results with different reliabilities are discrepant. Also, the more confident with the results given by experts are, the more valuable the results would be.

To illustrate the effectiveness of the proposed model concisely, the advantages and disadvantages of the existing models and the proposed model are summarized and shown in Table 1. As can be seen from the table, the proposed model overcomes some shortcomings of other models, such as not corresponding to the human cognitive habits, ignoring the reliability of the given evaluation result, and failing to handle the randomness. Therefore, the quality of risk assessment can be improved largely based on the above improvements. Whereas, the disadvantages of the proposed model are also obvious. That is, its calculation process is slightly complicated and the decision cost is high. However, compared with the loss of the decision-making mistake, the increasing decision cost and the complex calculation process may seem fairly trifling.

## Page 5

Table 1The advantages and disadvantages of the existing models and the proposed model.

| Description | Linguistic variable (Zadeh, 1975) | 2-Dimension linguistic variables (Zhu et al., 2009) | Cloud model (Li et al., 1995) | Model converting linguistic variable to cloud model (Wang and Feng, 2005) | The proposed model |
|--------------|----------------------------------|--------------------------------------------------|-------------------------------|---------------------------------------------------------------|---------------------|
| Advantages   | It accords with the human cognitive habits, and can depict the fuzziness. The calculation process is simple and the decision cost is low. | It accords with the human cognitive habits, and can depict the fuzziness and considers the reliability of the given evaluation result. The calculation process is simple | It can depict the fuzziness and randomness simultaneously. The calculation process is simple and the decision cost is low. | It accords with the human cognitive habits, and can depict the fuzziness and randomness simultaneously. Moreover, the decision cost is low. | It accords with the human cognitive habits, at the same time considers the reliability of the given evaluation result. And it can depict the fuzziness and randomness simultaneously. |

Disadvantages | It ignores the reliability of the given evaluation result and fails to handle the randomness. | It fails to handle the randomness and the decision cost is high. | It is not in accordance with the human cognitive habits, and ignores the reliability of the given evaluation result | It ignores the reliability of the given evaluation result. And its calculation process is highly complicated | Its calculation process is slightly complicated and the decision cost is high. |

3. Evaluation index system of China's PPP WTE incineration projects risk assessment

PPP projects involve a large number of uncertain risks (Xu et al., 2010), and CRFs identification is an essential phase in the project risk management process (Hwang et al., 2013). In this section, the CRFs for the risk assessment of PPP WTE incineration projects are identified and classified, and then the classified CRFs are integrated into an evaluation index system. Given that there is little study on the risk management of PPP WTE incineration projects, a four-phase procedure is adopted to establish the evaluation index system for PPP WTE incineration projects in this paper.

Phase 1. Identifying risk factors of various PPP infrastructure projects by literature review.

Considering that some risk factors are shared among various countries and PPP infrastructure projects, literature concerning with risk identification of international PPP infrastructure projects is reviewed in this phase. A large number of studies have attempted to identify risk factors in various PPP infrastructure projects, such as water supply projects (Ameyaw and Chan, 2015), transport projects (Garrido et al., 2017), green building projects (Zhao et al., 2016) and WTE incineration projects (Xu et al., 2015). Risks identified in 15 literature about PPP infrastructure projects between 2007 and 2016 are first marked down, and then a total of 37 risk factors for PPP projects are identified from the analyzed literature, as Table 2 shows.

Phase 2. Identifying CRFs of China's PPP WTE projects by case study analysis.

The case study analysis draws on documented lessons and experiences from projects that were stalled or terminated, completed or in operation, which provides an effective means to identify and understand factors that contribute to failure of the studied projects (Ameyaw and Chan, 2015). In this phase, a thorough analysis of 12 PPP WTE incineration projects in China is conducted, and 11 risk factors are identified from the analyzed cases, as shown in Table 3.

Phase 3. Selecting the CRFs by questionnaire survey.

After conducting the comprehensive literature review and case study analysis, a total of 39 (9 risk factors are duplicate in the above two steps) risk factors are gathered. Risk is generally characterized by the severity of an adverse consequence that can result from an action and the occurrence probability of the given adverse consequence (Liu et al., 2010). A questionnaire survey method is adopted to select the CRFs among the 39 identified risk factors, which has been used frequently in the PPP risk management studies (Ameyaw and Chan, 2015). The 39 identified risk factors are formulated into a questionnaire for a survey. The objective of the questionnaire is to require respondents to estimate the severity and the occurrence

## Page 6

Table 2Risk factors associated with various PPP infrastructure projects.

| No. | Risk factors | Reference | Total |
|-----|--------------|-----------|-------|
|     |              | 1         | 2     | 3     | 4     | 5     | 6     | 7     | 8     | 9     | 10    |
| 1   | Government intervention | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 6 |
| 2   | Force majeure | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 6 |
| 3   | Change in tax | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 6 |
| 4   | Financing and refinancing risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 6 |
| 5   | Change in interest rate | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 5 |
| 6   | Nationalization or expropriation | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 5 |
| 7   | Legal and policy risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 5 |
| 8   | Delay in approval and permits | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 5 |
| 9   | Organization and coordination risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 5 |
| 10  | Government corruption | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 5 |
| 11  | Environment risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 5 |
| 12  | Construction cost overrun | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 4 |
| 13  | Inflation risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 4 |
| 14  | Technical risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 4 |
| 15  | Design or construction deficiencies | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 4 |
| 16  | Unforeseen weather or geotechnical conditions | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 4 |
| 17  | Land acquisition risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 4 |
| 18  | Change in foreign exchange | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 4 |
| 19  | Public opposition risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 4 |
| 20  | Weak regulation system | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 4 |
| 21  | Residual value risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 4 |
| 22  | Low operation productivity | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 4 |
| 23  | Prolonged construction period | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 4 |
| 24  | Improper distribution of responsibilities and rights | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 3 |
| 25  | Faulty demand forecasting | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 3 |
| 26  | Improper operation and management | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 3 |
| 27  | Payment risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 3 |
| 28  | Infrastructures support lack risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 3 |
| 29  | Government credit risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 3 |
| 30  | Government decision-making risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 3 |
| 31  | Slumping financial market | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 3 |
| 32  | Industrial regulatory change | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 2 |
| 33  | Early termination | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 2 |
| 34  | Contract change risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 2 |
| 35  | Poor contract design | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 2 |
| 36  | Unstable government | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 2 |
| 37  | Lack of PPP experience | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 1 |

a References: 1 = Medda (2007); 2 = Maslyukivska (2007); 3 = Xu et al. (2010); 4 = Ke et al. (2010); 5 = Hwang et al. (2013); 6 = Ameyaw and Chan (2015); 7 = Chou and Pramudawardhani (2015); 8 = Xu et al. (2015); 9 = Zhao et al. (2016); 10 = Satsoque et al. (2016).

Table 3PPP WTE incineration cases and risk factors.

| No. | Risk factors | Projects | Total |
|-----|--------------|---------|-------|
|     |              | I         | II     | III    | IV     | V     | VI     | VII    | VIII   | IX     | X     | XI     | XII    |
| 1   | Improper operation and management | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 6 |
| 2   | MSW supply risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 5 |
| 3   | Public opposition risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 5 |
| 4   | Legal and policy risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 4 |
| 5   | Environment risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 4 |
| 6   | Payment risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 3 |
| 7   | Government decision-making risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 2 |
| 8   | Contract change risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 2 |
| 9   | Infrastructures support lack risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 1 |
| 10  | Technical risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 1 |
| 11  | Revenue risk | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 1 |

a Projects: 1=Beijing Liulitun; II=Tianjin Shuanggang; III=Shenzhen Pinghu; IV=Shenzhen Nanshan; V=Zhongshan Center Zutuan; VI=Ningbo Fenglin; VII=Zhengzhou Yingjin; VIII=Wuhan North Hankou; IX=Anhui Wuhu; X=Chongqing Tongxing; XI=Jilin Siping; XII=Kunming Wuhua.

probability of each risk factor. In order to get a high-quality result of questionnaire, it is necessary to select potential respondents. Considering that the number of professionals involved in the implementation of MSW incineration projects in China is relatively small, and the similarity between thermal power plant and WTE incineration plant, the following three conditions are designed to identify qualified respondents for this questionnaire:

- Workers who have at least three years working experience in the PPP WTE incineration plants or thermal power plants construction.
- Project managers who have managed at least one PPP WTE incineration project or thermal power plants construction.
- Scholars who have published at least one paper in international journals related to the PPP projects risk management.

## Page 7

The opinions of these qualified respondents provide an insight to risks in PPP WTE incineration projects. Moreover, a 7-point scale is defined for this evaluation (where 1 = extremely low; 2 = very low; 3 = low; 4 = fair; 5 = high; 6 = very high and 7 = extremely high). Through visiting some completed MSW incineration plants and thermal power projects as well as sending E-mail to scholars, a total of 200 questionnaires are sent out, and feedback from 31 workers, 5 project managers and 17 scholars are received, yielding a response rate of 26.5%, which meets the norm of 20–30% of most questionnaire surveys in the construction industry (Akintoye, 2000). Then, a mean score ranking technique, which is a normal technique used to analyze the results obtained by questionnaire surveys, is employed to select the CRFs.

Firstly, the mean score (MS) for each risk factor with respect to their occurrence probability and severity degree is calculated by Eq. (2) (Chan and Kumaraswamy, 1996)

\[
MS = \frac{\sum (f \times s)}{N}, (1 \leq MS \leq 7) \tag{2}
\]

where \( s \) is the score given to each risk factor by the respondents, ranging from 1 to 7; \( f \) is the frequency of each rating for each risk factor; and \( N \) is the total number of responses concerning a particular risk factor.

Secondly, after calculating the probability and severity mean score, the 'Impact' of a risk factor can be calculated by Eq. (3) (Chan et al., 2014)

\[
\text{Impact} = \sqrt{\text{probability} \times \text{severity}} \tag{3}
\]

Thirdly, the risk factors can be ranked based on their 'Impact' values. The 'Impact' values and ranking results are shown in Table 4. The risk factors with normalized impact values \(\geq 0.5\) are deemed as 'CRF'.

**Phase 4.** Constructing the evaluation index system.

In this phase, the 14 selected CRFs are divided into four categories according to their relation, including the construction and operation risk, the macro-economic risk, the legal and sociopolitical risk and the government risk. Then, the evaluation index system of China's PPP WTE incineration projects risk assessment is constructed and shown in Fig. 3.

**4. A risk assessment framework for PPP WTE incineration projects**

In this section, a three-stage decision framework for PPP WTE incineration projects risk assessment is established and presented in Fig. 4. A risk assessment committee is set up consisting of decision makers, risk managers of different level, inquiry panel, risk evaluation panel and calculation panel. It is inevitable that the views of these members of panel are different. So, the Delphi technique, developed by the RAND Corporation during the 1950s and 60s, is adopted since a consensus among them is needed. The key elements are: 1) anonymous responses by experts to multiple rounds of formal questionnaires; 2) an exercise incorporating iterative, controlled feedback with respect to the information provided at each round; and 3) summary of the group's responses. The technique is designed to minimize the influence of dominant individuals, group pressure, and irrelevant communication and to reduce noise.

The corresponding tasks of different roles have been stated explicitly during the three phases, which will greatly improve management efficiency and quality in practice.

**Stage 1.** Determining several feasible projects.

First of all, the decision makers screen out a number of projects in the most promising provinces based on the information of the MSW amount and electricity demand in various provinces of China. Then, according to feasible reports and combining with the budget and expected return of the firm, they further choose the projects which are economically feasible. The aim of this stage is to eliminate inferior projects and keep a number of "qualified" sites. The benefits would be twofold. On the one hand, the complexity and difficulty of decision-making can be reduced partly; on the other hand, nonsense and useless work can be avoided.

**Stage 2.** Constructing the evaluation index system.

In the second stage, two tasks need to be completed: 1) gathering the risk factors for PPP WTE incineration projects through literature review and case study analysis; 2) selecting CRFs from the gathered risk factors via questionnaire survey. The questionnaire designed by the inquiry panel aims to collect the experience of project managers and workers as well as the knowledge of scholar.

**Stage 3.** Ranking the projects based on the proposed method.

In the third stage, the detailed steps of ranking the feasible projects are summarized as follows.

**Step 1.** Assigning the 2-dimension linguistic variables of each project on each risk criterion.

| CRFs | Probability | Severity | Impact | Ranking | Normalization |
|------|-------------|----------|--------|---------|---------------|
| Public opposition | 6.07 | 6.13 | 6.10 | 1 | 1.00 |
| Insufficient MSW supply | 5.62 | 6.35 | 5.97 | 2 | 0.96 |
| Improper operation and management | 6.18 | 5.34 | 5.74 | 3 | 0.88 |
| Payment risk | 5.88 | 5.41 | 5.64 | 4 | 0.84 |
| Technical risk | 5.91 | 5.23 | 5.56 | 5 | 0.81 |
| Environment risk | 5.81 | 5.32 | 5.56 | 6 | 0.81 |
| Government corruption | 5.67 | 5.34 | 5.50 | 7 | 0.79 |
| Legal and policy risk | 4.67 | 6.03 | 5.31 | 8 | 0.72 |
| Government decision-making risk | 4.68 | 5.63 | 5.13 | 9 | 0.66 |
| Government credit risk | 4.64 | 5.62 | 5.11 | 10 | 0.65 |
| Lack of PPP experience | 5.83 | 4.22 | 4.96 | 11 | 0.60 |
| Government intervention | 4.09 | 5.75 | 4.85 | 12 | 0.56 |
| Lack of infrastructures support | 4.55 | 5.07 | 4.80 | 13 | 0.55 |
| Revenue risk | 5.62 | 4.07 | 4.69 | 14 | 0.51 |

a Normalized value = (actual impact value-minimum impact value)/(maximum impact value-minimum impact value).

## Page 8

Experts from the evaluation panel are responsible to assess the performance of each project on each risk criterion. Before the experts assign the 2-dimension linguistic variable, generally it is necessary to set an appropriate linguistic assessment set in advance (Liu and Yu, 2014).

The calculation tasks in following steps are undertaken by the calculation panel.

\[
CWA_{o}(Y_1, Y_2, ..., Y_n) = \left( \sum_{i=1}^{k} \omega_i E_{X_i}, \sqrt{\sum_{i=1}^{n} \omega_i E_{n_i}^2}, \sqrt{\sum_{i=1}^{n} \omega_i H_{e_i}^2} \right)
\]

(4)

Step 2. Converting the 2-dimension linguistic variables into clouds \( Y_i(E_{X_i}, E_{n_i}, H_{e_i}) \) by using the new conversion model.

Using the new conversion model as stated in definition 4 to convert the decision-making information in the form of 2-dimension linguistic variables \( \hat{s} = (s_i, h_j) \), into clouds, denoted as \( Y_i(E_{X_i}, E_{n_i}, H_{e_i}) \).

Step 3. Aggregating the evaluation values of each expert into a collective value.

After the 2-dimension linguistic variables are converted to clouds, an aggregation operator must be performed for a collective value. The cloud weighted arithmetic averaging (CWAA) operator (Wang et al., 2014a) is utilized to this aggregation process.

Let \( Y_i(E_{X_i}, E_{n_i}, H_{e_i}) \) (\( i = 1, 2, ..., n \)) be a collection of clouds, \( \omega = (\omega_1, \omega_2, ..., \omega_k) \) be the weight vector of experts and \( \sum_{i=1}^{k} \omega_i = 1 \). Then their collective values with the use of the CWAA is shown as follows (Wang et al., 2014a).

Step 4. Calculating performance scores of each project on each criterion.

The Technique for Order Preference by Similarity to Ideal Solution (TOPSIS) method is employed to calculate the performance scores. The basic principle of TOPSIS is that the chosen alternative should have the shortest distance from positive-ideal solution and farthest from the negative-ideal solution. Firstly, let \( Y_i(E_{X_i}, E_{n_i}, H_{e_i}) \) (\( i = 1, 2, ..., n \)) be a collection of clouds, and the positive and negative ideal clouds can be obtained by Eq. (5) as follows:

\[
y^+ = (\max E_{X_i}, \min E_{n_i}, \min H_{e_i}), y^- = (\min E_{X_i}, \max E_{n_i}, \max H_{e_i})
\]

## Page 9

Then, using the normal cloud generator (Li et al., 2009) to calculate the size of clouds. Next, the performance score of each project can be determined by \(R_i\), which is defined as follows:

\[
R_i^* = \frac{S_i - S^-}{S^+ - S^-}
\]  

(6)

where \(S_i\) is the size of each cloud, while \(S^+\) and \(S^-\) are the sizes of positive and negative ideal clouds respectively. The larger \(R_i^*\) is, the better the project will be.

The objects of this step are to: 1) help decision makers to further understand the performance of several feasible projects on each risk factor, and in which way decision makers can make a more rational selection; and 2) provide guidance for policy makers to take corresponding measures to eliminate or mitigate the identified high risks (as far as is reasonable) in an effort to draw more potential investors.

**Step 5.** Aggregating the collective values of each criterion into one result.

Because there are correlations among the risk criteria, the CCI operator is utilized in this aggregation process. First, the low-level risk managers determine the weights of the criteria and the correlation coefficient among the criteria. Then, the fuzzy densities are deduced by the calculation panel. Finally, the collective values of each criterion are aggregated into one result by utilizing the CCI operator.

**Step 6.** Ranking the projects.

Using Eqs. (5) and (6), overall performance scores of each project is calculated based on the idea of the TOPSIS, and then the projects are ranked according to the overall performance scores.

**Step 7.** Selecting the optimal one.

## Page 10

The high-level risk managers analyze the advantages and disadvantages of projects, and feedback the result to decision makers. The decision makers then determine the optimal PPP WTE incineration project through analyzing and discussing the evaluation result.

5. Empirical demonstration

With the Chinese government actively supporting the WTE incineration industry, a risk investment firm located in Beijing, China is going to invest in WTE incineration projects. The MSW amount and electricity demand quantity of ten Chinese representative provinces are reviewed (Fig. 5a and b). Considering that there are large amounts of MSW and high electricity demand in Guangdong and Jiangsu province, the decision makers of this firm hold that the two provinces are ideal for WTE business.

The risk evaluation panel includes three experts \(E_k (k = 1, 2, 3)\) whose academic backgrounds are project management and thermoelectricity fields. After consulting the decision makers, three economic indicators are selected to screen these projects that are total investment, internal rate of return and payback period. After that, the weights of the three indicators are calculated as (0.3, 0.3, 0.4) using analytic hierarchy process (AHP) technique. Then, the corresponding values of the potential projects are collected from the approved feasibility study reports. Then, simple additive weighting (SAW) technique is employed to obtain the overall score of the potential projects. Finally, a ranking result is got according to their overall scores.

After the project selection, the top four projects are screened out, and labeled as \(A_1, A_2, A_3, A_4\). The general engineering characteristics of the four projects are given in Table 5.

Firstly, as the criteria involved are all the cost type (a lower value is better), the \(I\) class linguistic set is defined in descending order to

### Table 5
General engineering characteristics of the four projects.

| Engineering characteristics | Project |    |    |    |
|-----------------------------|---------|-----|-----|-----|
|                             | \(A_1\) | \(A_2\) | \(A_3\) | \(A_4\) |
| Location                    | Huishan district, Wuxi city, Jiangsu province | Huqiu district, Suzhou city, Jiangsu province | Jinwan district, Zhuhai city, Guangdong province | Longhu district, Shantou city, Guangdong province |
| Land area (square meters)   | 235600 | 187000 | 346000 | 209000 |
| Waste disposal capacity(thousand tons/year) | 400 | 233 | 346 | 292 |
| Installed capacity (MW)      | 2*12 | 2*9 | 1*20 | 1*15 |
| Total investment (billion RMB) | 0.363 | 0.277 | 0.428 | 0.315 |
| Internal rate of return (%) | 9.61 | 8.29 | 8.62 | 8.47 |
| Payback period (year)       | 9.15 | 8.32 | 9.27 | 8.46 |

### Table 6
2-Dimension linguistic information given by the expert \(E_1\).

| Criteria | \(A_1\) | \(A_2\) | \(A_3\) | \(A_4\) |
|----------|--------|--------|--------|--------|
| C11      | (s_1, h_1) | (s_2, h_1) | (s_1, h_1) | (s_1, h_0) |
| C12      | (s_1, h_1) | (s_2, h_0) | (s_0, h_0) | (s_1, h_1) |
| C13      | (s_1, h_1) | (s_2, h_1) | (s_1, h_1) | (s_2, h_1) |
| C14      | (s_0, h_1) | (s_2, h_1) | (s_1, h_1) | (s_1, h_1) |
| C15      | (s_2, h_0) | (s_1, h_1) | (s_1, h_1) | (s_1, h_1) |
| C16      | (s_1, h_1) | (s_2, h_1) | (s_1, h_1) | (s_0, h_1) |
| C21      | (s_1, h_1) | (s_2, h_0) | (s_2, h_1) | (s_1, h_1) |
| C22      | (s_2, h_1) | (s_1, h_1) | (s_1, h_1) | (s_2, h_0) |
| C31      | (s_1, h_1) | (s_2, h_1) | (s_1, h_0) | (s_1, h_1) |
| C32      | (s_1, h_1) | (s_1, h_1) | (s_0, h_1) | (s_1, h_1) |
| C41      | (s_0, h_0) | (s_1, h_0) | (s_1, h_0) | (s_1, h_1) |
| C42      | (s_1, h_1) | (s_1, h_1) | (s_2, h_0) | (s_1, h_1) |
| C43      | (s_1, h_1) | (s_2, h_1) | (s_1, h_1) | (s_1, h_1) |
| C44      | (s_2, h_1) | (s_1, h_0) | (s_2, h_1) | (s_0, h_0) |

## Page 11

simplify the calculation. The \( I \) class linguistic set and \( II \) class linguistic set are shown as follows.

\[
S_I = (s_{-2} = \text{very high}; s_{-1} = \text{high}; s_0 = \text{fair}; s_1 = \text{low}; s_2 = \text{very low});
\]

\[
H_{II} = (h_{-1} = \text{partial confident}; h_0 = \text{familiar confident}; h_1 = \text{fully confident})
\]

The performances of projects on each criterion are assessed by the three experts with 2-dimension linguistic variables, as shown in Tables 6–8 respectively.

Secondly, in this case \( U = [0, 100], k = 1 \). The 2-dimension linguistic variables given above are all transformed into clouds, as shown in Tables 9–11 respectively.

Thirdly, according to the knowledge background of the three experts, their weight vector is determined as \((0.35, 0.3, 0.35)\). Then the evaluation information of each expert is aggregated into a collective value, as shown in Table 12.

Fourthly, the performance of the four projects on each criterion is calculated by utilizing Eqs. (5) and (6), which is shown in Fig. 6.

Fifthly, the weights of the criteria are obtained by the AHP method and showed in Table 13.

The correlation coefficient matrixes are constructed as follows.

|    | C1    | C2    | C3    | C4    |
|------|-------|-------|-------|-------|
| \( Q_1 \) | \( C_1 \) | -    | 0.1156 | 0.1326 |
| \( Q_1 \) | \( C_2 \) | 0.1156 | -    | 0.0577 |
| \( Q_1 \) | \( C_3 \) | 0.1326 | 0.0577 | -    |
| \( Q_1 \) | \( C_4 \) | 0.1581 | 0.0867 | 0.1629 |
| \( Q_1 \) | \( C_1 \) | 0.2    | 0.2    | 0.2    |
| \( Q_1 \) | \( C_2 \) | 0.045  | -    | 0    |
| \( Q_1 \) | \( C_3 \) | 0    | -    | 0    |
| \( Q_1 \) | \( C_4 \) | 0    | 0    | 0    |
| \( Q_1 \) | \( C_1 \) | 0.0139 | 0.06  | 0.056 |
| \( Q_1 \) | \( C_2 \) | 0.0592 | 0.0118 | 0    |
| \( Q_1 \) | \( C_3 \) | 0.2    | 0.2    | 0.2    |
| \( Q_1 \) | \( C_4 \) | 0.1942 | -    | 0    |
| \( Q_1 \) | \( C_1 \) | 0.1942 | -    | 0    |
| \( Q_1 \) | \( C_2 \) | 0.1942 | -    | 0    |
| \( Q_1 \) | \( C_3 \) | 0.0385 | 0.0291 | 0    |
| \( Q_1 \) | \( C_4 \) | 0.0358 | 0.0291 | 0    |

Table 7

2-Dimension linguistic information given by the expert \( E_2 \).

| Criteria | \( A_1 \) | \( A_2 \) | \( A_3 \) | \( A_4 \) |
|----------|---------|---------|---------|---------|
| C11      | (s_{-1}, h_1) | (s_1, h_0) | (s_1, h_1) | (s_2, h_1) |
| C12      | (s_{-1}, h_1) | (s_{-2}, h_0) | (s_0, h_0) | (s_{-1}, h_1) |
| C13      | (s_{-1}, h_1) | (s_{-2}, h_1) | (s_1, h_0) | (s_1, h_1) |
| C14      | (s_2, h_1) | (s_0, h_1) | (s_{-1}, h_0) | (s_2, h_1) |
| C15      | (s_{-2}, h_1) | (s_{-1}, h_1) | (s_2, h_1) | (s_1, h_0) |
| C16      | (s_2, h_1) | (s_2, h_1) | (s_1, h_1) | (s_2, h_0) |
| C21      | (s_1, h_1) | (s_1, h_1) | (s_{-1}, h_0) | (s_2, h_0) |
| C22      | (s_2, h_1) | (s_1, h_1) | (s_{-1}, h_1) | (s_2, h_0) |
| C31      | (s_{-1}, h_1) | (s_2, h_1) | (s_{-1}, h_1) | (s_1, h_1) |
| C32      | (s_1, h_1) | (s_1, h_1) | (s_0, h_1) | (s_1, h_0) |
| C41      | (s_{-1}, h_1) | (s_{-1}, h_1) | (s_{-1}, h_0) | (s_2, h_0) |
| C42      | (s_2, h_1) | (s_0, h_1) | (s_{-1}, h_0) | (s_1, h_0) |
| C43      | (s_2, h_1) | (s_{-1}, h_1) | (s_{-1}, h_0) | (s_1, h_1) |
| C44      | (s_2, h_0) | (s_{-1}, h_1) | (s_{-1}, h_1) | (s_1, h_1) |

Table 8

2-Dimension linguistic information given by the expert \( E_3 \).

| Criteria | \( A_1 \) | \( A_2 \) | \( A_3 \) | \( A_4 \) |
|----------|---------|---------|---------|---------|
| C11      | (s_2, h_1) | (s_1, h_1) | (s_{-2}, h_1) | (s_1, h_1) |
| C12      | (s_1, h_{-1}) | (s_1, h_0) | (s_0, h_{-1}) | (s_1, h_0) |
| C13      | (s_1, h_1) | (s_{-1}, h_1) | (s_{-1}, h_0) | (s_2, h_0) |
| C14      | (s_2, h_1) | (s_0, h_1) | (s_{-1}, h_0) | (s_1, h_1) |
| C15      | (s_2, h_0) | (s_{-1}, h_1) | (s_1, h_1) | (s_1, h_1) |
| C16      | (s_2, h_0) | (s_1, h_1) | (s_{-1}, h_1) | (s_2, h_1) |
| C21      | (s_2, h_{-1}) | (s_2, h_0) | (s_{-1}, h_0) | (s_1, h_{-1}) |
| C22      | (s_{-2}, h_0) | (s_2, h_1) | (s_0, h_1) | (s_2, h_0) |
| C31      | (s_1, h_{-1}) | (s_{-2}, h_1) | (s_1, h_0) | (s_1, h_1) |
| C32      | (s_1, h_1) | (s_{-1}, h_1) | (s_{-2}, h_0) | (s_{-2}, h_1) |
| C41      | (s_1, h_1) | (s_1, h_0) | (s_0, h_0) | (s_1, h_1) |
| C42      | (s_1, h_1)

## Page 12

At last, the corresponding cloud variables of \(A_1, A_2, A_3, A_4\) are calculated and listed in Table 14.

Thus, the ranking result is \(A_4 > A_1 > A_2 > A_3\).

To depict the result vividly, the four corresponding clouds are presented in Fig. 7.

It can be seen from Table 13 that the \(Ex\) value of \(A_4\) is far larger than other projects and its \(En\) value and \(He\) value are quite small. It implies that the overall risk of \(A_4\) is very low and with less fluctuation. On the contrary, although \(A_1\) ranks the second with respect to the overall performance score (\(R^*\)), its \(En\) value and \(He\) value are relatively high, which proofs that the risk of project \(A_1\) is not stable. As for project \(A_2\) and \(A_3\), their overall performance scores are to too small compared to the optimal project \(A_4\), which demonstrates the overall risks of them are very high. Therefore, both \(A_2\) and \(A_3\) are not competitive.

Through analyzing the result, the optimal project is \(A_4\), followed by \(A_1\). However, as illustrated in Fig. 7, the performances of project \(A_4\) on C13 (insufficient MSW supply) and C32 (legal and policy risk) are very poor. Fortunately, the two poor performances can be improved by some measures taken by the local government. To mitigate the insufficient MSW supply risk effectively, the local government should make in-depth and careful studies on the amount of MSW collected, the population of project service area, the level of economic development in the feasibility study period, so as to ensure the design capacity of MSW incineration project coincides with the actual situation. On the other hand, the local government should also guarantee supplying the waste required by the concessionaire in accordance with the concession agreement signed by both sides (Xu et al., 2015). For the legal and policy risk, the local government should perfect the relative legislations and policies to effectively ensure their implement. In addition, there are changes of legislations and policies resulted from the inconsistency between the central and local policies (Song et al., 2013). The local government should make a commitment that their legislations and policies will be fully consistent with the central ones. Only in this way can the local government ensure the smooth progress of the project and attract more potential investors, so as to promote local economic development.

6. Comparison analysis

In order to verify the correctness and demonstrate the advantages of the proposed method, a comparison analysis is conducted with an existing method, that is 2-dimension linguistic computational model based on a 2-dimension uncertain linguistic power generalized weighted aggregation (2DLPGWA) operator (Liu and Yu, 2014). Liu and Yu (2014) proposed a 2DLPGWA operator, and then a method based on this operator is employed to the MCDM problems in which the criteria values take the form of 2-dimension uncertain linguistic information. To make the results comparable, the 2-dimension uncertain linguistic variable \(\hat{S} = (s_a, s_b, |h_c|)\) is degraded to a 2-dimension linguistic variable \(\hat{S} = (s_a, h_c)\) in the case of \(a = b, c = d\). The comparison analysis is based on the illustrative example introduced in Sect. 5. A three-step procedure is conducted

Table 9
Clouds transformed by the 2-dimension linguistic information given by the expert \(E_1\).

| Criteria | \(A_1\) | \(A_2\) | \(A_3\) | \(A_4\) |
|----------|--------|--------|--------|--------|
| C11      | (30.9, 9.55, 2.43) | (100, 10.3, 2.62) | (30.9, 6.37, 1.62) | (69.1, 9.55, 2.43) |
| C12      | (30.9, 6.37, 1.62) | (0, 15.45, 3.93) | (50, 5.9, 1.5) | (30.9, 6.37, 1.62) |
| C13      | (69.1, 6.37, 1.62) | (100, 10.3, 2.62) | (69.1, 6.37, 1.62) | (0, 10.3, 2.62) |
| C14      | (50, 3.93, 1) | (30.9, 6.37, 1.62) | (30.9, 6.37, 1.62) | (69.1, 6.37, 1.62) |
| C15      | (100, 15.45, 3.93) | (30.9, 6.37, 1.62) | (69.1, 6.37, 1.62) | (69.1, 6.37, 1.62) |
| C16      | (69.1, 6.37, 1.62) | (100, 10.3, 2.62) | (69.1, 6.37, 1.62) | (50, 3.93, 1) |
| C21      | (69.1, 19.1, 4.85) | (100, 15.45, 3.93) | (100, 10.3, 2.62) | (69.1, 19.1, 4.85) |
| C22      | (100, 10.3, 2.62) | (69.1, 6.37, 1.62) | (30.9, 6.37, 1.62) | (100, 15.45, 3.93) |
| C31      | (30.9, 6.37, 1.62) | (0, 10.3, 2.62) | (69.1, 9.55, 2.43) | (69.1, 6.37, 1.62) |
| C32      | (30.9, 6.37, 1.62) | (69.1, 6.37, 1.62) | (50, 3.93, 1) | (69.1, 6.37, 1.62) |
| C41      | (50, 5.9, 1.5) | (69.1, 9.55, 2.43) | (69.1, 9.55, 2.43) | (69.1, 6.37, 1.62) |
| C42      | (69.1, 6.37, 1.62) | (69.1, 19.1, 4.85) | (0, 15.45, 3.93) | (30.9, 6.37, 1.62) |
| C43      | (30.9, 6.37, 1.62) | (100, 10.3, 2.62) | (30.9, 6.37, 1.62) | (69.1, 6.37, 1.62) |
| C44      | (100, 10.3, 2.62) | (69.1, 9.55, 2.43) | (100, 10.3, 2.62) | (50, 5.9, 1.5) |

## Page 13

Table 10
Clouds transformed by the 2-dimension linguistic information given by the expert \( E_2 \).

| Criteria | \( A_1 \) | \( A_2 \) | \( A_3 \) | \( A_4 \) |
|----------|-----------|-----------|-----------|-----------|
| C11      | (30.9, 6.37, 1.62) | (69.1, 9.55, 2.43) | (69.1, 6.37, 1.62) | (100, 10.3, 2.62) |
| C12      | (30.9, 6.37, 1.62) | (0, 15.45, 3.93) | (50, 5.9, 1.5) | (30.9, 6.37, 1.62) |
| C13      | (30.9, 6.37, 1.62) | (0, 10.3, 2.62) | (69.1, 9.55, 2.43) | (69.1, 6.37, 1.62) |
| C14      | (100, 10.3, 2.62) | (50, 3.93, 1) | (30.9, 9.55, 2.43) | (100, 10.3, 2.62) |
| C15      | (0, 10.3, 2.62) | (30.9, 6.37, 1.62) | (100, 10.3, 2.62) | (69.1, 9.55, 2.43) |
| C16      | (100, 10.3, 2.62) | (100, 10.3, 2.62) | (69.1, 6.37, 1.62) | (100, 15.45, 3.93) |
| C21      | (69.1, 6.37, 1.62) | (69.1, 6.37, 1.62) | (30.9, 9.55, 2.43) | (100, 15.45, 3.93) |
| C22      | (100, 10.3, 2.62) | (69.1, 6.37, 1.62) | (30.9, 6.37, 1.62) | (69.1, 6.37, 1.62) |
| C31      | (30.9, 6.37, 1.62) | (100, 10.3, 2.62) | (30.9, 9.55, 2.43) | (69.1, 6.37, 1.62) |
| C32      | (69.1, 6.37, 1.62) | (69.1, 19.1, 4.85) | (100, 10.3, 2.62) | (69.1, 6.37, 1.62) |
| C41      | (30.9, 6.37, 1.62) | (30.9, 9.55, 2.43) | (30.9, 6.37, 1.62) | (30.9, 6.37, 1.62) |
| C42      | (69.1, 6.37, 1.62) | (69.1, 19.1, 4.85) | (69.1, 19.1, 4.85) | (69.1, 9.55, 2.43) |
| C43      | (0, 30.91, 7.85) | (69.1, 9.55, 2.43) | (0, 10.3, 2.62) | (69.1, 6.37, 1.62) |
| C44      | (69.1, 6.37, 1.62) | (69.1, 6.37, 1.62) | (30.9, 6.37, 1.62) | (69.1, 6.37, 1.62) |

Table 11
Clouds transformed by the 2-dimension linguistic information given by the expert \( E_3 \).

| Criteria | \( A_1 \) | \( A_2 \) | \( A_3 \) | \( A_4 \) |
|----------|-----------|-----------|-----------|-----------|
| C11      | (100, 10.3, 2.62) | (69.1, 6.37, 1.62) | (0, 10.3, 2.62) | (69.1, 6.37, 1.62) |
| C12      | (69.1, 19.1, 4.85) | (69.1, 9.55, 2.43) | (50, 11.8, 3) | (69.1, 9.55, 2.43) |
| C13      | (69.1, 6.37, 1.62) | (30.9, 6.37, 1.62) | (30.9, 9.55, 2.43) | (100, 15.45, 3.93) |
| C14      | (100, 10.3, 2.62) | (50, 3.93, 1) | (30.9, 9.55, 2.43) | (69.1, 6.37, 1.62) |
| C15      | (100, 15.45, 3.93) | (30.9, 6.37, 1.62) | (69.1, 6.37, 1.62) | (69.1, 6.37, 1.62) |
| C16      | (100, 15.45, 3.93) | (69.1, 6.37, 1.62) | (30.9, 6.37, 1.62) | (100, 10.3, 2.62) |
| C21      | (100, 30.91, 7.85) | (100, 15.45, 3.93) | (30.9, 9.55, 2.43) | (69.1, 19.1, 4.85) |
| C22      | (0, 15.45, 3.93) | (100, 10.3, 2.62) | (50, 3.93, 1) | (100, 15.45, 3.93) |
| C31      | (69.1, 19.1, 4.85) | (0, 10.3, 2.62) | (69.1, 9.55, 2.43) | (69.1, 6.37, 1.62) |
| C32      | (69.1, 6.37, 1.62) | (30.9, 6.37, 1.62) | (0, 15.45, 3.93) | (69.1, 6.37, 1.62) |
| C41      | (69.1, 6.37, 1.62) | (69.1, 9.55, 2.43) | (50, 5.9, 1.5) | (69.1, 6.37, 1.62) |
| C42      | (69.1, 6.37, 1.62) | (0, 30.91, 7.85) | (0, 15.45, 3.93) | (69.1, 6.37, 1.62) |
| C43      | (30.9, 19.1, 4.85) | (30.9, 6.37, 1.62) | (30.9, 19.1, 4.85) | (100, 15.45, 3.93) |
| C44      | (0, 15.45, 3.93) | (30.9, 6.37, 1.62) | (100, 10.3, 2.62) | (69.1, 6.37, 1.62) |

Table 12
Expert group aggregation.

| Criteria | \( A_1 \) | \( A_2 \) | \( A_3 \) | \( A_4 \) |
|----------|-----------|-----------|-----------|-----------|
| C11      | (68.46, 7.97, 2.29) | (79.92, 8.87, 2.

## Page 14

Table 13Weights of the criteria.  

<table>C1 (0.2447)C2 (0.2167)C3 (0.2593)C4 (0.2793)C11(0.1737)C21(0.4855)C31(0.4937)C41(0.2682)C12(0.1499)C21(0.5145)C32(0.5063)C42(0.2183)C13(0.2026)C43(0.2299)C14(0.1416)C44(0.2836)C15(0.1843)C16(0.1479)</table>  

Table 14The relevant parameters of the four projects.   

<table>Parameter<td colspan="4">ProjectA1A2A3A4Ex57.1257.0249.5667.19En50.5158.8643.9137.14He12.7314.9911.199.38s11.373610.634710.620015.5907R*0.3130.2020.2000.945</table>  

image[[73, 650, 480, 860]]
<center>Fig. 7. Final clouds of the four projects. </center>  

(i) It depicts the randomness of qualitative information. The I-dimensional linguistic information is integrated into the entropy and hyper entropy of clouds. In this way, the proposed method can depict the randomness of qualitative information perfectly, which greatly improves the decision quality. However, the Liu and Yu's method (2014) ignores the randomness of qualitative information.  

(ii) It reasonably measures the correlations among the decision criteria. The CCI operator, which combines the cloud model and Choquet integral with respect 2-order additive fuzzy measure, is utilized to handle the correlations among the decision criteria perfectly. It not only considers the object information of criteria, but also takes into account the inherent relationship between criteria in practical situations, which fails to be considered by Liu and Yu's method (2014) instead.  

## 7. Conclusions, contributions, limitations and outlooks  

### 7.1. Conclusions  

This paper builds a risk assessment framework of PPP waste-to-energy incineration projects under 2-dimension linguistic environment. Firstly, an evaluation index system of the China's MSW incineration projects risk assessment is established based on literature review, case study analysis and questionnaire survey. A total of 37 risk factors influencing the PPP WTE incineration projects in China through literature review and case study are identified, and 14 critical factors are selected and classified into 4 groups based on the results of the performed questionnaire survey. The results show that the "public opposition", "insufficient MSW supply" and "improper operation" are the top three risk factors regarding their impact index. Secondly, a conversion model between the 2-dimension linguistic variables and clouds is proposed by converting the I-dimensional linguistic information into the entropy and hyper entropy of clouds. Compared with existing models, it has several advantages: 1) it accords with the human cognitive habits, and at the same time considers the reliability of the given evaluation result; 2) it is able to fully describe the uncertainty of information through considering both randomness and fuzziness. It's remarkable that the linguistic variable transformed by the classical model is proved to be the special cases of the 2-dimension linguistic variable transformed by the proposed model. Thirdly, considering that there are surely correlations among the decision criteria involved in PPP MSW incineration projects risk assessment, the CCI operator is utilized to aggregate the decision information. Fourthly, a risk assessment framework integrating ideas of management for PPP MSW incineration projects is constructed based on  

Table 15Overall values of the four projects with respect to each criterion.   

<table>CriteriaA1A2A3A4C11(50.76, h-1)(51.35, h0)(5-0.76, h1)(51.3, h0)C12(5-0.3, h-1)(5-0.95, h0)(5-0.1, h-1)(5-0.31, h0)C13(50.42, h1)(5-0.3, h1)(5-0.29, h0)(5-0.33, h0)C14(51.32, h1)(5-0.34, h1)(5-1, h0)(51.3, h1)C15(50.84, h0)(5-1, h1)(5-1.3, h1)(51, h0)C16(51.64, h0)(51.66, h1)(5-0.32, h1)(51.29, h0)C21(51.35, h-1)(51.7, h0)(5-0.02, h0)(51.3, h-1)C22(50.64, h0)(51.34, h1)(5-0.66, h1)(52, h0)C31(5-0.3, h-1)(5-0.88, h1)(5-0.41, h0)(51, h1)C32(50.32, h1)(5-0.29, h-1)(5-0.13, h0)(5-0.01, h1)C41(50.05, h0)(50.4, h0)(5-0.95, h0)(50.41, h1)C42(51, h1)(5-0.1, h-1)(5-1.7, h0)(5-0.32, h1)C43(5-1.3, h-1)(5-0.29, h-1)(5-0.39, h-1)(51.35, h0)C44(50.3, h0)(5-0.31, h0)(5-0.88, h1)(50.65, h1)</table>

## Page 15

Table 16Comprehensive evaluation values of the four projects.  

<table>A1A2A3A4(50.682, h-1)(50.334, h-1)(50.012, h-1)(50.829, h-1)</table>  

above three points. Fifthly, a case study in China is carried out to illustrate the applicability of the proposed framework. The result shows the project A4 is the optimal one with minimum risk. Last but not least, a comparison analysis with an existing method is also conducted to prove the correctness and effectiveness of the proposed method.  

sub_title[[55, 261, 166, 274]]
### 7.2. Contributions  

The contributions of this study are multifaceted. Therefore, the target audiences of this study are extensive. Firstly, this study measures the impact of every risk factor quantitatively, and establishes an evaluation index system for PPP WTE incineration projects which decomposes the objective into several operable evaluation indexes. This contribution helps the risk managers better understand each risk factor, and to improve quality in practice. Secondly, this study proposes a conversion model between the 2- dimension linguistic variables and clouds that combines the advantages of both. This contribution will attract attention from researchers who study the 2- dimension linguistic variable or cloud model. Thirdly, the study specifies the tasks of decision makers, risk managers and various expert panels to reduce the duplication of effort and improve efficiency. This will help decision makers of investment firms with the improvement of management efficiency. Fourthly, the study provides not only the performance scores of projects under the over goal, but also that under the criteria. This merit can help the decision makers to analyze the merits and demerits of various projects clearly, so as to make more reasonable decisions. It also provides enough information for local government to raise awareness and prompt corresponding action to guard against the potential risks, and thus to attract investors.  

sub_title[[55, 606, 235, 619]]
### 7.3. Limitations and outlooks  

Despite some contributions have been made, there are still some limitations in this study. Firstly, the risk preferences of decision makers are not considered. Since decision makers' risk preferences have a great influence on the decision results, the accuracy of describing the risk preferences is a long- term goal to pursue. Secondly, it lacks the big data processing capability. With the increasing number of projects, the decision information to be processed will increases exponentially. Thus, enhancing the computing ability of the proposed model is admirable. In future research, we are going to introduce some psychological behavior theories, such as prospect theory, is going be introduced to take into account the risk preferences of decision makers. Moreover, intelligent algorithms such as artificial intelligence and deep learning will also be combined to assess risks of thousands of projects.  

The study has a wide range of applicability. It is not limited to the regions in China, but other areas worldwide are also applicable. Because the proposed risk assessment framework for PPP WTE incineration projects and the proposed transformation model is universally applicable. The potential inapplicability may lie in the selected critical risk factors since they are largely influenced by the national conditions and vary from country to country. Therefore, in the practical management problems, the managers should pay more attention to the suitability of the evaluation index system.  

Moreover, it is worth noting that this proposed method is applicable to many other MCDM problems, such as: construction project selection, material supplier selection and many other areas of management decision- making problems or strategy selection problems.  

## Acknowledgements  

Project supported by the Fundamental Research Funds for the Central Universities (NO. 2017XS099, NO. 2016MS70, NO. 2018ZD14), the 2017 Special Project of Cultivation and Development of Innovation Base (NO. Z171100002217024), the NCEPU "Double First- Class" Graduate Talent Cultivation Program and the Research Funds of Beijing Social Science (16GLC069).  

## References  

Akintoye, A., 2000. Analysis of factors influencing project cost estimating practice. Construct. Manag. Econ. 18, 77- 89. Al, S.A., Harik, G., Alameddine, I., Bruschi, D., Garcia, D.A., El- Fadel, M., 2017. Risk assessment of oil spills along the Mediterranean coast: a sensitivity analysis of the choice of hazard quantification. Sci. Total Environ. 574, 234- 245. Ameyaw, E.E., Chan, A.P., 2015. Evaluation and ranking of risk factors in public- private partnership water supply projects in developing countries using fuzzy synthetic evaluation approach. Expert Syst. Appl. 42, 5102- 5116. Arbulu, I., Lozano, J., Rey- Maquieira, J., 2017. The challenges of tourism to waste- to- energy public- private partnerships. Renew. Sustain. Energy Rev. 72, 916- 921. Ayodele, T.R., Ogunjuyigbe, A.S.O., Alao, M.A., 2017. Life cycle assessment of waste- to- energy (WTE) technologies for electricity generation using municipal solid waste in Nigeria. Appl. Energy 201, 200- 218. Chan, A.P., Lam, P.T., Wen, Y., Ameyaw, E.E., Wang, S., Ke, Y., 2014. Cross- sectional analysis of critical risk factors for PPP water projects in China. J. Infrastruct. Syst. 21, 1- 10. Chan, D.W., Kumaraswamy, M.M., 1996. An evaluation of construction time performance in the building industry. Build. Environ. 31, 569- 578. Chou, J.- S., Pramudawardhani, D., 2015. Cross- country comparisons of key drivers, critical success factors and risk allocation for public- private partnership projects. Int. J. Proj. Manag. 33, 1136- 1150. Cucchiella, F., D'Adamo, I., Gastaldi, M., 2017. Sustainable waste management: waste to energy plant as an alternative to landfill. Energy Convers. Manag. 131, 18- 31. Dong, J., Chi, Y., Zou, D., Fu, C., Huang, Q., Ni, M., 2014. Energy- environment- economy assessment of waste management systems from a life cycle perspective: model development and case study. Appl. Energy 114, 400- 408. Fernándezgonzález, J.M., Grindlay, A.L., Serranobernardo, F., Rodríguezrojas, M.I., Zamorano, M., 2017. Economic and environmental review of Waste- to- Energy systems for municipal solid waste management in medium and small municipalities. Waste Manag. 67, 360- 374. Garrido, L., Gomez, J., Baeza, M.D.L.A., Vassallo, J.M., 2017. Is EU financial support enhancing the economic performance of PPP projects? An empirical analysis on the case of Spanish road infrastructure. Transport Pol. 56, 19- 28. Gierczak, M., 2014. The quantitative risk assessment of MINI, MIDI and MAXI horizontal directional drilling projects applying fuzzy fault tree analysis. Tunn. Undergr. Space Technol. 43, 67- 77. Guo, Y., Meng, X., Wang, D., Meng, T., Liu, S., He, R., 2016. Comprehensive risk evaluation of long- distance oil and gas transportation pipelines using a fuzzy Petri net model. J. Nat. Gas Sci. Eng. 33, 18- 29. Hwang, B.- G., Zhao, X., Gay, M.J.S., 2013. Public private partnership projects in Singapore: factors, critical risks and preferred risk allocation from the perspective of contractors. Int. J. Proj. Manag. 31, 424- 433. Javed, A., Larijani, H., Ahmadinia, A., Emmanuel, R., Mannion, M., Gibson, D., 2017. Design and implementation of a cloud enabled random neural network- based decentralized smart controller with intelligent sensor nodes for HVAC. IEEE Internet of Things Journal 4, 393- 403. Jiang, Y., Nan, Z., Yang, S., 2013. Risk assessment of water quality using Monte Carlo simulation and artificial neural network method. J. Environ. Manag. 122, 130- 136. Jin, X.H., Doloi, H., 2008. Interpreting risk allocation mechanism in public- private partnership projects: an empirical study in a transaction cost economics perspective. Construct. Manag. Econ. 26, 707- 721. Ke, Y., Wang, S., Chan, A.P., Lam, P.T., 2010. Preferred risk allocation in China's public- private partnership (PPP) projects. Int. J. Proj. Manag. 28, 482- 492. Khakzad, N., Khan, F., Amyotte, P., 2011. Safety analysis in process facilities: comparison of fault tree and Bayesian network approaches. Reliab. Eng. Syst. Saf. 96, 925- 932. Khan, M.D., Khan, N., Sultana, S., Joshi, R., Ahmed, S., Yu, E., Scott, K., Ahmad, A., Khan, M.Z., 2017. Bioelectrochemical

## Page 16

2-2.  
Li, D., Haijun, M., Xuemei, S., 1995. Membership cloud and membership cloud generators. J. Comput. Res. Dev. 32, 15–20.  
Li, D., Liu, C., Gan, W., 2009. A new cognitive model: cloud model. Int. J. Intell. Syst. 24, 357–375.  
Liu, J., Martínez, L., Wang, H., Rodríguez, R.M., Novozhilov, V., 2010. Computing with words in risk assessment. Int. J. Comput. Intell. Syst. 3, 396–419.  
Liu, P., 2012. An approach to group decision making based on 2-dimension uncertain linguistic information. Technol. Econ. Dev. Econ. 18, 424–437.  
Liu, P., He, L., Yu, X., 2016. Generalized hybrid aggregation operators based on the 2-dimension uncertain linguistic information for multiple attribute group decision making. Group Decis. Negot. 25, 103–126.  
Liu, P., Liu, X., 2016. Multi-attribute group decision-making method based on cloud distance operators with linguistic information. Int. J. Fuzzy Syst. 19, 1–14.  
Liu, P., Yu, X., 2014. 2-Dimension uncertain linguistic power generalized weighted aggregation operator and its application in multiple attribute group decision making. Knowl. Base Syst. 57, 69–80.  
Maslyukivska, O., 2007. European infrastructure procurement through PPP. Management Procurement & Law 160, 159–167.  
Medda, F., 2007. A game theory approach for the allocation of risks in transport public private partnerships. Int. J. Proj. Manag. 25, 213–218.  
Nie, Y., 2008. Development and prospects of municipal solid waste (MSW) incineration in China. Front. Environ. Sci. Eng. China 2, 1–7.  
Okoro, U., Kolios, A., Lin, C., 2017. Multi-criteria risk assessment approach for components risk ranking – the case study of an offshore Wave Energy Converter. International Journal of Marine Energy 17, 21–39.  
Papapostolou, A., Karakosta, C., Nikas, A., Psarras, J., 2017. Exploring opportunities and risks for RES-E deployment under Cooperation Mechanisms between EU and Western Balkans: a multi-criteria assessment. Renew. Sustain. Energy Rev. 80, 519–530.  
Peng, H.G., Wang, J.Q., 2017. Cloud decision model for selecting sustainable energy crop based on linguistic intuitionistic information. Int. J. Syst. Sci. 48, 1–18.  
Sastoque, L.M., Arboleda, C.A., Ponz, J.L., 2016. A proposal for risk allocation in social infrastructure projects applying PPP in Colombia. Procedia Engineering 145, 1354–1361.  
Song, J., Song, D., Zhang, X., Sun, Y., 2013. Risk identification for PPP waste-to-energy incineration projects in China. Energy Pol. 61, 953–962.  
Song, J., Sun, Y., Jin, L., 2017. PESTEL analysis of the development of the waste-to-energy incineration industry in China. Renew. Sustain. Energy Rev. 80, 276–289.  
Wan, Z., Chen, J., Craig, B., 2015. Lessons learned from Huizhou, China's unsuccessful waste-to-energy incinerator project: assessment and policy recommendations. Util. Pol. 33, 63–68.  
Wang, H.L., Feng, Y.Q., 2005. On multiple attribute group decision making with linguistic assessment information based on cloud model. Control Decis. 20, 679–681 + 685.  
Wang, J.-q., Peng, L., Zhang, H.-y., Chen, X.-h., 2014a. Method of multi-criteria group decision-making based on cloud aggregation operators with linguistic information. Inf. Sci. 274, 177–191.  
Wang, J.Q., Peng, J.J., Zhang, H.Y., Liu, T., Chen, X.H., 2015. An uncertain linguistic multi-criteria group decision-making method based on a cloud model. Group Decis. Negot. 24, 171–192.  
Wang, J.Q., Peng, L., Zhang, H.Y., Chen, X.H., 2014b. Method of multi-criteria group decision-making based on cloud aggregation operators with linguistic information. Inf. Sci. 274, 177–191.  
Wu, L., Zuo, C., Zhang, H., 2015. A cloud model based fruit fly optimization algorithm. Knowl. Base Syst. 89, 603–617.  
Wu, Y., Chen, K., Zeng, B., Yang, M., Geng, S., 2016a. Cloud-based decision framework for waste-to-energy plant site selection–A case study from China. Waste Manag. 48, 593–603.  
Wu, Y., Li, L., Xu, R., Chen, K., Hu, Y., Lin, X., 2017a. Risk assessment in straw-based power generation public-private partnership projects in China: a Fuzzy Synthetic Evaluation analysis. J. Clean. Prod. 161, 977–990.  
Wu, Y., Liu, L., Gao, J., Chu, H., Xu, C., 2017b. An extended VIKOR-based approach for pumped hydro energy storage plant site selection with heterogeneous information. Information 8, 106.  
Wu, Y., Yang, M., Zhang, H., Chen, K., Wang, Y., 2016b. Optimal site selection of electric vehicle charging stations based on a cloud model and the PROMETHEE. Method. Energies 9, 157.  
Xu, Q., Ge, J., 2011. Reduction of CO2 emission using bioreactor technology for waste management in China. Energy Procedia 5, 1026–1031.  
Xu, Y., Chan, A.P., Xia, B., Qian, Q.K., Liu, Y., Peng, Y., 2015. Critical risk factors affecting the implementation of PPP waste-to-energy projects in China. Appl. Energy 158, 403–411.  
Xu, Y., Yeung, J.F., Chan, A.P., Chan, D.W., Wang, S.Q., Ke, Y., 2010. Developing a risk assessment model for PPP projects in China—a fuzzy synthetic evaluation approach. Autom. ConStruct. 19, 929–943.  
Yan, H., Wu, D., Huang, Y., Wang, G., Shang, M., Xu, J., Shi, X., Shan, K., Zhou, B., Zhao, Y., 2017. Water eutrophication assessment based on rough set and multidimensional cloud model. Chemometr. Intell. Lab. Syst. 164, 103–112.  
Zadeh, L.A., 1975. The concept of a linguistic variable and its application to approximate reasoning. Inf. Sci. 8, 199–249.  
Zhang, D.Q., Tan, S.K., Gersberg, R.M., 2010. Municipal solid waste management in China: status, problems and challenges. J. Environ. Manag. 91, 1623–1633.  
Zhao, L., Dong, X., Chen, W., Jiang, L., Dong, X., 2017. The combined cloud model for edge detection. Multimed. Tool. Appl. 76, 15007–15026.  
Zhao, X., Hwang, B.-G., Gao, Y., 2016. A fuzzy synthetic evaluation approach for risk assessment: a case of Singapore's green projects. J. Clean. Prod. 115, 203–213.  
Zhu, W.D., Zhou, G.Z., Yang, S.L., 2009. An approach to group decision making based on 2-dimension linguistic assessment information. Syst. Eng. 27, 113–118.

