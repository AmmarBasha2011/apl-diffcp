Last updated: 2026-12-19

# مكتبة diffcp للغة APL

مكتبة diffcp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `diffcp`.

## التثبيت

```
عمار مكتبة تحميل diffcp
```

أو من داخل مشروعك:

```apl
استورد diffcp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `diffcp`، فلازم تكون متسطبة:

```
pip install diffcp
```

## الكلمات اللي بتضيفها

**38 عنصراً عربياً** (الدوال: 26، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديف_سي_بي_كون_بروجرام_بي` | `diffcp.cone_program.pi` | دالة |
| `ديف_سي_بي_كون_بروجرام_بيرموت_بسد_روس` | `diffcp.cone_program.permute_psd_rows` | دالة |
| `ديف_سي_بي_كون_بروجرام_سولف_اند_ديريفاتيف` | `diffcp.cone_program.solve_and_derivative` | دالة |
| `ديف_سي_بي_كون_بروجرام_سولف_اند_ديريفاتيف_باتش` | `diffcp.cone_program.solve_and_derivative_batch` | دالة |
| `ديف_سي_بي_كون_بروجرام_سولف_اند_ديريفاتيف_غلاف` | `diffcp.cone_program.solve_and_derivative_wrapper` | دالة |
| `ديف_سي_بي_كون_بروجرام_سولف_اند_ديريفاتيف_ينتيرنال` | `diffcp.cone_program.solve_and_derivative_internal` | دالة |
| `ديف_سي_بي_كون_بروجرام_سولف_فقط` | `diffcp.cone_program.solve_only` | دالة |
| `ديف_سي_بي_كون_بروجرام_سولف_فقط_باتش` | `diffcp.cone_program.solve_only_batch` | دالة |
| `ديف_سي_بي_كون_بروجرام_سولف_فقط_غلاف` | `diffcp.cone_program.solve_only_wrapper` | دالة |
| `ديف_سي_بي_كون_بروجرام_سولف_ينتيرنال` | `diffcp.cone_program.solve_internal` | دالة |
| `ديف_سي_بي_كون_بروجرام_سولفير_خطأ` | `diffcp.cone_program.SolverError` | دالة |
| `ديف_سي_بي_كون_بروجرام_ينفيرس_بيرموت_بسد_سولوتيون` | `diffcp.cone_program.inverse_permute_psd_solution` | دالة |
| `ديف_سي_بي_كونيس_بارس_كون_قاموس` | `diffcp.cones.parse_cone_dict` | دالة |
| `ديف_سي_بي_كونيس_بارس_كون_قاموس_كب` | `diffcp.cones.parse_cone_dict_cpp` | دالة |
| `ديف_سي_بي_كونيس_بسد_ديم` | `diffcp.cones.psd_dim` | دالة |
| `ديف_سي_بي_كونيس_بي` | `diffcp.cones.pi` | دالة |
| `ديف_سي_بي_كونيس_فيك_بسد_ديم` | `diffcp.cones.vec_psd_dim` | دالة |
| `ديف_سي_بي_كونيس_فيك_سيم` | `diffcp.cones.vec_symm` | دالة |
| `ديف_سي_بي_كونيس_ونفيك_سيم` | `diffcp.cones.unvec_symm` | دالة |
| `ديف_سي_بي_وتيلس_جلب_عشوائي_ليك` | `diffcp.utils.get_random_like` | دالة |
| `ديف_سي_بي_وتيلس_ريجولاريز_P` | `diffcp.utils.regularize_P` | دالة |
| `ديف_سي_بي_وتيلس_سكس_بيانات_فروم_كفكسبي_بروبليم` | `diffcp.utils.scs_data_from_cvxpy_problem` | دالة |
| `ديف_سي_بي_وتيلس_كومبوت_ادجوينت_بيرتوربيد_سولوتيون` | `diffcp.utils.compute_adjoint_perturbed_solution` | دالة |
| `ديف_سي_بي_وتيلس_كومبوت_بيرتوربيد_سولوتيون` | `diffcp.utils.compute_perturbed_solution` | دالة |
| `ديف_سي_بي_وتيلس_ليست_سكواريس_يق_سكس_بيانات` | `diffcp.utils.least_squares_eq_scs_data` | دالة |
| `ديف_سي_بي_وتيلس_يمبيد_بروبليم` | `diffcp.utils.embed_problem` | دالة |
| `ديف_سي_بي_EXP` | `diffcp.EXP` | ثابت |
| `ديف_سي_بي_POS` | `diffcp.POS` | ثابت |
| `ديف_سي_بي_PSD` | `diffcp.PSD` | ثابت |
| `ديف_سي_بي_SOC` | `diffcp.SOC` | ثابت |
| `ديف_سي_بي_ZERO` | `diffcp.ZERO` | ثابت |
| `ديف_سي_بي_كونيس_EQ_DIM` | `diffcp.cones.EQ_DIM` | ثابت |
| `ديف_سي_بي_كونيس_EXP` | `diffcp.cones.EXP` | ثابت |
| `ديف_سي_بي_كونيس_EXP_DUAL` | `diffcp.cones.EXP_DUAL` | ثابت |
| `ديف_سي_بي_كونيس_POS` | `diffcp.cones.POS` | ثابت |
| `ديف_سي_بي_كونيس_PSD` | `diffcp.cones.PSD` | ثابت |
| `ديف_سي_بي_كونيس_SOC` | `diffcp.cones.SOC` | ثابت |
| `ديف_سي_بي_كونيس_ZERO` | `diffcp.cones.ZERO` | ثابت |
