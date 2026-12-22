# مجلد وكيل التصميم | Design Agent Folder (`agent/`)

هذا المجلد مخصص لتشغيل **وكيل ذكاء اصطناعي (AI Agent)** أو معالج تفاعلي يقوم بـ:
1. **سؤال صاحب المشروع عدة أسئلة** (نوع الموقع، الطابع البصري، فاتح/داكن، اسم العلامة، النصوص، العربية RTL أو الإنجليزية LTR، اللون الأساسي، والصور).
2. **تحليل الإجابات واختيار التصميم الأنسب تلقائياً** من بين القوالب العشرة الكاملة في `templates/`.
3. **سحب القالب إلى مجلد مشروع مستقل** (`output/<project-name>/`) دون المساس بالريبو الأساسي.
4. **تعديل الهوية والألوان والنصوص والاتجاه** عبر `site-config.json` وملفات HTML.
5. **إضافة الصور المخصصة** (صورة الهيرو، صورة تسجيل الدخول، وصور الكروت) داخل `assets/images/` وربطها تلقائياً بالموقع.

---

## محتويات المجلد | Contents

- `AGENT_PROMPT.md` — تعليمات النظام الكاملة للوكيل (عربي + إنجليزي) لاستخدامها مع أي AI Agent.
- `SKILL.md` — ملف Skill جاهز للتحميل مباشرة داخل Antigravity أو أي بيئة تدعم Skills.
- `questions.json` — قائمة الأسئلة المنظمة مع أوزان التقييم لترشيح التصميم الأنسب من بين الـ 10 تصاميم.
- `design_catalog.json` — فهرس كامل لكل القوالب العشرة وجميع أزرار Evolution الـ 100 المرتبطة بها.
- `scripts/design_wizard.py` — سكربت Python يعمل بالوضع التفاعلي (يسأل صاحب المشروع مباشرة) أو بالوضع الآلي (`--answers`).

---

## طريقة التشغيل | Usage

### 1. التشغيل التفاعلي المباشر (يسألك الأسئلة بالعربي):
```bash
python3 agent/scripts/design_wizard.py --lang ar
```

### 2. التشغيل عبر الوكيل (Non-interactive مع إضافة صور):
```bash
python3 agent/scripts/design_wizard.py \
  --answers my-answers.json \
  --hero-image ./my-hero.png \
  --login-image ./my-login.png \
  --card-images ./c1.png ./c2.png \
  --out output/my-new-site
```

### 3. الاستخدام مع AI Coding Agent (مثل Antigravity / Cursor / Claude):
وجّه الوكيل لقراءة `agent/AGENT_PROMPT.md` (أو فعّل `agent/SKILL.md`) واطلب منه:
> "اتبع تعليمات `agent/AGENT_PROMPT.md` واسألني الأسئلة لتصميم موقعي وسحب القالب المناسب وتعديله وإضافة صور."
