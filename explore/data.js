window.EXPLORE_CHAPTERS = {
  "01": {
    "vi": "Tính lồi & Điều kiện tối ưu",
    "en": "Convexity & Optimality"
  },
  "02": {
    "vi": "Thuật toán bậc 1 & bậc 2",
    "en": "First- & Second-Order Methods"
  },
  "03": {
    "vi": "Ràng buộc, KKT & Đối ngẫu",
    "en": "Constraints, KKT & Duality"
  }
};

window.EXPLORE_NODES = {
  "overview": {
    "id": "overview",
    "level": 1,
    "parent": null,
    "scene": "overview",
    "children": [
      "convexity",
      "solvers-1st-2nd",
      "kkt-duality"
    ],
    "rel": [],
    "chapters": [
      "01",
      "02",
      "03"
    ],
    "title": {
      "vi": "Bản đồ Tối ưu hóa cho Khoa học Dữ liệu",
      "en": "Optimization for Data Science Map"
    },
    "lead": {
      "vi": "Từ hàm lồi và điều kiện KKT đến Gradient Descent, Momentum, Newton/BFGS và tối ưu có ràng buộc.",
      "en": "From convexity and KKT conditions to Gradient Descent, Momentum, Newton/BFGS, and duality."
    },
    "what": {
      "vi": "Hầu hết bài toán huấn luyện AI và ra quyết định đều quy về tìm $\\arg\\min_{x \\in \\mathcal{C}} f(x)$.",
      "en": "Almost every ML training and decision problem reduces to minimizing $f(x)$ over a feasible set $\\mathcal{C}$."
    },
    "how": {
      "vi": "Với hàm lồi khả vi, mọi điểm dừng đều là cực tiểu toàn cục: $$\\nabla f(x^*) = 0 \\iff x^* \\in \\arg\\min f(x)$$",
      "en": "For differentiable convex functions, every stationary point is global: $$\\nabla f(x^*) = 0 \\iff x^* \\in \\arg\\min f(x)$$"
    },
    "why": {
      "vi": "Hiểu tốc độ hội tụ $O(1/k)$ vs tuyến tính vs bậc hai giúp chọn đúng bộ tối ưu cho từng bài toán.",
      "en": "Understanding sublinear, linear, and quadratic rates guides picking the right solver."
    },
    "specs": [
      [
        {
          "vi": "Bậc 1",
          "en": "First-order"
        },
        "GD, SGD, Momentum, Adam, Proximal"
      ],
      [
        {
          "vi": "Bậc 2",
          "en": "Second-order"
        },
        "Newton, L-BFGS, Gauss-Newton"
      ],
      [
        {
          "vi": "Ràng buộc",
          "en": "Constrained"
        },
        "KKT, Lagrange Duality, ADMM"
      ]
    ],
    "fact": {
      "vi": "Mở ↗ Interactive Labs để xem quỹ đạo hội tụ trực quan của Gradient Descent, Newton và BFGS.",
      "en": "Open ↗ Interactive Labs to compare trajectories of Gradient Descent, Newton, and BFGS."
    }
  },
  "convexity": {
    "id": "convexity",
    "level": 2,
    "parent": "overview",
    "scene": "convexity",
    "children": [],
    "rel": [
      "solvers-1st-2nd",
      "kkt-duality"
    ],
    "chapters": [
      "01"
    ],
    "title": {
      "vi": "Tập lồi & Hàm lồi",
      "en": "Convex Sets & Functions"
    },
    "lead": {
      "vi": "Ranh giới quan trọng nhất trong tối ưu không phải tuyến tính vs phi tuyến mà là lồi vs không lồi.",
      "en": "The decisive watershed in optimization is convex vs non-convex, not linear vs nonlinear."
    },
    "what": {
      "vi": "Hàm lồi có đồ thị luôn nằm trên tiếp tuyến của nó; ma trận Hessian nửa xác định dương ($\\nabla^2 f \\succeq 0$).",
      "en": "Convex functions lie above their tangents and have positive semidefinite Hessians ($\\nabla^2 f \\succeq 0$)."
    },
    "how": {
      "vi": "Điều kiện bậc 1 cho hàm lồi: $$f(y) \\ge f(x) + \\nabla f(x)^\\top (y - x)$$",
      "en": "First-order convexity condition: $$f(y) \\ge f(x) + \\nabla f(x)^\\top (y - x)$$"
    },
    "why": {
      "vi": "Đảm bảo thuật toán lặp không bị kẹt ở cực tiểu cục bộ giả.",
      "en": "Guarantees iterative algorithms cannot get trapped in spurious local minima."
    },
    "specs": [
      [
        {
          "vi": "Bài toán lồi",
          "en": "Convex"
        },
        "LP, QP, Lasso, Ridge, Logistic, SVM"
      ],
      [
        {
          "vi": "Không lồi",
          "en": "Non-convex"
        },
        "Deep Neural Networks (nhiều điểm yên ngựa)"
      ]
    ],
    "fact": {
      "vi": "Số điều kiện $\\kappa = L/\\mu$ quyết định mức độ 'dẹt' của thung lũng và tốc độ zig-zag của GD.",
      "en": "Condition number $\\kappa = L/\\mu$ measures valley elongation and GD zig-zagging."
    }
  },
  "solvers-1st-2nd": {
    "id": "solvers-1st-2nd",
    "level": 2,
    "parent": "overview",
    "scene": "solvers-1st-2nd",
    "children": [],
    "rel": [
      "convexity",
      "kkt-duality"
    ],
    "chapters": [
      "02"
    ],
    "title": {
      "vi": "Bậc 1 (GD/Adam) & Bậc 2 (Newton)",
      "en": "First- & Second-Order Solvers"
    },
    "lead": {
      "vi": "Dữ liệu lớn chuộng bậc 1 (SGD/Adam) vì rẻ; bài toán vừa chuộng L-BFGS hội tụ siêu nhanh.",
      "en": "Huge models favor first-order SGD/Adam; medium problems love quasi-Newton L-BFGS."
    },
    "what": {
      "vi": "Gradient Descent chỉ dùng đạo hàm bậc 1; Newton và BFGS tận dụng thông tin độ cong bậc 2.",
      "en": "GD uses first-order slopes; Newton and BFGS incorporate second-order curvature."
    },
    "how": {
      "vi": "Bước cập nhật Newton: $$x_{k+1} = x_k - [\\nabla^2 f(x_k)]^{-1} \\nabla f(x_k)$$",
      "en": "Newton update step: $$x_{k+1} = x_k - [\\nabla^2 f(x_k)]^{-1} \\nabla f(x_k)$$"
    },
    "why": {
      "vi": "Lựa chọn đúng thuật toán giúp rút ngắn thời gian huấn luyện từ nhiều giờ xuống vài giây.",
      "en": "Picking the right solver cuts optimization time from hours to seconds."
    },
    "specs": [
      [
        {
          "vi": "GD (lồi)",
          "en": "GD (convex)"
        },
        "$O(1/k)$, mạnh lồi $O((1-1/\\kappa)^k)$"
      ],
      [
        {
          "vi": "Newton",
          "en": "Newton"
        },
        "Hội tụ bậc hai gần nghiệm $x^*$"
      ]
    ],
    "fact": {
      "vi": "Quasi-Newton L-BFGS xấp xỉ nghịch đảo Hessian chỉ từ $m$ vector gradient gần nhất.",
      "en": "L-BFGS approximates the inverse Hessian using only the last $m$ gradient pairs."
    }
  },
  "kkt-duality": {
    "id": "kkt-duality",
    "level": 2,
    "parent": "overview",
    "scene": "kkt-duality",
    "children": [],
    "rel": [
      "convexity",
      "solvers-1st-2nd"
    ],
    "chapters": [
      "03"
    ],
    "title": {
      "vi": "KKT, Lagrange & Đối ngẫu",
      "en": "KKT, Lagrange & Duality"
    },
    "lead": {
      "vi": "Nhân tử Lagrange biến ràng buộc cứng thành giá bóng (shadow price) trong hàm mục tiêu.",
      "en": "Lagrange multipliers turn hard constraints into shadow prices inside the objective."
    },
    "what": {
      "vi": "Hệ điều kiện KKT gồm: dừng, khả thi gốc, khả thi đối ngẫu và bù trừ ($\\lambda_i g_i = 0$).",
      "en": "KKT combines stationarity, primal/dual feasibility, and complementary slackness."
    },
    "how": {
      "vi": "Bài toán đối ngẫu Lagrange: $$g(\\lambda, \\nu) = \\inf_x \\mathcal{L}(x, \\lambda, \\nu) \\le p^*$$",
      "en": "Lagrange dual function: $$g(\\lambda, \\nu) = \\inf_x \\mathcal{L}(x, \\lambda, \\nu) \\le p^*$$"
    },
    "why": {
      "vi": "Nền tảng của SVM (support vectors chính là $\\lambda_i > 0$), Lasso và quy hoạch tuyến tính.",
      "en": "Drives SVMs (support vectors have $\\lambda_i > 0$), Lasso, and linear programming."
    },
    "specs": [
      [
        {
          "vi": "Đối ngẫu yếu",
          "en": "Weak duality"
        },
        "Luôn đúng: $d^* \\le p^*$"
      ],
      [
        {
          "vi": "Đối ngẫu mạnh",
          "en": "Strong duality"
        },
        "$d^* = p^*$ (Slater cho bài toán lồi)"
      ]
    ],
    "fact": {
      "vi": "Trong SVM, chỉ những điểm nằm sát lề mới có $\\lambda_i > 0$ — gọi là Support Vectors.",
      "en": "In SVMs, only points on the margin have $\\lambda_i > 0$ — the Support Vectors."
    }
  }
};
