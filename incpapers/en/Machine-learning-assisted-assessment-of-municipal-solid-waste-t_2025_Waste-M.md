## Page 1

Machine learning-assisted assessment of municipal solid waste thermal treatment efficacy via rapid image recognition and visual analysis

Zixiao Wu a, Jia Jia b, Xiaohui Sun c, Dongsheng Shen a, Foquan Gu a, Ying Kang c, Yuyang Long a, c

a School of Environmental Science and Engineering, Zhejiang Provincial Key Laboratory of Solid Waste Treatment and Recycling, Zhejiang Engineering Research Center of Non-ferrous Metal Waste Recycling, Zhejiang Gongshang University, Hangzhou 310012, China
b Zhejiang Huamei Environment Technology Co., Ltd, Hangzhou 310012, China
c Ecological Environmental Monitoring Center of Zhejiang Province, Hangzhou 310012, China

ABSTRACT

Decentralized thermal treatment is a common method for municipal solid waste (MSW) disposal in rural areas. However, evaluating the effect of incineration has always been challenging owing to the difficult and time-consuming measurements involved. Herein, this study presented a rapid image recognition method for assessing the effects of thermal treatment on MSW using a neural network algorithm and a BAEVA 1.0 software based on the relation between the ignition loss of the incinerated bottom ash and its color properties. Through Pearson correlation analysis, the results demonstrated a strong correlation (R² > 0.80) between the ignition loss and the R, G, and B color values. To enhance evaluation accuracy, we introduced the backpropagation artificial neural network (BPANN) algorithm, which exhibited an average evaluation error of only 3.21 in crossvalidation, 27.9% lower than that of the linear regression model. Building upon the BPANN, we developed BAEVA 1.0 as a software tool for thermal treatment effect evaluation. This tool exhibited advantages in functionality, convenience, and accuracy compared to existing methods. Overall, this research provides an important rapid assessment approach for evaluating the effects of MSW incineration when measurement conditions are unavailable.

1. Introduction

Population growth and economic development drive urbanization, which leads to generation of substantial municipal solid waste (MSW). The world annually generates approximately 1.9 billion tons of such waste, a figure projected to escalate to 3.4 billion tons by 2050 (Silpa et al., 2018). In this regard, thermal treatment, including incineration and pyrolysis, is a pivotal and effective strategy for reducing the volume of waste. Surveys indicate that > 2,100 waste incineration power plants, with a combined incineration capacity of 230 million tons, exist globally (Smart Core Industry Research Center, 2020). Developed countries such as the United States, Japan, and Switzerland contribute > 40% to this capacity. The utilization of pyrolysis is as prevalent as that of incineration (Aisha et al., 2022), and thermal treatment has nearly become an essential technology regarding waste management.

Thermal treatment generates considerable quantities of bottom ash. The characteristics of bottom ash are influenced by the type of thermal treatment furnaces, operational parameters, and the components of the original waste (Pastapure et al., 2022). Consequently, bottom ash provides direct feedback on the operational state of the involved waste thermal treatment furnaces. The properties of bottom ash are a crucial metric for assessing the efficacy of waste treatment via thermal processes (Long et al., 2021). Currently, the physical and chemical properties of bottom ash are the subject of extensive research (Liu et al., 2022). Notably, the loss of ignition (LI) of bottom ash, indicative of incomplete waste combustion, is the most definitive measure of a thermal treatment’s waste management effectiveness (Mu et al., 2017). Regular LI assessments also help monitor the operational irregularities and aging of thermal treatment furnaces. However, LI measurement is resource-intensive, limited, and time-consuming (Kumar et al., 2020). To monitor the operational status of ongoing, large-scale thermal treatment operations and provide timely feedback for control, there is a critical need to efficiently, accurately, and promptly understand the effects of the involved waste treatment. Despite its widespread adoption, the challenge of rapidly evaluating the effectiveness of thermal treatment persists.

* Corresponding author.
E-mail address: longyy@zjgsu.edu.cn (Y. Long).

https://doi.org/10.1016/j.wasman.2025.01.013
Received 8 May 2024; Received in revised form 6 January 2025; Accepted 8 January 2025
Available online 13 January 2025
0956-053X/ © 2025 Elsevier Ltd. All rights are reserved, including those for text and data mining, AI training, and similar technologies.

## Page 2

During thermal treatment, the texture, particle size, and color of the bottom ash undergo substantial changes owing to the thermal treatment effect and other influencing factors (Chen et al., 2022). The visual appearance characteristics of the bottom ash comprehensively reflect its composition and properties. Therefore, the color information of the bottom ash can be utilized for evaluating its quality by employing image recognition for rapid evaluation purposes (Li and Zhang, 2024). Image recognition refers to the swift identification of objects by analyzing their visual information (Guo et al., 2022). To achieve high accuracy in recognition tasks, image recognition often incorporates mathematical statistical methods (Zhang et al., 2021) such as machine learning (Chiu et al., 2022). Nambi et al (2015) established a correlation between mango skin color and structural characteristics using a backpropagation artificial neural network (BPANN) algorithm, thereby facilitating mango grading at different maturity stages. Agarwal and Gupta (2018) employed linear regression (LR) algorithmic analysis with leaf images to estimate the chlorophyll content in spinach leaves. These studies collectively demonstrate that machine learning algorithm–based image recognition is a potent approach for enhancing image analytical capabilities via elimination of the uncertainties associated with subjective human recognition as well as realistic environmental and operational conditions (Shu et al., 2020). Therefore, employing machine learning-based image recognition methods has notable potential for rapidly evaluating the effects of thermal treatment.

Building on these insights, this study leveraged image recognition to comprehensively analyze the correlations between the color attributes of bottom ash and its LI. This study also explored the feasibility of evaluating the thermal treatment effects based on these correlations. To facilitate this, a rapid evaluation tool, BAEVA (bottom ash evaluation software) 1.0, was developed using machine learning techniques. This software provides a quick, on-site reference for assessing the quality of bottom ash produced during thermal treatment.

2. Material and methods

2.1. Waste material preparation

According to existing research (Han et al., 2019), four primary waste components—paper, plastic, fabric, and wood (all suitable for thermal treatment)—were gathered for this experiment. Waste samples were collected from the campus of Zhejiang Gongshang University. Once transported to a laboratory, the waste was sorted; then perishable and noncombustible materials were removed. Subsequently, the remaining components were then weighed and mixed, either as single-type or simulated mixed waste batches, to serve as feedstock for the involved thermal treatment furnace.

2.2. Experimental method for the simulated incineration

Incineration process was replicated in a laboratory setting to develop a rapid evaluation method for assessing the thermal treatment effects. The experiment utilized an incinerator comprising several components: the primary furnace body, a grate, a blast system, an electric control system, and a combustion engine. The flue gas purification system included a rapid-cooling deacidification tower, a secondary-cooling tower, and an activated-carbon absorption device (Fig. 1). Approximately 1.5 kg of the three types of mixed waste was fed into the incinerator and then incinerated at temperatures of 590°C, 650°C, and 710°C (±30)°C for approximately 30 min. The extensive temperature setting was employed to simulate the harsh working conditions of the decentralized thermal treatment without temperature control devices. The ventilation volumes were set at 9, 11, and 13 (±1) m³h⁻¹. Based on existing research, the ratios of plastic, paper, fabric, and wood in the mixed wastes were adjusted to 50.0 %:0%:50.0 %:0%, 40.0 %:40.0 %:20.0 %:0%, and 42.2 %:35.3 %:17.6 %:5.9 %, respectively. On one hand, the progressive complexity of the mixture proportions aligns more closely with real-world operational conditions, thereby enhancing the

## Page 3

model's applicability to actual scenarios. On the other hand, it was also beneficial for accelerating the model convergence in the subsequent modeling. A total of 27 experimental groups were established, with three parallel experiments in each group. Samples of bottom ash were subsequently collected for analysis.

2.3. Analyses

The bottom ash was pulverized into a uniform powder and placed in a sealed photographic box with white paper lining the bottom. Images were captured using a Canon EOS 550D digital camera. The involved settings were as follows: aperture of f/5.6, exposure time of 1/80 s, automatic white balance enabled, flash disabled, and the camera was positioned 40 cm from the sample. Each sample was photographed thrice.

Following image acquisition, the bottom ash samples were analyzed using alignment with established methodologies (Oliver et al., 2019). In brief, a porcelain crucible was first heated to a constant weight at 600°C ± 25°C. The bottom ash was then added to the crucible, which was again heated to a constant weight at the same temperature. The weights of the porcelain crucible and the bottom ash, both before and after incineration, were meticulously recorded to calculate the LI.

2.4. Software development method

Herein, a software for evaluating the thermal treatment effect on bottom ash, named BAEVA 1.0, was developed based on LR and BPANN models. The software was programed in Python. Initially, the LR and BPANN model algorithms were implemented using the “numpy” package. Data stored in Excel were accessed and manipulated using the “xlrd” and “xltulits” packages for model training, with the training outcomes subsequently saved back to Excel for the researcher’s review. Following the model training, the “tkinter” package was employed to construct a graphical user interface for the application. The Python Imaging Library (PIL) package was then employed within this interface to import and analyze images. The analysis results were displayed through the “GUI” package. The complete experimental hardware and software setup utilized for developing and testing the algorithm and software is documented in Supplementary Material Table S1.

For the models, seven factors were chosen as input variables: rubber and plastic proportion (%), fabric proportion (%), paper proportion (%), wood and bamboo proportion (%), thermal treatment temperature (°C), ventilation volume (m³/h), and color value (R, G, and B color values obtained using the photographs). And LI (%) was chosen as the output variable.

The LR model formula is presented in Eq. (1). A first-order linear model was employed, where the learning rate was 0.01 and the number of iterations was 10,000.

\[
y = \theta_0 + \theta_1x_1 + \theta_2x_2 + \theta_3x_3 + \theta_4x_4 + \theta_5x_5 + \theta_6x_6 + \theta_7x_7 \tag{1}
\]

Where \( y \) is the output variable (LI). \( x_1, x_2, x_3, x_4, x_5, x_6, x_7 \) are the seven input variables. \( \theta_0, \theta_1, \theta_2, \theta_3, \theta_4, \theta_5, \theta_6, \theta_7 \) are the linear model parameters.

The BPANN model utilized herein has a three-layer structure that comprises an input layer, a hidden layer, and an output layer. The input layer receives the seven input variables identical to those used in the LR model. The hidden layer comprises five neurons; each neuron computes its value by considering the weighted sum of the seven input variables, where each variable is multiplied by its respective weight and then all are summed together. Subsequently, the data are passed through an activation function before reaching the output layer; the “Sigmoid” function is employed for activation (Eq. (2)). Once activated, each neuron’s output is again multiplied by its respective weight, and these values are summed to produce the final output variable, which is the LI (%). The model was trained through 50,000 iterations to optimize the weights for accurate LI prediction.

\[
y = \frac{1}{1 + e^{-x}} \tag{2}
\]

In the experiments conducted, a total of 81 data groups were collected. For the cross-validation analysis, 80% of the data, amounting to 65 groups, were randomly chosen as the training set. The remaining 20%, comprising 16 groups, were designated as the test set. Following model establishment, this test set was used to evaluate the prediction accuracy of the model, ensuring that the model’s performance metrics were validated under conditions that simulate real-world applications.

3. Results and discussion

3.1. Rapid thermal treatment effect-evaluation method based on machine learning

This study observed a strong correlation between the LI of the bottom ash and its R, G, and B color values (Supplementary Material Text S1). Therefore, rapid evaluation of the LI of the bottom ash based on its R, G, and B color values is feasible. In the practical implementation of thermal treatment, the process effectiveness is influenced by dynamic factors such as ventilation volume. Therefore, considering an integrated approach that links dynamic factors, including the thermal treatment temperature, ventilation volume, and waste composition ratios, is essential when evaluating the LI of bottom ash. This comprehensive approach ensures a more accurate and reliable assessment of the thermal treatment efficacy.

Fig. 2 illustrates the significant fluctuations in the LI with varying waste composition. Fabric waste addition tends to increase the LI, whereas wood waste incorporation reduces it, suggesting that waste composition is a more influential factor on the LI than either temperature or ventilation volume. The effects of temperature and ventilation volume on the LI showed inconsistent patterns across different settings. Table 1 presents the divided correlation results according to the three variables. A notable linear relation was observed between the color values and LI, with \( R^2 \) values ranging from -0.746 to -0.769, particularly when the waste composition was simplified. Like the LI outcomes, waste proportion emerged as the dominant factor affecting these correlations, and the effect was more significant than that of either temperature or ventilation volume.

In summary, although the linear model remains viable for LI prediction, it is important to recognize that MSW incineration is a complex process with no readily apparent rules. Therefore, when analyzing the impact of these factors on LI, it is imperative to incorporate additional analytical methods to delve deeper into the data, and to enhance the understanding and predictive accuracy of the process dynamics.

The use of statistical analysis methods such as machine learning is common for analyzing multiple factor scenarios (Xing et al., 2019). The descriptive statistics based on 81 groups of data are presented in Table 2. The data were uniformly distributed, and the overall data distribution was wide, rendering the establishment of a model with a large applied range suitable (Ahani et al., 2019).

An LR model was established, and the model was employed for LI prediction. In Table 3, the maximum error between the predicted value of the LR model and the actual result was 14.4, and the minimum was 0.06, indicating a large difference. Meanwhile, the median error was only 3.30, lower than the average error of 4.35. This indicated that the prediction results of most groups were relatively accurate, while the prediction errors of a few groups were large. The standard deviation (SD) of 3.68 also reflected the phenomenon of the large prediction error of a few of the results. Overall, the LR model had a great prediction effect for most data and exhibited certain reliability. This may have been because the relation between the input and output parameters was approximately linear, which led to the LR model (also based on the linear relation) achieving good results (Azadi et al., 2016). However, the prediction accuracy of a few groups was low; therefore, there was still

## Page 4

room for further optimization. Overall, it was feasible to use the LR model to analyze and rapidly evaluate the thermal treatment effect under multiple factors conditions.

Although LR model has yielded certain insights, it struggled with nonlinear issues. In contrast, the BPANN model proved to be an effective

### Table 1
Pearson correlation between loss of ignition and RGB value (all data were classified by three experiment conditions).

| Divided experiment condition | Level/% | R value | G value | B value |
|-------------------------------|---------|---------|---------|---------|
| Waste proportion (Proportions of plastic, paper, fabric and wood waste) | 50:0:50:0 | -0.746 | -0.755 | -0.769 |
| Temperature/°C | 50:0:50:0 | -0.746 | -0.755 | -0.769 |
| Waste proportion (Proportions of plastic, paper, fabric and wood waste) | 50:0:50:0 | -0.746 | -0.755 | -0.769 |
| Temperature/°C | 50:0:50:0 | -0.746 | -0.755 | -0.769 |
| Ventilation volume/(m³/h) | 9 ± 1 | -0.238 | -0.244 | -0.231 |
| | 11 ± 1 | -0.162 | -0.158 | -0.167 |
| | 13 ± 1 | -0.282 | -0.303 | -0.266 |

### Table 2
Descriptive statistics for basic information of prepared bottom ash.

| Maximum | Minimum | Mean | Median | SD |
|---------|---------|------|--------|----|
| rubber/plastic waste/% | 50 | 40 | 43.7 | 41.2 | 4.55 |
| paper waste/% | 50 | 35.3 | 41.8 | 40 | 6.25 |
| fabric waste/% | 20 | 0 | 12.5 | 17.6 | 2.83 |
| wood/bamboo waste/% | 5.88 | 0 | 1.96 | 0 | 2.82 |
| temperature/% | 740 | 560 | 650 | 650 | 74.9 |
| Air volume/(m³/h) | 14 | 8 | 11 | 11 | 2.50 |
| R color value | 116.9 | 45.6 | 84.4 | 86.2 | 16.7 |
| heat loss rate/% | 56.4 | 17.6 | 33.1 | 31.5 | 11.8 |

### Table 3
Data prediction error and crossvalidation error results of linear regression and backpropagation (BP) neural network models.

| Maximum | Minimum | Median | Mean | SD |
|---------|---------|--------|------|----|
| Linear Regression error/% | PE* | 14.4 | 0.06 | 3.30 | 4.35 | 3.68 |
| | CVE* | 15.6 | 0.08 | 3.46 | 4.45 | 3.86 |
| BP neural network error/ % | PE | 7.81 | 0.02 | 2.41 | 3.04 | 2.18 |
| | CVE | 8.06 | 0.01 | 2.44 | 3.21 | 2.38 |

PE: prediction error. CVE: cross validation error.

and feasible machine learning algorithm for handling both linear and nonlinear problems, making it a popular choice in the field of solid waste management (Ibrahim et al., 2024). Herein, the BPANN was been optimized for prediction (Supplementary Material Table S3), and its performance is detailed in Table 3. The maximum error between the predicted values of the BPANN model and the actual results was 7.81, lower than that of the LR model. In addition, the minimum difference was also smaller (only 0.02). The mean and median errors with the BPANN model were reduced by 30.1% and 27.0%, respectively, to 3.04 and 2.41, respectively. Similarly, the SD decreased to 2.18, marking a reduction of 40.8%. These metrics indicated a significant improvement in the prediction accuracy using the BPANN model. Comparative studies in similar fields support these findings. For instance, Azadi and Ayoub (2016) utilized an artificial neural network (ANN) model to predict MSW across different seasons, achieving an R² value of 0.86 compared to an R² value of 0.70 with the LR model, an improvement of approximately 23%. Jahanadideh et al. (2009) reported that their ANN model for predicting medical waste production was approximately 50% more accurate than the LR model, highlighting the superior capability of ANN models in complex prediction scenarios involving solid waste.

The predictive performance of the BPANN model is illustrated in Fig. 3, which shows the results from a test set comprising 16 groups (20% of all data). In Fig. 3a, the predicted values from the BPANN model align more closely with the actual results, demonstrating its superior analytical and predictive capabilities. Fig. 3b further highlights the

## Page 5

accuracy of the BPANN model showing that under the LR model, seven data points had errors of > 5% (beyond the two dashed lines), whereas the BPANN model displayed only three such instances. This indicates a significantly lower probability of substantial errors with the BPANN model compared to the LR model. Herein, to get closer to the situation of insufficient measurement conditions, extensive condition settings were adopted. This will increase the inaccuracy of the prediction results. First, it indicated that the BPANN had achieved good results; second, it indicated that increasing the amount of data to reduce this error is an important development direction for the future. For certain datasets, notably, those with the lowest actual LI values, both models exhibited larger prediction errors. This can be attributed to these data points approaching the boundaries of the dataset range, potentially diminishing the prediction accuracy. Notably, expanding the numerical range of the data set is another important direction for improving the model accuracy. Nevertheless, even in these challenging instances, the BPANN model consistently reported smaller errors than the LR model, suggesting that it has a corrective influence on analysis and prediction. Overall, across all metrics, the BPANN model outperformed the LR model, establishing itself as a more effective mathematical tool for predictive analysis in this context.

Although the BPANN model is relatively complex and exhibits a potential risk for overfitting (Ahani et al., 2019; Xing et al., 2019) (it might perform well on training data but poorly on new, unseen data), crossvalidation techniques were employed to evaluate and mitigate this concern. As detailed in Table 3, the crossvalidation results for the BPANN model demonstrated an average error of 3.21, which was 27.9% lower than that observed with the LR model. In addition, the SD associated with the BPANN model was 2.38, indicating a 38.3% reduction compared to that for the LR model. These results closely align with earlier findings, suggesting that the BPANN model did not exhibit significant overfitting herein. Overall, the findings affirm that the BPANN model is feasible and effective for analyzing and evaluating the effects of thermal treatment. Moreover, this study successfully established a rapid evaluation method for thermal treatment effects by integrating image recognition and machine learning algorithms, providing a robust tool for practical application in the field.

3.2. Visual analysis software for the rapid thermal treatment effect-evaluation method

To facilitate the practical application of the rapid evaluation method for thermal treatment effects, a multifaceted analysis software named BAEVA 1.0 was developed. This software incorporates both the LR and BPANN training models. It is equipped with various functionalities, including data reading, image recognition, computational analysis, and feedback on results. Developed in Python, BAEVA 1.0 is a compact yet robust tool, comprising a total of 309 lines of code, making it both efficient and accessible for users requiring quick and accurate evaluation of thermal treatment effects.

The software operation process comprises three steps: (1) Users manually input the waste proportion, thermal treatment temperature, and ventilation volume. (2) User provided an image of the bottom ash, and the BAEVA 1.0 software extracts the R, G, and B color values from the image. (3) A machine learning model evaluates the LI of the bottom ash, which is then displayed on the screen.

The BAEVA 1.0 interface is presented in Fig. 4. In the first selection bar of the interface (Fig. 4a), users can select one of four common thermal treatment temperature ranges: 560-620°C, 620-680°C, 680-740°C, or 740-800°C. Similarly, input variables such as ventilation volume, plastic proportion, fabric proportion, and paper proportion can be entered into their respective columns. Meanwhile, the software automatically calculates the remaining components as the wood waste proportion. The result is displayed in a white box on the right-hand side (Fig. 4b). By clicking “Load picture” button, a pop-up window for image selection appears (Fig. 4c). After selecting a target image and clicking “Show picture”, users can confirm and read the color information from that specific image within an interface pop-up (Fig. 4d). Subsequently, clicking “Color calculate” reveals R, G, and B values of that image in an adjacent white box adjacent to it (Fig. 4e). Finally, by clicking “Calculate LI” button (Fig. 4f), the resulting LI value for the bottom ash is displayed in a designated box on its right side. The software operation process was concluded upon completion. More detailed information about the BAEVA 1.0 software is presented in Supplementary Material Text S4.

In terms of functionality, the software was based on the BP neural network model, which can analyze multiple factors and nonlinear problems and has strong functionality. In terms of convenience, all data are selected within a range rather than requiring the user to input specific values. In addition, there is no need to input the proportion of wood waste, which is automatically calculated after the input of other waste proportions. Furthermore, the color values do not need to be determined in advance because the input bottom ash image is automatically read. Overall, the convenience of using the software is high. In terms of accuracy, the average error of BPANN prediction was only 3.04, indicating good accuracy. The model was utilized for predicting and analyzing the properties of bottom ash, thereby reducing analysis and determination costs. Apart from considering the color value of the bottom ashes, the software’s input parameters encompass the municipal solid waste (MSW) composition (e.g., rubber/plastic) and process conditions, enhancing its universality. Consequently, the software accounts for the influence of composition on the color value of bottom ashes to a certain

## Page 6

degree, exhibiting a degree of applicability across bottom ashes with varying compositions. Nonetheless, the approach of merely categorizing MSW into rubber/plastic categories falls short of fully capturing the comprehensive impact of composition on the color value. To enhance the model's development potential, incorporating real-world engineering data can significantly enhance its accuracy. Additionally, simpler and more easily measurable indicators, such as stacking density and porosity, can be integrated to better encapsulate the actual characteristics of MSW. In summary, BAEVA 1.0 is a highly effective and feasible software that excels in functionality, convenience, accuracy, and economy. It successfully realizes visualization and rapid evaluation of thermal treatment effects, providing a valuable tool for both research and practical applications in waste management.

4. Conclusions

This research identified a significant correlation between the LI of bottom ash from thermal treatment and its R, G and B color values, with a Pearson correlation coefficient \( R^2 \) consistently exceeding 0.8. Affirming the viability of image recognition for evaluating the thermal treatment effects. To enhance the method dynamically and increase the evaluation accuracy, machine learning techniques were integrated into the model. In particular, the BPANN model showed superior performance in the crossvalidation tests, with an average prediction error of

## Page 7

only 3.21, 27.9% lower than that of the LR model. Furthermore, the SD of the error was reduced by 38.3%, highlighting the model's consistency. Building on these advantages, the BAEVA 1.0 software was developed, featuring robust functionality, user-friendliness, and high accuracy. Overall, this research provides valuable insights and a practical tool that could be instrumental for future studies and applications in rapid thermal treatment evaluation.

**CRediT authorship contribution statement**

**Zixiao Wu:** Writing – original draft, Visualization, Software, Methodology, Investigation. **Jia Jia:** Validation, Software, Resources, Investigation. **Xiaohui Sun:** Validation, Software, Resources, Methodology, Investigation. **Dongsheng Shen:** Writing – review & editing, Software, Resources, Project administration, Methodology, Investigation. **Foquan Gu:** Visualization, Validation, Resources, Methodology, Investigation. **Ying Kang:** Visualization, Validation, Software, Methodology, Investigation. **Yuyang Long:** Writing – review & editing, Resources, Project

## Page 8

Z. Wu et al.  

administration, Funding acquisition, Conceptualization.  

# Declaration of competing interest  

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.  

# Acknowledgements  

The authors would like to acknowledge the support from National Key R&D Program of China (2018YFD1100600), and Natural Science Foundation of Zhejiang Province (LGG22E080014). The authors would like to thank Yupeng Lou from Shiyanjia Lab (http://www.shiyanjia.com) for the analysis help.  

# Appendix A. Supplementary data  

Supplementary data to this article can be found online at https://doi.org/10.1016/j.wasman.2025.01.013.  

# Data availability  

The data that has been used is confidential.  

# References  

Agarwal, A., Gupta, S., 2018. Assessment of spinach seedling health status and chlorophyll content by multivariate data analysis and multiple linear regression of leaf image features. Compu. Electron. Agr. 152, 281–289.  
Ahani, Z., Arjmandi, P., Hoveidi, M., et al., 2019. A multi-objective optimization model for municipal waste management system in Tehran city. Iran. International J. Environ. Sci. Technol. 16 (10), 5447–5462.  
Aisha, A., Muhammad, S., Gordon, M., et al., 2022. A review of pyrolysis technologies and Feedstock: a blending approach for plastic and biomass towards optimum biochar yield. Renew. Sust. Energ. Rev. 167, 112715. https://doi.org/10.1016/j.rser.2022.112715.  
Azadi, S., Ayoub, K., 2016. Verifying the performance of artificial neural network and multiple linear regression in predicting the mean seasonal municipal solid waste generation rate: A case study of Fars province. Iran. Waste Manage. 48, 14–23. https://doi.org/10.1016/j.wasman.2015.09.034.  

Chen, Z., Yuan, Z., Zhang, B.o., et al., 2022. Effect of secondary air mass flow rate ratio on the slagging characteristics of the pre-combustion chamber in industrial pulverized coal-fired boiler. Energy 251, 123860. https://doi.org/10.1016/j.energy.2022.123860.  
Chiu, M., Tu, Y., Kao, M., et al., 2022. Applying deep learning image recognition technology to promote environmentally sustainable behavior. Sustain. Prod. Consump. 31, 736–749. https://doi.org/10.1016/j.spc.2022.03.031.  
Guo, L., Wang, W., Zhong, L., et al., 2022. Texture analysis of the microstructure of internal curing concrete based on image recognition technology. Case Stud. Constr. Mat. 17, e01360.  
Han, Z., Ye, C., Zhang, Y., et al., 2019. Characteristics and management modes of domestic waste in rural areas of developing countries: a case study of China. Environ. Sci. Pollut. r. 26 (9), 8485–8501. https://doi.org/10.1007/s11356-019-04289-w.  
Ibrahim, M., Haider, A., Lim, J., et al., 2024. Artificial neural network modeling for the prediction, estimation, and treatment of diverse wastewaters: A comprehensive review and future perspective. Chemosphere 362, 142860.  
Kumar, A., Maria, E., Janke, T., et al., 2020. Determination of loss on ignition test conditions for nonmetal fraction from processed waste printed circuit boards. Resour. Conserv. Recy. 163, 105105.  
Li, Y., Zhang, X., 2024. Multi-modal deep learning networks for RGB-D pavement waste detection and recognition. Waste Manage. 177, 125–134.  
Liu, J., Wang, Z., Xie, G., et al., 2022. Resource utilization of municipal solid waste incineration fly ash - cement and alkali-activated cementitious materials: a review. Sci. Total Environ. 852, 158254.  
Long, Y., Qiu, J., Bao, B., et al., 2021. Effect of Fe₂O₃ on the leaching behavior of Cr in hazardous waste incineration fly ash after thermal treatment. Environ. Technol. Innov. 24, 102072. https://doi.org/10.1016/j.et.2021.102072.  
Mu, Y., Saffarzadeh, A., Shimaoka, T., et al., 2017. Influence of ignition process on mineral phase transformation in municipal solid waste incineration (MSWI) fly ash: implications for estimating loss-on-ignition (loi). Waste Manage. 59, 222–228. https://doi.org/10.1016/j.wasman.2016.09.028.  
Nambi, V., Thangavel, K., Jesudas, D., et al., 2015. Scientific classification of ripening period and development of colour grade chart for indian mangoes using multivariate cluster analysis. Sci. Horticulturae. 193, 90–98. https://doi.org/10.1016/j.scienta.2015.05.031.  
Pastapure, V., Singh, D., Kumar, S., 2022. Engineering behavior of municipal solid waste incinerated bottom ash with the addition of lime. Mater. Today Proc.  
Shu, T., Chen, Y., Xiong, C., et al., 2020. Application of image recognition technology based on embedded technology in environmental pollution detection. Microprocess. Microsyst. 75, 103061.  
Silpa, K., Lisa, Y., Perinaz, B., et al., 2018. What a waste 2.0: a global snapshot of solid waste management to 2050. World Bank, Washington, DC.  
Smart Core Industry Research Center, 2020. Market research and analysis on the development of global waste incineration power generation in 2020.  
Xing, J., Luo, K., Wang, H., et al., 2019. A Comprehensive study on estimating higher heating value of biomass from proximate and ultimate analysis with machine learning approaches. Energy 188, 116077.  
Zhang, Q., Zhang, X., Mu, X., et al., 2021. Recyclable waste image recognition based on deep learning. Resour. Conserv. Recy. 171, 105636.

