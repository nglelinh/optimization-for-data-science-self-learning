window.EXPLORE_SCENES = {};
(function () {
  const K = window.ExploreKit;

  window.EXPLORE_SCENES["overview"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Optimization \u2014 Finding Global Minima" : "T\u1ed1i \u01b0u h\u00f3a \u2014 T\u00ecm C\u1ef1c ti\u1ec3u To\u00e0n c\u1ee5c", L === "en" ? "Click each pillar (\u2197) to inspect KKT conditions and iterative solvers" : "B\u1ea5m t\u1eebng tr\u1ee5 c\u1ed9t (\u2197) \u0111\u1ec3 kh\u00e1m ph\u00e1 \u0111i\u1ec1u ki\u1ec7n KKT & thu\u1eadt to\u00e1n l\u1eb7p");
    const c1 = K.card(svg, 42, 102, 274, 466, {
      accent: "#10b981",
      badge: L === "en" ? "PILLAR 1 \u00b7 THEORY" : "TR\u1ee4 C\u1ed8T 1 \u00b7 L\u00dd THUY\u1ebeT",
      title: L === "en" ? "Convex Sets & Functions" : "T\u1eadp l\u1ed3i & H\u00e0m l\u1ed3i",
      sub: "Hessian \u2ab0 0 \u00b7 Jensen \u00b7 Global",
      formula: "f(\u03b8x+(1-\u03b8)y) \u2264 \u03b8f(x)+(1-\u03b8)f(y)",
      targetId: "convexity", go: go
    });
    K.block(svg, "convex-hull", 66, 212, 104, 92, { label: "Convex Set", targetId: "convexity", go: go });
    K.block(svg, "optimization-valley", 188, 212, 104, 92, { label: "Convex Bowl", targetId: "convexity", go: go });
    K.block(svg, "loss-landscape", 94, 344, 170, 108, { label: "Non-Convex", targetId: "convexity", go: go });
    K.mathPill(svg, 179, 498, 224, "\u2207\u00b2f(x) \u2ab0 0 (PSD)", { accent: "#10b981" });
    const c2 = K.card(svg, 343, 102, 274, 466, {
      accent: "#2563eb",
      badge: L === "en" ? "PILLAR 2 \u00b7 SOLVERS" : "TR\u1ee4 C\u1ed8T 2 \u00b7 THU\u1eacT TO\u00c1N",
      title: L === "en" ? "First- & Second-Order Solvers" : "B\u1eadc 1 (GD/Adam) & B\u1eadc 2 (Newton)",
      sub: "SGD \u00b7 Momentum \u00b7 L-BFGS",
      formula: "x_{k+1} = x_k - \u03b7 \u2207f(x_k)",
      targetId: "solvers-1st-2nd", go: go
    });
    K.block(svg, "derivative-tangent", 367, 212, 104, 92, { label: "Gradient", targetId: "solvers-1st-2nd", go: go });
    K.block(svg, "optimization-valley", 489, 212, 104, 92, { label: "Momentum", targetId: "solvers-1st-2nd", go: go });
    K.block(svg, "matrix-grid", 395, 344, 170, 108, { label: "Hessian", targetId: "solvers-1st-2nd", go: go });
    K.mathPill(svg, 480, 498, 224, "Newton: x - [\u2207\u00b2f]\u207b\u00b9\u2207f", { accent: "#2563eb" });
    const c3 = K.card(svg, 644, 102, 274, 466, {
      accent: "#7c3aed",
      badge: L === "en" ? "PILLAR 3 \u00b7 CONSTRAINTS" : "TR\u1ee4 C\u1ed8T 3 \u00b7 R\u00c0NG BU\u1ed8C",
      title: L === "en" ? "KKT, Lagrange & Duality" : "KKT, Lagrange & \u0110\u1ed1i ng\u1eabu",
      sub: "Primal \u00b7 Dual \u00b7 Slater",
      formula: "L(x, \u03bb) = f(x) + \u2211 \u03bb\u1d62 g\u1d62(x)",
      targetId: "kkt-duality", go: go
    });
    K.block(svg, "convex-hull", 668, 212, 104, 92, { label: "Constraints", targetId: "kkt-duality", go: go });
    K.block(svg, "matrix-grid", 790, 212, 104, 92, { label: "Lagrange", targetId: "kkt-duality", go: go });
    K.block(svg, "eigen-transform", 696, 344, 170, 108, { label: "Dual View", targetId: "kkt-duality", go: go });
    K.mathPill(svg, 781, 498, 224, "\u03bb\u1d62 g\u1d62(x*) = 0 (Complementarity)", { accent: "#7c3aed" });
    K.connector(svg, [[316, 330], [343, 330]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[617, 330], [644, 330]], { arrow: true, flow: true, color: "#2563eb" });
    const steps = [
      {
            "ch": "01",
            "title": {
                  "vi": "Hàm lồi",
                  "en": "Convexity"
            },
            "desc": {
                  "vi": "Đảm bảo cực tiểu cục bộ chính là cực tiểu toàn cục.",
                  "en": "Guarantees every local minimum is globally optimal."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Bậc 1 & Bậc 2",
                  "en": "Iterative Solvers"
            },
            "desc": {
                  "vi": "GD đi ngược gradient; Newton tận dụng độ cong Hessian $H^{-1}\\nabla f$.",
                  "en": "GD follows $-\\nabla f$; Newton rescales by curvature $H^{-1}\\nabla f$."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "KKT & Đối ngẫu",
                  "en": "KKT & Duality"
            },
            "desc": {
                  "vi": "Giải bài toán ràng buộc qua hàm Lagrange và bài toán đối ngẫu.",
                  "en": "Solves constrained problems via Lagrangians and duality."
            }
      }
];
    const groups = [c1, c2, c3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["convexity"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Convex Sets & Functions" : "T\u1eadp l\u1ed3i & H\u00e0m l\u1ed3i", L === "en" ? "Recognizing convexity vs non-convex loss landscapes" : "\u0110i\u1ec1u ki\u1ec7n nh\u1eadn di\u1ec7n b\u00e0i to\u00e1n l\u1ed3i v\u00e0 s\u1ef1 kh\u00e1c bi\u1ec7t v\u1edbi non-convex");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Convex Set" : "T\u1eadp kh\u1ea3 thi l\u1ed3i",
      sub: "Ch\u1ee9a m\u1ecdi \u0111o\u1ea1n n\u1ed1i",
      formula: "\u03b8x+(1-\u03b8)y \u2208 C"
    });
    K.block(svg, "convex-hull", 102, 256, 140, 118, { label: "Convex Hull" });
    K.mathPill(svg, 172, 428, 208, "Feasible region", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Convex Function" : "Thung l\u0169ng l\u1ed3i",
      sub: "Duy nh\u1ea5t to\u00e0n c\u1ee5c",
      formula: "\u2207\u00b2f(x) \u2ab0 0"
    });
    K.block(svg, "optimization-valley", 410, 256, 140, 118, { label: "Convex Bowl" });
    K.mathPill(svg, 480, 428, 208, "Local = Global", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Non-Convex" : "B\u1ec1 m\u1eb7t Non-Convex",
      sub: "Saddle points",
      formula: "Deep Loss L(\u03b8)"
    });
    K.block(svg, "loss-landscape", 718, 256, 140, 118, { label: "Saddles" });
    K.mathPill(svg, 788, 428, 208, "Momentum escapes", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "Strong convexity \u03bc > 0 \u21d2 linear convergence", { accent: "#10b981" });
    const steps = [
      {
            "ch": "01",
            "title": {
                  "vi": "Tập lồi",
                  "en": "Convex Set"
            },
            "desc": {
                  "vi": "Mọi đoạn thẳng nối hai điểm khả thi đều nằm hoàn toàn trong miền.",
                  "en": "Every segment joining two feasible points stays inside the set."
            }
      },
      {
            "ch": "01",
            "title": {
                  "vi": "Hàm lồi",
                  "en": "Convex Func"
            },
            "desc": {
                  "vi": "Độ cong luôn hướng lên đảm bảo chỉ có một đáy toàn cục.",
                  "en": "Upward curvature guarantees global optimality at $\\nabla f = 0$."
            }
      },
      {
            "ch": "01",
            "title": {
                  "vi": "Không lồi",
                  "en": "Non-convex"
            },
            "desc": {
                  "vi": "Mạng sâu có vô số điểm yên ngựa — SGD/Momentum giúp thoát nhanh.",
                  "en": "Deep nets have abundant saddle points escaped by SGD noise."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["solvers-1st-2nd"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "First- & Second-Order Solvers" : "B\u1eadc 1 (GD/Adam) & B\u1eadc 2 (Newton)", L === "en" ? "Trading per-iteration cost against convergence speed" : "\u0110\u00e1nh \u0111\u1ed5i chi ph\u00ed m\u1ed7i b\u01b0\u1edbc l\u1eb7p v\u1edbi t\u1ed1c \u0111\u1ed9 h\u1ed9i t\u1ee5");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Gradient Descent" : "Gradient & Step",
      sub: "Backtracking / \u03b7",
      formula: "x - \u03b7\u2207f(x)"
    });
    K.block(svg, "derivative-tangent", 102, 256, 140, 118, { label: "Slope \u2207f" });
    K.mathPill(svg, 172, 428, 208, "O(d) per step", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Momentum / Adam" : "Momentum / Adam",
      sub: "Gi\u1ea3m dao \u0111\u1ed9ng",
      formula: "v \u2190 \u03b2v + \u2207f"
    });
    K.block(svg, "optimization-valley", 410, 256, 140, 118, { label: "Accelerated" });
    K.mathPill(svg, 480, 428, 208, "Adaptive LR", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Newton / BFGS" : "Newton / BFGS",
      sub: "\u0110\u1ed9 cong Hessian",
      formula: "H\u207b\u00b9\u2207f"
    });
    K.block(svg, "matrix-grid", 718, 256, 140, 118, { label: "Hessian H" });
    K.mathPill(svg, 788, 428, 208, "Quadratic rate", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "GD: O(d) cost \u00b7 Newton: O(d\u00b3) cost, quadratic rate", { accent: "#2563eb" });
    const steps = [
      {
            "ch": "02",
            "title": {
                  "vi": "Gradient",
                  "en": "Gradient"
            },
            "desc": {
                  "vi": "Đi theo hướng giảm dốc nhất cục bộ với bước nhảy $\\eta < 2/L$.",
                  "en": "Steps opposite the gradient with stability bound $\\eta < 2/L$."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Quán tính",
                  "en": "Momentum"
            },
            "desc": {
                  "vi": "Tích lũy vận tốc giúp vượt nhanh thung lũng hẹp và giảm zig-zag.",
                  "en": "Accumulates velocity to suppress zig-zagging in narrow valleys."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Độ cong",
                  "en": "Curvature"
            },
            "desc": {
                  "vi": "Newton/BFGS điều chỉnh bước theo Hessian nên bất biến với tỷ lệ trục.",
                  "en": "Newton/BFGS rescale by curvature for scale-invariant steps."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["kkt-duality"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "KKT, Lagrange & Duality" : "KKT, Lagrange & \u0110\u1ed1i ng\u1eabu", L === "en" ? "KKT optimality conditions and strong duality for constraints" : "\u0110i\u1ec1u ki\u1ec7n t\u1ed1i \u01b0u KKT v\u00e0 \u0111\u1ed1i ng\u1eabu m\u1ea1nh cho b\u00e0i to\u00e1n c\u00f3 r\u00e0ng bu\u1ed9c");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Lagrangian" : "H\u00e0m Lagrange",
      sub: "Ph\u1ea1t m\u1ec1m r\u00e0ng bu\u1ed9c",
      formula: "f + \u03bb\u1d40g + \u03bd\u1d40h"
    });
    K.block(svg, "matrix-grid", 102, 256, 140, 118, { label: "L(x,\u03bb,\u03bd)" });
    K.mathPill(svg, 172, 428, 208, "Shadow prices", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "KKT System" : "\u0110i\u1ec1u ki\u1ec7n KKT",
      sub: "B\u00f9 tr\u1eeb \u03bb\u1d62g\u1d62 = 0",
      formula: "\u2207\u2093L = 0"
    });
    K.block(svg, "convex-hull", 410, 256, 140, 118, { label: "Boundary" });
    K.mathPill(svg, 480, 428, 208, "Active constraints", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Dual Problem" : "\u0110\u1ed1i ng\u1eabu m\u1ea1nh",
      sub: "Max dual function",
      formula: "p* = d*"
    });
    K.block(svg, "eigen-transform", 718, 256, 140, 118, { label: "Duality" });
    K.mathPill(svg, 788, 428, 208, "Kernel trick ready", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "Strong duality (Slater): p* = d*", { accent: "#7c3aed" });
    const steps = [
      {
            "ch": "03",
            "title": {
                  "vi": "Lagrange",
                  "en": "Lagrange"
            },
            "desc": {
                  "vi": "Ghép ràng buộc vào hàm mục tiêu bằng nhân tử $\\lambda_i \\ge 0$.",
                  "en": "Absorbs constraints via multipliers $\\lambda_i \\ge 0$."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "KKT",
                  "en": "KKT"
            },
            "desc": {
                  "vi": "Ràng buộc không chạm biên có $\\lambda_i = 0$ (không ảnh hưởng nghiệm).",
                  "en": "Inactive constraints have $\\lambda_i = 0$."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "Đối ngẫu",
                  "en": "Duality"
            },
            "desc": {
                  "vi": "Chuyển sang bài toán đối ngẫu giúp áp dụng Kernel Trick cho SVM.",
                  "en": "The dual formulation unlocks the kernel trick in SVMs."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.CourseExplorer.init({
    storageKey: "opt-explore-lang",
    brand: { vi: "Kh\u00e1m ph\u00e1 T\u1ed1i \u01b0u h\u00f3a", en: "Optimization Explorer" },
    docTitle: { vi: "Kh\u00e1m ph\u00e1 T\u1ed1i \u01b0u h\u00f3a cho Khoa h\u1ecdc D\u1eef li\u1ec7u \u2014 Interactive Explorer", en: "Optimization Explorer \u2014 Interactive Concept Map" },
    rootId: "overview"
  });
})();
