(function () {
  "use strict";
  const STORAGE_KEY = "opt-explore-lang";
  const GROUPS = [
{
  "title": {
    "vi": "Phòng thí nghiệm tích hợp (35)",
    "en": "Built-in Interactive Labs (35)"
  },
  "items": [
    {
      "vi": "Tập lồi & Bao lồi",
      "en": "Convex Sets & Convex Hull",
      "url": "./labs/convex-sets.html"
    },
    {
      "vi": "Ràng buộc lồi & Miền chấp nhận được",
      "en": "Convex Constraints & Feasible Regions",
      "url": "./labs/convex-constraints-feasible-regions.html"
    },
    {
      "vi": "Hàm liên hợp Fenchel & Đối ngẫu",
      "en": "Convex Conjugates & Duality",
      "url": "./labs/convex-conjugates-duality.html"
    },
    {
      "vi": "Hàm lồi & Bất đẳng thức Jensen",
      "en": "Convex Functions Demo",
      "url": "./labs/convex-demo.html"
    },
    {
      "vi": "Phép chiếu lên Tập lồi",
      "en": "Projection onto Convex Sets",
      "url": "./labs/convex-projection.html"
    },
    {
      "vi": "Tổng quan Tối ưu hóa Lồi",
      "en": "Convex Optimization Overview",
      "url": "./labs/convex-optimization-overview.html"
    },
    {
      "vi": "Quy hoạch tuyến tính (LP) cơ bản",
      "en": "Linear Programming Demo",
      "url": "./labs/linear-programming-demo.html"
    },
    {
      "vi": "Minh họa Hình học Quy hoạch tuyến tính",
      "en": "LP Geometric Illustration",
      "url": "./labs/linear-programming-illustration.html"
    },
    {
      "vi": "Nền tảng Toán học Quy hoạch tuyến tính",
      "en": "LP Mathematical Foundation",
      "url": "./labs/lp-math-foundation.html"
    },
    {
      "vi": "Thuật toán Đơn hình (Simplex Demo)",
      "en": "Simplex Algorithm Demo",
      "url": "./labs/simplex-algorithm-demo.html"
    },
    {
      "vi": "Minh họa Đơn hình (Simplex)",
      "en": "Simplex Geometric Illustration",
      "url": "./labs/simplex-illustration.html"
    },
    {
      "vi": "Tối ưu hóa bảng Đơn hình (Tableau)",
      "en": "Simplex Tableau Optimization",
      "url": "./labs/simplex-optimization-demo.html"
    },
    {
      "vi": "Đối ngẫu Quy hoạch tuyến tính",
      "en": "LP Duality Illustration",
      "url": "./labs/lp-duality-illustration.html"
    },
    {
      "vi": "Định lý Đối ngẫu Mạnh & Bù trừ",
      "en": "Strong Duality & Complementary Slackness",
      "url": "./labs/duality-linear-programming.html"
    },
    {
      "vi": "Đối ngẫu Lagrangian tổng quát",
      "en": "General Lagrangian Duality",
      "url": "./labs/lagrangian-duality.html"
    },
    {
      "vi": "Hạ Gradient (Gradient Descent Demo)",
      "en": "Gradient Descent Demo",
      "url": "./labs/gradient-descent-demo.html"
    },
    {
      "vi": "Minh họa Quỹ đạo Hạ Gradient",
      "en": "Gradient Descent Illustration",
      "url": "./labs/gradient-descent-illustration.html"
    },
    {
      "vi": "Tìm kiếm đường Armijo (Backtracking)",
      "en": "Backtracking Line Search",
      "url": "./labs/backtracking-line-search.html"
    },
    {
      "vi": "Hạ Gradient Ngẫu nhiên (SGD Demo)",
      "en": "Stochastic Gradient Descent Demo",
      "url": "./labs/stochastic-gradient-demo.html"
    },
    {
      "vi": "Minh họa SGD & Momentum",
      "en": "SGD & Momentum Illustration",
      "url": "./labs/stochastic-gradient-illustration.html"
    },
    {
      "vi": "Phương pháp Newton bậc hai",
      "en": "Newton Method Illustration",
      "url": "./labs/newton-method-illustration.html"
    },
    {
      "vi": "Mô phỏng Phương pháp Newton",
      "en": "Newton Method Demo",
      "url": "./labs/newtons-method-demo.html"
    },
    {
      "vi": "Phương pháp Tựa-Newton (BFGS Demo)",
      "en": "Quasi-Newton BFGS Demo",
      "url": "./labs/quasi-newton-demo.html"
    },
    {
      "vi": "Minh họa BFGS & L-BFGS",
      "en": "BFGS & L-BFGS Illustration",
      "url": "./labs/quasi-newton-illustration.html"
    },
    {
      "vi": "Phương pháp Dưới-Gradient (Subgradient)",
      "en": "Subgradient Method Demo",
      "url": "./labs/subgradient-demo.html"
    },
    {
      "vi": "Minh họa Dưới-vi phân (Subdifferential)",
      "en": "Subgradient Illustration",
      "url": "./labs/subgradient-illustration.html"
    },
    {
      "vi": "Toán tử Cận kề (Proximal Operator)",
      "en": "Proximal Operator Demo",
      "url": "./labs/proximal-operator-demo.html"
    },
    {
      "vi": "Hạ Gradient Cận kề (ISTA / FISTA)",
      "en": "Proximal Gradient Demo",
      "url": "./labs/proximal-gradient-demo.html"
    },
    {
      "vi": "Minh họa Proximal Gradient",
      "en": "Proximal Gradient Illustration",
      "url": "./labs/proximal-gradient-illustration.html"
    },
    {
      "vi": "Điều kiện tối ưu KKT (Demo)",
      "en": "KKT Conditions Demo",
      "url": "./labs/kkt-conditions-demo.html"
    },
    {
      "vi": "Nhân tử Lagrange & Ràng buộc đẳng thức",
      "en": "Lagrangian & KKT Clean Lab",
      "url": "./labs/lagrangian-kkt-clean.html"
    },
    {
      "vi": "Lagrangian & KKT đầy đủ",
      "en": "Lagrangian & KKT Conditions",
      "url": "./labs/lagrangian-kkt-conditions.html"
    },
    {
      "vi": "Bài toán Bình phương tối thiểu (Least Squares)",
      "en": "Least Squares Problems",
      "url": "./labs/least-squares-problems.html"
    },
    {
      "vi": "Địa hình Hàm mất mát (Loss Landscapes)",
      "en": "Loss Function Landscapes",
      "url": "./labs/loss-function-landscapes.html"
    },
    {
      "vi": "Thuật toán Đơn hình Nelder–Mead (Không đạo hàm)",
      "en": "Nelder-Mead Simplex",
      "url": "./labs/nelder-mead.html"
    }
  ]
},

  {
    "title": {
      "vi": "CS Visual Lab & Open Source",
      "en": "CS Visual Lab & Open Source"
    },
    "items": [
      {
        "vi": "Gradient Descent (CS Visual Lab)",
        "en": "Gradient Descent (CS Visual Lab)",
        "url": "https://cs-visual-lab.vercel.app/modules/11-3-gradient-descent"
      },
      {
        "vi": "Quy hoạch động (CS Visual Lab)",
        "en": "Dynamic Programming (CS Visual Lab)",
        "url": "https://cs-visual-lab.vercel.app/modules/4-12-dynamic-programming"
      },
      {
        "vi": "Visualize Optimization Algorithms",
        "en": "Visualize Optimization Algorithms",
        "url": "https://github.com/jiupinjia/Visualize-Optimization-Algorithms"
      },
      {
        "vi": "Interactive Math — Optimization",
        "en": "Interactive Math — Optimization",
        "url": "https://github.com/nglelinh/interactive_math/tree/main/optimization"
      }
    ]
  }
];
  const btn = document.getElementById("btn-labs");
  const dialog = document.getElementById("labs-dialog");
  const closeBtn = document.getElementById("labs-close");
  const search = document.getElementById("labs-search");
  const tree = document.getElementById("labs-tree");
  const titleEl = document.getElementById("labs-title");
  const subEl = document.getElementById("labs-sub");
  const btnLang = document.getElementById("btn-lang");
  if (!btn || !dialog || !tree) return;

  function getLang() {
    try {
      const saved = localStorage.getItem(STORAGE_KEY);
      if (saved === "en" || saved === "vi") return saved;
    } catch (_) {}
    if (btnLang && btnLang.textContent.trim() === "VI") return "en";
    return "vi";
  }

  function render() {
    const lang = getLang();
    const q = (search && search.value || "").trim().toLowerCase();
    if (titleEl) titleEl.textContent = lang === "en" ? "Interactive Labs & Visualizers" : "Phòng thí nghiệm & Mô phỏng tương tác";
    if (subEl) subEl.textContent = lang === "en" ? "Visualizations for Gradient Descent, Newton, BFGS, and optimization algorithms." : "Tr\u1ef1c quan h\u00f3a Gradient Descent, Newton, BFGS v\u00e0 c\u00e1c thu\u1eadt to\u00e1n t\u1ed1i \u01b0u.";
    if (closeBtn) {
      closeBtn.textContent = lang === "en" ? "✕ Close" : "✕ Đóng";
      closeBtn.setAttribute("aria-label", lang === "en" ? "Close" : "Đóng");
    }
    if (search) search.placeholder = lang === "en" ? "Filter simulations..." : "Tìm nhanh mô phỏng...";

    let html = "";
    let count = 0;
    for (const g of GROUPS) {
      const filtered = g.items.filter((it) => {
        if (!q) return true;
        return it.vi.toLowerCase().includes(q) || it.en.toLowerCase().includes(q) || it.url.toLowerCase().includes(q);
      });
      if (!filtered.length) continue;
      count += filtered.length;
      html += '<div class="ov-group"><h3 class="ov-group-title">' + g.title[lang] + '</h3><div class="csvis-grid">';
      for (const it of filtered) {
        html += '<a class="csvis-card" href="' + it.url + '" target="_blank" rel="noopener noreferrer">' +
          '<span>' + it[lang] + '</span><span class="csvis-card-arrow" aria-hidden="true">↗</span></a>';
      }
      html += "</div></div>";
    }
    tree.innerHTML = count ? html : '<p class="csvis-empty">' + (lang === "en" ? "No matching labs." : "Không tìm thấy mô phỏng phù hợp.") + "</p>";
  }

  btn.addEventListener("click", () => {
    render();
    if (typeof dialog.showModal === "function") dialog.showModal();
    else dialog.setAttribute("open", "open");
    if (search) search.focus();
  });
  if (closeBtn) closeBtn.addEventListener("click", () => dialog.close());
  dialog.addEventListener("click", (e) => { if (e.target === dialog) dialog.close(); });
  if (search) search.addEventListener("input", render);
  if (btnLang) btnLang.addEventListener("click", () => setTimeout(render, 0));
})();
