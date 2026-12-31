# Optimization reels (Manim)
Render 1080x1920 scenes (`manim -qh`), captions only (no voice-over). Scenes: gd_step.py (GD), subgradient.py (Sub), newton.py (Newton), bfgs_race.py (QN). Shared helpers: common.py, common_b.py. Output goes to public/videos/reels/*_{vi,en}.mp4.
Second wave: prox_shrink.py (Prox), central_path.py (Path), frank_wolfe.py (FW).

Long reels (21/11, 65–95 s, 5 stages: setup, key idea, algorithm with numpy values, contrast, takeaway): r_*.py with shared layout rl.py and numerics o3lib.py.
Render one: `REEL_LANG=vi manim -qh r_cd.py Cd` (env: ~/teaching/.venv-manim, conda-forge manim 0.22). Scene map:
r_gd GD gd-step-sizes | r_sub Sub subgradient-fan | r_newton Newton newton-parabola | r_bfgs QN bfgs-vs-gd | r_prox Prox prox-shrink |
r_path Path central-path | r_fw FW frank-wolfe | r_polyak Polyak polyak-step | r_game Game matrix-game | r_dual Dual dual-lower-bound |
r_ld LassoDual lasso-dual | r_kkt Kkt kkt-normals | r_pd Pdip primal-dual-ipm | r_pn Pn prox-newton | r_dd Dec dual-decomposition |
r_admm Admm admm-lasso | r_cd Cd coordinate-descent | r_bnb Bnb branch-bound | r_cut Cut gomory-cut

Third wave (22/11, about 2:40–4 min, same 5 stages, one scene per lesson group; numbers checked by numpy asserts at import):
r_mom Mom momentum-nesterov | r_sgd Sgd sgd-minibatch | r_ada Ada adagrad-rmsprop-adam | r_simplex Simplex simplex-pivots |
r_kktw KktW kkt-water-filling | r_slater Slater strong-duality-slater | r_ls Ls line-search | r_fista Fista ista-fista |
r_maxflow MaxFlow max-flow-min-cut | r_saddle Saddle saddle-escape
Preview fast: `FAST=1 REEL_LANG=vi manim -ql r_mom.py Mom`. Compress: `ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 26 -pix_fmt yuv420p -movflags +faststart -an out.mp4`.

Fourth wave (23/11, about 2:45–3:10, silent, same 5 stages; numbers checked by numpy asserts at import):
r_cvx Cvx convexity-tests (03-01-01, 03-01-03) | r_foc Foc first-order-optimality (04-03) | r_ndec NDec newton-decrement (14-03) |
r_lbfgs Lbfgs l-bfgs (18-07) | r_admmg AdmmG admm-general (20-04-01) | r_ad Ad autodiff-forward-reverse (27-02, 27-03) |
r_pl Pl pl-condition (28-05) | r_fedavg FedAvg fedavg-drift (29-02)
Preview fast: `FAST=1 REEL_LANG=vi manim -ql r_cvx.py Cvx`. Final: `REEL_LANG=vi manim -qh r_cvx.py Cvx` (and `en`), then the same ffmpeg command as above.
Vietnamese narration drafts for later dubbing, with measured stage/caption times: `vo_scripts_batch2.py` (same `(k, offset, text)` format as `vo/narration_vi.py`).

Fifth wave (23/11, extended in place to about 2:50–3:30, silent, same 5 stages, same output names): the 9 shortest long reels
r_admm Admm admm-lasso | r_bfgs QN bfgs-vs-gd | r_dd Dec dual-decomposition | r_cut Cut gomory-cut | r_kkt Kkt kkt-normals |
r_pd Pdip primal-dual-ipm | r_newton Newton newton-parabola | r_bnb Bnb branch-bound | r_gd GD gd-step-sizes
now add derivations, worked hand-computed rounds and extra contrasts (numbers checked by numpy asserts at import). Narration drafts with measured times: `vo_scripts_batch3.py`.
| `opt_convex_vs_nonconvex.py` | `ConvexVsNonconvex` | `convex-vs-nonconvex_vi.mp4` | `01_02_convex_optimization_problem` |
| `opt_convex_sets.py` | `ConvexSetsHulls` | `convex-sets-hulls_vi.mp4` | `02_01_03_Convex-set` |
| `opt_0001_continuity.py` | `OptContinuity` | `opt-0001-continuity-lipschitz.mp4` | `00_01_01_Continuity_and_Uniform_Continuity` (184.6s, ambient audio) |
| `opt_0003_gradient.py` | `OptGradient` | `opt-0003-gradient-directional.mp4` | `00_01_03_Gradient_and_Directional_Derivatives` (188.0s, ambient audio) |
| `opt_0004_taylor.py` | `OptTaylor` | `opt-0004-taylor-newton.mp4` | `00_01_04_Taylor_Series` (185.2s, ambient audio) |
| `opt_0002_multivar.py` | `OptMultivar` | `opt-0002-multivar-hessian.mp4` | `00_01_02_Derivatives_and_Multivariable_Calculus` (183.2s, ambient audio) |
| `opt_0021_vectors.py` | `OptVectors` | `opt-0021-vectors-norms.mp4` | `00_02_01_Vectors_and_Vector_Spaces` (181.2s, ambient audio) |
| `opt_0022_matrices.py` | `OptMatrices` | `opt-0022-matrices-transforms.mp4` | `00_02_02_Matrices_and_Linear_Transformations` (186.3s, ambient audio) |
| `opt_0023_eigen.py` | `OptEigen` | `opt-0023-eigen-conditioning.mp4` | `00_02_03_Eigenvalues_and_Eigenvectors` (186.1s, ambient audio) |
| `opt_0031_sets.py` | `OptSets` | `opt-0031-set-theory.mp4` | `00_03_01_Set_Theory_Fundamentals` (187.0s, ambient audio) |
| `opt_0032_topology.py` | `OptRealTopology` | `opt-0032-real-topology.mp4` | `00_03_02_Topology_in_Real_Analysis` (185.2s, ambient audio) |
| `opt_0041_prob.py` | `OptProbBasics` | `opt-0041-probability-basics.mp4` | `00_04_01_Basic_Probability_Theory` (185.2s, ambient audio) |
| `opt_0042_dists.py` | `OptProbDists` | `opt-0042-probability-distributions.mp4` | `00_04_02_Common_Probability_Distributions` (185.1s, ambient audio) |
| `opt_0043_mle.py` | `OptMLE` | `opt-0043-likelihood-mle.mp4` | `00_04_03_Likelihood_and_Maximum_Likelihood_Estimation` (186.3s, ambient audio) |
| `opt_0000_intro.py` | `OptCh00Intro` | `opt-0000-chapter00-roadmap.mp4` | `00_Introduction` (183.4s, ambient audio) |
| `opt_0010_calc_overview.py` | `OptCalcOverview` | `opt-0010-calculus-overview.mp4` | `00_01_Calculus` (182.9s, ambient audio) |
| `opt_0020_linalg_overview.py` | `OptLinalgOverview` | `opt-0020-linalg-overview.mp4` | `00_02_Basic_Linear_Algebra` (185.7s, ambient audio) |
| `opt_0030_analysis_overview.py` | `OptAnalysisOverview` | `opt-0030-real-analysis-overview.mp4` | `00_03_Real_Analysis_and_Set_Theory` (184.4s, ambient audio) |
| `opt_0040_prob_overview.py` | `OptProbOverview` | `opt-0040-prob-stats-overview.mp4` | `00_04_Probability_and_Statistics` (188.1s, ambient audio) |
| `opt_0050_apps.py` | `OptCh00Apps` | `opt-0050-foundations-applications.mp4` | `00_05_Applications_Recent` (188.2s, ambient audio) |
| `opt_0060_quiz_review.py` | `OptCh00QuizReview` | `opt-0060-chapter00-synthesis.mp4` | `00_06_Quiz_Basic_Concepts` (186.0s, ambient audio) |
| `opt_0100_intro.py` | `OptCh01Intro` | `opt-0100-intro-optimization.mp4` | `01_00_Introduction` (186.2s, ambient audio) |
| `opt_0101_problems.py` | `OptCh01Problems` | `opt-0101-optimization-problems.mp4` | `01_01_optimization_problems` (186.0s, ambient audio) |
| `opt_0103_goals.py` | `OptCh01Goals` | `opt-0103-goals-topics.mp4` | `01_03_goals_and_topics` (186.0s, ambient audio) |
| `opt_0104_history.py` | `OptCh01History` | `opt-0104-convex-history.mp4` | `01_04_brief_history_of_convex_optimization` (186.0s, ambient audio) |
| `opt_0105_apps.py` | `OptCh01Apps` | `opt-0105-applications-recent.mp4` | `01_05_Applications_Recent` (186.1s, ambient audio) |
| `opt_0106_quiz.py` | `OptCh01Quiz` | `opt-0106-quiz-review.mp4` | `01_06_Quiz_Optimization_Problems` (186.1s, ambient audio) |
| `opt_0107_exercises.py` | `OptCh01Exercises` | `opt-0107-practical-exercises.mp4` | `01_07_Practical_Exercises_Introduction` (186.0s, ambient audio) |
| `opt_0200_convex_sets_overview.py` | `OptCh02Overview` | `opt-0200-convex-sets-overview.mp4` | `02_Convex_sets` (183.9s, ambient audio) |
| `opt_0210_affine_convex.py` | `OptAffineConvex` | `opt-0210-affine-and-convex.mp4` | `02_01_Affine_and_Convex_Sets` (185.8s, ambient audio) |
| `opt_0211_line_segment_ray.py` | `OptLineSegRay` | `opt-0211-line-segment-ray.mp4` | `02_01_01_Line_line_segment_ray` (185.5s, ambient audio) |
| `opt_0212_affine_set.py` | `OptAffineSet` | `opt-0212-affine-set.mp4` | `02_01_02_Affine_set` (185.1s, ambient audio) |
| `opt_0214_convex_cone.py` | `OptConvexCone` | `opt-0214-convex-cone.mp4` | `02_01_04_Convex_cone` (185.4s, ambient audio) |
| `opt_0215_hyperplane.py` | `OptHyperplane` | `opt-0215-hyperplane-halfspace.mp4` | `02_01_05_Hyperplane` (185.8s, ambient audio) |
| `opt_0220_examples_overview.py` | `OptCh02Examples` | `opt-0220-important-examples.mp4` | `02_02_Some_important_examples` (192.4s, ambient audio) |
| `opt_0221_convex_examples.py` | `OptConvexExamples` | `opt-0221-convex-sets-examples.mp4` | `02_02_01_Convex_sets_examples` (185.1s, ambient audio) |
| `opt_0222_cone_examples.py` | `OptConeExamples` | `opt-0222-convex-cone-examples.mp4` | `02_02_02_Convex_cone_examples` (185.6s, ambient audio) |
| `opt_0230_preserve_ops.py` | `OptPreserveConvex` | `opt-0230-preserve-convexity.mp4` | `02_03_Operations_that_preserve_convexity` (184.4s, ambient audio) |
| `opt_0240_gen_ineq.py` | `OptGenIneq` | `opt-0240-generalized-inequalities.mp4` | `02_04_Generalized_inequalities` (183.5s, ambient audio) |
| `opt_0250_separating_hp.py` | `OptSepSupHyperplanes` | `opt-0250-separating-supporting-hyperplanes.mp4` | `02_05_Separating_and_supporting_hyperplanes` (182.1s, ambient audio) |
| `opt_0260_dual_overview.py` | `OptDualOverview` | `opt-0260-dual-cones-overview.mp4` | `02_06_Dual_cones_and_generalized_inequalities` (182.0s, ambient audio) |
| `opt_0261_dual_cones.py` | `OptDualCones` | `opt-0261-dual-cones.mp4` | `02_06_01_Dual_cones` (184.9s, ambient audio) |
| `opt_0262_dual_ineq.py` | `OptDualGenIneq` | `opt-0262-dual-generalized-inequalities.mp4` | `02_06_02_Dual_generalized_inequalities` (185.6s, ambient audio) |
| `opt_0270_apps.py` | `OptCh02Apps` | `opt-0270-convex-sets-applications.mp4` | `02_07_Applications_Recent` (184.3s, ambient audio) |
| `opt_0280_quiz.py` | `OptCh02Quiz` | `opt-0280-convex-sets-quiz.mp4` | `02_08_Quiz_Convex_Sets` (184.3s, ambient audio) |
| `opt_0290_exercises.py` | `OptCh02Exercises` | `opt-0290-convex-sets-exercises.mp4` | `02_09_Practical_Exercises_Convex_Sets` (183.7s, ambient audio) |
| `opt_0300_convex_funcs_overview.py` | `OptCh03Overview` | `opt-0300-convex-functions-overview.mp4` | `03_00_Convex_functions` (184.4s, ambient audio) |
| `opt_0310_basic_props.py` | `OptBasicProps` | `opt-0310-basic-properties.mp4` | `03_01_00_Basic_properties_and_examples` (186.8s, ambient audio) |
| `opt_0312_convex_examples.py` | `OptConvexFuncExamples` | `opt-0312-convex-function-examples.mp4` | `03_01_02_examples_of_convex_function` (188.9s, ambient audio) |
| `opt_0320_preserve_ops.py` | `OptPreserveConvexFuncs` | `opt-0320-operations-preserve-convexity.mp4` | `03_02_operations_that_preserve_convexity` (181.9s, ambient audio) |
| `opt_0330_conjugate.py` | `OptConjugate` | `opt-0330-conjugate-function.mp4` | `03_03_the_conjugate_function` (188.8s, ambient audio) |
| `opt_0340_quasiconvex_overview.py` | `OptQuasiconvexOverview` | `opt-0340-quasiconvex-overview.mp4` | `03_04_00_Quasiconvex_functions` (184.2s, ambient audio) |
| `opt_0341_quasiconvex_def.py` | `OptQuasiconvexDef` | `opt-0341-quasiconvex-definition.mp4` | `03_04_01_quasiconvex_functions_definition_and_examples` (186.0s, ambient audio) |
| `opt_0342_quasiconvex_props.py` | `OptQuasiconvexProps` | `opt-0342-quasiconvex-properties.mp4` | `03_04_02_basic_properties_of_quasiconvex_functions` (185.4s, ambient audio) |
| `opt_0343_diff_quasiconvex.py` | `OptDiffQuasiconvex` | `opt-0343-differentiable-quasiconvex.mp4` | `03_04_03_differentiable_quasiconvex_functions` (184.0s, ambient audio) |
| `opt_0344_preserve_quasiconvex.py` | `OptPreserveQuasiconvex` | `opt-0344-preserve-quasiconvexity.mp4` | `03_04_04_operations_that_preserve_quasiconvexity` (186.7s, ambient audio) |
| `opt_0350_log_concave.py` | `OptLogConcave` | `opt-0350-log-concave-convex.mp4` | `03_05_log_concave_and_log_convex_functions` (186.2s, ambient audio) |
| `opt_0360_gen_ineq_convex.py` | `OptGenIneqConvex` | `opt-0360-convexity-generalized-ineq.mp4` | `03_06_convexity_with_respect_to_generalized_inequalities` (183.5s, ambient audio) |
| `opt_0370_euclid_norm_proof.py` | `OptEuclidNormProof` | `opt-0370-euclidean-norm-convexity.mp4` | `03_07_euclidean_norm_convexity_proof` (185.0s, ambient audio) |
| `opt_0380_apps.py` | `OptCh03Apps` | `opt-0380-convex-functions-applications.mp4` | `03_08_Applications_Recent` (184.9s, ambient audio) |
| `opt_0390_quiz.py` | `OptCh03Quiz` | `opt-0390-convex-functions-quiz.mp4` | `03_09_Quiz_Convex_Functions` (181.8s, ambient audio) |
| `opt_0395_exercises.py` | `OptCh03Exercises` | `opt-0395-convex-functions-exercises.mp4` | `03_10_Practical_Exercises_Convex_Functions` (184.1s, ambient audio) |
| `opt_0400_basics_overview.py` | `OptCh04Overview` | `opt-0400-convex-opt-basics.mp4` | `04_00_Convex_optimization_basics` (187.3s, ambient audio) |
| `opt_0401_terminology.py` | `OptTerminology` | `opt-0401-basic-terminology.mp4` | `04_01_Basic_terminology` (186.2s, ambient audio) |
| `opt_0402_solution_sets.py` | `OptSolutionSets` | `opt-0402-convex-solution-sets.mp4` | `04_02_Convex_solution_sets` (185.8s, ambient audio) |
| `opt_0404_partial_opt.py` | `OptPartialOpt` | `opt-0404-partial-optimization.mp4` | `04_04_Partial_optimization` (185.8s, ambient audio) |
| `opt_0405_transformations.py` | `OptTransformations` | `opt-0405-transformations-change-vars.mp4` | `04_05_Transformations_and_change_of_variables` (184.0s, ambient audio) |
| `opt_0406_elim_eq.py` | `OptElimEquality` | `opt-0406-eliminating-equality.mp4` | `04_06_Eliminating_equality_constraints` (185.4s, ambient audio) |
| `opt_0407_slack_vars.py` | `OptSlackVars` | `opt-0407-slack-variables.mp4` | `04_07_Slack_variables` (185.0s, ambient audio) |
| `opt_0408_relaxation.py` | `OptRelaxation` | `opt-0408-relaxation.mp4` | `04_08_Relaxation` (186.1s, ambient audio) |
| `opt_0409_apps.py` | `OptCh04Apps` | `opt-0409-convex-opt-applications.mp4` | `04_09_Applications_Recent` (184.0s, ambient audio) |
| `opt_0410_quiz.py` | `OptCh04Quiz` | `opt-0410-convex-opt-quiz.mp4` | `04_10_Quiz_Convex_Optimization_Basics` (184.7s, ambient audio) |
| `opt_0411_exercises.py` | `OptCh04Exercises` | `opt-0411-convex-opt-exercises.mp4` | `04_11_Practical_Exercises_Convex_Optimization_Problems` (184.5s, ambient audio) |
| `opt_0500_canonical_overview.py` | `OptCh05Overview` | `opt-0500-canonical-problems.mp4` | `05_00_Canonical_Problems` (186.9s, ambient audio) |
| `opt_0501_lp.py` | `OptLinearProg` | `opt-0501-linear-programming.mp4` | `05_01_Linear_Programming_(LP)` (184.5s, ambient audio) |
| `opt_0502_qp.py` | `OptQuadraticProg` | `opt-0502-quadratic-programming.mp4` | `05_02_Quadratic_Programming_(QP)` (185.3s, ambient audio) |
| `opt_0521_least_squares.py` | `OptLeastSquares` | `opt-0521-least-squares.mp4` | `05_02_01_Least_Square` (186.0s, ambient audio) |
| `opt_0522_gp.py` | `OptGeomProg` | `opt-0522-geometric-programming.mp4` | `05_02_02_Geometric_Programming` (189.3s, ambient audio) |
| `opt_0523_linreg_stat.py` | `OptLinRegStat` | `opt-0523-linear-regression-stat.mp4` | `05_02_03_Linear_Regression_Statistical_View` (185.3s, ambient audio) |
| `opt_0524_logreg.py` | `OptLogReg` | `opt-0524-logistic-regression.mp4` | `05_02_04_Logistic_Regression` (186.7s, ambient audio) |
| `opt_0503_qcqp.py` | `OptQCQP` | `opt-0503-qcqp.mp4` | `05_03_Quadratically_Constrained_Quadratic_Programming_(QCQP)` (185.6s, ambient audio) |
| `opt_0504_socp.py` | `OptSOCP` | `opt-0504-socp.mp4` | `05_04_Second_Order_Cone_Programming_(SOCP)` (183.3s, ambient audio) |
| `opt_0505_sdp.py` | `OptSDP` | `opt-0505-sdp.mp4` | `05_05_Semidefinite_Programming_(SDP)` (186.1s, ambient audio) |
| `opt_0506_conic.py` | `OptConicProg` | `opt-0506-conic-programming.mp4` | `05_06_Conic_Programming_(CP)` (187.1s, ambient audio) |
| `opt_0507_dcp_cvxpy.py` | `OptDcpCvxpy` | `opt-0507-dcp-cvxpy.mp4` | `05_07_Modeling_with_DCP_CVXPY` (180.4s, ambient audio) |
| `opt_0508_apps.py` | `OptCh05Apps` | `opt-0508-canonical-applications.mp4` | `05_08_Applications_Recent` (184.9s, ambient audio) |
| `opt_0509_quiz.py` | `OptCh05Quiz` | `opt-0509-canonical-quiz.mp4` | `05_09_Quiz_Canonical_Problems` (184.3s, ambient audio) |
| `opt_0510_exercises.py` | `OptCh05Exercises` | `opt-0510-canonical-exercises.mp4` | `05_10_Practical_Exercises_Canonical_Problems` (184.9s, ambient audio) |
| `opt_0600_gd_overview.py` | `OptCh06Overview` | `opt-0600-gradient-descent-overview.mp4` | `06_00_gradient_descent` (185.2s, ambient audio) |
| `opt_0615_hessian_approx.py` | `OptHessianApprox` | `opt-0615-hessian-approximation.mp4` | `06_01_05_hessian_approximation` (184.1s, ambient audio) |
| `opt_0616_hessian_ex.py` | `OptHessianEx` | `opt-0616-hessian-exercises.mp4` | `06_01_06_hessian_exercises` (183.3s, ambient audio) |
| `opt_0620_step_sizes.py` | `OptStepSizes` | `opt-0620-choose-step-sizes.mp4` | `06_02_how_to_choose_step_sizes` (185.3s, ambient audio) |
| `opt_0630_convergence_overview.py` | `OptConvOverview` | `opt-0630-convergence-analysis.mp4` | `06_03_convergence_analysis` (183.6s, ambient audio) |
| `opt_0631_quad_upper.py` | `OptQuadUpperBound` | `opt-0631-quadratic-upper-bound.mp4` | `06_03_01_convex_function_quadratic_upper_bound` (180.2s, ambient audio) |
| `opt_0632_conv_proof.py` | `OptConvProof` | `opt-0632-convergence-proof.mp4` | `06_03_02_convergence_analysis_and_proof` (181.2s, ambient audio) |
| `opt_0633_backtracking_conv.py` | `OptBacktrackingConv` | `opt-0633-backtracking-convergence.mp4` | `06_03_03_convergence_analysis_for_backtracking` (181.8s, ambient audio) |
| `opt_0634_strong_convex_conv.py` | `OptStrongConvexConv` | `opt-0634-strong-convexity-conv.mp4` | `06_03_04_convergence_analysis_under_strong_convexity` (182.5s, ambient audio) |
| `opt_0635_conditions_prac.py` | `OptConditionsPrac` | `opt-0635-conditions-practicalities.mp4` | `06_03_05_look_at_the_conditions_and_practicalities` (184.1s, ambient audio) |
| `opt_0636_can_we_do_better.py` | `OptCanWeDoBetter` | `opt-0636-can-we-do-better.mp4` | `06_03_06_can_we_do_better` (184.1s, ambient audio) |
| `opt_0640_grad_boost.py` | `OptGradBoost` | `opt-0640-gradient-boosting.mp4` | `06_04_gradient_boosting` (181.8s, ambient audio) |
| `opt_0670_reg_loss.py` | `OptRegLoss` | `opt-0670-regularization-losses.mp4` | `06_07_regularization_and_loss_functions` (183.1s, ambient audio) |
| `opt_0680_apps.py` | `OptCh06Apps` | `opt-0680-gd-applications.mp4` | `06_08_Applications_Recent` (184.1s, ambient audio) |
| `opt_0690_quiz.py` | `OptCh06Quiz` | `opt-0690-gd-quiz.mp4` | `06_09_Quiz_Gradient_Descent` (184.1s, ambient audio) |
| `opt_0695_review_ch00_06.py` | `OptReviewCh0006` | `opt-0695-review-ch00-06.mp4` | `06_10_Comprehensive_Review_Ch00-06` (181.9s, ambient audio) |
| `opt_0699_exercises.py` | `OptCh06Exercises` | `opt-0699-gd-exercises.mp4` | `06_11_Practical_Exercises_Optimization_Algorithms` (184.1s, ambient audio) |
| `opt_2806_asot.py` | `ASOTDeepReel` | `opt-2806-asot-optimal-transport.mp4` | `28_06_asot_optimal_transport` (240.6s, Vietnamese Algenib VO) |
