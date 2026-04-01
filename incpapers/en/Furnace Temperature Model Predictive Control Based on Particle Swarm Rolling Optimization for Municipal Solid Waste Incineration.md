## Page 1

Article

Furnace Temperature Model Predictive Control Based on Particle Swarm Rolling Optimization for Municipal Solid Waste Incineration

Hao Tian 1,2, Jian Tang 1,2,* and Tianzheng Wang 1,2

1 School of Information Science and Technology, Beijing University of Technology, Beijing 100124, China; tianh@emails.bjut.edu.cn (H.T.); wangtz@emails.bjut.edu.cn (T.W.)
2 Beijing Laboratory of Smart Environmental Protection, Beijing 100124, China
* Correspondence: freeflytang@bjut.edu.cn or freeflytang@126.com

Abstract: Precise control of furnace temperature (FT) is crucial for the stable, efficient operation and pollution control of the municipal solid waste incineration (MSWI) process. To address the inherent nonlinearity and uncertainty of the incineration process, a FT control strategy is proposed. Firstly, by analyzing the process characteristics of the MSWI process in terms of FT control, the secondary air flow is selected as the manipulated variable to control the FT. Secondly, an FT prediction model based on the Interval Type-2 Fuzzy Broad Learning System (IT2FBLS) is developed, incorporating online parameter learning and structural learning algorithms to enhance prediction accuracy. Next, particle swarm rolling optimization (PSRO) is used to solve the optimal control law sequence to ensure optimization efficiency. Finally, the stability of the proposed method is validated using Lyapunov theory, confirming the controller’s reliability in practical applications. Experiments based on actual operational data confirm the method’s effectiveness.

Keywords: municipal solid waste incineration (MSWI); furnace temperature (FT); model predictive control (MPC); interval type-2 fuzzy broad learning system (IT2FBLS); particle swarm rolling optimization (PSRO)

check for updates

Citation: Tian, H.; Tang, J.; Wang, T. Furnace Temperature Model Predictive Control Based on Particle Swarm Rolling Optimization for Municipal Solid Waste Incineration. Sustainability 2024, 16, 7670. https://doi.org/10.3390/su16177670

Academic Editor: Dimitrios Komilis

Received: 15 July 2024
Revised: 16 August 2024
Accepted: 29 August 2024
Published: 4 September 2024

Copyright: © 2024 by the authors. Licensee MDPI, Basel, Switzerland. This article is an open access article distributed under the terms and conditions of the Creative Commons Attribution (CC BY) license (https://creativecommons.org/licenses/by/4.0/).

1. Introduction

Rapid urbanization and increasing consumption levels have led to a significant accumulation of municipal solid waste (MSW) [1], posing serious threats to environmental protection and human health. Improper management of MSW, which contains toxic substances, flammable materials, and large amounts of organic matter, can result in soil, water, and air pollution, endangering ecological balance and safety [2]. In densely populated developing countries like China, the challenge of MSW treatment and disposal is even more pronounced [3]. MSW Incineration (MSWI) technology is crucial for advancing renewable energy recycling, sustainable development, and environmental protection in cities worldwide. It has been widely adopted by developed countries such as in the US, Europe, and Japan [4,5]. However, due to the variability in MSW composition in developing countries like China, which introduces uncertainty into the incineration process, on-site control technology in MSWI plants still largely relies on manual control by field experts, despite the long-term industrial application and localization of automatic combustion control systems imported from developed countries [3,6]. Therefore, there is a current research focus on combining practical experience to develop large-scale, integrated, and intelligent MSWI control systems with localized MSW characteristics. The goal is to optimize the incineration process using efficient intelligent control technology to achieve sustainable, low-carbon, and harmless development [3].

The effective control of furnace temperature (FT) is critical for the MSWI process. Proper FT control ensures complete combustion, improves energy efficiency, and reduces

## Page 2

harmful gas emissions and waste residuals, minimizing environmental impact [7]. Current research on intelligent FT control primarily focuses on fuzzy neural network (FNN) controllers. For instance, Tian et al. [8] designed a self-organizing FNN controller based on a growth-deletion-merging mechanism. Ding et al. [9] designed a self-organizing FNN controller based on multi-task learning. Ding et al. [10–12] and He et al. [13] developed various event-triggered mechanisms for FNN controllers to enhance the efficiency of controller updates. Furthermore, to address the strong uncertainty in the MSWI process, Tang et al. [14] designed an Interval Type-2 FNN (IT2FNN) controller, which improves uncertainty handling through re-fuzzification of membership functions, and its effectiveness was demonstrated through simulations with real industrial data. While fuzzy neural controllers integrate the benefits of fuzzy logic and neural networks to manage system nonlinearity and uncertainty, they still require accurate system models and often rely on trial and error to determine control rules, which can lead to incomplete or inaccurate rules and necessitates further performance improvement.

Model predictive control (MPC), a sophisticated control algorithm, predicts future dynamic changes in complex industrial processes by constructing a predictive model and optimizing future control actions based on this model. MPC accounts for both dynamic characteristics and constraints, providing optimal control actions within a finite time domain [15,16]. By considering both current and future states, MPC responds effectively to system changes, offering advantages in control performance and accuracy. MPC has been extensively studied for complex industrial processes. For example, Han et al. [17] proposed an MPC based on a self-organizing Radial Basis Function Neural Network (RBFNN) for controlling the dissolved oxygen concentration in municipal wastewater treatment processes, predicting future dynamic changes through the RBFNN. Xie et al. [18] proposed an adaptive MPC based on neuron adaptive splitting and merging RBFNN and applied it to the control of the iron removal process in a wet zinc smelting plant. For the MSWI process, Qiao et al. [19] proposed an event-triggered adaptive MPC strategy for flue gas oxygen content control using a time-based gradient descent method to update model parameters online to address uncertainty. Sun et al. [20] used a self-organizing dual long short-term memory neural network to construct a compact model of flue gas oxygen content, developing an MPC strategy. Meng et al. [21] constructed a self-organizing FNN based on a self-organizing addition-deletion mechanism and the LM algorithm, obtaining a predictive model with a simplified structure and high prediction accuracy. Tang et al. [22] designed an IT2FNN predictive model with online parameter learning and self-organizing mechanisms and developed an MPC control strategy for FT based on this model. These applications demonstrate MPC’s effectiveness in managing process dynamics and complexity.

MPC solves control laws through rolling optimization, adjusting system behavior in each control cycle. While gradient descent methods have achieved good control results, they may encounter local optima or slow convergence in highly nonlinear systems [23]. The particle swarm optimization (PSO) algorithm, known for its global optimization capability and fast convergence, has been applied to MPC rolling optimization. For example, Yan et al. [24] proposed a nonlinear NOx emission prediction model with an improved random configuration network and used PSO for constraint backstepping optimization. Feng et al. [25] developed a parameter-adaptive PSO algorithm for optimizing control laws in rolling mills. These studies show that PSO-based rolling optimization outperforms gradient-based methods. However, research on applying PSO to FT control in MSWI is limited.

Given that MPC’s effectiveness relies on the predictive model’s accuracy and robustness [26], neural networks are often used for this purpose but are constrained by their depth [27,28]. Shallow networks may underperform in complex process modeling, while deep networks may become too complex, affecting real-time performance. To address this, Chen et al. [29] designed a broad learning system (BLS) based on the random vector functional link neural network, training parameters using a ridge regression pseudo-inverse

## Page 3

algorithm [30]. This approach saves computational resources and shortens model training time while improving model performance. BLS has been widely applied in data-driven modeling, text classification, and computer vision [31–33]. To further enhance network generalization and feature extraction capabilities, Feng et al. [34] combined BLS and FNN [35] to design a fuzzy BLS (FBLS), replacing the feature nodes of BLS with FNN subsystems. However, the deterministic membership degree of FBLS makes it difficult to achieve good predictive performance under strong uncertainties. To address this, Han et al. [36] proposed IT2FBLS, which showed enhanced identification and uncertainty handling capabilities for nonlinear systems in experimental results. Liu et al. [37] designed an IT2FBLS-based sludge self-healing controller, identifying system fault conditions to accurately extract fault features and designing adaptive expansion strategies to improve the fitting accuracy and robustness of IT2FBLS. Experimental results validated its effectiveness.

In summary, this article presents an MPC strategy for managing FT in the MSWI process, utilizing particle swarm rolling optimization (PSRO). The strategy involves the following steps: first, describe the MSWI process technology for FT control and examine its control characteristics. Next, develop an FT prediction model using IT2FBLS to forecast future FTs. Then, apply PSRO to determine the optimal sequence of control actions to enhance accuracy. Finally, assess the convergence of the PSRO process using the Lyapunov method. Simulations using actual MSWI process data confirmed the effectiveness of the proposed strategy.

Through a literature review, it was found that MPC has been applied to FT control in the MSWI process. However, in existing FT control research, the application of meta-heuristic algorithms to MPC has not been reported. Therefore, the purpose of this study was to investigate an intelligent control method suitable for FT control in the MSWI field. The main innovations of this method are as follows: (1) IT2FBLS is used to construct a prediction model for FT control to improve accuracy and overcome process uncertainty; (2) the PSO algorithm is applied to the rolling optimization process of MPC to design a control-oriented PSRO strategy; (3) the convergence of the proposed control strategy is analyzed to ensure the theoretical foundation of the algorithm.

2. Problem Formulation

2.1. Overview and Characteristic Analysis of the MSWI Process in Terms of FT Control

In the grate furnace used in the MSWI process, MSW is fed into the incinerator by a grab and undergoes drying, combustion, and burnout stages. These processes are supported by combustion air, high-temperature radiation, and heating. During incineration, the organic matter in the MSW is gasified and pyrolyzed, releasing heat and destroying pathogenic organisms such as viruses and bacteria. The entire process is divided into six subsystems: solid waste fermentation, solid waste combustion, waste heat exchange, steam power generation, flue gas cleaning, and flue gas emission, as shown in Figure 1.

As shown in Figure 1, the MSWI process flow is as follows:

MSW is delivered to the plant by compactor collection vehicles, weighed at a weigh-bridge, and unloaded into the deposit pool from the platform. In the pool, the MSW is thoroughly crushed, mixed, and stacked using a crane grab, allowing for microorganisms to ferment and naturally dehydrate the waste [38]. This fermentation process, which usually takes 5–7 days, increases the calorific value of the solid portion by about 30%. The grab then lifts the fermented MSW and transfers it to the hopper [39], where it slides into the chute and is fed into the incinerator. The MSW is dried by the furnace’s heat radiation and the preheated primary air before entering the combustion stage. During combustion, air is added to provide the necessary oxygen, and in some cases, other media may assist. After several hours of high-temperature combustion, the combustible components are fully burned, generating heat, while the non-combustible ash is pushed out of the furnace by the burnout grate. The high-temperature flue gas produced from MSW combustion passes through various boiler heating surfaces, where it is absorbed and cooled. Toxic substances and heavy metals in the flue gas are treated through denitrification [40], desulfurization,

## Page 4

dust removal, and ash collection, converting them into non-toxic, harmless gases that meet environmental standards and are released into the atmosphere through a chimney by an induced draft fan [41]. Meanwhile, deionized water in the waste heat boiler absorbs the heat generated by incineration, converting it into high-temperature steam. This steam expands to generate power, driving the turbine and generator to produce electricity.

The primary objective of the MSWI process is to safely treat MSW, with power generation or heat production serving as secondary goals. Typically, the power output of the steam turbine generator in an MSWI plant is synchronized with the incinerator’s operation, and the external power grid does not impose restrictions on power dispatching. Consequently, the main goal of the MSWI process’s automatic control system is to ensure stable MSW combustion, maintain consistent boiler steam production, minimize the loss on ignition of slag, and reduce pollutant emissions as much as possible.

FT is directly influenced by the solid waste combustion process. During this process, MSW is mechanically fed onto the grate, where it undergoes drying, combustion, and burnout as it moves along the grate, eventually transforming into ash and high-temperature flue gas. Primary air is introduced from beneath the grate to supply oxygen for combustion, while secondary air is injected above the flame to provide oxygen for redox reactions in the flue gas and to enhance turbulence within the furnace. This makes the MSWI process an “air and material distribution” system, with key manipulated variables being primary air flow, secondary air flow, and grate speed.

Through analysis and insights from operational engineers at the MSWI plant [42], five key variables were identified as critical to influencing FT: primary air flow, secondary air flow, the average speed of the feeder, the average speed of the drying grate, and urea injection flow—the latter being used to lower pollutant concentrations within the incinerator. These five inputs formed the basis of the controlled object model for FT, from which the manipulated variable (MV) was chosen. Pearson correlation coefficient (PCC) values between these variables and FT were calculated using specific operational data from the plant, with detailed results available in [14].

Among the variables considered, aqueous ammonia showed the highest PCC value with FT, followed by secondary air flow. However, the reliance on aqueous ammonia stems from differences in control technologies between Chinese MSWI plants and those in developed countries, leading to its excessive use in some plants to meet emission standards. As a result, aqueous ammonia was not selected as the manipulated variable for FT. Instead,

## Page 5

since stable combustion is the central goal of MSWI control through the "air and material distribution" process, secondary air flow was chosen as the manipulated variable for FT in this study.

This study specifically examined data from a single day of operation, where FT ranged between 880 °C and 988 °C. Future research will explore FT fluctuations across different ranges and conduct multi-condition studies over extended periods.

2.2. Model Predictive Control

MPC is a type of multi-objective discrete control method that repeatedly solves optimization problems in each control iteration to obtain the optimal control law within a finite time horizon at each moment. The implementation of optimization algorithms is typically based on accurate predictions of the controlled variables by the predictive model, and its objective function is usually set as follows:

\[
\hat{f}(t) = \sum_{i=1}^{H_p} e(t + i_p)^T w_{ip}^y e(t + i_p) + \sum_{j=1}^{H_u} \Delta u(t + j_u - 1)^T w_{ju}^u \Delta u(t + j_u - 1)
\]

(1)

where \( H_p \) and \( H_u \) represent the prediction horizon and control horizon of the system (i.e., the step size of the predicted values and control law set in each iteration, satisfying \( H_p > H_u \) [43]); \( e(t) \) is the deviation between the predicted value and the reference trajectory at time \( t \); \( \Delta u(t) \) is the change in the control law at time \( t \); \( w_{ip}^y \) and \( w_{ju}^u \) are the weighting parameters of the objective function; and \( \hat{f} \) is the objective function for the system's online optimization control.

The data-driven FT prediction model constructed in this article is described as a nonlinear autoregressive exogenous (NARX) system, with inputs \( X(t) = u(t - 1), \ldots, u(t - n_u) \), \( y(t - 1), \ldots, y(t - n_y) \), and outputs for future steps \( y_p(t) \), where \( y \) and \( u \) are the system's output and input, and \( n_y \) and \( n_u \) are the maximum lags of the system's output and input.

2.3. Particle Swarm Optimization (PSO)

PSO is a widely used computational method for solving optimization problems by mimicking the social behavior of birds [44]. Its simplicity and effectiveness make it a popular choice for finding optimal solutions in complex scenarios.

In PSO, a swarm of particles represents potential solutions to the optimization problem [45]. These particles traverse the solution space, adjusting their positions based on their own experiences and those of neighboring particles. Each particle is characterized by a position and velocity, which are updated using following formulas [46]:

\[
\begin{cases}
v_n(t + 1) = a \cdot v_d^n(t) + b_1 \cdot r_1 \cdot (p_{\text{best}}^n(t) - x_n(t)) + b_2 \cdot r_2 \cdot (g_{\text{best}}(t) - x_n(t)) \\
x_n(t + 1) = x_n(t) + v_n(t + 1)
\end{cases}
\]

(2)

where \( n \in [1, N] \), \( N \) is the number of particle; \( d \in [1, D] \), \( D \) is the dimension of particle; \( a \) is the inertia coefficient; \( v_d^n(t) \) is the \( d \)-dimensional velocity of the \( n \)th particle at the current time; \( b_1 \) and \( b_2 \) are acceleration coefficients; \( r_1 \) and \( r_2 \) are uniformly distributed random numbers in the interval \([0, 1]\); \( p_{\text{best}}^n(t) \) is the individual optimal position of the \( n \)th particle at the current time; \( g_{\text{best}}(t) \) is the global optimal position of the population; and \( x_n(t) \) is the particle position.

3. Materials and Methods

3.1. Materials

Some detailed information about an MSW plant in Beijing is as follows. The capacity of MSW is 628.8 t/d. The length of grate is 11 m, and the width is 12.9 m. The primary air flow is 67,500 m³/h. The temperature of air is 200 °C. Primary air enters the bed from four

## Page 6

independent parts of grate below. The flow rate of each part accounts for 24.31%, 43.35%, 19.27%, and 13.07% of primary air, respectively.

The data were collected through an edge verification platform of an MSWI power plant equipped with a safety isolation acquisition device. The device facilitates one-way data transmission, mitigating interference issues during the data acquisition process, as shown in Figure 2.

Figure 2. Structure of edge verification platform of MSWI power plant.

Figure 2 illustrates the edge verification platform, which includes a safety isolation acquisition device, an OPC server, and a data acquisition and storage platform. The safety isolation device ensures unidirectional data flow, safeguarding the system from external signal interference and malicious attacks. Using hardware isolation technology, data are securely transmitted from the plant’s DCS net to the OPC server via high-speed Ethernet and TCP/IP protocols and stored according to predefined intervals or trigger conditions. The OPC server uniformly manages and distributes various types of data and communicates with both upper-level computers and the lower-level data storage platform. The data acquisition and storage platform collects, processes, and stores data received from the OPC server.

The experimental data were obtained from the operational records of an actual MSWI plant in Beijing for a specific day from 8:00 to 24:00. After preprocessing, the dataset consisted of 857 samples with 6 features, including 1 manipulated variable (secondary air flow), 4 disturbance variables (primary air flow, feeder speed, dryer grate speed, ammonia injection rate), and 1 controlled variable (FT).

3.2. Methods

The proposed strategy is shown in Figure 3.

## Page 7

Figure 3 shows that the proposed PSRO-MPC control strategy includes a Particle Swarm Rolling Optimization Module (PSROM) and an Interval Type-2 Fuzzy Broad Prediction Module (IT2FBPM). The functions of each module are as follows.

(1) Interval Type-2 Fuzzy Broad Prediction Module (IT2FBPM). The inputs are the historical MV and FT, defined as \(X(t) = [u(t-1), \ldots, u(t-n_u), y(t-1), \ldots, y(t-n_y)]\), and the output is the predicted output \(y_p(t)\) for the next 1 to \(H_p\) moments. It includes four submodules, among which the IT2FBLS Prediction Submodule is used to calculate the model predicted output for the next 1 to \(H_p\) moments. The Parameter Learning Submodule and Structural Learning Submodule are used for online updating of IT2FBLS parameters and the number of enhancement nodes to improve prediction accuracy and reduce model redundancy. The Feedback Correction Submodule corrects \(\hat{y}(t)\) through the prediction error \(\varepsilon(t)\) to obtain the predicted output \(y_p(t)\).

(2) Particle Swarm Rolling Optimization Module (PSROM). The input is the system error, and its output is the corrected secondary air flow. The input of the interval type-2 fuzzy broad prediction module consists of the current and historical MV and FT, and its output is the FT prediction.

The PSRO-MPC control process operates as follows: first, the particle swarm rolling optimization module adjusts the secondary air flow based on system error. Next, the IT2FBLS prediction submodule calculates the model's predicted output using current and historical MV and FT as inputs. Concurrently, the parameter learning submodule and structural learning submodule update the IT2FBLS parameters and the number of enhancement nodes in real time to enhance prediction accuracy and reduce model redundancy. Finally,

## Page 8

the feedback correction submodule corrects the predicted output based on the prediction error, producing the final predicted output.

Taking time \( t \) as an example, the calculation process of the control system is described as follows. First, we calculate the system error between the FT reference trajectory \( y_r(t) \) and the predicted value \( y_p(t) \) at this moment, which serves as the input of the PSROM. After optimization using the PSO algorithm, the optimal control sequence of MV \( u^*(t) = [u(t), \ldots, u(t + H_u)] \) is calculated. This sequence is then used as the input of the controlled object model to calculate the FT value at the current moment. Next, \( u^*(t) \) and \( y(t) \) are used as inputs of the IT2FBPM, and the IT2FBLS prediction model sub-module calculates the model output \( \hat{y}(t) = [\hat{y}(t), \ldots, \hat{y}(t + H_p)] \). The difference in this output \( y(t) \) is taken to calculate the prediction error \( \varepsilon(t) \). Then, parameter learning and structure learning are performed on the IT2FBLS prediction model at the current moment to reduce \( \varepsilon(t) \). Finally, \( \varepsilon(t) \) is used to perform feedback correction on \( \hat{y}(t) \), obtaining the FT prediction value of the system \( y_p(t) \), thus completing the calculation of the control system at time \( t \).

3.2.1. Interval Type-2 Fuzzy Broad Prediction Module (IT2FBPM)

IT2FBLS Prediction Submodule

The IT2FBLS prediction submodule includes an input layer, IT2FNN layer, enhancement layer, and output layer. Taking time \( t \) as an example, the calculation process of the \( k \)-th subsystem of the prediction model is obtained as follows:

\[
z^k = \phi(X(t))
\]  

(3)

where \( \phi(\cdot) \) is a nonlinear function, and the calculation process can refer to reference [36].

The output of the IT2FNN layer composed of \( K \) subsystems is denoted as

\[
z = [z^1, \ldots, z^K]
\]  

(4)

The enhancement layer receives the output of the IT2FNN layer as its input and performs nonlinear transformations, consisting of \( L \) enhancement nodes. Taking the \( l \)-th enhancement node as an example (\( l = 1, \ldots, L \)), its output is

\[
h_l = \tanh(z w_l^{f,e} + \beta_l^{f,e})
\]  

(5)

where \( w_l^{f,e} = [w_{1l}^{f,e}, \ldots, w_{Kl}^{f,e}]^T \) and \( \beta_l^{f,e} \) are the connection weight vector and bias term coefficient between the IT2FNN layer and the \( l \)-th enhancement layer, respectively.

(1) The output layer linearly combines the outputs of the IT2FNN layer and the enhancement layer to obtain the final model output, as follows:

\[
\hat{y}(t) = z(t) w_f(t) + h(t) w_e(t)
\]  

\[
= \sum_{k=1}^{K} z^k(t) w_{fk}(t) + \sum_{l=1}^{L} h_l(t) w_{el}(t)
\]  

(6)

where \( w_f(t) = [w_{f1}(t), \ldots, w_{fK}(t)]^T \) is the weight vector between the IT2FNN layer output and the output layer, and \( w_e(t) = [w_{e1}(t), \ldots, w_{eL}(t)]^T \) is the weight vector between the enhancement layer output and the output layer.

The \( \hat{y}(t) \) obtained from Equation (6) is used as the input of the IT2FBLS model at the next time step, repeating Equations (3)–(6), to calculate the output at future times \( t + 1, \ldots, t + H_p \), where \( H_p \) is the prediction horizon.

As a broad learning model, IT2FBLS does not rely on the backpropagation algorithm of sequential sample inputs for pre-training. Instead, it solves the weights between the IT2FNN layer, enhancement layer, and output layer by simultaneously inputting large-scale

## Page 9

sample data in one batch. The initial values of parameters \(w_f\) and \(w_e\) are solved using the ridge regression approximation algorithm, as follows:

\[
W_{f,e}(t) = \begin{bmatrix} -T & - \\ A & (t)A(t) + \lambda I \end{bmatrix}^{-1} - T \begin{bmatrix} - \\ A & (t) \times Y(t) \end{bmatrix}
\]  

(7)

where \(W_{f,e}(t) = w_f^T(t) |w_e^T(t), A(t) = z(t)|h(t), I\) is the identity matrix, \(\lambda\) is the regularization coefficient, and \(Y(t)\) is the matrix of the actual output values of all samples.

Parameter Learning Submodule

To enhance the predictive model's adaptability to real scenarios, online parameter updates based on the prediction error \(\epsilon(t)\) are performed during actual industrial control processes, using gradient descent to update parameters \(w_f(t)\) and \(w_e(t)\).

First, define the performance function as follows:

\[
E(t) = \frac{1}{2} \epsilon^2(t) = \frac{1}{2} (y(t) - y_p(t))^2
\]  

(8)

Next, compute the partial derivatives of the above parameters, specifically as follows:

\[
\frac{\partial E(t)}{\partial w_{fk}} = \frac{\partial E(t)}{\partial \epsilon(t)} \frac{\partial \epsilon(t)}{\partial y(t)} \frac{\partial y(t)}{\partial w_{fi}} = -e(t)z^k
\]  

(9)

\[
\frac{\partial E(t)}{\partial w_{el}} = \frac{\partial E(t)}{\partial \epsilon(t)} \frac{\partial \epsilon(t)}{\partial y(t)} \frac{\partial y(t)}{\partial w_{el}} = -e(t)h_l
\]  

(10)

Finally, update the parameters based on the gradient descent method, as follows:

\[
w_{fk}(t+1) = w_{fk}(t) - \eta \frac{\partial E(t)}{\partial w_{fk}}
\]  

(11)

\[
w_{el}(t+1) = w_{el}(t) - \eta \frac{\partial E(t)}{\partial w_{el}}
\]  

(12)

where \(\eta \in (0,1)\) is the learning rate.

Structural Learning Submodule

For the MSWI process, the initial structure of IT2FBLs is inadequate to cope with the system's high uncertainty and dynamic changes. Therefore, an adaptive structural optimization strategy is designed to extend or reduce the number of enhancement nodes in the enhancement layer during control to improve the model's robustness and adaptability.

(1) Enhancement Node Growth: The prediction error \(\epsilon(t)\) between the actual system output and the predictive model output is used as the criterion for the enhancement node growth. When the square of \(\epsilon(t)\) exceeds a certain threshold, a set of enhancement nodes is added, denoted as \(J+1\). It follows the following specific rules:

\[
\begin{cases} 
IF & : \frac{1}{2} \epsilon^2(t) \geq G_{\text{th}} \\ 
THEN & : y_p(t) = z(t)w_z(t) + h_{J+1}(t)w_{e,J+1}(t) 
\end{cases}
\]  

(13)

where \(G_{\text{th}} \in [0,1]\) is the threshold for structural growth determination; \(h_{J+1}\) and \(w_{e,J+1}\) are the output vector and weight vector of the expanded enhancement layer, respectively, which are as follows:

\[
h_{J+1} = [h_1(t), h_2(t), \dots, h_J(t), h_{J+1}(t)]
\]  

(14)

## Page 10

\[ w_{e,J+1} = [w_{e,1}, w_{e,2}, \ldots, w_{e,J}, w_{e,J+1}]^T \] (15)

where \( h_{J+1}(t) = \tanh(z(t)w_{J+1}(t) + \beta_{J+1}(t)) \); \( w_{J+1} \) and \( \beta_{J+1} \) are the connection weights and bias terms after structural expansion, with initial values set as follows:

\[ \begin{cases} w_{J+1}(t) = \text{rand}(0,1) \\ \beta_{J+1}(t) = \text{rand}(0,1) \\ w_{e,J+1} = 0 \end{cases} \] (16)

where \(\text{rand}(0,1)\) represents a random number uniformly distributed between 0 and 1.

(2) Enhancement Node Reduction: To prevent structural redundancy due to excessive growth of enhancement nodes, the useless rate is used as the criterion for structural reduction. The useless rate is calculated by the accumulated number of times each set of enhancement nodes plays an important role within the assessment period.

Taking the \( j \)-th set of enhancement nodes as an example, its useless rate is as follows:

\[ \text{Rate\_useless}_j = \frac{R_j}{T_d} \] (17)

where \( R_j \) is the number of times the \( j \)-th set of enhancement nodes did not play an important role, and \( T_d \) is the assessment period for structural reduction. The calculation for \( R_j \) is as follows:

\[ R_j = \begin{cases} R_j + 1, h_j(t) < R_{th} \\ R_j, h_j(t) > R_{th} \end{cases} \] (18)

where \( R_j \) is initially 0, \( R_{th} \) is the threshold for determining the importance of enhancement nodes, and \( h_j(t) \) is the output value of the \( j \)-th set of enhancement nodes at time \( t \) (\( t = 1, 2, \ldots, T_d \)).

When the useless rate exceeds a certain threshold, the set of nodes is deleted according to the following specific rules:

\[ \begin{cases} \text{IF} & : \text{Rate\_useless}_j \geq D_{\text{th}} \\ \text{THEN} & : \hat{y}(t) = z(t)w_z(t) + h_{J-1}(t)w_{e,J-1}(t) \end{cases} \] (19)

where \( D_{\text{th}} \) is the threshold for structural reduction determination; \( h_{J-1} \) and \( w_{e,J-1} \) are the reduced output vector and weight vector, respectively.

To ensure the stability of network output and avoid the impact of structural reduction on the network, network parameters need to be compensated. Assuming the \( j \)-th set of enhancement nodes has the smallest Euclidean distance to the deleted nodes (the \( j \)-th set of enhancement nodes), the parameters are compensated as follows:

\[ \begin{cases} \bar{w}_j(t) = w_j(t) \\ \bar{\beta}_j(t) = \beta_j(t) \\ \bar{w}_{e,j}(t) = w_{e,j}(t) + (h_j(t)/h_j(t))w_{e,j}(t) \end{cases} \] (20)

where \( w_j, \beta_j, \) and \( w_{e,j} \) are the corresponding parameters of the \( \tilde{j} \)-th set of enhancement nodes before compensation; \( \bar{w}_j, \bar{\beta}_j, \) and \( \bar{w}_{e,j} \) are the corresponding parameters of the \( \tilde{j} \)-th set of enhancement nodes after compensation.

Feedback Correction Submodule

As a complex industrial process, the inherent high uncertainty of the MSWI process makes it difficult for the IT2FBLS prediction model to accurately reflect the true dynamic changes in FT, resulting in a deviation between the predicted output value \( \hat{y}(t) \) and the actual value \( y(t) \). In this control strategy, the purpose of error compensation is to reduce this deviation. By using the prediction error \( \epsilon(t) \) at the current time, a series of subse-

## Page 11

quent predictive model outputs within the prediction horizon are compensated for. The compensated output is the FT prediction output of the system, as follows:

\[ y_p(t + i) = \hat{y}(t + i) + \varepsilon(t) \]  

where \(i = 1, \ldots, H_p\).

3.2.2. Particle Swarm Rolling Optimization Module (PSROM)

The primary purpose of online optimization control is to make the objective function of the MPC system gradually approach its minimum within a given prediction and control horizon, thereby solving for the optimal control variables in a fixed horizon to achieve predictive control of the controlled variables. For ease of calculation, the objective function in Equation (1) is rewritten as follows:

\[ \hat{f}(t) = \rho_1[r(t) - \hat{y}(t)]^T[r(t) - \hat{y}(t)] \]  

where \(r(t)\) is the tracking value vector; and \(y_p(t)\) is the prediction value vector. They are denoted as follows:

\[ r(t) = [r(t + 1), r(t + 2), \ldots, r(t + H_p)]^T \]  

\[ y_p(t) = [y_p(t + 1), y_p(t + 2), \ldots, y_p(t + H_p)]^T \]  

To optimize control performance and improve FT control accuracy, this study used the PSO algorithm to achieve the rolling optimization process of MPC.

The rolling optimization process for the \(n\)th particle can be rewritten according to Equation (2) as follows:

\[ v_d^n(t + 1) = av_d^n(t) + b_1r_1(p_{\text{best}}^n(t) - u(t)) + b_2r_2(\delta_{\text{best}}(t) - u(t)) \]  

\[ u_d^n(t + 1) = u_d^n(t) + v_d^n(t + 1) \]  

where \(d = 1, \ldots, H_u, H_u\) is the control horizons, i.e., particle dimensions; \(u(t)\) is the MV, i.e., the current position of the particle.

By using random numbers \(r_1\) and \(r_2\), randomness is introduced into the exploration of the search space, enhancing the particle's tendency to explore unknown spaces, but also slowing down the convergence speed. Considering the real-time requirements of the control process, this article adopts a deterministic PSO [47], which sets the random numbers to their expected values, i.e., \(r_1 = r_2 = 0.5\).

Remark: Given the dynamic unknowns, strong disturbances, and uncertainties in the FT control of the MSWI process, applying intelligent optimization algorithms for MPC must prioritize safety. As this is the first application of the PSO algorithm for FT control, starting with a simple PSO aids in convergence analysis and establishes a theoretical foundation for understanding the algorithm's convergence. This meets the safety and performance requirements for FT control. In future work, we will explore improved PSO algorithms to further enhance control performance while maintaining safety.

3.2.3. Convergence Analysis

The PSO algorithm defines each particle as a potential optimal solution to a multidimensional space problem. In addition to the velocity component, it stores the historical individual optimum and global optimum. During each iteration, the particle calculates a new position by adjusting the velocity along each dimension. Since each dimension is updated independently of others, and the only link between the dimensions in the search space is the objective function, this article analyzes the convergence of the PSO algorithm in one dimension while ensuring generality.

For ease of explanation in the following text, the symbols in Equation (25) are simplified as follows:

## Page 12

\[ b = \frac{b_1 + b_2}{2} \] (27)

\[ p = \frac{b_1}{b_1 + b_2} p_{\text{best}}^n(t) + \frac{b_2}{b_1 + b_2} g_{\text{best}}(t) \] (28)

Substituting Equations (27) and (28) into Equations (25) and (26), the deterministic PSO algorithm can be described in the following state equation form:

\[ \begin{cases} 
y(t+1) = Ay(t) + Bp \\
y(t+1) = \begin{bmatrix} u(t) \\ v(t) \end{bmatrix}, \\
A = \begin{bmatrix} 1 - b & a \\ -b & a \end{bmatrix} \\
B = \begin{bmatrix} b \\ b \end{bmatrix}
\end{cases} \] (29)

In the context of dynamic systems theory, \( y(t) \) is the particle state composed of its current position and velocity, \( A \) is the dynamic matrix, whose properties determine the temporal behavior of the particle, \( p \) is the external input used to drive the particle to a specific position, and \( B \) is the input matrix representing the influence of the external input on the particle state.

Typically, the initial particle state is not in equilibrium. Determining whether the particle will eventually stabilize at an equilibrium state, i.e., whether the PSO algorithm converges and how the particle moves within the state space, is crucial for the algorithm's engineering application. Based on Lyapunov's dynamic system theory, it is shown that the convergence of the particle depends on the eigenvalues of the dynamic matrix \( A \), with the solution process as follows:

\[ |\lambda I - A| = \lambda^2 - (1 + a - b)\lambda + a = 0 \] (30)

The necessary and sufficient condition for the existence of an equilibrium point in the particle swarm dynamic system described by Equation (29) is that the magnitudes of the two eigenvalues of \( A \) are both less than 1. In this case, the particle will eventually stabilize at the equilibrium point as shown in Equation (31), and the PSO algorithm will converge.

\[ y^{\text{eq}} = \begin{bmatrix} p, 0 \\ x^{\text{eq}} = p \end{bmatrix}^T, \text{ that is} \] (31)

\[ x^{\text{eq}} = p \text{ and } v^{\text{eq}} = 0 \]

where \( y^{\text{eq}} \) is the equilibrium point, \( x^{\text{eq}} \) and \( v^{\text{eq}} \) are the position and velocity at the equilibrium point, and \( p = p_{\text{best}}^n = g_{\text{best}} \).

From Equation (30), it can be seen that to satisfy the equilibrium point condition, i.e., the magnitudes of the eigenvalues are both less than 1, the parameters of the state equation must meet the following conditions:

\[ a < 1, b > 0, 2a - b + 2 > 0 \] (32)

According to Lyapunov's first method, when the PSO algorithm parameters satisfy Equation (32), the particle will converge to the equilibrium point, and the PSO algorithm will be convergent.

4. Results and Discussion

4.1. Performance Metrics

The experimental section describes the building of predictive models and tracking control experiments. To accurately and effectively analyze the performance of the predictive

## Page 13

models, this study uses Root Mean Square Error (RMSE) and Coefficient of Determination (R-squared, \( R^2 \)) as evaluation metrics, defined as follows:

\[
RMSE = \sqrt{\frac{1}{N_s} \sum_{n=1}^{N_s} (y_n - \hat{y}_{p,n})^2} \tag{33}
\]

\[
R^2 = 1 - \frac{\sum_n (y_n - \hat{y}_{p,n})^2}{\sum_n (y_n - \bar{y})^2} \tag{34}
\]

where \( y_n \) is the actual value of the sample, \( \hat{y}_n \) is the predicted output of the sample, \( \bar{y} \) is the mean of all sample data, and \( N_s \) is the total number of samples.

For the analysis of the proposed control strategy's performance, Integral of Squared Error (ISE), Integral of Absolute Error (IAE), and Maximal Deviation from setpoint (Dev\(^{\text{max}}\)) are chosen as control metrics. These metrics define the evaluation criteria for the proposed PSRO-MPC control strategy as follows: [48,49]

\[
ISE = \frac{1}{t_f - t_0} \sum_{t=t_0}^{t_f} e^2(t) \tag{35}
\]

\[
IAE = \frac{1}{t_f - t_0} \sum_{t=t_0}^{t_f} |e(t)| \tag{36}
\]

\[
\text{Dev}^{\text{max}} = \max \left( e(t_0), \cdots, e\left(t_f\right) \right) \tag{37}
\]

where \( t_0 \) and \( t_f \) are the initial time and number of iterations of the controller.

4.2. Prediction Model Experimental Results

In the prediction experiment, the experimental dataset was divided into training, validation, and testing sets in a ratio of 2:1:1. The maximum lag for input and output was set to 1, with an initial number of 20 IT2FNN subsystems, each with three fuzzy rules. The initial number of enhancement layer nodes was 9, with 1 neuron in the prediction output layer, and a regularization parameter of \( 2^{-3} \). Backpropagation NN (BPNN) and FBLS were used for comparative experiments. The hyperparameters for BPNN were set as follows: 8 neurons in the hidden layer, 1 neuron in the output layer, a maximum of 3000 iterations, and a learning rate of 0.005. The hyperparameters for FBLS were set as follows: 9 fuzzy subsystems, 3 fuzzy rules, 10 enhancement nodes, and a regularization parameter of \( 2^{-3} \).

The prediction results of FT by the IT2FBLS model are shown in Figure 4. The performance metrics of each prediction model across the three datasets are shown in Table 1.

Table 1. Performance indicators of predictive models.

| Model          | Dataset     | RMSE     | \( R^2 \) |
|----------------|--------------|----------|----------|
| IT2FBLS        | Training     | 3.2470 × 10<sup>0</sup> | 9.7098 × 10<sup>−1</sup> |
|                | Validation   | 3.2974 × 10<sup>0</sup> | 9.7013 × 10<sup>−1</sup> |
|                | Testing       | 3.4554 × 10<sup>0</sup> | 9.6730 × 10<sup>−1</sup> |
| FBLS           | Training     | 3.3715 × 10<sup>0</sup> | 9.6871 × 10<sup>−1</sup> |
|                | Validation   | 3.3774 × 10<sup>0</sup> | 9.6867 × 10<sup>−1</sup> |
|                | Testing       | 3.6378 × 10<sup>0</sup> | 9.6376 × 10<sup>−1</sup> |
| BPNN           | Training     | 4.0779 × 10<sup>0</sup> | 9.5422 × 10<sup>−1</sup> |
|                | Validation   | 3.9428 × 10<sup>0</sup> | 9.5729 × 10<sup>−1</sup> |
|                | Testing       | 4.0666 × 10<sup>0</sup> | 9.5472 × 10<sup>−1</sup> |

## Page 14

From Figure 4 and Table 1, it can be seen that the IT2FBLs prediction model can effectively predict FT, and compared to other models, IT2FBLs has the best performance.

Figure 4. Output curve of prediction model.

4.3. Tracking Control Experiment Results

Two sets of simulation experiments were designed: constant value tracking with a setpoint of 930 °C and a maximum of 150 iterations; and variable tracking with a setpoint of 930–935 °C, a maximum of 200 iterations, and change setpoints at the 50th, 100th, and 150th iterations. A 60dBW Gaussian white noise was applied to each disturbance. To evaluate the control effectiveness of the proposed method, comparative experiments were conducted using gradient descent-based MPC (GD-MPC), an IT2FBLs controller, and an incremental PID controller. The controller hyperparameters were set as follows: PSRO-MPC, \( Hu = 1 \), \( Hp = 3 \), 5 particles, 10 optimization iterations, \( a = 0.9 \), \( b_1 \) and \( b_2 \) both 2; GD-MPC, \( Hu = 8 \), \( Hu = 1 \), and parameter learning rate 0.7; IT2FBLs, 3 IT2FNN subsystems, 6 fuzzy rules, 9 enhancement nodes, and regularization parameter \( 2^{-30} \); PID, Proportional parameter 0.05, integral parameter 0.005, and differential parameter 0.005.

## Page 15

4.3.1. Constant Setpoint Value Experimental Results

The experimental results are shown in Figures 5–8 and Table 2.

Figure 5. Constant setpoint value tracking curve.

Figure 6. Constant setpoint value error (a) and MV curve (b).

## Page 16

Figure 7. Objective function variation curve of PSRO in constant setpoint value control.

Figure 8. Curve of enhancement node count in constant setpoint value control.

Table 2. Comparison of constant setpoint value tracking performance indicators.

| Performance Index | ISE | IAE | DEVmax |
|-------------------|-----|-----|--------|
| PSRO-MPC         | 1.165 × 10<sup>-1</sup> | 1.173 × 10<sup>-1</sup> | 2.2429 × 10<sup>0</sup> |
| GD-MPC          | 4.6300 × 10<sup>-2</sup> | 1.3970 × 10<sup>-1</sup> | 1.6269 × 10<sup>0</sup> |
| IT2FBLS         | 5.8105 × 10<sup>-2</sup> | 1.3652 × 10<sup>-1</sup> | 1.6915 × 10<sup>0</sup> |
| PID             | 6.7040 × 10<sup>-1</sup> | 7.0620 × 10<sup>-1</sup> | 1.7428 × 10<sup>0</sup> |

From Figures 5-8 and Table 2, it can be seen that PSRP-MPC can effectively control FT, making it quickly converge to the setpoint tracking value, with tracking errors consistently at a low level, within ±0.1 °C. After stabilization, the tracking error is much lower than that of other controllers, demonstrating better stability and robustness, indicating the effectiveness of the PSRO algorithm compared to gradient-based algorithms. Due to initial value settings, its convergence speed is relatively slow, but it has smaller errors after convergence, reflected in performance metrics as IAE being superior to other algorithms. The objective function can converge to a lower level, indicating the effectiveness of the PSRO algorithm. As the control error gradually decreases, the prediction model reduces its enhancement nodes through structural learning algorithms, maintaining performance while alleviating computational resource consumption.

## Page 17

4.3.2. Experimental Results of Variable Setpoint Values

The results are shown in Figures 9–12 and Table 3.

Figure 9. Variable setpoint value tracking curve.

Figure 10. Variable setpoint value error (a) and MV curve (b).

## Page 18

Figure 11. Objective function variation curve of PSRO in variable setpoint value control.

Figure 12. Curve of enhancement node count in variable setpoint value control.

Table 3. Comparison of variable setpoint value tracking performance indicators.

| Performance Index | ISE | IAE | DEVmax |
|-------------------|-----|-----|--------|
| PSRO-MPC         | 2.6051 x 10^0 | 2.0791 x 10^-1 | 3.2747 x 10^0 |
| GD-MPC           | 4.2040 x 10^-1 | 3.7190 x 10^-1 | 3.3937 x 10^0 |
| IT2FBLs          | 4.8357 x 10^-1 | 3.3440 x 10^-1 | 5.1309 x 10^0 |
| PID              | 3.2857 x 10^0 | 1.5120 x 10^0 | 4.3929 x 10^0 |

From Figures 9–12 and Table 3, it can be seen that PSRP-MPC can quickly re-track the setpoint value after a change, demonstrating good rapidity. The stabilized tracking error consistently remains at a low level, within ±0.1 °C. Compared to other controllers, the proposed method has the best IAE and DEVmax, and the second-best ISE. Notably, due to the characteristics of the PSO algorithm, a non-tracking phenomenon occurred after stable tracking, affecting performance metrics, reflected in some peaks in the objective function curve, while the number of enhancement nodes increased to reduce control error impact. Additionally, due to the influence of the particle's initial values, the proposed method has a narrower variable setpoint value control range.

4.4. Experimental Results of Hyperparameter Analysis

This section describes a sensitivity analysis on the hyperparameters that affect the performance of the PSRO-MPC. The hyperparameters include weight coefficients \(a\), \(b_1\), and \(b_2\) in Equation (25) and the number of particles \(N\) of PSRO. In addition, there is also the hyperparameters \(H_p\) and \(H_u\) of MPC. The corresponding range of values is shown in Table 4.

## Page 19

Table 4. Range of controller hyperparameter values.

| Hyperparameter | Symbol | Range | Step |
|-----------------|--------|-------|------|
| Prediction horizon | \( H_p \) | [1, 20] | 2 |
| Control horizon | \( H_u \) | [1, 20] | 2 |
| Weight coefficient | \( a \) | [0.0001, 1] | 0.1 |
| Weight coefficient | \( b_1 \) | [0.0001, 4] | 0.4 |
| Weight coefficient | \( b_2 \) | [0.0001, 4] | 0.4 |
| The number of particles | \( N \) | [3, 30] | 3 |

The experiment used a constant tracking setpoint value for analysis, the evaluation metric was the ISE, and a single factor analysis strategy was employed. The experimental results are as follows.

From Figure 13, it can be seen that the larger the number of particles \( N \), the smaller the ISE, approaching zero, but computation time and resource consumption also increase. Once \( N \) increases beyond a certain value, the ISE does not significantly decrease. Therefore, it is advisable to select a value within the range of [6, 10]. At the same time, the control system’s ISE is negatively correlated with \( a \), and increasing its value will significantly reduce system error. Therefore, it is advisable to choose a larger value. \( b_1 \) and \( b_2 \) have similar effects on the system ISE. When their values are in the range of [2, 2.4], the ISE is minimized. It is advisable to select values within this range, but the constraints of Equation (32) must also be considered. When \( H_p \) increases, the ISE shows a decreasing trend, but if it exceeds a certain range, the ISE increases, and computational resource consumption also rises. Therefore, \( H_p \) should not be too large and can be selected within the range of [1, 10]. The value of \( H_u \) is negatively correlated with the ISE, and when it is in the range of [9, 13], the ISE is minimized. However, its value is constrained and cannot exceed the value of \( H_p \).

Figure 13. Hyperparameter analysis curve.

4.5. Comprehensive Analysis

The method proposed in this article has several limitations at each stage, as outlined below.

(1) In the PSRO phase, the use of the PSO algorithm for online control law optimization results in high computational costs due to the large number of particles and dimensions. This challenges the real-time performance of the control process. Future work will explore the use of a surrogate model to reduce computational resource consumption.

(2) During variable setpoint value tracking, the PSRO algorithm may struggle with significant setpoint changes due to limitations of initial particle values, resulting in slow convergence of the control error. Previous studies using gradient descent for rolling optimization have shown the possibility of compensating for the aforementioned

## Page 20

disadvantages. Future work will focus on integrating gradient descent with the PSO algorithm to enhance performance.

(3) The proposed control strategy mainly achieves the optimization of control laws through particle exploration and exploitation. However, unconstrained exploration may cause the FT to deviate from the setpoint value range, leading to untraceable results, which is a clear limitation of existing methods. Therefore, in the future, we will achieve safe tracking of setpoint values by imposing constraints on control laws.

5. Conclusions

To address the nonlinearity and uncertainty inherent in the MSWI process, this article proposes an MPC strategy based on PSRO for managing FT. The main contributions include the following: (1) designing an IT2FBLS-based prediction model and developing online parameter and structural learning algorithms to enhance prediction accuracy. (2) Using PSRO to determine the optimal control law sequence for efficient optimization. (3) Analyzing the convergence of the PSRO process to ensure controller reliability in practical applications. Experimental validation with real MSWI process data confirmed the effectiveness of the proposed approach.

It is worth noting that the proposed IT2FBLS prediction model significantly advances the control of FT in the MSWI process. By effectively modeling the complex, nonlinear dynamics of FT, the IT2FBLS model enhances the predictive accuracy of MPC strategies. This advancement ensures more stable and efficient FT operations, leading to reduced emissions and improved energy recovery. The model's adaptability to the intricate data in MSWI processes underscores its relevance and potential impact, making a valuable contribution to the broader field of sustainable waste management technologies.

We developed an IT2FBLS prediction model using operational data from an MSWI plant in Beijing, China. The model's adequacy and adaptability were rigorously evaluated by comparing its predictions to actual FT values and benchmarking its performance against alternative methods. The results confirmed the model's superior accuracy in capturing the complex dynamics of the MSWI process and its robustness under varying operational conditions. Moreover, the IT2FBLS model was successfully integrated into the MPC framework for FT control, leading to improved stability and efficiency in temperature control. This outcome underscores the model's practical applicability and its potential to enhance control strategies in the MSWI field.

Future research will focus on the following: (1) optimizing initial value settings in the PSO algorithm to enhance the range of FT control. (2) Implementing safety constraints to prevent deviations during tracking. (3) Evaluating the robustness of the controller under varying operating conditions. (4) Investigating the potential applications and challenges of the proposed method in real industrial systems.

The advantages of this study include the following: (1) the novel application of the PSO algorithm in MPC rolling optimization for the MSWI process, specifically for FT control. (2) A high tracking accuracy achieved with the PSRO-MPC strategy. (3) Effective handling of process uncertainty through the IT2FBLS-based FT prediction model. (4) An online parameter update and structural optimization strategy that enhances prediction accuracy and reduces model redundancy. (5) The research is grounded in real MSWI plant data, providing significant practical insights.

The limitations of this study include the following: (1) the strategy's dependence on initial values, which can restrict the control range during variable setpoint tracking. To address this, future work will integrate gradient descent algorithms to optimize initial values and develop a hybrid optimization strategy. (2) The broad constraints applied to the control law may result in FT deviations from the setpoint. Future research will focus on dynamically applying safety constraints to ensure stable FT tracking.

## Page 21

Author Contributions: Conceptualization, T.W.; Methodology, J.T.; Validation, T.W.; Formal analysis, J.T.; Investigation, H.T.; Resources, H.T.; Data curation, T.W.; Writing – original draft, H.T.; Writing—review & editing, J.T.; Supervision, J.T. All authors have read and agreed to the published version of the manuscript.

Funding: This research received no external funding.

Institutional Review Board Statement: Not applicable.

Informed Consent Statement: Not applicable.

Data Availability Statement: The data presented in this study are available on request from the corresponding author.

Conflicts of Interest: The authors declare no conflict of interest.

Abbreviations

| Number | Abbreviations | Meanings |
|--------|---------------|-----------|
| 1      | FT            | Furnace temperature |
| 2      | MSWI          | Municipal solid waste incineration |
| 3      | IT2FBLS      | Interval Type-2 Fuzzy Broad Learning System |
| 4      | MPC           | Model Predictive Control |
| 5      | PSRO          | Particle Swarm Rolling Optimization |
| 6      | MSW           | Municipal solid waste |
| 7      | FNN           | Fuzzy neural network |
| 8      | IT2FNN        | Interval Type-2 FNN |
| 9      | RBFNN         | Radial Basis Function Neural Network |
| 10     | PSO           | Particle swarm optimization |
| 11     | BLS           | Broad learning system |
| 12     | FBLS          | Fuzzy BLS |
| 13     | PCC           | Pearson correlation coefficient |
| 14     | MV            | Manipulated variable |
| 15     | NARX          | Nonlinear autoregressive exogenous |
| 16     | PSROM         | Particle Swarm Rolling Optimization Module |
| 17     | IT2FBPM       | Interval Type-2 Fuzzy Broad Prediction Module |
| 18     | BMM           | Begian-Melek-Mendel |
| 19     | RMSE          | Root Mean Square Error |
| 20     | R²            | R-squared |
| 21     | ISE           | Integral of Squared Error |
| 22     | IAE           | Integral of Absolute Error |
| 23     | Devmax        | Maximal Deviation from setpoint |
| 24     | BPNN          | Backpropagation NN |
| 25     | GD-MPC        | Gradient descent-based MPC |

References

1. Gómez-Sanabria, A.; Kiesewetter, G.; Klimont, Z.; Schoepp, W.; Haberl, H. Potential for future reductions of global GHG and air pollutants from circular waste management systems. Nat. Commun. 2022, 13, 106. [CrossRef] [PubMed]
2. Jun-Fei, Q.; Zi-Hao, G.; Jian, T. Dioxin emission concentration measurement approaches for municipal solid wastes incineration process: A survey. Acta Autom. Sin. 2020, 46, 1063–1089.
3. Tang, J.; Xia, H.; Yu, W.; Qiao, J.F. Research status and prospects of intelligent optimization control for municipal solid waste incineration process. Acta Autom. Sin. 2023, 49, 2019–2059.
4. Bajić, B.Ž.; Dodić, S.N.; Vučurović, D.G.; Dodić, J.M.; Grahovac, J.A. Waste-to-energy status in Serbia. Renew. Sustain. Energy Rev. 2015, 50, 1437–1444. [CrossRef]
5. Kalyani, K.A.; Pandey, K.K. Waste to energy status in India: A short review. Renew. Sustain. Energy Rev. 2014, 31, 113–120. [CrossRef]
6. Gui, W.; Yue, W.; Xie, Y.; Zhang, H.; Yang, C. A review of intelligent optimal manufacturing for aluminum reduction production. Acta Autom. Sin. 2018, 44, 1957–1970.
7. Hunsinger, H.; Jay, K.; Vehlow, J. Formation and destruction of PCDD/F inside a grate furnace. Chemosphere 2001, 46, 1263–1272. [CrossRef]

## Page 22

8. Tian, H.; Tang, J.; Xia, H.; Wang, T.; Cui, C.; Pan, X. Furnace Temperature Control based on Adaptive TS-FNN for Municipal Solid Waste Incineration Process. In Proceedings of the 2023 35th Chinese Control and Decision Conference (CCDC), Yichang, China, 20–22 May 2023; IEEE: Piscataway, NJ, USA, 2023; pp. 360–365.
9. Ding, H.; Tang, J.; Qiao, J. Data-driven modeling and self-organizing control of municipal solid waste incineration process. Acta Autom. Sin. 2023, 49, 550–566.
10. Ding, H.; Qiao, J.; Huang, W.; Yu, T. Cooperative Event-Triggered Fuzzy-Neural Multivariable Control with Multi-Task Learning for Municipal Solid Waste Incineration Process. IEEE Trans. Ind. Inform. 2023, 20, 765–774. [CrossRef]
11. Ding, H.; Qiao, J.; Huang, W.; Yu, T. Event-triggered fuzzy neural multivariable control for a municipal solid waste incineration process. Sci. China Technol. Sci. 2023, 66, 3115–3128. [CrossRef]
12. Ding, H.; Qiao, J.; Huang, W.; Yu, T. Event-triggered online learning fuzzy-neural robust control for furnace temperature in municipal solid waste incineration process. IEEE Trans. Autom. Sci. Eng. 2023, 21, 1201–1213. [CrossRef]
13. He, H.; Meng, X.; Tang, J.; Qiao, J. Event-triggered-based self-organizing fuzzy neural network control for the municipal solid waste incineration process. Sci. China Technol. Sci. 2023, 66, 1096–1109. [CrossRef]
14. Tang, J.; Tian, H.; Xia, H.; Qiao, J.F. Interval Type-II FNN-based furnace temperature control for municipal solid waste incineration (MSWI) process. J. Beijing Univ. Technol. 2023; accept.
15. Liu, X.; Ma, L.; Kong, X.; Lee, K.Y. Robust model predictive iterative learning control for iteration-varying-reference batch processes. IEEE Trans. Syst. Man, Cybern. Syst. 2019, 51, 4238–4250. [CrossRef]
16. Cui, J.; Liu, X.; Chai, T. Approximate scenario-based economic model predictive control with application to wind energy conversion system. IEEE Trans. Ind. Inform. 2022, 19, 5821–5829. [CrossRef]
17. Han, H.-G.; Qiao, J.-F.; Chen, Q.-L. Model predictive control of dissolved oxygen concentration based on a self-organizing RBF neural network. Control Eng. Pr. 2012, 20, 465–476. [CrossRef]
18. Xie, S.; Xie, Y.; Huang, T.; Gui, W.; Yang, C. Generalized predictive control for industrial processes based on neuron adaptive splitting and merging RBF neural network. IEEE Trans. Ind. Electron. 2018, 66, 1192–1202. [CrossRef]
19. Qiao, J.; Sun, J.; Meng, X. Event-triggered adaptive model predictive control of oxygen content for municipal solid waste incineration process. IEEE Trans. Autom. Sci. Eng. 2022, 21, 463–474. [CrossRef]
20. Sun, J.; Meng, X.; Qiao, J. Data-driven optimal control for municipal solid waste incineration process. IEEE Trans. Ind. Inform. 2023, 19, 11444–11454. [CrossRef]
21. Meng, X.; Peng, Y.H.; Sun, Z.J.; Qiao, J.F. Model Predictive Control of Furnace Temperature for Municipal Solid Waste Incineration Process. In Proceedings of the 34th China Process Control Conference (CPCC), Hefei, China, 21–23 May 2023; IEEE: Piscataway, NJ, USA, 2023; pp. 1–11.
22. Tang, J.; Wang, B.K.; Xia, H.; Wang, T.Z.; Qiao, J.F. Furnace temperature prediction control based on self-organizing IT2FNN for municipal solid waste incineration process. J. Beijing Univ. Technol. 2024; Accept.
23. Le-Le, M.; Xiang-Jie, L.; Fu-Rong, G. Status and challenges of iterative learning model predictive control. Acta Autom. Sin. 2022, 48, 1385–1401.
24. Wang, R.; Yan, A. R-SCN based Model Predictive Control for NOx Emissions of MSWI Process. In Proceedings of the 2023 CAA Symposium on Fault Detection, Supervision and Safety for Technical Processes (SAFEPROCESS), Yibin, China, 22–24 September 2023; IEEE: Piscataway, NJ, USA, 2023; pp. 1–5.
25. Feng, L.; Yang, F.; Zhang, W.; Tian, H. Model predictive control of duplex inlet and outlet ball mill system based on parameter adaptive particle swarm optimization. Math. Probl. Eng. 2019, 2019, 6812754. [CrossRef]
26. Wang, M.; Wang, Y.; Chen, G. Interval type-2 fuzzy neural network based constrained GPC for NH 3 flow in SCR de-NO x process. Neural Comput. Appl. 2021, 33, 16057–16078. [CrossRef]
27. Pan, D.; Jiang, Z.; Chen, Z.; Gui, W.; Xie, Y.; Yang, C. Temperature measurement and compensation method of blast furnace molten iron based on infrared computer vision. IEEE Trans. Instrum. Meas. 2018, 68, 3576–3588. [CrossRef]
28. Akpan, V.A.; Hassapis, G.D. Nonlinear model identification and adaptive model predictive control using neural networks. ISA Trans. 2011, 50, 177–194. [CrossRef] [PubMed]
29. Chen, C.L.P.; Liu, Z. Broad learning system: An effective and efficient incremental learning system without the need for deep architecture. IEEE Trans. Neural Netw. Learn. Syst. 2017, 29, 10–24. [CrossRef]
30. Yuan, L.; Li, T.; Tong, S.; Xiao, Y.; Shan, Q. Broad learning system approximation-based adaptive optimal control for unknown discrete-time nonlinear systems. IEEE Trans. Syst. Man, Cybern. Syst. 2021, 52, 5028–5038. [CrossRef]
31. Jin, J.-W.; Chen, C.P.; Li, Y.-T. Regularized robust broad learning system for uncertain data modeling. Neurocomputing 2018, 322, 58–69. [CrossRef]
32. Du, J.; Vong, C.-M.; Chen, C.L.P. Novel efficient RNN and LSTM-like architectures: Recurrent and gated broad learning systems and their applications for text classification. IEEE Trans. Cybern. 2020, 51, 1586–1597. [CrossRef]
33. Guo, H.; Sheng, B.; Li, P.; Chen, C.L.P. Multiview high dynamic range image synthesis using fuzzy broad learning system. IEEE Trans. Cybern. 2019, 51, 2735–2747. [CrossRef]
34. Feng, S.; Chen, C.L.P. Fuzzy broad learning system: A novel neuro-fuzzy model for regression and classification. IEEE Trans. Cybern. 2018, 50, 414–424. [CrossRef] [PubMed]
35. Jang, J.-S.R. ANFIS: Adaptive-network-based fuzzy inference system. IEEE Trans. Syst. Man Cybern. 1993, 23, 665–685. [CrossRef]

## Page 23

36. Han, H.; Liu, Z.; Liu, H.; Qiao, J.; Chen, C.L.P. Type-2 fuzzy broad learning system. IEEE Trans. Cybern. 2022, 52, 10352–10363. [CrossRef]  
37. Liu, Z.; Han, H.; Yang, H.; Qiao, J. Design of broad learning-based self-healing predictive control for sludge bulking in wastewater treatment process. IEEE Trans. Ind. Inform. 2022, 19, 6220–6233. [CrossRef]  
38. Xin, M.; Sun, Y.; Li, W.; Yin, J.; Wu, Y.; Long, Y.; Bian, R.; Wang, Y.-N.; Wang, H.; Yang, Y.; et al. Exposure levels of PCDD/Fs from co-landfill scenario with MSW and stabilized fly ash during hydrolysis-acidogenesis. J. Clean. Prod. 2023, 394, 136343. [CrossRef]  
39. Oischinger, J.; Kohl, M.; Meiller, M.; Walberer, J.; Daschner, R.; Hornung, A.; Grafmans, F.; Warnecke, R.; Breitenberger, R.; Dannerbeck, F.; et al. Characterization of different solid fuels from waste for an advanced online fuel control system designed for large-scale incineration plants. Waste Manag. Res. 2023, 42, 126–134. [CrossRef]  
40. Liang, D.; Wang, F.; Lv, G. The resource utilization and environmental assessment of MSWI fly ash with solidification and stabilization: A review. Waste Biomass Valorization 2023, 15, 37–56. [CrossRef]  
41. Liu, J.; Xie, G.; Wang, Z.; Zeng, C.; Fan, X.; Li, Z.; Ren, J.; Xing, F.; Zhang, W. Manufacture of alkali-activated cementitious materials using municipal solid waste incineration (MSWI) ash: Immobilization of heavy metals in MSWI fly ash by MSWI bottom ash. Constr. Build. Mater. 2023, 392, 131848. [CrossRef]  
42. Xia, H.; Tang, J.; Aljerf, L.; Wang, T.; Gao, B.; Xu, Q.; Wang, Q.; Ukaogo, P. Assessment of PCDD/Fs formation and emission characteristics at a municipal solid waste incinerator for one year. Sci. Total. Environ. 2023, 883, 163705. [CrossRef]  
43. Sasi, A.; Zeilinger, M.N.; Köhler, J. Robust adaptive MPC using control contraction metrics. Automatica 2023, 155, 111169. [CrossRef]  
44. Zuo, Z.; Yang, X.; Li, Z.; Wang, Y.; Han, Q.; Wang, L.; Luo, X. MPC-based cooperative control strategy of path planning and trajectory tracking for intelligent vehicles. IEEE Trans. Intell. Veh. 2020, 6, 513–522. [CrossRef]  
45. Taieb, A.; Salhi, H.; Chaari, A. Adaptive TS fuzzy MPC based on particle swarm optimization-cuckoo search algorithm. ISA Trans. 2022, 131, 598–609. [CrossRef] [PubMed]  
46. He, H.; Wang, Y.; Han, R.; Han, M.; Bai, Y.; Liu, Q. An improved MPC-based energy management strategy for hybrid vehicles using V2V and V2I communications. Energy 2021, 225, 120273. [CrossRef]  
47. Trelea, I.C. The particle swarm optimization algorithm: Convergence analysis and parameter selection. Inf. Process. Lett. 2002, 85, 317–325. [CrossRef]  
48. Han, H.; Liu, Z.; Liu, H.; Qiao, J. Knowledge-data-driven model predictive control for a class of nonlinear systems. IEEE Trans. Syst. Man, Cybern. Syst. 2019, 51, 4492–4504. [CrossRef]  
49. Zhao, J.; Dai, H.; Wang, Z.; Chen, C.; Cai, X.; Song, M.; Guo, Z.; Zhang, S.; Wang, X.; Geng, H. Self-organizing modeling and control of activated sludge process based on fuzzy neural network. J. Water Process. Eng. 2023, 53, 103641. [CrossRef]  

Disclaimer/Publisher's Note: The statements, opinions and data contained in all publications are solely those of the individual author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to people or property resulting from any ideas, methods, instructions or products referred to in the content.

