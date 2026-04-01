## Page 1

Closed-loop identification of a MSW grate incinerator using Bayesian Optimization for selecting model inputs and structure

Johannes Lips\textsuperscript{a, *}, Stefan DeYoung\textsuperscript{b}, Max Schönsteiner\textsuperscript{b}, Hendrik Lens\textsuperscript{a}

\textsuperscript{a} University of Stuttgart, Institute of Combustion and Power Plant Technology, Stuttgart, Germany
\textsuperscript{b} MARTIN GmbH für Umwelt- und Energietechnik, Munich, Germany

ARTICLE INFO

Keywords:
System identification
Municipal Solid Waste (MSW) incineration
Grate incineration
Dynamic process modelling
Bayesian Optimization

ABSTRACT

The creation of low-order dynamic models for complex industrial systems is complicated by disturbances and limited sensor accuracy. This work presents a system identification procedure that uses machine learning methods and process knowledge to robustly identify a low-order closed-loop model of a municipal solid waste (MSW) grate incineration plant. These types of plants are known for their strong disturbances coming from fuel composition variations. Using Bayesian Optimization, the algorithm both ranks and selects inputs from the available sensor data and chooses the model structure from a broad grey-box model class. This results in accurate low-order models that respect the known physics of the process. Multiple flue gas composition measurements are used as inputs to provide information on the fuel composition. The method is applied and validated using data of an industrial MSW incineration plant and compared against four established methods, of which the resulting models either show unphysical dynamic behaviour or have lower performance than the proposed method. Also on a numerical benchmark, the proposed method outperforms the alternative methods. The obtained MSW incinerator models give excellent predictions and confidence intervals for the steam capacity and intermediate quantities such as supply air flow and flue gas temperature. The identified continuous-time models are fully given, and their step-response dynamics are discussed. The models can be used to develop model-based coordinated unit control schemes for grate incineration plants. The presented method shows great potential for low-order grey-box identification of systems with partial knowledge of the model structure.

1. Introduction, motivation and objective

1.1. Introduction to MSW grate incineration

With the volume of generated municipal solid waste (MSW) globally increasing, MSW incineration offers a way to reduce the volume of waste, to thermally decompose its harmful and toxic compounds, and to recover energy released in the process as useful heat or electric power (Makarichi, Jutidamrongphan, & Techato, 2018). Grate incineration is a particularly common and well-established method for MSW incineration, as it is able to process large amounts of MSW without strong preprocessing (sorting/shredding). Although the technology behind MSW incinerators is similar, installations are often made to order and therefore vary in their specifications.

A typical setup of a grate incineration plant, including the main components and the main measured variables, is given in Fig. 1 and is described below. The MSW is moved from a storage bunker to a feed hopper by a crane (not depicted). From there, a ram feeder or stoker periodically pushes the waste onto the top of a moving grate. Depending on the layout of the plant, it is possible that there are multiple ram feeders and parallel grates. As the waste travels downwards on the grate, the combustion process, consisting of multiple process steps, including drying, pyrolysis, gasification, as well as fixed carbon and volatiles combustion, takes place. The main air supply, called primary air, is provided through the grate from below. Secondary air, which is required to improve volatiles combustion, is supplied through nozzles located in the walls above the grate. The steam generator, typically a drum boiler without reheating, cools the flue gas, which undergoes thorough flue gas cleaning before going through the stack. In a connected steam cycle (not shown), the generated steam is used to produce electricity or heat for industrial processes and district heating (Leskens, Van Kessel, & Van den Hof, 2002; Qin, Bai, Shen, & Zhang, 2008).

The high-level manipulated variables in the process are the movement of the ram feeder, \( x_{ram} \), the volumetric flow rates of the primary and secondary air, \( \dot{V}_{pa} \) and \( \dot{V}_{sa} \), as well as the binary output 'Grate ON',

## Page 2

which is true when the grate is moving and false when not. The speed at which the grate is moving and the distribution of the primary air under the grate could be added as additional manipulated variables. However, in this work, these are assumed to be part of a lower-level control loop and are not considered. The main controlled variables are (a) the live steam load ( \(\dot{Q}_s\) in MW or as mass flow, \(m_s\), in t/h) (b) and the volumetric oxygen fraction at the end of the boiler \(\phi_{\text{dfg}}^{O_2}\), where the index dfg stands for dry flue gas. The temperature of the flue gas in the region above the secondary air inlet \(T_{\text{fg}}\) is also measured and controlled. This is necessary, as the temperature must be kept above 850 °C for at least 2 s after the last secondary air inlet, in order to destroy dioxins and other unburnt flue gas components (Qin et al., 2008). Other measured variables include the preheated primary air temperature \(T_{\text{pa}}\), the volumetric carbon dioxide concentration at the boiler end \(\phi_{\text{dfg}}^{CO_2}\) and the volumetric water concentration at the boiler end \(\phi_{\text{dfg}}^{H_2O}\) (with wfg standing for wet flue gas), as well as the live steam pressure \(p_s\) and temperature \(T_s\). The disturbance variables are the heating value and the mass flow of the fuel. These vary continuously due to the varying composition, density, and moisture content of the waste.

Although grate incinerators robustly process different types of waste, the system is highly nonlinear and the disturbances cause large fluctuations in the controlled variables. Even in modern plants equipped with fast and accurate sensors and advanced MIMO control concepts, large deviations are common. For example, peak deviations from steady-state setpoints from up to 10% for the steam load and up to 20% for the oxygen fraction setpoint were seen in the data analysed for this work (5 s resolution data). The complexity of the process and the benefits associated with better control performance explain the persisting research in the field.

1.2. Unit control and low-order models for MSW grate incineration

Traditionally, MSW incineration plants set their operating point corresponding to the waste throughput or heating demand, making them baseload power plants that are inflexible from the power system perspective. This mode of operation is not suited to the increasingly volatile production of renewable energy and the sector coupling that characterize modern energy systems.

A flexible operation method, either directly reacting to market price signals or as part of an optimized portfolio of generation units, would fit the needs of the energy system and increase possibilities for plant operators. Practically, this would mean that a superordinate control system continuously controls the operating point of the plant with respect to price signals or coordinated together with the operating points of other portfolio units. This is called unit control and can be implemented using methods such as those outlined for thermal power stations in VDI/VDE-Gesellschaft Mess- und Automatisierungstechnik (GMA) (2003). In order to use such model-based control approaches, low-order closed-loop plant models are needed.

Many high-quality, first-principle and CFD dynamic models for both biomass and waste grate incineration can be found in the literature (Alobaid et al., 2018; Magnanelli, Tranás, Carlsson, Mosby, & Becian, 2020; Xia et al., 2020). These complex models are used to improve the understanding of the process and to develop new combustion control concepts with improved performance, but cannot be used for unit control. The literature models are generally formulated as a set of differential-algebraic equations (DAEs), possibly containing partial differential equations. However, model-based predictive control algorithms normally require a model that is based on ordinary differential equations (ODE). The literature models are high-order models that come with a high computational cost and typically take the (in reality unknown) fuel composition as input. Linearization and model-order reduction (MOR) methods could be applied to find ODE formulations of the DAE models. The highly individual character of the layout of MSW incineration plants would, however, require a complex model for each plant on which the superordinate control system is applied. Even if linearization and MOR methods would result in useful low-order models, the modelling effort would therefore remain large for each new plant considered, when using a complex model as a starting point.

On the other hand, some research groups developed low-order models of grate incinerators that form a good basis for models suitable for unit control, but should be improved in terms of ease of development and accuracy in modelling MSW fuel fluctuations. Bauer, Gölles, Brunner, Dourdoumas, and Obernberger (2010) developed a low-order physics-based model for biomass grate incineration, which was successfully used in a model-predictive combustion controller (Kortela & Jamsa-Jounela, 2015). This model, which takes the biomass inlet mass flow rate and moisture content as inputs, is not suitable for MSW, since these quantities are not measured in a MSW plant.

The models created by Leskens et al. (2002) and Loos, Hokka, and Jörgl (1996) consider MSW as fuel and do not require the fuel composition as input. Both used the MATLAB System Identification Toolbox (Ljung, 2023) to create models and obtained satisfactory results for the selected plant operating point. However, in order to gather the data for model creation, excitation signals were added to the controller outputs, disturbing regular plant operation, which would ideally be avoided. Also, the models did not attempt to capture any of the dynamics associated with the varying fuel composition, nor did they use additional available measurement signals to improve the model quality. Furthermore, the possibilities of system identification have evolved since the development of these models. Finally, these models only considered the main process behaviour and did not include the combustion controller. A controller model would need to be added to these models to obtain a closed-loop model, as is required by a superordinate controller used for unit control. It is not advisable to use the actual incineration controller implementation as part of the low-order model, because the implementation might vary from plant to plant, risking an increased modelling effort; the implementation might be highly nonlinear and complex, significantly increasing the complexity of the model; and the implementation might not be available to the plant operator.

## Page 3

In summary, only few studies have looked into low-order modelling of MSW grate incineration, and both the physics-based and the system identification literature models are not readily applicable for unit control applications.

1.3. Research objective and innovation

The goal of this work is to develop a methodology for the identification of low-order closed-loop models for industrial MSW incinerators based on process knowledge and operational data. This method differs from the methods described in the literature, because:

- It only requires operational data for the identification, making it easy to apply to different plants.
- The obtained model is a low-order model that does not take the (unknown) fuel mass flow and composition as inputs.
- Multiple flue gas composition measurements are used as inputs to the model to provide information about the fuel quality on the grate.
- The closed-loop plant, including the incineration controller, is modelled.

Unlike any literature model, the obtained models can serve as a basis for a model-based superordinate unit control, allowing MSW incineration plants to advance from their traditional inflexible operation to more flexible operation modes, in accordance with the needs of a modern energy system with high volatile renewable generation.

The presented methodology uses process knowledge to define a broad grey-box model class and uses regularization, cross-validation, and Bayesian Optimization to identify the optimal model structure. Thanks to this, highly accurate models can be obtained, even with regular operational data. To the best of the authors' knowledge, this approach has not been described or used before in the literature. The method outperforms competing methods both for the MSW incinerator modelling and on a numerical benchmark. Because of this, the method also has potential for system identification applications in other fields.

1.4. Paper structure

Following this introduction, Section 2 contains a brief review of traditional system identification, a discussion of various traditional and modern identification techniques that were attempted but did not succeed in developing highly accurate low-order models for the MSW incineration problem, and an extensive discussion of the proposed new system identification procedure. This discussion is intentionally kept general (that is, not specific to the MSW incineration application) to allow readers to easily apply the method to other applications. Appendix A presents a numerical example in which the presented system identification procedure is benchmarked against the other discussed methods. In the Modelling section (Section 3), the available plant measurement data is introduced, and its preprocessing is discussed before constructing two distinct models, both using the extended system identification procedure. For each of the models, both the model setup and individual validation results are presented in dedicated subsections. The full models are given in Appendix B. The models are compared and discussed in the Discussion section (Section 4). That section also presents step responses illustrating the system's dynamic behaviour, which provide insight into the system and possible applications of the models. A Final Remarks paragraph (Section 5) concludes the work.

2. System identification procedure

2.1. Traditional system identification procedure

Following the notation introduced by Ljung, Chen, and Mu (2020), consider a single experiment consisting of \(N\) consecutive time domain observations of measurement data \((u, y)\), as well as a model \(\mathcal{M}(\theta)\) with parameters \(\theta\) taken from the model class

\[\mathcal{M} = \{\mathcal{M}(\theta) | \theta \in D_\theta\}, \tag{1}\]

with \(D_\theta\) the domain of the parameter space. The output of the model, \(\hat{y}(t|\theta)\), is obtained by applying the model \(\mathcal{M}(\theta)\) to the input \(u\).

The mean squared error, MSE, is introduced as

\[\text{MSE}(\theta) = \frac{1}{N} \sum_{t=1}^{N} (y(t) - \hat{y}(t|\theta))^2. \tag{2}\]

The coefficient-of-determination, \(R^2\), is a performance metric which is easy to interpret and can be related to the MSE as

\[R^2(\theta) = 1 - \frac{\text{MSE}(\theta)}{\frac{1}{N} \sum_{t=1}^{N} (y(t) - \hat{y})^2}. \tag{3}\]

with \(\hat{y}\) the mean value of \(y\) in the observed data.

In system identification, the optimal parameters \(\hat{\theta}\) and the corresponding optimal model \(\mathcal{M}(\hat{\theta})\) within the model class \(\mathcal{M}\) are sought. The optimum is expressed as

\[\hat{\theta} = \underset{\theta \in D_\theta}{\text{argmin}} \text{MSE}(\theta) \tag{4}\]

and can be found using the System Identification Toolbox in MATLAB (Ljung, 2023). The model can be validated by evaluating \(R^2\) and MSE for an unseen dataset, called the validation or test dataset.

A high MSE on the validation data means the model does not perform well in general, which can be due to

1. underfitting (bias error): \(\mathcal{M}\) is too restrictive and does not contain any model that represents the true system with sufficient accuracy;
2. overfitting (variance error): \(\mathcal{M}(\hat{\theta})\) was obtained by fitting not only the true system behaviour, but also the (stochastic) noise and disturbances, leading to higher MSE for validation data than for training data.

An ideal model class is general enough to accurately identify the true system dynamics without additional degrees of freedom in \(D_\theta\) that could be used to (falsely) identify noise and disturbances as part of the system dynamics.

To deal with the bias/variance trade-off problem, a regularization term can be added to Eq. (4) (Ljung, 2023):

\[\hat{\theta} = \underset{\theta \in D_\theta}{\text{argmin}} \text{MSE}(\theta) + \frac{1}{N} \lambda R(\theta). \tag{5}\]

\(L_2\)-Regularization, with \(R(\theta) = \|\theta\|_2^2\), is most commonly applied and penalizes large values of \(\theta\) to reduce the complexity of the model. \(L_1\)-Regularization, with \(R(\theta) = \|\theta\|_1\), can be used to obtain sparse or parsimonious models (Ohlsson, 2010).

System identification problems can be mathematically ill-posed, in which case the solution is not unique, i.e., there exist multiple models that achieve equally good performance. Available knowledge of the system's physical behaviour can then help to make \(\mathcal{M}\) smaller and to find a solution that agrees with this knowledge. In a grey-box approach, the model class \(\mathcal{M}\) is based on (partial) knowledge of the system's structure. Alternatively, constrained state-space identification methods can be used.

2.2. Preliminary-tested identification methods

Four established methods that use the concepts outlined above were implemented using the MATLAB System Identification Toolbox (Ljung, 2023) and applied to the MSW incineration identification problem. For the baseline performance, the MATLAB command n4sidi is used to find state-space models using the CVA, MOESP and SSARX subspace methods, selecting the model with the best performance on the training data MSE (Eq. (2)). To get a good bias/variance trade-off, the model

## Page 4

order that n4sid suggests based on the Hankel singular values of the model states is used.

Dai et al. (2024) introduce and discuss a widely applicable NLARX method that uses regularization-based feature selection to reduce the number of regressors. The method, which will be referred to as Dai2024, is implemented using a large library of linear candidate regressor functions. The model delays \((n_k)\) are estimated using delayest (using the MATLAB notation for ARX models). A five-point grid is used to find the best \(L_1\)-norm regularization parameter for the feature selection, evaluating the model performance on the MSE of the training data.

Apart from these two general methods, two methods in which (partial) system knowledge is used to restrict \(\mathcal{M}\) were tested. Simulation results with high-order models suggest that a so-called process model with up to three real poles and a time delay is a good structure for model class \(\mathcal{M}\), matching the physical behaviour of the plant (Alobaid et al., 2018; Magnanelli et al., 2020):

\[
G_\theta(s) = \frac{K_p e^{-sT_d}}{\prod_{i=1}^{3} 1 + sT_i} \quad \theta = [K_p \quad T_d \quad T_1 \quad T_2 \quad T_3].
\]

(6)

The domain of the time constants was limited to

\[
\forall i : T_i \leq T_{\text{max}} = 10^4 \text{ s},
\]

(7)

which was chosen as a time constant significantly larger than any dynamic effects that can be expected based on knowledge of the system. For a system with \(n\) inputs and a single output, the resulting model class is

\[
\mathcal{M} = \left\{ \left[ G_{\theta_1} \quad G_{\theta_2} \quad \ldots \quad G_{\theta_n} \right] \mid \theta = \left[ \theta_1 \quad \theta_2 \quad \ldots \quad \theta_n \right] \in D_\theta \right\}.
\]

(8)

This model structure is imposed in a grey-box method, which will be referred to as Grey, using \(L_2\)-regularization to avoid overfitting.

Finally, a constrained state-space PEM-identification method is tested. If detailed knowledge of the system is available, physically meaningful states can be defined and the structure of the state-space can be limited to reflect the system's physics. However, the physics underlying the MSW incinerator are high-order and complex (Alobaid et al., 2018; Magnanelli et al., 2020), and implementing them as a constrained state-space would be time-consuming and result in a high-complexity model. For a low-order model, it is possible to select the model order based on the Hankel singular values and apply constraints similar to those applied for the grey-box model. This method is called ConSS and is implemented by imposing the modal form of the state-space representation with additional constraints on the pole placement (limiting the poles to real values corresponding to the range for the time constants of the grey-box model).

In Appendix A, the method this paper introduces in the next section, SysID-HP, is benchmarked against the preliminary methods.

2.3. SysID-HP: System identification procedure with hyperparameter tuning

Because none of the preliminary-tested methods gave satisfactory results for the identification, either showing unphysical behaviour or poor performance (see discussion in Section 4 and Appendix A), an improved grey-box method with Hyperparameter Tuning using Bayesian Optimization was developed to refine the model structure and select optimal hyperparameters. The method is called SysID-HP in this paper. The goal of the method is to obtain parsimonious models that deal with the bias/variance trade-off problem effectively for the over-actuated disturbed MSW incineration system while respecting the available (partial) system knowledge. The resulting procedure should be easily applicable in industrial applications. The procedure should also stay close to the traditional system identification that is known by practitioners and results in interpretable models.

Without trying to give a full overview, some noteworthy studies and advancements in system identification that inspired this work are mentioned here. Regularization with various kernels is often applied, for example, by Khosravi, Iannelli, et al. (2020). Tacx, de Rozario, and Oomen (2021) have discussed model order selection in system identification, with a focus on robust control applications. Sena et al. (2021) have used Bayesian optimization to select the model order and the number of memory taps of a Volterra filter for the nonlinear system identification of optical transmitter filters. Kivits and Van den Hof (2019) have presented an undirected graph-based approach as an alternative to classical directional system identification. This approach can help to combine physical system knowledge with system identification and to select the correct inputs for system identification in the classical sense.

As basis for the model, the model class and cost function from the regularized grey-box method are used (Eqs. (5)–(8)). Note that the most complex structure corresponding with the available process knowledge is used to define \(\mathcal{M}\). The optimal model might not require the maximum allowed complexity of the model class. Additionally, sequential system identification, which aims to correctly attribute the system dynamics to the input signals by performing multiple consecutive stages of system identification, is applied. In the first stage, only a selection of inputs is used in order to identify the dominant dynamics. In the second stage, the already-identified parts remain unchanged and additional inputs are added to identify the residual dynamics, etc. This reduces the number of degrees of freedom at any time in the identification algorithm and has proven effective in reducing overfitting (Loos et al., 1996). In this work, three sequential stages are used.

The hyperparameters of the method, \(\eta\), are tuneable parameters which are set before the system identification is performed. These are listed below, with their allowed values indicated between brackets.

- For each available signal, the variable that decides whether to use the signal as model input (binary).
- For each selected input, the number of poles in Eq. (6) (integer in \([0, 3]\)).
- For each input, the stage number in which the input is considered for the first time (regarding the sequential system identification) (integer in \([0, 3]\)). Based on system knowledge, it is possible that some inputs are known to be responsible for a major part of the dominant dynamics. These inputs are set to be always part of the first stage.
- For each stage, the regularization parameter \(\lambda\) in Eq. (5) is a hyperparameter (real in \([0, 10^4]\)).

To find a low MSE on the validation data, hyperparameter tuning is performed. This means that the hyperparameters \(\eta\) are optimized in an outer optimization loop (the inner being the system identification) to find

\[\hat{\eta} = \underset{\eta \in D_\eta}{\text{argmin}} \quad J(\eta).\]

(9)

In this equation, \(D_\eta\) is the domain of \(\eta\), defined by the allowed values of each hyperparameter listed above. The procedure used to tune the hyperparameters is illustrated in Fig. 2 and described in the following.

A prerequisite for hyperparameter tuning in this context is a performance metric which reflects the model performance on unseen data. \(K\)-fold cross-validation is a popular method through which such metrics can be obtained (Arlot & Celisse, 2010). Given a set \(\mathcal{E}\) of \(N_E\) experiments that are available for system identification, divide the experiments into \(K\) groups or folds, each group \(k\) containing experiments \(\mathcal{E}_k\). For each fold \(k \in \mathcal{K} = \{1, \ldots, K\}\), find the optimal model \(\mathcal{M}(\hat{\theta}_k^\eta)\) with

\[\hat{\theta}_k^\eta = \underset{\theta \in D_\theta}{\text{argmin}} \quad \sum_{i \in \mathcal{E} \setminus \mathcal{E}_k} \text{MSE}(\theta | \eta) \bigg|_i,\]

(10)

in which \(\text{MSE}(\theta | \eta)\) is the evaluation of MSE for experiment \(i\) using parameters \(\theta\) and hyperparameters \(\eta\). The evaluation metric \(J(\eta)\) is defined as

\[J(\eta) = \frac{1}{N_E} \sum_{k \in \mathcal{K}} \sum_{i \in \mathcal{E}_k} \text{MSE}(\hat{\theta}_k^\eta | \eta) \bigg|_i.\]

(11)

## Page 5

Note that using \( K \)-fold cross-validation means that the optimization in Eq. (10) needs to be done \( K \) times, significantly increasing the evaluation time of the algorithm.

There are several methods for tuning hyperparameters, the most naive being grid search or random search, which test several sets of hyperparameters in a structured or random way. If the computational cost of the underlying optimization is small and the hyperparameter space \( D_{\eta} \) is low-dimensional with a limited domain, these approaches are suitable. The considered problem, a multi-input system identification procedure of a complex system, has an expensive optimization function and \( D_{\eta} \) is high-dimensional, with a large domain in some dimensions. This makes naive search algorithms inefficient. A more intelligent approach would use the already observed locations in \( D_{\eta} \) and the observations made, which can be summarized as \( D = \{(\eta, J(\eta))\} \), to determine the next \( \eta \) to evaluate.

Bayesian Optimization (BO) is a method that uses past observations to select the new observation point. It approaches the hyperparameter tuning task (9) as an optimization problem. BO has been successfully applied in related fields, such as controller tuning (Brunzema, Von Rohr, & Trimpe, 2022). In BO, the objective function \( J(\eta) \) is modelled as a Gaussian process (GP) \( \tilde{J}(\eta | D) \) with \( D \) the set of previous observation points and observed \( J(\eta) \) (Garnett, 2023). Based on the GP, an acquisition function \( \alpha \) is constructed, whose maximum dictates the next location in \( D_{\eta} \) to observe. The acquisition function contains a trade-off between exploiting regions of \( D_{\eta} \) in which the expected value of \( \tilde{J}(\eta | D) \) is low, so that \( J(\eta) \) is probably good, and exploring regions in which \( \tilde{J}(\eta | D) \) has high uncertainty, so that \( J(\eta) \) is possibly good. The BO algorithm is summarized in Algorithm 1.

Algorithm 1 Bayesian Optimization algorithm (Garnett, 2023).

Require: Initial dataset \( D \) can be empty  
1: \( \hat{J}_{\eta} \leftarrow \infty \)  
2: repeat  
3: Update GP \( \tilde{J} \) and acquisition function \( \alpha \)  
4: \( \eta \leftarrow \arg \max_{\eta \in D_{\eta}} \alpha (\eta' | D) \) get next location  
5: \( J_{\eta} \leftarrow J(\eta) \) observe location (Eq. (11))  
6: \( D \leftarrow D \cup \{(\eta, J_{\eta})\} \) update dataset  
7: if \( J_{\eta} < \hat{J}_{\eta} : (\hat{\eta}, \hat{J}_{\eta}) \leftarrow (\eta, J_{\eta}) \) update best location  
8: until termination condition \( \eta \) e.g. max iterations  
9: return \( \hat{\eta} \)

Although BO introduces an additional computational cost for the construction and evaluation of the Gaussian process and acquisition function, this cost is low compared to the cost to evaluate \( J \), so that the targeted search for \( \hat{\eta} \) is computationally less expensive than a naive search algorithm. By choosing a maximum number of 300 iterations as a termination condition, it was ensured that the process could be completed in under 10 h on a standard personal computer. The BO hyperparameter tuning is implemented using the bayesopt command in MATLAB, with the default ARD Matern 5/2 kernel for the Gaussian process and the 'Expected Improvement' acquisition function \( \alpha (\eta | D) \), which evaluates how much the optimization objective \( J \) is likely to improve if the next evaluation is done at \( \eta \) given \( D \) (The MathWorks Inc., 2023). The MATLAB implementation allows for evaluating additional constraint functions, for example, to check the feasibility of a solution. As a feasibility constraint, Eq. (7) was implemented; If the optimal model at the observation location has a pole with value \( T_{p,\text{max}} \), the observation location is marked as infeasible.

3. MSW incinerator model

The preliminary methods are used to develop what will be called Preliminary Models of the system, which are discussed in this section and revisited in Section 4, where some aspects are illustrated. Using SysID-HP, two models of the MSW grate incineration plant are created. The first one, called the Basic Model, applies the described system identification procedure with hyperparameter tuning (SysID-HP) a single time on the complete closed-loop system. The second model divides the system into multiple connected subsystems that represent parts of the process. Some of these subsystems are identified using SysID-HP, some make use of algebraic equations instead. The resulting model is called the Comprehensive Model as it offers more insight in the process by providing additional intermediate physical quantities as extra outputs. Because the goal of the models is low-order modelling for coordinated unit control purposes, all models focus on the steam load dynamics. The complete models are given in Appendix B.

3.1. Plant data and data preprocessing

Measurement data, including all signals discussed in the Introduction and given in Fig. 1, were available in 5 s resolution from a MSW plant in Europe with a rated steam capacity of 32.2 MW at 50 bar and 430 °C. A ten-day period was selected from the operational data. During these days, the plant varied its operating point in a daily rhythm, between a steam load of 90 to 100 % during the day and a part load of approximately 65 % during the night. Since the setpoint was changed manually by the plant operator, the exact transition between the regimes varied from day to day, sometimes consisting of a few large setpoint changes, sometimes of several small changes spread

## Page 6

over a large or a small time span. Minor changes to the \(\phi_{\text{difg}}^{O_2}\) setpoint (also operated manually) often occurred together with a change in the setpoint of the steam load. The dynamics associated with these \(\phi_{\text{difg}}^{O_2}\) setpoint changes could not be observed separately. Therefore, the \(\phi_{\text{difg}}^{O_2}\) setpoint is not considered as input in this work.

The frequent changes in the load setpoint make the data particularly suitable for testing the proposed system identification method. It should be noted that this operation method is not common for waste incineration plants, which, if sufficient waste is available and no regulatory restrictions apply, normally run continuously at full load. However, any waste incineration plants could ramp up and down the steam load, providing data similar to the available data. Also, the high-load parts of the start-up and shutdown processes can provide similar data if the auxiliary burners of the plant are not in operation.

Data standardization of the form

\[
x^* = \frac{x - \bar{x}}{\max(x) - \min(x)}
\]  

(12)

is used for all measurement signals. Not only does this compensate for offsets, it also maps all signals to a similar range, avoiding signals with a larger magnitude from dominating the MSE.

The dataset needs to be split into multiple experiments, which are assigned to two groups, the training data and the test data, in agreement with Fig. 2. The data is split and assigned as follows:

1. The data is split automatically based on the steam load setpoint, splitting 10 minutes before a major setpoint change, resulting in 27 experiments with sufficient excitation.
2. The experiments are randomly split in 20 training and 7 validation experiments.
3. For SysID-HP, the training experiments are randomly split into \(K = 5\) groups for cross-validation, so each group consists of 4 experiments.

The measurement of the position of the ram feeder, \(x_{\text{ram}}\), is transformed into a variable proportional to the volumetric fuel flow, \(\dot{V}_{\text{fuel}}\). The position of the ram varies periodically between far from and close to the grate. This movement is split into periods that begin when the ram feeder is at its farthest point from the grate at time \(t_i\). \(t_{i+1}\) is the next time such a minimum position is observed. The volumetric fuel flow can then be approximated from \(x_{\text{ram}}\) and the surface area of the ram, \(A_{\text{ram}}\), as

\[
\dot{V}_{\text{fuel}}(t) = A_{\text{ram}} \frac{\max_{t \in [t_i, t_{i+1}]} (x_{\text{ram}}(t)) - x_{\text{ram}}(t_i)}{t_{i+1} - t_i}
\]

\[
\forall t \in [t_i, t_{i+1}].
\]  

(13)

Because of the data standardization (Eq. (12)), it is not necessary to know \(A_{\text{ram}}\) to be able to use \(\dot{V}_{\text{fuel}}\). Due to the varying density of the waste, the identified correlation cannot be extended to the fuel mass flow. The reference plant has two parallel ram feeders, so \(\dot{V}_{\text{fuel}}\) is calculated for each ram feeder individually, and the average \(\dot{V}_{\text{fuel}}\) is used.

The steam load of the plant can be expressed as the mass flow rate, \(\dot{m}_s\), or the thermal power, \(\dot{Q}_s\). The two are related through

\[
\dot{Q}_s = \dot{m}_s (h_s - h_{\text{feedwater}}).
\]  

(14)

The thermal power formulation is used in this work, because it is more robust, as the nonlinear dependency of the water enthalpy on pressure and temperature is compensated. An additional advantage of using \(\dot{Q}_s\) instead of \(\dot{m}_s\) is the generalizability of the approach, as \(\dot{Q}_s\) will be less sensitive to changes in operating mode (for example, between plants which have sliding pressure and constant pressure mode).

### 3.2. Input-output configuration

The basis of the system to be identified is

\[
\dot{Q}_s = G (\dot{Q}_{s,SP}).
\]  

(15)

Based on process knowledge, variables that might influence the system are made available as system inputs, which the SysID-HP might choose to use. The fuel composition is known to be a disturbance with a strong effect on the steam load. Although not measured, information about the composition of the fuel on the grate is contained in the volumetric concentration measurements of the flue gas at the end of the boiler. The measured concentrations of \(CO_2\), \(H_2O\), and \(O_2\) are related to the combustion processes shortly before, and the \(H_2O\) measurement is also related to the fuel drying process. If steady-state conditions were present, these measurements, in combination with air flow measurements, could be used to determine the fuel composition (David, Bernhardt, Beckmann, Krein, & Vodegel, 2023). Dynamically, this is not possible. However, \(\phi_{\text{difg}}^{CO_2}\), \(\phi_{\text{wfg}}^{H_2O}\), and \(\phi_{\text{difg}}^{O_2}\) still contain additional information about the current combustion process, under the assumption that the transport time of the flue gas between the grate and the boiler end is small compared to the time span in which the fuel composition on the grate undergoes significant changes. This assumption is justified, considering that the residence time of the solids on the grate is typically between half an hour and one hour (Buekens, 2013). It is also known that the temperature of the preheated primary air \(T_{\text{pa}}\) has an effect on the fuel drying process and the steam load.

The resulting system to be identified is given as

\[
\dot{Q}_s = G (\dot{Q}_{s,SP}, T_{\text{pa}}, \phi_{\text{wfg}}^{H_2O}, \phi_{\text{difg}}^{CO_2}, \phi_{\text{difg}}^{O_2})
\]  

(16a)

\[
= G (\dot{Q}_{s,SP}, \delta),
\]  

(16b)

in which \(\delta\) summarizes the additional inputs.

As discussed in Section 1, the flue gas temperature \(T_{\text{fg}}\) needs to be sufficiently high to control the flue gas emissions. For unit control applications, it is a quantity that should be monitored, so Eq. (16) can be augmented to include it as an output. \(\dot{V}_{\text{pa}}\) and \(\dot{V}_{\text{sa}}\) can also be included as additional outputs. This results in the MIMO model

\[
[\dot{Q}_s, T_{\text{fg}}, \dot{V}_{\text{pa}}, \dot{V}_{\text{sa}}] = G (\dot{Q}_{s,SP}, \delta).
\]  

(17)

### 3.3. Preliminary models

Using the same training data as defined in Section 3.1, the preliminary methods are used to estimate Eq. (17). Because \(\dot{Q}_s\) is the main quantity of interest, the analysis of the models is done based on the MSE of \(\dot{Q}_s\) on the validation data. On this performance metric, \(n4sid\) obtained the highest score. With the MOESP subspace identification method, \(n4sid\) obtains \(R^2 = 87.6\%\) and \(89.5\%\) for \(\dot{Q}_s\) on the estimation and validation data, respectively. The other models found with the preliminary methods perform worse than \(n4sid\). The \(R^2\) for \(\dot{Q}_s\) obtained by these models are: \(Dai2024\): training \(70.6\%\), validation \(80.8\% - ConSS\): training \(70.4\%\), validation \(77.5\% - Grey\): training \(83.9\%\), validation \(85.6\%\).

All models have reasonable performance, and no model shows overfitting. However, the model with the best performance, \(n4sid\), does not respect the known dynamics of the system, as it shows non-minimum phase behaviour and an overshoot in the step response for a setpoint change of \(\dot{Q}_s\). This is illustrated and discussed in Section 4. The second-best model, Grey, does respect the physics of the system, but shows significantly lower performance than \(n4sid\).

### 3.4. Basic model

For the Basic Model, Eq. (16) is estimated using SysID-HP. The best hyperparameters found through the Bayesian Optimization hyperparameter tuning procedure were to use all 5 inputs in a single stage,

## Page 7

The figure shows the measured and predicted values of the basic model output with 95% confidence intervals for the measured and predicted values of the basic model output with 95% confidence intervals. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown in the second row. The measured values are shown in the first row, and the predicted values are shown

## Page 8

Table 1
Model performance metrics for n4sid, Grey, Basic and Comprehensive (Comp.) Model, as well as for the Comp. Subprocess Models. The MSE is given for the standardized variables (Eq. (12)).

| Estimation | Validation |
|------------|------------|
| MSE [-]    | R² [%]    |
| n4sid      | 4.08·10⁻³ |
| Grey       | 5.09·10⁻³ |
| Basic      | 2.46·10⁻³ |
| Comp.      | 3.96·10⁻³ |
| \(\bar{V}_{pa}\) | 3.69·10⁻³ |
| \(\bar{V}_{sa}\) | 3.84·10⁻³ |
| \(T_{fg}\)   | 3.81·10⁻³ |
| \(Q_s\)    | 2.72·10⁻³ |

Model performance metrics for the Subprocess Models, as well as for the Basic and complete Comprehensive Model (the complete configuration shown in Fig. 4), and the two best performing preliminary-tested models are shown in Table 1. It is seen that the Comprehensive Model is slightly inferior to the Basic Model with respect to performance on \(Q_s\), though it provides additional outputs that the Basic Model does not have. The Comprehensive Model obtains similar performance as n4sid, when factoring out that n4sid violates the dynamics underlying the system (see Section 4). The Subprocess identification works well considering the complexity of the process and disturbance influences. The overall high \(R^2\) and low MSE indicate that there is no underfitting. The small differences in performance between the training and the test data indicate that there is no overfitting either.

The first and second subprocess identifications perform the worst and have the largest performance differences between estimation and validation. This can be explained by the strong nonlinearities in these processes that contain the incineration processes and controller. The steam generator subprocess is less complex. This is reflected in better performance of the identified system. It is remarkable that the performance of the complete comprehensive model is similarly good as the last subprocess. This can be explained by the low-pass behaviour of the last subprocess. Thanks to the inertia of the steam generator, fast fluctuations or inaccuracies of the previous subprocesses are smoothed out.

The performance of the Comprehensive Model subprocesses is also illustrated for one validation experiment in Fig. 5. It is clear that the models capture the main dynamics of each of the subprocesses. Nevertheless, the influence of disturbances on the system is significant. For example, in \(\bar{V}_{pa}\), large deviations between the model and measurement are seen between \(t = 11 \text{h}\) and \(13 \text{h}\), where periodic disturbances occur that probably stem from soot blowing, which cannot be described by the model. However, the measurements largely fall into the 95% confidence interval of the models.

The furnace temperature and steam load, shown in Fig. 5, have significantly smaller confidence intervals than the air flow models, also encompassing most of the measurements. This shows that the identification procedure works excellently for the identified processes: both the model prediction and the confidence interval are meaningful for unseen validation (i.e., test) data. It can also be seen that some fast dynamics are captured, which is thanks to the additional inputs considered in the identification procedure.

## Page 9

model's step response does not correspond with expert knowledge and results from high-order models, such as the step responses presented by Magnanelli et al. (2020) using a first-principle finite-element model. The n4sid step response shows non-minimum phase behaviour going down to 98.8% of the initial value and an overshoot going up to 102% of the final value. Both of these behaviours are not expected and do not show in Magnanelli's model. It is possible for a model with incorrect dynamics to perform well in terms of MSE and \(R^2\), because not all dynamics are sufficiently excited, or the dynamics are being masked by noise, resulting in an ill-posed problem.

The SysID-HP models show the expected step behaviour, including the characteristic slow response, typical for grate-firing, because of the long fuel conversion times on the grate (Bauer et al., 2010). This is a feature of the grey-box structure that was used to incorporate system knowledge. Grey shows similar step responses, but performs worse than the SysID-HP methods in terms of MSE and \(R^2\).

The consistent performance and results of the Basic Model and the Comprehensive Model are positive and indicate that the Basic Model should be used if only the steam load output is required. The Comprehensive Model is more complex to create, but offers additional outputs which match the measured variables well for validation data. Depending on the specific control application, the additional outputs can be useful, e.g. for monitoring the flue gas temperature while a model-based controller plans an operating schedule.

5. Final remarks

The proposed system identification method with hyperparameter tuning successfully combines system identification with multiple methods that find their origin in machine learning: cross-validation, regularization and Bayesian optimization. Using the method, it is possible to identify the closed-loop dynamics of grate-fired municipal solid waste (MSW) incineration plants, which are known for their heavy disturbances resulting from the fluctuating fuel composition. When evaluating both performance metrics and agreement with known system physics, the method performs better than traditional subspace identification methods, constrained state-space identification, a recently-developed ARX-based method with \(L_1\)-regularization, and traditional grey-box identification, both for the MSW incinerator modelling and a numerical benchmark in which limited knowledge of the model structure was assumed. This implies that the same method could be used for the identification of other processes or systems with partially known dynamics. The combination of sequential system identification with Bayesian optimization could be particularly useful for the closed-loop identification of over-actuated systems.

To the best of the authors' knowledge, for the first time in the literature, multiple flue gas composition measurements have been used as additional model inputs to improve the model quality. The combination of the system identification method with physics-based knowledge to yield additional outputs, as was done for the Comprehensive Model, did not improve, nor deteriorate, the model performance. The advantage of the Comprehensive Model over the Basic Model is therefore limited to the availability of additional model outputs, which must be weighted against the additional modelling effort.

The system identification in this work focused on the dynamics of the steam load in a closed-loop identification procedure. The method can be extended to include, e.g., the dynamics of oxygen setpoint changes, if the appropriate data is available.

The presented method can be easily applied to industrial MSW grate incineration plants to obtain a low-order closed-loop system model, which cannot be achieved by any literature approach known to the authors. The models can be used as part of unit control schemes, allowing for a more flexible operation of MSW incineration plants, adapted to the needs of the power system.

Another possible application is the evaluation of the current condition of existing incineration plants: models could be created for

Fig. 6. Validation results showing the normalized steam load setpoint, corresponding measurement and the output of n4sid, the Basic, and the complete Comprehensive Model (validation experiment 1/7).

Fig. 7. Simulated step on the steam load setpoint with constant additional inputs \(\delta\). Top: Steam load setpoint and model responses. Bottom: other outputs of the Comprehensive Model.

4. Model comparison and discussion

The SysID-HP models are successful in predicting their respective outputs and give meaningful confidence intervals, as seen in Table 1, Figs. 3 and 5.

Validation results of n4sid (the best performing preliminary model), the Basic and Comprehensive Model are shown in Fig. 6 for one of the validation experiments, together with the setpoint and measurement of the steam load. All models agree well with the measurement data and give similar results, both at times with major setpoint changes and times when disturbances dominate the dynamic behaviour. The similar performance reflects the results from Table 1, where the average performance results are shown for all the training and validation experiments are shown.

The results of a simulated step in the steam load setpoint are shown in Fig. 7. Here, the problem with n4sid becomes clear, as this model's step response does not correspond with expert knowledge and results from high-order models, such as the step responses presented by Magnanelli et al. (2020) using a first-principle finite-element model. The n4sid step response shows non-minimum phase behaviour going down to 98.8% of the initial value and an overshoot going up to 102% of the final value. Both of these behaviours are not expected and do not show in Magnanelli's model. It is possible for a model with incorrect dynamics to perform well in terms of MSE and \(R^2\), because not all dynamics are sufficiently excited, or the dynamics are being masked by noise, resulting in an ill-posed problem.

The SysID-HP models show the expected step behaviour, including the characteristic slow response, typical for grate-firing, because of the long fuel conversion times on the grate (Bauer et al., 2010). This is a feature of the grey-box structure that was used to incorporate system knowledge. Grey shows similar step responses, but performs worse than the SysID-HP methods in terms of MSE and \(R^2\).

The consistent performance and results of the Basic Model and the Comprehensive Model are positive and indicate that the Basic Model should be used if only the steam load output is required. The Comprehensive Model is more complex to create, but offers additional outputs which match the measured variables well for validation data. Depending on the specific control application, the additional outputs can be useful, e.g. for monitoring the flue gas temperature while a model-based controller plans an operating schedule.

5. Final remarks

The proposed system identification method with hyperparameter tuning successfully combines system identification with multiple methods that find their origin in machine learning: cross-validation, regularization and Bayesian optimization. Using the method, it is possible to identify the closed-loop dynamics of grate-fired municipal solid waste (MSW) incineration plants, which are known for their heavy disturbances resulting from the fluctuating fuel composition. When evaluating both performance metrics and agreement with known system physics, the method performs better than traditional subspace identification methods, constrained state-space identification, a recently-developed ARX-based method with \(L_1\)-regularization, and traditional grey-box identification, both for the MSW incinerator modelling and a numerical benchmark in which limited knowledge of the model structure was assumed. This implies that the same method could be used for the identification of other processes or systems with partially known dynamics. The combination of sequential system identification with Bayesian optimization could be particularly useful for the closed-loop identification of over-actuated systems.

To the best of the authors' knowledge, for the first time in the literature, multiple flue gas composition measurements have been used as additional model inputs to improve the model quality. The combination of the system identification method with physics-based knowledge to yield additional outputs, as was done for the Comprehensive Model, did not improve, nor deteriorate, the model performance. The advantage of the Comprehensive Model over the Basic Model is therefore limited to the availability of additional model outputs, which must be weighted against the additional modelling effort.

The system identification in this work focused on the dynamics of the steam load in a closed-loop identification procedure. The method can be extended to include, e.g., the dynamics of oxygen setpoint changes, if the appropriate data is available.

The presented method can be easily applied to industrial MSW grate incineration plants to obtain a low-order closed-loop system model, which cannot be achieved by any literature approach known to the authors. The models can be used as part of unit control schemes, allowing for a more flexible operation of MSW incineration plants, adapted to the needs of the power system.

Another possible application is the evaluation of the current condition of existing incineration plants: models could be created for

## Page 10

different plants, and by using the model responses and confidence intervals, experts could evaluate whether a plant could profit from different operating methods, maintenance, or a retrofit, e.g., when observing exceptionally slow dynamics or large confidence intervals. The developed models, which were created in order to evaluate the method, are disclosed in Appendix B and can also be used for further research, the development of unit control schemes, the qualitative assessment of the influence of fuel variations on process outputs, or the combination with steam cycle models such as Lips and Lens (2022).

**CRediT authorship contribution statement**

Johannes Lips: Writing – original draft, Validation, Methodology, Conceptualization. Stefan DeYoung: Writing – review & editing, Data curation. Max Schönsteiner: Writing – review & editing, Data curation. Hendrik Lens: Writing – review & editing, Supervision.

**Declaration of competing interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

**Acknowledgements**

This research is part of the project “CHP 4.0 – Regional combined heat and power plants in a changing energy system”. It is funded by the German Federal Ministry for Economic Affairs and Climate Action, Germany under grant number FKZ 03EE5031 E.

**Appendix A. Benchmarking SysID-HP against competing techniques**

In this appendix, SysID-HP and the methods introduced in Section 2.2 (n4sid, Dai2d24, Grey, ConSS) are benchmarked using a numerical example. Because the true system is known, it is possible to evaluate how well the identified parameters correspond with the true system parameters. This is not possible for the MSW grate incineration system. The MATLAB System Identification Toolbox is used for implementing the algorithms (Ljung, 2023).

The setup of the example is inspired by the example presented in Khosravi, Yin, et al. (2020). The system to be identified is:

\[
Y = G_1 U_1 + G_2 U_2, \tag{A.1}
\]

\[
G_1(s) = \frac{K_1 e^{-sT_{d1}}}{1 + sT_1} \tag{A.2}
\]

\[
G_2(s) = K_2 \tag{A.3}
\]

with parameters \( K_1 = 1 \), \( T_{d1} = 20 \, \text{s} \), \( T_1 = 10 \, \text{s} \), \( K_2 = 0 \). The inputs are Gaussian with \( u_1(t) \sim \mathcal{N}(0,1) \) and \( u_2(t) \sim \mathcal{N}(0,1) \). The length of the identification data is \( 100 \, \text{s} \) and the sampling frequency is \( 1 \, \text{Hz} \). Gaussian noise of three different levels (\( \sigma^2 = 0.001, 0.01, 0.1 \)) is added to the system output. At each noise level, 50 trials, each consisting of 10 noise realizations, are sampled. For each trial, all identification procedures are performed on an estimation data set that contains 8 of the 10 realizations, the average MSE of the 2 validation realizations is used as a performance metric for the trial.

The n4sid and Dai2d24 methods do not take system knowledge into account and are implemented as described in Section 2.2. For Grey and SysID-HP, a model structure as given by Eqs. (6) and (8) is used, assuming that only partial knowledge about the system structure is available. For SysID-HP, a single stage, 2-fold CV, and \( \lambda \in [0, 10^{-9}] \) are used. SysID-HP is terminated after 15 runs. For ConSS, constraints to limit the poles to be real and stable are applied.

Table A.1 contains the average MSE over all trials with the same noise level. It is seen that SysID-HP outperforms the other methods for all three noise levels. Dai2d24 and Grey can model the system's time delay, resulting in better performance than n4sid and ConSS. The sparsification in Dai2d24 removes the majority of available regressors, leaving on average 16 (\( \sigma^2 = 0.001 \)) to 19 regressors (\( \sigma^2 = 0.1 \)). In Fig. A.1, the identified parameters are shown for Grey and SysID-HP for \( \sigma^2 = 0.001 \), with a grey-dotted line indicating the true parameter value. The dominant-pole approximation is used for the \( T_1 \) plot. The parameters estimated by SysID-HP are accurate, with very small interquartile range, showing that the method consistently performs well, unlike Grey. This analysis also holds for higher noise levels.

**Appendix B. Identified incinerator models**

All models are identified using standardized variables (Eq. (12)), which require scaling and an offset. For easier use in independent research, the full models are given below using offset-normalized variables as in- and outputs. As before, normalized variables have a typical regular range is [0, 1]. For concentrations, \( 100\% \) is taken as normalization reference. As concentrations of \( \text{CO}_2 \), \( \text{O}_2 \), and \( \text{H}_2\text{O} \) are normally one order of magnitude smaller than \( 100\% \), the gains associated with these inputs are sometimes high, without this indicating a major influence of this input on the output. A list of variables, offsets and reference values as used in this work is given in Table B.2. The in-/ output \( x^* \) of the system relates to the normalized variable \( x \) as

\[
x^* = x - \lambda_c. \tag{B.1}
\]

The transformation between \( x^* \) and \( x \) needs to be done before and after applying the model. Inputs that were available for the SysID-HP procedure, but not selected as part of the final model, are not included in the model description given in the following. Although dead times \( T_d \) were possible in the model structure (6), any identified delays were negligible compared with the governing system dynamics, and they are left out in the model descriptions, i.e. \( T_d = 0 \), resulting in fully linear models.

**B.1. Basic model**

The Basic Model takes the form

\[
Y = GU, \tag{B.2}
\]

with

\[
y = \hat{Q}_s,
\]

## Page 11

Table B.2 Model variables, offsets, reference values and units.  

<table>VariableOffset ΔcReferenceUnitsQc0.81758132.2MWVpa0.7815643.95·104N m3/hVsa0.8570331.76·104N m3/hTpa1.029000120°CTig0.944238880°Cmfg0.80281823kg/sI0.7580522.02·104K kg/sQd, CO20.078830100%Qd, H2O0.112913100%Qw, wfg0.144002100%</table>  

\[u = \left[Q_{\mathrm{s,SP}}T_{\mathrm{pa}}Q_{\mathrm{wfg}}^H_2OQ_{\mathrm{dfg}}^O_2Q_{\mathrm{dfg}}^T\right]^T,\] \[G(s) = \left[ \begin{array}{ll}0.98703 0.082006 0.01116\\ 1525.2s + 1 38.561s + 1 (566.98s + 1)^2\\ -0.7977 -1.4063\\ (7635.1s + 1)^2 320.17s + 1 \end{array} \right].\]  

### B.2. Comprehensive model  

The subprocesses of the Comprehensive Model take the same form as the Basic Model. The primary air volumetric flow model is given by:  

\[y = V_{\mathrm{pa}},\] \[u = \left[Q_{\mathrm{s,SP}}T_{\mathrm{pa}}Q_{\mathrm{wfg}}^H_2OQ_{\mathrm{dfg}}^O_2Q_{\mathrm{dfg}}^T\right]^T,\] \[G(s) = \left[ \begin{array}{ll}0.68754 0.33679 0.89669\\ 799.67s + 1 4025.5s + 1 836.38s + 1\\ -0.75509 -0.79057\\ (4686.5s + 1)^2 5182s + 1 \end{array} \right].\]  

The secondary air volumetric flow model is given by:  

\[y = V_{\mathrm{sa}},\] \[u = \left[Q_{\mathrm{s,SP}}Q_{\mathrm{wfg}}^H_2OQ_{\mathrm{dfg}}^O_2Q_{\mathrm{dfg}}^T\right]^T,\] \[G(s) = \left[ \begin{array}{ll}0.83353 -0.17113 -1.4383 -1.271\\ 830.16s + 1 96.153s + 1 (8367.7s + 1)^2 \end{array} \right].\]  

The flue gas temperature model is given by:  

\[y = T_{\mathrm{fg}},\] \[u = \left[V_{\mathrm{pa}}V_{\mathrm{sa}}Q_{\mathrm{s,SP}}Q_{\mathrm{wfg}}^H_2O\right]^T,\] \[G(s) = \left[ \begin{array}{ll}0.057537 (6113s + 1)(4262.9s + 1) 0.34828\\ (6113s + 1)(4262.9s + 1) (213.55s + 1)(3.638s + 1) 0.041691 \end{array} \right].\]  

The flue gas mass flow model is analytically described in Eq. (22). The product of flue gas temperature and mass flow, \(I\) , is defined in Eq. (23) and used as input for the steam generator model. The identified steam generator model is given by:  

\[y = \dot{Q}_{\mathrm{s}},\] \[u = \left[I\dot{m}_{\mathrm{fg}}T_{\mathrm{fg}}\right]^T,\] \[G(s) = \left[ \begin{array}{ll}0.81495 0.14197 0.67983\\ (189.63s + 1)(181.22s + 1) 9479.9s + 1 30.29s + 1 \end{array} \right].\]  

## References  

Alobaid, F., Al-Maliki, W. A. K., Lanz, T., Haaf, M., Brachthäuser, A., Epple, B., et al. (2018). Dynamic simulation of a municipal solid waste incinerator. Energy, 149, 230- 249. http://dx.doi.org/10.1016/j.energy.2018.01.170. Arlot, S., & Celisse, A. (2010). A survey of cross-validation procedures for model selection. Statistics Surveys, 4, 40- 79. http://dx.doi.org/10.1214/09-SS054.  

Bauer, R., Gölles, M., Brunner, T., Dourdoumas, N., & Obernberger, I. (2010). Modelling of grate combustion in a medium scale biomass furnace for control purposes. Biomass and Bioenergy, 34(4), 417- 427. http://dx.doi.org/10.1016/j.biombioe.2009.12.005.  

Beckmann, M., Horeni, M., Metschke, J., Krüger, J., Papa, G., Englmaier, L., et al. (2005). Possibilities of process optimization in municipal solid waste incineration plants by an online balancing program. In Proceedings of the international conference on incineration and thermal treatment technologies.  

Brunzema, P., Von Rohr, A., & Trimepe, S. (2022). On controller tuning with time-varying Bayesian optimization. In 2022 IEEE 61st conference on decision and control (pp. 4046- 4052). http://dx.doi.org/10.1109/CDC51059.2022.9992649.  

Buekens, A. (2013). Incineration technologies. Springer briefs in applied sciences and technology, New York, NY: Springer New York, http://dx.doi.org/10.1007/978- 1- 4614- 5752- 7.  

Dai, T., Aljanadeh, K., Chen, R., Singh, R., Stothert, A., & Ljung, L. (2024). Deep learning of dynamic systems using system identification toolbox™. http://dx.doi.org/10.13140/RG.2.2.29127.47527.  

David, A., Bernhardt, D., Beckmann, M., Krein, A., & Vodegel, S. (2023). Determination of the fuel composition during operation to optimise the combustion behaviour. Fuel, 343, Article 127903. http://dx.doi.org/10.1016/j.fuel.2023.127903.  

Garnett, R. (2023). Bayesian optimization. Cambridge University Press.  

Khosravi, M., Iannelli, A., Yin, M., Parsi, A., & Smith, R. S. (2020). Regularized system identification. IFAC-PapersOnLine, 53(2), 406- 411. http://dx.doi.org/10.1016/j.ifacol.2020.12.200.  

Khosravi, M., Yin, M., Iannelli, A., Parsi, A., & Smith, R. S. (2020). Low-complexity identification by sparse hyperparameter estimation. IFAC-PapersOnLine, 53(2), 412- 417. http://dx.doi.org/10.1016/j.ifacol.2020.12.207.  

Kivits, E. L., & Van den Hof, P. M. (2019). A dynamic network approach to identification of physical systems. In 2019 IEEE 58th conference on decision and control (pp. 4533- 4538). http://dx.doi.org/10.1109/CDC40024.2019.9030041.  

Kortela, J., & Jamsa- Jounela, S.- L. (2015). Fault- tolerant model predictive control (FTMPC) for the BioGrate boiler. In 2015 IEEE 20th conference on emerging technologies & factory automation (pp. 1- 6). IEEE, http://dx.doi.org/10.1109/ETFA.2015.7301478.  

Leskens, M., Van Kessel, L., & Van den Hof, P. (2002). MIMO closed- loop identification of an MSW incinerator. Control Engineering Practice, 10(3), 315- 

