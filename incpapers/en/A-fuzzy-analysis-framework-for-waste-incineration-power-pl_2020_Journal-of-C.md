## Page 1

A fuzzy analysis framework for waste incineration power plant comprehensive benefit evaluation from refuse classification perspective

Yunna Wu a, b, Yao Tao a, b, *, Zhongqing Deng a, b, Jianli Zhou a, b, Chuanbo Xu a, b, Buyuan Zhang a, b

a School of Economics and Management, North China Electric Power University, Beijing, China
b Beijing Key Laboratory of New Energy and Low-Carbon Development (North China Electric Power University), Changping, Beijing, 102206, China

ABSTRACT

The waste-to-energy project has been concerned a lot due to its environmental friendliness. With the implementation of refuse classification, the utilization rate of resources has been improved and the comprehensive benefit of incineration power plant has been impacted as well. Thus, to assess the incineration power plant performance from refuse classification perspective, the article constructs a complete decision framework. Firstly, 13 sub-criteria are identified into 3 categories and the hesitant fuzzy linguistic term sets (HFLTS) is employed to ensure the completeness of evaluation information. Secondly, the analytic hierarchy process (AHP) method and entropy method are combined to obtain the indexes weights, avoiding the subjectivity in weight judgment. Thirdly, based on principle of fuzzy relation synthesis, fuzzy synthetic evaluation (FSE) method is used to calculate the final result. A case study is carried out to validate the applicability of the proposed framework. In addition, the article puts forward suggestions in economics, environment and society to improve the overall benefit of incineration power plant. From a new perspective, this paper provides a theoretical reference for the future development of incineration power plants and expands literature in benefit evaluation.

Keywords:
Refuse classification
Incineration power plant
Comprehensive benefit evaluation
HFLTS
Combined weight
FSE method

© 2020 Elsevier Ltd. All rights reserved.

1. Introduction

With the rapid development of population, urbanization and consumption, the increasing quantity of municipal solid waste (MSW) is deemed as an important issue that had a large negative impact on life quality. Generally speaking, the treatments to waste mainly include landfill, compost and incineration. Requiring resource-saving and environment-friendly, the incineration performs best compared with other treatments (Dong et al., 2014). At the same time, in view of the shortage of energy sources, waste to energy provides an approach to address the energy demand and obtains a great attention for its higher energy recovery rate and less land occupation (He and Lin, 2019) (Assamoi and Lawryshyn, 2012). Incineration power plant which uses incineration to convert MSW to electricity, meeting the requirement of waste reduction, recycling and harmlessness, has a great potential. It can be seen that the incineration power plant not only plays a role in solving the problem of MSW disposal but also generates energy from waste material (Cheng and Hu, 2010).

The initial MSW management was born after the industrial revolution (Perry, 1992). During the last quarter of the 19th century, human found that incinerating and recovering can handle the increasing waste volumes, then the first batch of incineration plants appeared in US and Europe (Makarichi, 2018). After decades of advancement, the technologies of incineration have developed from simple open pit burning to highly efficient incineration power plant (Wang, et al., 2016a). In China, the incineration technology was first introduced at end of 1980s and the first modernized incineration plant was built in Guangdong province in 1988 (Liu et al., 2006). In order to utilize the resource in waste fully, Chinese government promotes construction of waste classification system. Generally, the garbage can be divided into four categories, recyclables, kitchen waste, harmful waste and other wastes. The recyclables mainly include waste paper, plastic, glass, metal and

## Page 2

cloth, which can be reused after recycling and processing. For the kitchen waste, it also named wet waste due to the high moisture content, has a negative impact on calorific value of fuel. Harmful waste contains heavy metals, toxic substances and waste do harm to human health or the environment. Except these three categories, the other wastes mainly refer to bricks, ceramics, paper towels and others that hard to recycle. Unclassified waste holds inhomogeneous mixtures and would produce large amount of aromatic hydrocarbons after combustion, however, the classification could make waste more homogeneous and stable which improves the calorific value of material and reduces the emission of pollutants (Li et al., 2019).

Totally, the main goal of waste classification is to classify the waste as available resource, and the more detailed classification of waste is beneficial to the utilization of back-end resources (Nie et al., 2018). Under the classification of waste management, the waste incineration industry gains huge business opportunities but also faces several challenges. For example, waste classification brings a high calories value but fewer number of combustion materials, so that whether the calorific value hedging would reduce the generation benefits or not. Besides, the problems such as how to balance the relationship among the business related to the incineration industry, how to guide the residents participate in waste classification automatically (Meng et al., 2018) and how to determine the contribution of incineration power plant after waste classification are also noteworthy. However, the former researches on incineration power plant focused on technologies a lot but the overall benefit of power plant a few (Hui et al., 2012) (Feng et al., 2018) (Khalil et al., 2019) (Caneghem et al., 2012). Distinguish from the single evaluation on ecology or biology, the comprehensive benefit evaluation is more macroscopic and defined as the sum of identifiable and quantifiable total benefits. That is to say, the comprehensive benefits indicate the integrated representation of performance in all aspects. Thus, doing a comprehensive benefit evaluation of incineration power plant is conductive to realize the status of plant and meaningful to the further development.

Comprehensive benefit evaluation is a multi-criteria decision making (MCDM) problem. Suffering from the complex evaluation factors, especially under the refuse classification, the assessment of incineration power plant comprehensive benefit has much to optimize. Several shortcomings and inadequacies still exist in performance decision process. On the one hand, comprehensive benefit includes many factors such as market benefit, safety benefit or economic benefit, the traditional evaluation index system is no longer adapted to current standard in sustainable development. Meanwhile, considering the garbage classification, some fresh criteria need to be added in the evaluation system. On the other hand, uncertainty and fuzziness are inevitable problems in decision making. Description of decision information is often incomplete and the experts' views could not have a good expression. Furthermore, the calculation methods to criteria weights and alternative ratings are so various that the employee of decision methods depends on the specific circumstances.

Up to now, there are so many researches about MCDM. In the aspect of information description, fuzzy set theory is studied by scholars. Proposed by Zadeh (1965), the fuzzy set has an advantage in disposing of uncertain, incomplete and ambiguous information than traditional crisp number Wu et al. (2018a). It improved the information adequacy and rich the expression. Nevertheless, when there are several sources of vagueness appeared simultaneously, original fuzzy set could not handle these information well (Wu et al., 2019b). For this reason, the fuzzy sets are expanded into type-2 fuzzy set (Zadeh, 1974) (Wu et al., 2019d) and interval fuzzy set (Zeng and Zhao, 2006), which could process high-order uncertainty but difficult to calculate. Moreover, facing the situation that the experts are restricted in knowledge area or thinking model, it is difficult to use only one linguistic set to express their information clearly. Thus, to manage the situation that expert hovers between the several values to assess an attribute, hesitant fuzzy sets was put forward (Torra, 2010). And considering the completeness that expression with several values is richer than a single term, hesitant fuzzy linguistic term sets (HFLTS) is proposed by Rodríguez et al. (2012). For the purpose of calculating easily, quantify the linguistic language is a necessary step. Fuzzy number, transforming the language into a connected set of possible values with a weight between 0 and 1, was developed by scholars (Dubois and Prade, 1978). Based on this, Zadeh et al. (1996) promoted it to triangular fuzzy number (TFN) which including lower bound, upper bound and most possible value. Because of the good ability to ensure integrality of decision information and availability of data, TFN is applied to modeling fuzzy data widely (Wu et al., 2018c). Sánchez-Lozano et al. (2016) transformed criteria into a fuzzy decision matrix through triangular fuzzy number in a site selection of wind farm and pointed out that the criteria in decision-making not only include the crisp numbers but also the qualitative values which could be showed by fuzzy membership. Sheen (2005) emphasized that the TFN represented a rational basis to quantify the vagueness in decision-making problems and did a financial evaluation with a fuzzy profitability model. Gan et al. (2017) proposed a model with TFN to study the economic feasibility analysis of renewable energy projects in the whole life. Zhao et al. (2014) deepened the application of TFN into hesitant triangular fuzzy information aggregation in MCDM problems. Wu et al. (2019b) introduced TFN to risk assessment on offshore PV power generation projects, the result showed that TFN could handle vague information well in MCDM problems. It can be seen that TFN could protect the integrity of information, therefore, utilizing the TFN in the comprehensive benefit evaluation of incineration power plant has theoretical reliability and practical significance.

At the same time, the ranking method is also a very significant step in MCDM. In view of the difference between alternatives, the ranking method is mainly used to quantify this distance and compare their size. Some methods like Technique for Order Preference by Similarity to Ideal Solution (TOPSIS), Analytic Hierarchy Process (AHP), Visekriterijumska Optimizacija Ikompromisno Resenje (VIKOR) are commonly used in alternative ranking (Kumar et al., 2017). Vavrek and Chovancová (2019) proposed the CV-TOPSIS technique to assess the energy sustainability development in EU and quantified the performance of economy and environment. Long and Geng (2015) utilized the Entropy method to ensure the objectivity of criteria weight and proposed a decision framework with TOPSIS of photovoltaic module selection under fuzzy environment. Nixon et al. (2013) expanded the application of AHP and provided a framework for selection of waste management in India. Khoshand et al. (2018) built a model with AHP to assess comprehensive benefits of different cases for energy recovery from waste according to the criteria including technical feasibility, economic issues and so on. Liu et al. (2014) put forward a framework with interval 2-tuple linguistic VIKOR to select the disposal site for MSW. Büyüközkan and Karabulut (2017) constructed a model with AHP and VIKOR methods to evaluate the property of renewable energy projects, and pointed out that the evaluation was deemed as not only an economic problem but also an environment and social one.

However, the above methods largely focus on difference between reality and optimum but not assesses the performance degree well. Only the membership of each degree can be determined, the decision-makers (DMs) can understand the project situation more intuitively. Thus, considering the process of decision making always exists an interaction among indexes and the complexity of

## Page 3

decision system, employing fuzzy synthetic evaluation (FSE) based on the fuzzy relation principle could handle these problems well (Shidpour et al., 2016). Evaluating membership grade of a project from multiple attributes through the principle of fuzzy relation synthesis, FSE method gains a wide concentration on MCDM field (Mu et al., 2014). Wang et al. (2018) transformed a multidimensional index system into one-dimensional and assessed the energy-saving technologies with AHP-FSE method, the result shows more credible after qualitative analysis and quantitative calculation. Li et al. (2018) introduced Entropy method into FSE, improving the utilization of objective data during the decision making. Li and Yu (2017) combined Entropy and FSE to evaluate the air pollution, the result shows that Entropy method leads a more objective consequence. Wu et al. (2017a) utilized a multi-criteria fuzzy comprehensive evaluation framework to assess the risk of straw power generation project under PPP mode and identify the key risk factors. Wu and Zhou (2019) applied FSE to do a risk assessment of rooftop distributed PV under EPC mode. Wang, et al. (2016b) utilized triangular fuzzy number to represent decision information and FSE to determine the knowledge management performance, and the group support system was introduced to improve the efficiency of evaluation. Tseng et al. (2019) employed FSE to do a benefit evaluation of industry from economic, environmental aspects. Obviously, FSE has strong practicability and operability in the problems of multi-criteria and multi-objective. Considering that the comprehensive benefit evaluation of incineration power plant related with uncertain and fuzzy factors from many aspects, thus, employ a model with FSE to do a comprehensive benefit evaluation is feasible.

Based on the description above, the current paper aims to solve the following two problems. The first is determination of factors which has an influence on incineration power plant comprehensive benefit, and the second is establishment of decision model for incineration power plant performance evaluation. Taking a refuse classification perspective, the originality of paper includes the following aspects: Build a three-dimensional evaluation index system including economic benefit, environmental benefit and social benefit. Focus on the perspective of refuse classification, the criteria for incineration power plant performance evaluation become more special and pertinence; A performance evaluation model is established based on combined weight method and fuzzy comprehensive evaluation method. Meanwhile, with the help of HFLTS and TFN, the fuzziness of decision has been handled well and the reliability of decision information has been enhanced greatly. The combination model provides a framework for decision-making in waste-to-energy evaluation field where are not many in this research; For the purpose of improving the overall performance, the measurements to improve efficiency are put forward in economy, environment and society. The decision-framework in current article is built on the basis of theory in traditional MCDM field and waste-to-energy. After the research on incineration power plant performance, we expect that the contribution of current study might be listed as follows: This paper can contribute to the theory about waste-to-energy performance from a new visual angle and expand the knowledge of benefit management; An evaluation index system for incineration power plant comprehensive benefit can assist managers in realizing and analyzing performance factors better; With awareness of final comprehensive benefit, the project manager could do a better choice whether the operation of plant is shut off or maintained or improved; The suggestions to improve the benefit in economy, environment and society can provide a reference for project leaders and policy makers.

The rest of article is structured as follows. Section 2 builds a novel performance evaluation index system based on the existed study. Section 3 explains the principle of decision-making methods and presents a complete decision framework. Section 4 applies the model in a case study. Section 5 gives suggestions to optimize the comprehensive benefits of incineration power plant. Section 6 concludes this study and points out its limitations.

2. Index system for incineration power plant comprehensive benefit

Evaluation index system describes the project from several aspects, playing a significant role in decision making. For the renewable energy project performance evaluation, Zhang et al. (2019) constructed a criteria system included economic, environmental, social and technical for dimensions. It is note that the emission reduction, land requirement, investment cost and job creation were employed as sub-criteria in the index system. Nie et al. (2018) suggested the economic factor should be given priority in analysis of MSW problems, and the classification of MSW depended on classification and environmental consciousness of residents heavily. Meanwhile, some sub-criteria like operating cost, recycling profits, leachate, management system were mentioned in the text. Ezeah and Roberts (2012) considered population quality, education levels, living habits and other factors were essential in the classification of MSW. Labuschagne et al. (2005) entailed social equity, economic efficiency and environmental performance into the performance evaluation of business sustainability. Wu et al. (2018a) put forward an evaluation index system for waste-to-energy plant site including impacts on air, waste discharge, public acceptability, local economy development, improvement of living standards and so on. Wu et al. (2016) established a criteria system for a refuse power plant investment decision, depending on production, environment, land, policy and others. According to referring the relative literatures and realizing the influence of refuse classification, we establish an index system for comprehensive benefit evaluation of incineration power plant including economic factors, environmental factors and social factors. The details are shown as follows:

2.1. Economic benefit (C1)

- Waste disposal fees (C11) (Mak et al., 2019) (Chu et al., 2019): Waste disposal fees mainly refer to the fees that residents should pay for domestic waste disposal services. Because of the large amount of garbage, the difficulty of measurement and the high cost of collection, the current way of garbage disposal fees is mainly to levy garbage treatment fees on public utilities such as water and electricity, and to collect garbage fees directly through property agencies. With the development of refuse classification, establishing a proper waste treatment charging system can promote the construction of an incentive and restraint mechanism in waste reduction, resource-based and harmless treatment.
- Investment cost (C12) (Badgett et al., 2019): The investment of incineration power plant is generally high, mainly containing construction cost and operation cost. The former is closely related to incineration equipment and technology, with a cost of about 300–500 thousand yuan per ton. And the latter mainly includes maintenance, depreciation and management fees, nearly costs 80–100 yuan per ton.
- Profit (C13) (Eboh et al., 2019): The profits of garbage power plants mainly come from electricity sales, government subsidies, heating and slag sales. Generally speaking, electricity sales account for about 70% of revenue. Government subsidy is mainly to encourage and support the development of the industry. Heating and slag selling are to improve the comprehensive economic value of power plants. Furthermore, the high calories of waste through refuse classification could provide a

## Page 4

steady generation in incineration, which means the benefit in electricity sales could be improved.

- Power generation per ton garbage (C14) (Ibkünle et al., 2019): As an economic and technical index, it mainly refers to electricity generation of each ton of waste incineration. On the one hand, this criterion indicates the technological advance. On the other hand, with the refuse classification, the calories of waste is higher than before which could improve the power generation of per ton of garbage leading a better economic performance.

- Payback period (C15) Wu et al. (2019c): The time it takes for the total income of the project to reach the total investment of the project after putting into operation. Generally, the payback period of incineration power plants is 8–12 years.

2.2. Environmental benefit (C2)

- Leachate (C21) (Moody and Townsend, 2017): The component of the landfill leachate contains heavy metals and many dissolved organic matters. Be derived from refuse burning, the leachate has a harm to land and air without a proper dealing. A garbage classification is conducive to improve the dry wet separation and reduce the moisture of waste.

- Land savings (C22) (Cheng et al., 2007): Compared with composting and landfill plant, incineration power plant has less impact on land pollution. Therefore, due to the scarcity of land, introducing land savings in environmental benefit would conduce to indicate the protection and utilization of land.

- Air pollution (C23) (Tabata, 2013) (Lim et al., 2014): Dioxins, acid gases, heavy metals and other pollutants produced by incineration power plant have a negative impact on air quality. Classifying rubbish could remove the polluted substances and reduce the production of harmful gases.

- Waste recycle (C24) (Meng et al., 2019): Municipal garbage is a resource that in a mistaken time and mistaken place. Recycling the garbage not only avoids resource waste but also improves the utilization of materials. According to the refuse classification, the valuable is identified before incineration and the residue is processed to produce cement additives, brick or paving based materials in high quality. Thus, the index is significant to the macro environment benefit.

2.3. Social benefit (C3)

- Disposal quantity of waste (C31) (Nagpure, 2019): The increasing number of garbage causes the Garbage Siege phenomenon, which has a negative influence on human activities. Considering that the one of the key roles of incineration power plant is taking care of garbage, thus introducing this criterion could reflect the impact of incineration plant on society.

- Promotion of local development (C32) (Savva et al., 2013): The operation of incineration power plant would promote development of related industries which include plastic, kitchen and other industries. Meanwhile, the incineration power generation has less pollution and improves regional environmental quality greatly which could attract foreign investment and is conductive to other tertiary industries, so as to have a contribution to local development.

- Public acceptability (C33) (Liu et al., 2019): For a long time, NIMBY (not in my back yard) is a thorny problem in waste incineration industry, impeding its development. Negative public acceptability always brings a hinder at the beginning of the project, publicizing emission targets in time and accepting public supervision are important ways to solve this problem. Thus, building a harmonious factory-citizen relationship will provide tremendous impetus for the development and survival of power plants.

- Job creation (C34) (Lim et al., 2014): The incineration power generation project has a characteristic in long time and wide

## Page 5

range, referring project planning, mechanical equipment placement, equipment maintenance, and various fields in the operation process. These activities which all have a large demand of labors produce good social benefits in job creation.

From above, we can gain an index system which is classified into three categories and 13 sub-criteria, as shown in Fig. 1.

3. Materials and methods

3.1. Definitions and operations of hesitant fuzzy linguistic term sets (HFLTS)

The HFLTS is an extension based on the theory of hesitant fuzzy sets, has an advantage in description of information given by DMs. Different from the traditional single linguistic term, the one evaluation set in HFLTS might contain multiple linguistic terminology which describe the criteria more comprehensively, reduced the loss of information and became more applicable. Meanwhile, the number of linguistic term can indicate the confidence of experts, for example, if there are many linguistic terms used in one evaluation set, we could deem that the experts might not be very professional and the weight of them could be reduced appropriately in process of experts opinion aggregation. The basic definitions of HFLTS are shown as follows (Rodríguez et al., 2012).

Let \( S = \{s_0, s_1, s_2, \ldots, s_n\} \) be a set of linguistic terms. A HFLTS, \( H_S \) is a continuous linguistic term ordered in \( S \). Let \( G_{H_S} \) be a generation represented by HFLTS, the elements of \( G_{H_S} = (V_N, V_T, I, P) \) are defined as follows:

\[
(1) \quad V_N = \left\{ \begin{array}{ll} \text{(primary term),} & \text{(composite term),} \\ \text{(unary relation),} & \text{(binaryrelation),} \\ \text{(conjunction)} \end{array} \right\} \\
(2) \quad V_T = \left\{ \text{lower than, greater than, between, and, } s_0, \ldots, s_n \right\} \\
(3) \quad I \in V_N
\]

Next, transforming the expression \( \mathcal{C} \) produced by \( G_H \) into HFLTS through the function \( E_{G_H} \). The function \( E_{G_H} \) is defined as follows:

\[
E_{G_H} : \mathcal{C} \to H_S
\]

According to the DMs' knowledge and experience to the project, the linguistic expression about evaluation criteria would be given. Furthermore, transforming these initial language value into HFLTS form, the operation rules are defined as follows:

\[
\mu_{\bar{a}} = \left\{ \begin{array}{ll} \text{(primary term),} & \text{(composite term),} \\ \text{(unary relation),} & \text{(binaryrelation),} \\ \text{(conjunction)} \end{array} \right\} \\
(1) \quad E_{G_H}(s_i) = \{s_i / s_i \in S\} \\
(2) \quad E_{G_H}(\text{less than } s_i) = \{s_j / s_j \in S \text{ and } s_j \leq s_i\} \\
(3) \quad E_{G_H}(\text{greater than } s_i) = \{s_j / s_j \in S \text{ and } s_j \geq s_i\} \\
(4) \quad E_{G_H}(\text{between } s_i \text{ and } s_j) = \{s_k / s_k \in S \text{ and } s_i \leq s_k \leq s_j\}
\]

3.2. Definition and algorithm of triangular fuzzy number (TFN)

The fuzzy number is not a single value but a set of possible values, each possible value has its own membership between 0 and 1. Triangular fuzzy number, proposed by Zadeh in 1965, has an advantage in description of information for the reason that it consists of lower bound, upper bound and most possible value (Jie et al., 2017), shown in Fig. 2.

\[
\bar{a} = (a^L, a^M, a^U) \quad \text{represents a triangular fuzzy number, the membership degree is expressed as follows:}
\]

\[
\mu_{\bar{a}}(x) = \left\{ \begin{array}{ll} \left( \frac{x - a^L}{a^U - a^L} \right) / \left( \frac{a^M - a^L}{a^U - a^M} \right) & a^L \leq x \leq a^M \\ \left( \frac{a^U - x}{a^L - x} \right) / \left( \frac{a^M - a^L}{a^U - a^M} \right) & a^M \leq x \leq a^U \\ 0 & x > a^U \end{array} \right.
\]

Where \( a^L, a^M \) and \( a^M \) are the lower bound, upper bound and most possible value.

If there are \( m \) triangular fuzzy numbers, the aggregated value can be gained through the follow formula:

\[
h = \left( \frac{1}{m} \sum \bar{a}_i \right) = \left( \frac{1}{m} \sum a_i^L, \frac{1}{m} \sum a_i^M, \frac{1}{m} \sum a_i^U \right)
\]

Fuzzy number describes evaluation information well in decision-making progress but the calculation methodology is difficult, thus de-fuzzing the fuzzy values into best non-fuzzy performance (BNP) can solve this problem. Generally speaking, the center of area (COA) method is simple and practical and do not need to consider DMs' preferences, the formula is defined as follows (Rostamzadeh et al., 2015):

\[
\text{BNP: } D_{\bar{a}} = a^L + \frac{(a^U - a^L) + (a^M - a^L)}{3}
\]

Moreover, determining the similarity degree between two TFNs is a meaningful step which could gain an intuitive and visual result. To sure the distance between TFNs, the formula can be defined as follows (Wu et al., 2017b):

\[
Sd(\alpha, \beta) = 1 - \frac{|a^L - \beta^L| + |\alpha^M - \beta^M| + |\alpha^U - \beta^U|}{3}
\]

Where \( \alpha = (a^L, \alpha^M, \alpha^U) \) and \( \beta = (\beta^L, \beta^M, \beta^U) \) are two triangular fuzzy numbers, \( Sd(\alpha, \beta) \) is a similarity degree between \( \alpha \) and \( \beta \). So, it can be seen that the value of similarity degree higher the two TFNs closer.

3.3. Entropy

Entropy method is an objective weighting method, which only depends on the data itself. Based on the entropy value of decision information, the subjectivity of expert weight method could be avoided effectively. The detail steps of calculation are defined as follows (Yuan et al., 2019):

## Page 6

Suppose a decision matrix \( D = \begin{bmatrix} x_{11} & x_{12} & \cdots & x_{1m} \\ x_{21} & x_{22} & \cdots & x_{2m} \\ \vdots & \vdots & \ddots & \vdots \\ x_{n1} & x_{n2} & \cdots & x_{nm} \end{bmatrix} \), where \( x_{ij} \) means the value of alternative \( i \) on criterion \( j \).

Step 1. Calculate the contribution degree \( p_{ij} \).

\[
p_{ij} = x_{ij} / \sum_{i=1}^{n} x_{ij} \tag{6}
\]

Where \( p_{ij} \) means the contribution degree of alternative \( i \) regarding the criterion \( j \).

Step 2. Calculate the entropy value \( e_j \) for the criterion \( j \).

\[
e_j = -k \sum_{i=1}^{n} p_{ij} \cdot \ln p_{ij} \tag{7}
\]

Where \( e_j \) means the contribution degree of all alternatives to criterion \( j \), and the constant \( k \) is generally taken \( 1 / \ln n \).

Step 3. Calculate the otherness coefficient \( g_j \) for the criterion \( j \).

\[
g_j = 1 - e_j \tag{8}
\]

Where \( g_j \) means the deviation degree of each alternative on criterion \( j \).

Step 4. Calculate the weight value of each criterion.

\[
w_j = g_j / \sum_{i=1}^{m} g_i \tag{9}
\]

3.4. Analytic hierarchy process (AHP) method

AHP is a subjective weighting method (Saaty, 1990). Depending on the relative importance among the indexes, it makes full use of experts' knowledge and experience and measures the importance of criteria effectively. The specific process are shown as follows (Wu et al., 2019a):

Step 1. Build a judgment matrix. The expert committee determines the relative importance among indexes with a help of 1–9 scale method. Then, a judgment matrix Acan be obtained.

\[
A = \begin{pmatrix} a_{11} & a_{12} & \cdots & a_{1n} \\ a_{21} & a_{22} & \cdots & a_{2n} \\ \cdots & \cdots & \cdots & \cdots \\ a_{n1} & a_{n2} & \cdots & a_{nn} \end{pmatrix}
\]

Where \( a_{ij} \) means the relative importance that criterion \( i \) to the criterion \( j \) and \( a_{ii} = 1 \).

Step 2. Normalize \( \bar{W} = [W_1, W_2, \cdots, W_n]^T \) and gain a weight vector through following formula:

\[
W_{si} = \frac{\left(\prod_{j=1}^{n} a_{ij}\right)^{1/n}}{\sum_{i=1}^{n} \left(\prod_{j=1}^{n} a_{ij}\right)^{1/n}} \tag{10}
\]

Step 3. Examine the consistency. In the AHP method, a random consistency ratio \( CR \) is usually used to check the matrix consistency to avoid the deviations. If the \( CR \) is lower than 0.1, then the judgment matrix \( A \) passes the consistency check.

\[
CR = \frac{\sum_{i=1}^{n} \frac{(AW_s)_i}{nW_s} - n}{n - 1} \tag{11}
\]

\[
CR = \frac{CR}{RI} \tag{12}
\]

Where \( (AW_s)_i \) means the element \( i \) in vector \( AW \), \( CI \) means consistency test index and \( RI \) means random consistency index.

3.5. Fuzzy synthetic evaluation (FSE) method

Based on the fuzzy mathematics, fuzzy synthetic evaluation is mainly applied to quantify factors with hazy situation or unclear boundaries. Transforming the qualitative evaluation into quantitative evaluation, the method has strong practicability and a great advantage to solve the problems which are difficult to quantify. The process of fuzzy synthetic evaluation is mainly divided into three steps (Wu et al., 2018b):

Step 1. Construct first-level evaluation vector \( B_{ci} \).

\[
B_{ci} = \begin{pmatrix} h_{ci1} \\ \vdots \\ h_{cij} \end{pmatrix} \tag{13}
\]

Step 2. Calculate the second-level evaluation vector \( B_c \).

\[
h_{ci} = W_{ci} \cdot B_{ci} = \begin{pmatrix} w_{ci1} & \cdots & w_{cij} \end{pmatrix} \cdot \begin{pmatrix} h_{ci1} \\ \vdots \\ h_{cij} \end{pmatrix} \tag{14}
\]

\[
B_c = \begin{pmatrix} h_{c1} \\ \vdots \\ h_{cj} \end{pmatrix} \tag{15}
\]

Where \( w_{cij} \) means the weight of each evaluation criterion within every group.

Step 3. Calculate the overall evaluation value.

\[
B = W_i \cdot B_c = \begin{pmatrix} w_{c1} & \cdots & w_{cj} \end{pmatrix} \cdot \begin{pmatrix} h_{c1} \\ \vdots \\ h_{cj} \end{pmatrix} \tag{16}
\]

Where \( w_{ci} \) means the weight of first-level criteria.

3.6. Framework

In order to visual the whole process of decision-making, this section summarizes the methodology introduced above and proposes a three-phase decision framework. Fig. 3 displays the brief method flow and overall research procedure of comprehensive benefits evaluation.

4. Case study

In this section, the decision framework proposed in current paper would be applied in a case study to testify its validation. Now, there are three incineration power plants A, B, C. Firstly, the plant A

## Page 7

Phase 1. Preliminaries

Evaluation index system

Economic benefit
- Waste disposal fees
- Investment cost
- Profit
- Power generation per ton garbage
- Payback period

Environmental benefit
- Leachate
- Saving of land
- Air pollution
- Waste recycle

Information collection
\[ E_{0a}(s) = \{s_1, s_2\} \]
\[ E_{0a}(less \ than \ s) = \{s_1, s_2\} \in S \text{ and } s_2 \leq s_1 \]
\[ E_{0a}(greater \ than \ s) = \{s_1, s_2\} \in S \text{ and } s_2 \geq s_1 \]
\[ E_{0a}(between \ s_1 \ and \ s_2) = \{s_1, s_2\} \in S \text{ and } s_1 \leq s_2 \leq s_1 \]

Practical data
- Expert consultation

Data processing
- Triangular fuzzy numbers (TFNs)
\[ h = (\frac{1}{n} \sum \bar{a}) = (\frac{1}{n} \sum a_1^d, \frac{1}{n} \sum a_2^d, \frac{1}{n} \sum a_3^d) \]
- BNP: \( D_2 = a^d + \frac{(a^d - a^1) + (a^d - a^2)}{3} \)

Society benefit
- Disposal quantify of waste
- Promotion of local development
- Public acceptability
- Job creation

Phase 2. Calculation of weight

Calculate contribution degree
Calculate entropy value and otherness coefficient
Normalize weights
Gain objective weights
Entropy
Combined weight
AHP
Build judgment matrix
Calculate weights
Satisfy consistency
Calculate contribution degree
Phase 3. Conduct comprehensive assessment and offer suggestions

Construction of evaluation vector
Overall evaluation value
Analysis and suggestions to improve performance
Construction of weighting sets

Fig. 3. A framework for incineration power plant comprehensive benefit evaluation.

## Page 8

Table 1 Relevant data of each evaluation index.

| Index | Unit | A | B | C | Qualitative/Quantitative |
|--------|------|----|----|----|-------------------------|
| C11    | Yuan/ton | 70 | 84 | 62 | Quantitative |
| C12    | Billion yuan | 9 | 12 | 7 | Quantitative |
| C13    | Billion yuan | 3.1 | 4 | 2.5 | Quantitative |
| C14    | kWh/ton | 390 | 470 | 350 | Quantitative |
| C15    | Year | 9 | 12 | 8 | Quantitative |
| C21    | /    | 64 | 45 | 75 | Qualitative |
| C22    | /    | 70 | 80 | 72 | Qualitative |
| C23    | /    | 45 | 53 | 65 | Qualitative |
| C24    | /    | 70 | 90 | 52 | Qualitative |
| C31    | Ton   | 1400 | 2000 | 1200 | Quantitative |
| C32    | /    | 62 | 75 | 60 | Qualitative |
| C33    | /    | 90 | 80 | 57 | Qualitative |
| C34    | /    | 80 | 73 | 62 | Qualitative |

Table 2 Objective weights of evaluation index.

| Index | \( e_i \) | \( g_i \) | \( w_i \) |
|--------|------------|------------|------------|
| C11    | 0.9928119  | 0.0071881  | 0.0431302  |
| C12    | 0.9780668  | 0.0219332  | 0.1316049  |
| C13    | 0.9832172  | 0.0167828  | 0.1007014  |
| C14    | 0.9931209  | 0.0068791  | 0.0412765  |
| C15    | 0.9862645  | 0.0137355  | 0.0824168  |
| C21    | 0.9808235  | 0.0191765  | 0.1150638  |
| C22    | 0.9984653  | 0.0015347  | 0.0092088  |
| C23    | 0.9896524  | 0.0103476  | 0.0620881  |
| C24    | 0.9778806  | 0.0221194  | 0.1327219  |
| C31    | 0.9782534  | 0.0217466  | 0.1304852  |
| C32    | 0.9954252  | 0.0045748  | 0.0274498  |
| C33    | 0.9842803  | 0.0157197  | 0.0943224  |
| C34    | 0.9950785  | 0.0049215  | 0.0295303  |

is far away from the city center. In order to response a require of green development, plant A carries out the implementation of classified garbage which can save resources and land, cut down cost and reduce environmental pollution. Plant B, near the crowded areas, has an advanced technology and a considerable generation benefit. Meanwhile, it is in high status of the implementation of waste classification so that the local development and the satisfaction of residents are increasing. As for plant C, it still operated in the traditional ways which made it a little backward. No implementation of waste classification, its emission is more polluted than A and B, and the relevant industries are lifeless. To judge whether the comprehensive benefit of incineration power plant is good or not, the detail evaluation processions with data are acted as follows.

4.1. Weight determination

4.1.1. Objective weight

Based on the principle of difference driving, the objective weight of criteria can be calculated by comparing the differences of objective data among indicators. Considering there are both quantitative and qualitative factors in evaluation system, we decide the following methods for information collection: for the quantitative indicators, we employ the practical value directly; for the qualitative indicators, the 0–100 score method is chosen to evaluate their performance, and the higher the score is the better the indicator performs. The details are as seen in Table 1.

With the help of Eq. (6) to Eq. (9), the results of entropy method are shown in Table 2.

Table 3 The judgment matrix of each criterion.

| C11 | C12 | C13 | C14 | C15 | C21 | C22 | C23 | C24 | C31 | C32 | C33 | C34 |
|------|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| C11  | 1   | 2   | 1/2 | 2   | 2   | 1   | 2   | 1   | 3   | 1/2 | 1   | 2   |
| C12  | 1/2 | 1   | 1/3 | 1   | 3   | 1   | 2   | 1/2 | 2   | 1   | 1/2 | 1   |
| C13  | 2   | 3   | 1   | 2   | 2   | 2   | 3   | 1   | 1   | 1/2 | 1   | 3   |
| C14  | 1/2 | 1   | 1/2 | 1   | 1/2 | 1/2 | 2   | 1/2 | 1/2 | 1/2 | 1/2 | 1/2 |
| C15  | 1/2 | 1/3 | 1/2 | 2   | 1   | 1/3 | 1/2 | 1/2 | 1   | 1/2 | 1/2 | 1   |
| C21  | 1   | 1   | 1/2 | 2   | 3   | 1   | 2   | 1   | 2   | 1   | 1/2 | 3   |
| C22  | 1   | 1/2 | 1/3 | 1/2 | 2   | 1/2 | 1   | 1/2 | 1/2 | 3   | 1/2 | 1   |
| C23  | 1/2 | 2   | 1   | 2   | 2   | 1/2 | 2   | 1   | 2   | 2   | 2   | 1/2 |
| C24  | 1   | 1/2 | 1   | 2   | 2   | 1   | 2   | 1   | 2   | 1/2 | 2   | 4   |
| C31  | 1/3 | 1   | 2   | 2   | 1   | 1/2 | 1/3 | 1/2 | 1/2 | 1   | 2   | 1/2 |
| C32  | 2   | 2   | 1   | 2   | 2   | 1   | 2   | 1/2 | 2   | 1/2 | 1   | 3   |
| C33  | 1   | 2   | 3   | 2   | 2   | 2   | 1/2 | 1/2 | 2   | 1   | 1   | 3   |
| C34  | 1/2 | 1   | 1/2 | 2   | 1   | 1/3 | 1   | 2   | 1/4 | 1   | 1/3 | 1/3 |

## Page 9

Table 4  
Subjective weights of evaluation index.  

| Index | w    |
|---|---|
| C11    | 0.0908 |
| C12    | 0.0665 |
| C13    | 0.0998 |
| C14    | 0.0436 |
| C15    | 0.0423 |
| C21    | 0.0917 |
| C22    | 0.0552 |
| C23    | 0.0929 |
| C24    | 0.095 |
| C31    | 0.0649 |
| C32    | 0.097 |
| C33    | 0.1076 |
| C34    | 0.0528 |
| CR = 0.0875 < 0.1 |    |

4.1.2. Subjective weight  
Inviting the experts to analyze the correlations among the indexes and using a brainstorm to do a pair-wise comparison. Then determining the pair-wise comparison judgment matrices by means of 1–9 scale method, the detail data are shown in Table 3.  

According to the principle of AHP mentioned in current paper, the weight of each criterion can be calculated through Eq. (10) to Eq. (12) and the final results are shown in Table 4.  

4.1.3. Combined weight  
For the purpose that the final weight can represent the information not only in subjectivity but also in objectivity, a combined criterion weight \( W^* \) can be decided through the following formula (Yuan et al., 2019):  

\[W^* = \lambda W_{\text{Entropy}} + (1 - \lambda)W_{\text{AHP}} \quad (17)\]  

Where \( \lambda \) is a preference coefficient. To ensure a generality, here the value of \( \lambda \) is determined as 0.5.  

With the help of Eq. (17), the final results are shown in Fig. 4.  

With the results of subjective weights, objective weights and combined weight, a comparative analysis of evaluation index importance is carried out in Fig. 5.  

The results show that a gap existed between the objective and subjective weight of criteria, which indicates the weights calculated by objective method are often deviate from DMs' psychological expectations, particularly in C12, C22 and C32. Nevertheless, the gap also reflects the necessity of using combined weight method, which avoids weight values being too objective or subjective. In addition, it can be found that economic benefit (C1) always has most weight in each method. Therefore, economic benefit is the key factor to determine the comprehensive benefit of incineration power plant. As a basis of all materials, its decline would affect the overall benefit directly. Meanwhile, the weights of environmental benefit (C2) and social benefit (C3) are similar, which indicates these two factors are both worthy of attention. For the sub-criteria, C24 has the highest weight value, which means that waste management gets a great attention in the comprehensive benefit evaluation from the refuse classification perspective. It impacted the mechanism of classification and recovery but also ensured the calorific value of raw materials and the quality of residues in the incineration. At the same time, the values of C12, C13, C21, C31 and C33 are in the range of 0.08–0.1 states that these indexes are also vital in evaluation, the several reasons could explain this situation. Firstly, investment and profit are concerns of any projects. Secondly, paying attention to the impact of leachate can represent the effect of waste classification policy in environment and the ecological efficiency. Thirdly, the initial use of incineration power plant is waste treatment, paying attention to capacity of disposal is helpful to settlement of "Junk-Besieged-City". At the same time, due to the garbage classification is a spring implementation that a part of residents do not adapt to the new reform, so the employing public acceptability is also significant. From the above analysis, the key factors in incineration power plant are examined, certainly, the others in evaluation index system are also important.  

4.2. Data transforming  

In this section, the three expert groups are invited to give their judgment about the performance level towards each criterion through linguistic expressions. Considering their differences in cognition and practical experience of incineration power plant, the weights of experts in groups A, B and C are 0.3, 0.4 and 0.3 respectively. At first, the linguistic term set is determined as {s0 = Very Bad (VB), s1 = Bad (B), s2 = Medium Bad (MB), s3 = Moderate (M), s4 = Medium Good (MG), s5 = Good (G), s6 = Very Good (VG)}. According to the meaning of HFLTS, the detail messages given by experts are expressed in Table 5.  

Owing to the limited space of paper, we only present the hesitant fuzzy linguistic terms about plant A and the rest data would be given in Appendix A. After a collection of evaluation information, we transform these linguistic terms into triangular fuzzy number. Fig. 6 shows the lower value, middle value and upper value of the seven terms where y-axis refers to the membership of number and the x-axis refers to the value of triangular fuzzy number.  

To gain the overall consequence, aggregation of expert opinion is a significant step. Through Eq. (3) introduced in section 3, the aggregated results of plan A can be gained, as shown in Table 6.  

4.3. Fuzzy synthetic operation of comprehensive benefit  

The final value of comprehensive benefit evaluation would be calculate based on the above data. According to Eq. (13) to Eq. (16), the overall comprehensive benefit evaluation results of each incineration power plant are shown as follows:  

\[B = W^* \circ B_k = (w_{11}, w_{12}, \dots w_{34}) \circ (B_a, B_b, B_c) = (B_A, B_B, B_C)\]  

Fig. 4. The combined weight of each evaluation index.

## Page 10

### Table 5
Linguistic expressions and HFLTS of each criterion in plant A.

| Group 1 | Group 2 | Group 3 |
|---------|---------|---------|
|         | Linguistic expression | HFLTS | Linguistic expression | HFLTS | Linguistic expression | HFLTS |
| C11     | between M and G | {3,3,4,5} | between M and VG | {3,3,4,5,6} | between MG and G | {4,4,5} |
| C12     | between M and MG | {3,3,4} | M | {3} | between MG and G | {4,4,5} |
| C13     | between M and MG | {3,3,4} | between MB and G | {2,2,3,4,5} | MG | {4} |
| C14     | G | {4} | between MB and G | {3,3,4,5} | between MG and G | {4,4,5} |
| C15     | between M and MG | {3,3,4} | between MG and G | {4,4,5} | MG | {4} |
| C21     | between MB and MG | {2,2,3,3,4} | M | {3} | between M and MG | {3,3,4} |
| C22     | M | {3} | between MB and M | {2,2,3} | between M and MG | {3,3,4} |
| C23     | between MG and G | {4,4,5} | greater than MG | {4,4,5,6} | VG | {6} |
| C24     | between M and MG | {3,3,4} | between MB and G | {2,2,3,4,5} | MG | {4} |
| C31     | M | {3} | between MB and M | {2,2,3} | between MG and G | {4,4,5} |
| C32     | between MB and M | {2,2,3} | MB | {2} | between B and MG | {1,2,2,3,3,4} |
| C33     | greater than VG | {5,5,6} | greater than VG | {5,5,6} | greater than MG | {4,4,5,5,6} |
| C34     | between MG and G | {4,4,5} | greater than MG | {4,4,5,6} | MG | {4} |

\[B = ((0.485, 0.65, 0.807), (0.548, 0.711, 0.858), (0.301, 0.462, 0.63))\]

Where \( B_a, B_b \) and \( B_c \) mean the initial aggregated results of plant A, plant B and plant C, respectively.

From the calculation results, the comprehensive evaluation value of each incineration power plant is obtained (see in Fig. 7).

In order to compare these data objectively, removing the fuzziness of value becomes a necessary process. Based on Eq. (4), the BNP of each plant is calculated as follows:

\[BNP_A = 0.485 + \frac{((0.807 - 0.485) + (0.65 - 0.485))}{3} = 0.648\]

### Table 6
Triangular fuzzy numbers of each criterion in plant A.

| Group 1 | Group 2 | Group 3 | Aggregated results |
|---------|---------|---------|---------------------|
| C11     | (0.5,0.67,0.83) | (0.58,0.75,0.88) | (0.59,0.75,0.92) | (0.559,0.726,0.877) |
| C12     | (0.42,0.58,0.75) | (0.33,0.5,0.67) | (0.59,0.5,0.92) | (0.435,0.599,0.769) |
| C13     | (0.42,0.58,0.75) | (0.42,0.58,0.75) | (0.5,0.67,0.83) | (0.444,0.607,0.774) |
| C14     | (0.5,0.67,0.83) | (0.5,0.67,0.83) | (0.59,0.75,0.92) | (0.527,0.694,0.857) |
| C15     | (0.42,0.58,0.75) | (0.59,0.75,0.92) | (0.5,0.67,0.83) | (0.512,0.675,0.842) |
| C21     | (0.33,0.5,0.67) | (0.33,0.5,0.67) | (0.42,0.58,0.75) | (0.357,0.524,0.694) |
| C22     | (0.33,0.5,0.67) | (0.25,0.42,0.59) | (0.42,0.58,0.75) | (0.325,0.492,0.662) |
| C23     | (0.59,0.75,0.92) | (0.67,0.83,1) | (0.83,1,1) | (0.694,0.857,0.976) |
| C24     | (0.42,0.58,0.75) | (0.42,0.58,0.75) | (0.5,0.67,0.83) | (0.444,0.607,0.774) |
| C31     | (0.33,0.5,0.67) | (0.42,0.58,0.75) | (0.59,0.75,0.92) | (0.444,0.607,0.777) |
| C32     | (0.25,0.42,0.59) | (0.17,0.33,0.5) | (0.25,0.42,0.58) | (0.218,0.384,0.551) |
| C33     | (0.75,0.92,1) | (0.75,0.92,1) | (0.67,0.83,1) | (0.726,0.893,1) |
| C34     | (0.59,0.75,0.92) | (0.67,0.83,1) | (0.5,0.67,0.83) | (0.595,0.758,0.925) |

## Page 11

the waste separation, the incineration power plant could not only act better in the treatment efficiency of incinerator, but also improve its environment ability. However, a single policy about waste classification does not have a decisive effect on power plant comprehensive benefit. Thus, the article takes the economic, environment and society aspects into consideration to analyze the comprehensive performance, combining the characteristic of incineration power plant, and obtains a result that the comprehensive benefit of power plant under garbage classification almost performed better than moderate. Meanwhile, for the purpose of further development of incineration power plant in the future, several measurements to raise the plant's performance are given in this section.

1) Economic aspect: Paying attention to monitoring and assessment of waste incineration power projects, planning guidance and the policy support in financial subsidies. In the meantime, inviting society capital to join in the plant construction and applying financing models like PPP or BOT into the lifecycle of plant also are pretty ways to improve economics benefit too. Furthermore, considering the requirement of refuse classification, strengthening the construction of municipal solid waste treatment facilities as well as public service capacity that improve the calorific value of garbage and reduce the cost of sorting are benefit to efficiency of power generation plant. Also, making full use of power generation, heat supply and slag sale would bring a good profit, but it is also necessary to note that balance the interests of parties in the waste power generation industry chain and build a circular economic chain. Moreover, clarifying the current demand in power market and economic circumstance, participating in power market reform, adding the auxiliary services as frequency modulation transactions, building an integrated energy service model are also the ways to enhance the efficiency in economy.

2) Environmental aspect: Implementing the national environmental protection standards strictly, even becoming superior to them. Employing mature incineration technology and advanced equipment to eliminate the negative impact of harmful gases like dioxin and minimize the pollution emissions so that achieving a harmless and resourced-based development. Improving the management of refuse classification and waste incineration through actions in source classification and multistage utilization. Besides, transforming the governance route of waste from single treatment to comprehensive treatment is an efficient method to speed up the settlement of waste steege. With the significant goal of resource conversion and environmental protection, we should establish thorough legislation and develop innovative technologies. Attaching importance to environmental protection can realize the friendly development among industry and environment, which is in line with the trend of green development and can lead incineration power plant achieving more environmental benefits.

3) Social aspect: the definition of various kinds of rubbish should be clarified and some leading policies for the social benefit in waste field ought to be developed by governors. To encourage the residents to take part in refuse classification, a mechanism with excitation and punishment could be proposed. Moreover, some mandatory measures could be taken when necessary, which can not only improve the utilization of resources, but also reduce the pressure of garbage disposal in the incineration power plant. Meanwhile, disclosing the emission information of incineration plant to the public in time and accepting the supervision of public are meaningful to public acceptability. The sponsors could organize masses to visit the plant on site, which would update their cognitions to the incineration power plant

Fig. 7. The final comprehensive benefit result of each plant.

\[
BNP_B = 0.548 + \frac{((0.858 - 0.548) + (0.711 - 0.548))}{3} = 0.706
\]

\[
BNP_C = 0.301 + \frac{((0.63 - 0.301) + (0.462 - 0.301))}{3} = 0.464
\]

At the same time, to determine the certain comprehensive benefit performance, the similarity degrees between the assessment result and linguistic terms could be measured through Eq. (5):

\[
Sd(B_A, s_3) = 1 - \frac{|B_A^l - s_3^l| + |B_A^M - s_3^M| + |B_A^U - s_3^U|}{3} = 0.852
\]

\[
Sd(B_A, s_4) = 1 - \frac{|B_A^l - s_4^l| + |B_A^M - s_4^M| + |B_A^U - s_4^U|}{3} = 0.981
\]

\[
Sd(B_B, s_4) = 1 - \frac{|B_B^l - s_4^l| + |B_B^M - s_4^M| + |B_B^U - s_4^U|}{3} = 0.882
\]

\[
Sd(B_B, s_5) = 1 - \frac{|B_B^l - s_5^l| + |B_B^M - s_5^M| + |B_B^U - s_5^U|}{3} = 0.873
\]

\[
Sd(B_C, s_2) = 1 - \frac{|B_C^l - s_2^l| + |B_C^M - s_2^M| + |B_C^U - s_2^U|}{3} = 0.869
\]

\[
Sd(B_C, s_3) = 1 - \frac{|B_C^l - s_3^l| + |B_C^M - s_3^M| + |B_C^U - s_3^U|}{3} = 0.964
\]

## Page 12

and releases the tension in NIMBY. Furthermore, building the waste incineration power plants into a green energy regeneration base, ecological protection and Science Education Park is a pretty idea, which can not only play a role of demonstration and radiation in local development, improve the quality of life of residents, but also demonstrate the concept of ecological civilization of sustainable development.

6. Conclusion

Based on the perspective of refuse classification, our research proposes a complete framework to evaluate the comprehensive benefit of incineration power plant. Existing researches centralized on benefit of the waste-to-energy are still hold several flaws. Firstly, the attention on benefit are often concentrating on economy during evaluation. Ignorance of environment and society, some incineration power plants are far from beautiful in the beginning and leading the loss of benefit is floating. Secondly, due to the considerable evaluation indexes existed in decision-making, the interaction and fuzziness among the criteria are difficult to determine with simple number. Moreover, the ranking techniques used in previous researches could not take the objectivity and subjectivity during the calculation into consideration. Lastly, after gaining the final consequence, most suggestions to improve the incineration power plant in the future operation have a great space to optimal.

Considering the shortcomings mentioned above, the current paper mainly works as follows: Firstly, a benefit evaluation index system of incineration power plant, from the refuse classification perspective, is built including 13 performance factors that divided into three categories, namely economic benefit, environmental benefit and social benefit. Secondly, the article employs HFLTs to solve the fuzziness from decision information and transforms them into TFNs that reduces the loss of message. Combining the Entropy method and AHP method, the weights of evaluation indexes are suitable to complex situation. Next, the paper applies fuzzy comprehensive evaluation method and principle of maximum similarity to calculate the overall benefit level, and the applicability of model is confirmed through a case study. Lastly, aiming at the economy, environment and society three aspects, several suggestions are put forward under the characteristic of refuse classification. For the further development of incineration power plant, our study can provide a decision support and theoretical reference.

However, due to the experience of writers, there are still some limitations in the paper. On the one hand, the evaluation index system might not be perfect. Facing the intricate impacts on incineration power plant comprehensive benefit, the index system should be adjusted properly based on the specific situation. On the other hand, some countermeasures to improve the incineration power plant comprehensive benefit are not permanent that should be updated slightly with the time going by or in the particular case. Thus, we would pay more attention to these parts in future research to gain more practical results.

Declaration of competing interest

We declare that we have no financial and personal relationships with other people or organizations that can inappropriately influence our work, there is no professional or other personal interest of any nature or kind in any product, service and/or company that could be construed as influencing the position presented in, or the review of the manuscript entitled, "A fuzzy analysis framework for waste incineration power plant comprehensive benefit evaluation from refuse classification perspective".

No conflict of interest exists in the submission of this manuscript, and manuscript is approved by all authors for publication. I would like to declare on behalf of my co-authors that the manuscript has not been published before nor submitted to another journal for the consideration of publication.

Credit Authorship contribution statement

Yunna Wu: Writing - original draft. Yao Tao: Writing - original draft. Zhongqing Deng: Writing - original draft. Jianli Zhou: Writing - original draft. Chuanbo Xu: Writing - original draft. Buyuan Zhang: Writing - original draft.

Acknowledgements

This research is supported by the National Social Science Fund of China (19AGL027), the Fundamental Research Funds for the Central Universities (NO. 2018ZD14), the 2017 Special Project of Cultivation and Development of Innovation Base (NO. Z171100002217024).

Appendix A

| Group 1 | Group 2 | Group 3 |
|--------|--------|--------|
| Linguistic expression | HFLTS | Linguistic expression | HFLTS | Linguistic expression | HFLTS |
| C11 G | {s5} | greater than VG | {s5,s6} | between MG and G | {s4,s5} |
| C12 less than M | {s0,s1,s2,s3} | between MB and M | {s3} | between B and M | {s1,s2,s3} |
| C13 between MG and G | {s4,s5} | between M and MG | {s2,s3,s4,s5} | greater than VG | {s5,s6} |
| C14 greater than MG | {s4,s5,s6} | G | {s3,s4,s5} | greater than VG | {s5,s6} |
| C15 between MB and G | {s2,s3,s4,s5} | between M and MG | {s4,s5} | between MB and M | {s2,s3} |
| C21 greater than VG | {s5,s6} | between M and G | {s3} | between MG and G | {s4,s5} |
| C22 between MG and G | {s4,s5} | between M and MG | {s2,s3} | MG | {s4} |
| C23 between M and G | {s3,s4,s5} | between M and MG | {s4,s5,s6} | between MB and G | {s2,s3,s4,s5} |
| C24 greater than VG | {s5,s6} | greater than MG | {s2,s3,s4,s5} | VG | {s6} |
| C31 greater than MG | {s4,s5,s6} | between MG and G | {s3,s4} | greater than VG | {s5,s6} |
| C32 between M and MG | {s3,s4} | MG | {s2} | between M and VG | {s3,s4,s5,s6} |
| C33 greater than MG | {s4,s5,s6} | between MG and MG | {s5,s6} | MG | {s4} |
| C34 between MG and G | {s4,s5} | between M and MG | {s4,s5,s6} | between M and VG | {s3,s4,s5,s6} |

## Page 13

Table A2
Linguistic expressions and HFLTS of each criterion in plant C.

| Group 1 | Linguistic expression | HFLTS | Group 2 | Linguistic expression | HFLTS | Group 3 | Linguistic expression | HFLTS |
|---------|----------------------|-------|---------|----------------------|-------|---------|----------------------|-------|
| C11     | between MB and MG     | {s2,s3,s4} | G       | {s5}                | {s5} | between MG and G | {s4,s5} |
| C12     | between MG and G     | {s4,s5} | MG      | {s4}                | {s4} | greater than MG | {s4,s5,s6} |
| C13     | less than M           | {s0,s1,s2,s3} | between MB and M | {s2,s3} | between B and MB | {s1,s2} |
| C14     | between MG and G     | {s4,s5} | between MB and G | {s2,s3,s4,s5} | between M and MG | {s3,s4} |
| C15     | greater than MG       | {s4,s5,s6} | between M and MG | {s3,s4} | between M and G | {s3,s4,s5} |
| C21     | between B and M       | {s1,s2,s3} | MB      | {s2}                | {s2} | less than M | {s0,s1,s2,s3} |
| C22     | between M and G       | {s3,s4,s5} | between M and MG | {s3,s4} | between M and G | {s4} |
| C23     | between MB and M       | {s2,s3} | between B and M | {s1,s2,s3} | between MB and MG | {s2,s3,s4} |
| C24     | between MB and MG     | {s2,s3,s4} | between B and M | {s1,s2,s3} | between MB and M | {s2,s3} |
| C31     | between MB and M       | {s2,s3} | M       | {s3}                | {s3} | between B and MG | {s1,s2,s3,s4} |
| C32     | between B and MB       | {s1,s2} | MB      | {s2}                | {s2} | between MB and M | {s2,s3} |
| C33     | less than MB           | {s0,s1,s2} | between B and MB | {s1,s2} | between B and MB | {s1,s2} |
| C34     | between MB and MG     | {s2,s3,s4} | between M and MG | {s3,s4} | between MB and MG | {s2,s3,s4} |

Table A3
Triangular fuzzy numbers of each criterion in plant B.

| Group 1 | Group 2 | Group 3 | Aggregated results |
|---------|---------|---------|----------------------|
| C11     | (0.67,0.83,1) | (0.75,0.92,1) | (0.59,0.75,0.92) | (0.678,0.842,0.976) |
| C12     | (0.12,0.25,0.42) | (0.25,0.42,0.59) | (0.17,0.33,0.5) | (0.187,0.342,0.512) |
| C13     | (0.59,0.75,0.92) | (0.42,0.58,0.75) | (0.75,0.92,1) | (0.57,0.733,0.876) |
| C14     | (0.67,0.83,1) | (0.67,0.83,1) | (0.75,0.92,1) | (0.694,0.857,0.1) |
| C15     | (0.42,0.58,0.75) | (0.42,0.58,0.75) | (0.25,0.42,0.59) | (0.369,0.532,0.702) |
| C21     | (0.75,0.92,1) | (0.5,0.67,0.83) | (0.59,0.75,0.92) | (0.602,0.769,0.908) |
| C22     | (0.59,0.75,0.92) | (0.42,0.58,0.75) | (0.5,0.67,0.83) | (0.495,0.658,0.825) |
| C23     | (0.5,0.67,0.83) | (0.42,0.58,0.75) | (0.42,0.58,0.75) | (0.444,0.607,0.774) |
| C24     | (0.75,0.92,1) | (0.67,0.83,1) | (0.83,1,1) | (0.742,0.908,0.1) |
| C31     | (0.67,0.83,1) | (0.59,0.75,0.92) | (0.75,0.92,1) | (0.662,0.825,0.968) |
| C32     | (0.42,0.58,0.75) | (0.5,0.67,0.83) | (0.58,0.72,0.88) | (0.5,0.667,0.821) |
| C33     | (0.67,0.83,1) | (0.59,0.75,0.92) | (0.5,0.67,0.83) | (0.587,0.75,0.917) |
| C34     | (0.59,0.75,0.92) | (0.42,0.58,0.75) | (0.58,0.72,0.88) | (0.519,0.682,0.84) |

Table A4
Triangular fuzzy numbers of each criterion in plant C.

| Group 1 | Group 2 | Group 3 | Aggregated results |
|---------|---------|---------|----------------------|
| C11     | (0.33,0.5,0.67) | (0.67,0.83,1) | (0.59,0.75,0.92) | (0.544,0.707,0.877) |
| C12     | (0.59,0.75,0.92) | (0.5,0.67,0.83) | (0.67,0.83,1) | (0.578,0.742,0.908) |
| C13     | (0.12,0.25,0.42) | (0.25,0.42,0.59) | (0.09,0.25,0.42) | (0.163,0.318,0.488) |
| C14     | (0.59,0.75,0.92) | (0.42,0.58,0.75) | (0.42,0.58,0.75) | (0.471,0.631,0.801) |
| C15     | (0.67,0.83,1) | (0.42,0.58,0.75) | (0.5,0.67,0.83) | (0.519,0.682,0.849) |
| C21     | (0.17,0.33,0.5) | (0.17,0.33,0.5) | (0.12,0.25,0.42) | (0.155,0.306,0.476) |
| C22     | (0.5,0.67,0.83) | (0.42,0.58,0.75) | (0.5,0.67,0.83) | (0.468,0.634,0.798) |
| C23     | (0.25,0.42,0.59) | (0.17,0.33,0.5) | (0.33,0.5,0.67) | (0.242,0.408,0.578) |
| C24     | (0.33,0.5,0.67) | (0.17,0.33,0.5) | (0.25,0.42,0.59) | (0

## Page 14

subsidies and emissions in China. Energy Pol. 126, 190–199.  
Hui, L., Kong, S., Liu, Y., Hui, Z., 2012. Pollution control technologies of dioxins in municipal solid waste incinerator. Procedia Environ. Sci. 16 (4), 661–668.  
Ibikunle, R.A., Titiladunayo, I.F., Akinnuli, B.O., Dahunsi, S.O., Olayanju, T.M.A., 2019. Estimation of power generation from municipal solid wastes: a case Study of llorin metropolis, Nigeria. Energy Rep. 5, 126–135.  
Jie, C., Hui, Q., Gao, Y., Li, X., 2017. Human health risk assessment of contaminants in drinking water based on triangular fuzzy numbers approach in Yinchuan city, Northwest China. Expo. Health (6), 1–12.  
Khalil, M., Berawi, M.A., Heryanto, R., Rizalie, A., 2019. Waste to energy technology: the potential of sustainable biogas production from animal waste in Indonesia. Renew. Sustain. Energy Rev. 105, 323–331.  
Khoshand, A., Kamalan, H., Rezaei, H., 2018. Application of analytical hierarchy process (AHP) to assess options of energy recovery from municipal solid waste: a case study in Tehran, Iran. J. Mater. Cycles Waste Manag. 1–12.  
Kumar, A., Sah, B., Singh, A.R., Yan, D., He, X., Kumar, P., Bansal, R.C., 2017. A review of multi criteria decision making (MCDM) towards sustainable renewable energy development. Renew. Sustain. Energy Rev. 69, 596–609.  
Labuschagne, C., Brent, A.C., Erck, R.P.G.V., 2005. Assessing the sustainability performances of industries. J. Clean. Prod. 13 (4), 373–385.  
Li, R., Yu, J., 2017. The early-warning system based on hybrid optimization algorithm and fuzzy synthetic evaluation model. Inf. Sci. 435, 296–319.  
Li, X., Cundy, A.B., Chen, W., 2018. Fuzzy synthetic evaluation of contaminated site management policy from the perspective of stakeholders: a case study from China. J. Clean. Prod. 198, 1593–1601.  
Li, X., Ma, Y., Zhang, M., Zhan, M., Wang, P., Lin, X., Chen, T., Lu, S., Yan, J., 2019. Study on the relationship between waste classification, combustion condition and dioxin emission from waste incineration. Waste Dispos. Sustain. Energy 1 (2), 91–98.  
Lim, S.-Y., Lim, K.-M., Yoo, S.-H., 2014. External benefits of waste-to-energy in Korea: a choice experiment study. Renew. Sustain. Energy Rev. 34, 588–595.  
Liu, H.C., You, J.X., Fan, X.J., Chen, Y.Z., 2014. Site selection in waste management by the VIKOR method using linguistic assessment. Appl. Soft Comput. 21 (5), 453–461.  
Liu, Y., Ge, Y., Xia, B., Cui, C., Jiang, X., Skitmore, M., 2019. Enhancing public acceptance towards waste-to-energy incineration projects: lessons learned from a case study in China. Sustain. Cities Soc. 48, 101582.  
Liu, Z., Liu, Z., Li, X., 2006. Status and prospect of the application of municipal solid waste incineration in China. Appl. Therm. Eng. 26 (11), 1193–1197.  
Long, S., Geng, S., 2015. Decision framework of photovoltaic module selection under interval-valued intuitionistic fuzzy environment. Energy Convers. Manag. 106, 1242–1250.  
Mak, T.M.W., Yu, I.K.M., Wang, L., Hsu, S.-C., Tsang, D.C.W., Li, C.N., Yeung, T.L.Y., Zhang, R., Poon, C.S., 2019. Extended Theory of Planned Behaviour for Promoting Construction Waste Recycling in Hong Kong, 83. Waste Management, pp. 161–170.  
Makarichi, L., 2018. The evolution of waste-to-energy incineration: a review. Renew. Sustain. Energy Rev. 91, 812–821.  
Meng, X., Tan, X., Wang, Y., Wen, Z., Tao, Y., Qian, Y., 2018. Investigation on decision-making mechanism of residents' household solid waste classification and recycling behaviors. Resour. Conserv. Recycl. 140, 224–234.  
Meng, X., Tan, X., Wang, Y., Wen, Z., Tao, Y., Qian, Y., 2019. Investigation on decision-making mechanism of residents' household solid waste classification and recycling behaviors. Resour. Conserv. Recycl. 140, 224–234.  
Moody, C.M., Townsend, T.G., 2017. A comparison of landfill leachates based on waste composition. Waste Manag. 63, 267–274.  
Mu, S., Hu, C., Chohr, M., Wei, P., 2014. Assessing risk management capability of contractors in subway projects in mainland China. Int. J. Proj. Manag. 32 (3), 452–460.  
Nagpure, A.S., 2019. Assessment of quantity and composition of illegal dumped municipal solid waste (MSW) in Delhi. Resour. Conserv. Recycl. 141, 54–60.  
Nie, Y., Wu, Y., Zhao, J., Zhao, J., Chen, X., Maraseni, T., Qian, G., 2018. Is the finer the better for municipal solid waste (MSW) classification in view of recyclable constituents? A comprehensive social, economic and environmental analysis. Waste Manag. 79, 472–480.  
Nixon, J.D., Dey, P.K., Ghosh, S.K., Davies, P.A., 2013. Evaluation of options for energy recovery from municipal solid waste in India using the hierarchical analytical network process. Energy 59 (59), 215–223.  
Perry, W.E., 1992. The utilization of by-products and waste products in the production of commercial fertilizers. Fert. Res. 32 (1), 111–114.  
Rodríguez, R.M., Martínez, L., Herrera, F., 2012. Hesitant fuzzy linguistic term sets. IEEE Trans. Fuzzy Syst. 20 (1), 109–119.  
Rostamzadeh, R., Govindan, K., Esmaeili, A., Sabaghi, M., 2015. Application of fuzzy VIKOR for evaluation of green supply chain management practices. Ecol. Indicat. 49, 188–203.  
Saaty, T.L., 1990. How to make a decision: the analytic hierarchy process. Eur. J. Oper. Res. 48 (1), 9–26.  
Sánchez-Lozano, J., García-Cascales, M., Lamata, M., 2016. GIS-based onshore wind farm site selection using Fuzzy Multi-Criteria Decision Making methods.  
Evaluating the case of Southeastern Spain. Appl. Energy 171, 86–102.  
Savva, P., Costa, C., Charalambides, A., 2013. Environmental, economical and marketing aspects of the operation of a waste-to-energy plant in the kotsiatis landfill in Cyprus. Waste Biomass Valorization 4 (2), 259–269.  
Sheen, J., 2005. Fuzzy financial profitability analyses of demand side management alternatives from participant perspective. Inf. Sci. 169 (3–4), 329–364.  
Shidpour, H., Cunha, C.D., Bernard, A., 2016. Group multi-criteria design concept evaluation using combined rough set theory and fuzzy set theory. Expert Syst. Appl. 64, 633–644.  
Tabata, T., 2013. Waste-to-energy incineration plants as greenhouse gas reducers: a case study of seven Japanese metropolises. Waste Manag. Res. 31 (11), 1110–1117.  
Torra, V., 2010. Hesitant fuzzy sets. Int. J. Intell. Syst. 25 (6), 529–539.  
Tseng, M.-L., Wu, K.-J., Ma, L., Kuo, T.C., Sai, F., 2019. A hierarchical framework for assessing corporate sustainability performance using a hybrid fuzzy synthetic method-DEMATEL. Technol. Forecast. Soc. Change 144, 524–533.  
Vavrek, R., Chovancová, J., 2019. Assessment of economic and environmental energy performance of EU countries using CV-TOPSIS technique. Ecol. Indicat. 106, 105519.  
Wang, J., Ding, D., Liu, O., Li, M., 2016a. A synthetic method for knowledge management performance evaluation based on triangular fuzzy number and group support systems. Appl. Soft Comput. 39

