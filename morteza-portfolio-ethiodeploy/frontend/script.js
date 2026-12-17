
/* =========================================
   MKMORTEZA PORTFOLIO
   Main JavaScript
   ========================================= */


/* ---------- Contact configuration ---------- */

const CONTACT_EMAIL = "morteza.karani66@gmail.com";

const cfg = window.PORTFOLIO_CONFIG || {};

const isValidEmail = (value) =>
  typeof value === "string" &&
  /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value.trim());

/*
  Email priority:
  1. config.js email
  2. CONTACT_EMAIL fallback

  Backend email is never allowed to overwrite this value.
*/

let email = isValidEmail(cfg.email)
  ? cfg.email.trim()
  : CONTACT_EMAIL;

const apiBase = Object.prototype.hasOwnProperty.call(cfg, "apiBase")
  ? cfg.apiBase
  : "";

let backendOnline = false;
let currentLang = "en";

const $ = (selector, root = document) =>
  root.querySelector(selector);

const $$ = (selector, root = document) =>
  [...root.querySelectorAll(selector)];


/* =========================================
   TRANSLATIONS
   ========================================= */

const translations = {

  en: {

    nav_services: "Services",
    nav_work: "Selected work",
    nav_about: "About",
    nav_contact: "Contact",
    nav_cta: "Start a project",

    eyebrow: "INDEPENDENT SOFTWARE DEVELOPER",

    hero_title:
      'Morteza Karani builds digital products<br><em>that move business forward.</em>',

    hero_lead:
      "From robust back-end systems to polished web experiences, I help teams turn complex ideas into reliable software.",

    hero_button: "Discuss your project",
    hero_link: "Explore selected work",

    trust_label: "WHAT I BRING TO YOUR TEAM",

    services_kicker: "CAPABILITIES",

    services_title:
      'Technology that solves<br><em>real problems.</em>',

    services_intro:
      "I partner with founders, agencies and growing businesses to design, build and improve digital products.",

    service1_title: "Backend & API development",

    service1_desc:
      "Reliable Python and FastAPI services, integrations, authentication and scalable data-driven backends.",

    service2_title: "Web applications",

    service2_desc:
      "Responsive, intuitive interfaces and dashboards that make complex workflows feel simple.",

    service3_title: "AI-powered solutions",

    service3_desc:
      "Practical AI features, assistant workflows and integrations designed around real business needs.",

    service4_title: "Product engineering",

    service4_desc:
      "From an early prototype to a production-ready platform, with clear communication and steady delivery.",

    work_kicker: "SELECTED WORK",

    work_title:
      'A few things<br><em>in the making.</em>',

    work_intro:
      "A selection of product work and engineering initiatives. Detailed case studies can be shared during a project conversation.",

    project1_type: "WEB PLATFORM · MANAGEMENT",

    project1_desc:
      "A multi-role academy platform concept for managing learning operations, users and administrative workflows.",

    project2_type: "AI PRODUCT · SECURITY",

    project2_desc:
      "A Windows-first security assessment workspace concept connecting project management, authorized lab tooling and AI-assisted analysis.",

    work_note:
      "Project descriptions are concise portfolio summaries. Scope, role and live demos are available on request.",

    about_kicker: "A LITTLE ABOUT ME",

    about_title:
      'A technical partner,<br><em>not just a pair of hands.</em>',

    about_p1:
      "I’m Morteza Karani, an independent software developer focused on building practical web platforms, APIs and AI-enabled tools.",

    about_p2:
      "I value clear requirements, maintainable code and honest communication. I can collaborate directly with businesses or work behind the scenes with agencies and project managers as a development partner.",

    principle1: "Understand the business goal",
    principle2: "Build with care and clarity",
    principle3: "Deliver, learn and improve",

    process_kicker: "HOW I WORK",

    process_title:
      'Clear process. <em>Solid delivery.</em>',

    process1_title: "Discover",
    process1_desc: "Understand the goal, users, scope and constraints.",

    process2_title: "Plan",
    process2_desc: "Agree on milestones, deliverables and communication.",

    process3_title: "Build",
    process3_desc: "Develop in focused iterations and share progress.",

    process4_title: "Deliver",
    process4_desc: "Launch, document and support the next steps.",

    contact_kicker: "LET’S BUILD SOMETHING",

    contact_title:
      'Have a project<br>in mind? <em>Let’s talk.</em>',

    contact_desc:
      "Tell me what you’re building, where you need support and what success looks like. I’ll get back to you to discuss the next step.",

    contact_direct: "Prefer email?",

    form_name: "Your name",
    form_email: "Email address",
    form_service: "What do you need?",
    form_message: "Project overview",

    form_submit: "Prepare email",

    form_hint:
      "This opens your email app with the project details ready to send.",

    placeholder_name: "Jane Smith",
    placeholder_email: "jane@company.com",
    placeholder_message: "A little about your project...",

    option_web: "Web application",
    option_backend: "Backend / API",
    option_ai: "AI integration",
    option_agency: "Agency partnership",
    option_other: "Other",

    footer_note:
      "Independent software developer · Available for selected projects",

    back_top: "Back to top ↑",

    email_subject: "New project inquiry",

    form_submit_api: "Send message",

    form_hint_api:
      "Your message is sent directly through the server.",

    form_sending: "Sending your message…",

    form_success:
      "Your message has been received. I’ll get back to you soon!",

    form_error:
      "Sending failed. Opening your email app instead…",

    form_rate_limited:
      "You have sent several messages recently. Please try again a little later."

  },


  fa: {

    nav_services: "خدمات",
    nav_work: "نمونه‌کارها",
    nav_about: "درباره من",
    nav_contact: "ارتباط",
    nav_cta: "شروع همکاری",

    eyebrow: "توسعه‌دهنده مستقل نرم‌افزار",

    hero_title:
      'مرتضی کرانی، توسعه‌دهنده محصولات دیجیتال<br><em>برای پیشرفت کسب‌وکارها.</em>',

    hero_lead:
      "از زیرساخت‌های بک‌اند قدرتمند تا تجربه‌های کاربری حرفه‌ای؛ ایده‌های پیچیده را به نرم‌افزار قابل‌اعتماد تبدیل می‌کنم.",

    hero_button: "درباره پروژه صحبت کنیم",
    hero_link: "دیدن نمونه‌کارها",

    trust_label: "مهارت‌هایی که به تیم شما اضافه می‌کنم",

    services_kicker: "توانمندی‌ها",

    services_title:
      'فناوری برای حل<br><em>مسائل واقعی.</em>',

    services_intro:
      "با بنیان‌گذاران، آژانس‌ها و کسب‌وکارهای در حال رشد برای طراحی، توسعه و بهبود محصولات دیجیتال همکاری می‌کنم.",

    service1_title: "توسعه بک‌اند و API",

    service1_desc:
      "توسعه سرویس‌های Python و FastAPI، اتصال سامانه‌ها، احراز هویت و بک‌اندهای مقیاس‌پذیر.",

    service2_title: "اپلیکیشن‌های تحت وب",

    service2_desc:
      "رابط‌های واکنش‌گرا و داشبوردهایی ساده و کاربردی برای فرایندهای پیچیده.",

    service3_title: "راهکارهای مبتنی بر هوش مصنوعی",

    service3_desc:
      "قابلیت‌های کاربردی AI، دستیارهای هوشمند و اتصال سرویس‌ها متناسب با نیاز کسب‌وکار.",

    service4_title: "مهندسی محصول",

    service4_desc:
      "از نمونه اولیه تا پلتفرم آماده انتشار، با ارتباط شفاف و تحویل مرحله‌ای.",

    work_kicker: "نمونه‌کارهای منتخب",

    work_title:
      'چند محصول<br><em>در مسیر ساخت.</em>',

    work_intro:
      "نمونه‌ای از محصولات و فعالیت‌های مهندسی نرم‌افزار. جزئیات فنی و دمو در گفت‌وگوی کاری قابل ارائه است.",

    project1_type: "پلتفرم وب · مدیریت",

    project1_desc:
      "طرح یک سامانه چندنقشی برای مدیریت فرایندهای آموزشی، کاربران و امور اجرایی مجموعه‌های آموزشی.",

    project2_type: "محصول هوش مصنوعی · امنیت",

    project2_desc:
      "طرح یک محیط ویندوزی ارزیابی امنیت با مدیریت پروژه، ابزارهای آزمایشگاهی مجاز و تحلیل کمکی هوش مصنوعی.",

    work_note:
      "توضیحات پروژه‌ها خلاصه‌ای از نمونه‌کارها هستند. جزئیات نقش، محدوده و دمو در صورت درخواست ارائه می‌شود.",

    about_kicker: "درباره من",

    about_title:
      'یک همراه فنی؛<br><em>فراتر از کدنویسی.</em>',

    about_p1:
      "من مرتضی کرانی هستم؛ توسعه‌دهنده مستقل نرم‌افزار با تمرکز بر ساخت پلتفرم‌های وب، API و ابزارهای مجهز به هوش مصنوعی.",

    about_p2:
      "شفافیت در نیازمندی‌ها، کد قابل نگهداری و ارتباط صادقانه برایم مهم است. می‌توانم مستقیم با کسب‌وکارها یا در کنار آژانس‌ها و مدیران پروژه به‌عنوان همکار فنی همکاری کنم.",

    principle1: "درک هدف کسب‌وکار",
    principle2: "ساخت دقیق و شفاف",
    principle3: "تحویل، یادگیری و بهبود",

    process_kicker: "روش همکاری",

    process_title:
      'فرایند شفاف؛ <em>تحویل مطمئن.</em>',

    process1_title: "شناخت",
    process1_desc: "درک هدف، کاربران، محدوده و محدودیت‌ها.",

    process2_title: "برنامه‌ریزی",
    process2_desc: "توافق درباره مراحل، خروجی‌ها و نحوه ارتباط.",

    process3_title: "توسعه",
    process3_desc: "پیاده‌سازی مرحله‌ای و ارائه گزارش پیشرفت.",

    process4_title: "تحویل",
    process4_desc: "انتشار، مستندسازی و پشتیبانی از گام بعدی.",

    contact_kicker: "بیایید چیزی بسازیم",

    contact_title:
      'پروژه‌ای در ذهن دارید؟<br><em>گفت‌وگو کنیم.</em>',

    contact_desc:
      "درباره محصول، نیاز فنی و نتیجه‌ای که انتظار دارید بنویسید. برای بررسی قدم بعدی با شما تماس می‌گیرم.",

    contact_direct: "ارتباط مستقیم با ایمیل",

    form_name: "نام شما",
    form_email: "آدرس ایمیل",
    form_service: "چه خدمتی نیاز دارید؟",
    form_message: "توضیح پروژه",

    form_submit: "آماده‌سازی ایمیل",

    form_hint:
      "با زدن این دکمه، برنامه ایمیل شما با متن آماده باز می‌شود.",

    placeholder_name: "نام و نام خانوادگی",
    placeholder_email: "you@company.com",
    placeholder_message: "کمی درباره پروژه‌تان بنویسید...",

    option_web: "اپلیکیشن تحت وب",
    option_backend: "بک‌اند / API",
    option_ai: "یکپارچه‌سازی هوش مصنوعی",
    option_agency: "همکاری با آژانس",
    option_other: "سایر موارد",

    footer_note:
      "توسعه‌دهنده مستقل نرم‌افزار · آماده همکاری در پروژه‌های منتخب",

    back_top: "بازگشت به بالا ↑",

    email_subject: "درخواست همکاری و اجرای پروژه",

    form_submit_api: "ارسال پیام",

    form_hint_api:
      "پیام شما مستقیم از طریق سرور ارسال می‌شود.",

    form_sending: "در حال ارسال پیام…",

    form_success:
      "پیام شما با موفقیت ثبت شد. به‌زودی با شما تماس می‌گیرم.",

    form_error:
      "ارسال ناموفق بود. برنامه ایمیل شما با متن آماده باز می‌شود…",

    form_rate_limited:
      "تعداد پیام‌های ارسالی شما زیاد است. لطفاً کمی بعد دوباره تلاش کنید."

  }

};


/* =========================================
   LANGUAGE MANAGEMENT
   ========================================= */

function setLanguage(lang) {

  if (!translations[lang]) return;

  currentLang = lang;

  const isPersian = lang === "fa";

  document.documentElement.lang = lang;

  document.documentElement.dir = isPersian
    ? "rtl"
    : "ltr";

  document.body.dir = isPersian
    ? "rtl"
    : "ltr";


  // Regular text translations

  $$("[data-i18n]").forEach((element) => {

    const key = element.dataset.i18n;

    const value = translations[lang][key];

    if (value !== undefined) {
      element.textContent = value;
    }

  });


  // HTML translations

  $$("[data-i18n-html]").forEach((element) => {

    const key = element.dataset.i18nHtml;

    const value = translations[lang][key];

    if (value !== undefined) {
      element.innerHTML = value;
    }

  });


  // Placeholder translations

  $$("[data-i18n-placeholder]").forEach((element) => {

    const key = element.dataset.i18nPlaceholder;

    const value = translations[lang][key];

    if (value !== undefined) {
      element.placeholder = value;
    }

  });


  // Language button

  const toggle = $("#langToggle");

  if (toggle) {

    toggle.textContent = isPersian
      ? "EN"
      : "فا";

    toggle.setAttribute(
      "aria-label",
      isPersian
        ? "Switch to English"
        : "تغییر زبان به فارسی"
    );

  }


  // Keep the bilingual SEO title consistent.

  document.title =
    "Morteza Karani | مرتضی کرانی — Software Developer";


  renderEmail();

  applyFormMode();

}


/* ---------- Language toggle ---------- */

const langToggle = $("#langToggle");

if (langToggle) {

  langToggle.addEventListener("click", () => {

    setLanguage(
      currentLang === "en"
        ? "fa"
        : "en"
    );

  });

}


/* =========================================
   MOBILE NAVIGATION
   ========================================= */

const menuToggle = $("#menuToggle");

const desktopNav = $(".desktop-nav");

if (menuToggle && desktopNav) {

  menuToggle.setAttribute(
    "aria-expanded",
    "false"
  );

  menuToggle.addEventListener("click", () => {

    const isOpen =
      desktopNav.classList.toggle("open");

    menuToggle.setAttribute(
      "aria-expanded",
      String(isOpen)
    );

    menuToggle.setAttribute(
      "aria-label",
      isOpen
        ? "Close menu"
        : "Open menu"
    );

  });


  // Close menu after navigation.

  $$("a", desktopNav).forEach((link) => {

    link.addEventListener("click", () => {

      desktopNav.classList.remove("open");

      menuToggle.setAttribute(
        "aria-expanded",
        "false"
      );

      menuToggle.setAttribute(
        "aria-label",
        "Open menu"
      );

    });

  });


  // Close menu when clicking outside.

  document.addEventListener("click", (event) => {

    if (
      desktopNav.classList.contains("open") &&
      !desktopNav.contains(event.target) &&
      !menuToggle.contains(event.target)
    ) {

      desktopNav.classList.remove("open");

      menuToggle.setAttribute(
        "aria-expanded",
        "false"
      );

      menuToggle.setAttribute(
        "aria-label",
        "Open menu"
      );

    }

  });

}


/* =========================================
   FOOTER YEAR
   ========================================= */

const yearElement = $("#year");

if (yearElement) {

  yearElement.textContent =
    new Date().getFullYear();

}


/* =========================================
   EMAIL RENDERING
   ========================================= */

function renderEmail() {

  const emailLink = $("#emailLink");

  if (!emailLink) return;

  // Always use the configured primary email.

  emailLink.textContent =
    email + " ↗";

  emailLink.href =
    "mailto:" + email;

}


/* =========================================
   API URL
   ========================================= */

function apiURL(path) {

  return (apiBase || "") + path;

}


/* =========================================
   FORM MODE
   ========================================= */

function applyFormMode() {

  const hint = $("#formHint");

  const submitLabel = $(
    ".submit-button [data-i18n='form_submit']"
  );

  const t = translations[currentLang];


  if (hint) {

    hint.classList.remove(
      "ok",
      "err"
    );

    hint.textContent = backendOnline
      ? t.form_hint_api
      : t.form_hint;

    if (backendOnline) {
      hint.classList.add("ok");
    }

  }


  if (submitLabel) {

    submitLabel.textContent = backendOnline
      ? t.form_submit_api
      : t.form_submit;

  }

}


/* =========================================
   BACKEND CONNECTION
   ========================================= */

async function checkBackend() {

  // Restore local configured email.

  email = isValidEmail(cfg.email)
    ? cfg.email.trim()
    : CONTACT_EMAIL;

  renderEmail();


  // null disables backend completely.

  if (apiBase === null) {

    backendOnline = false;

    applyFormMode();

    return;

  }


  try {

    const response = await fetch(
      apiURL("/api/site-config"),
      {
        method: "GET",
        headers: {
          "Accept": "application/json"
        }
      }
    );


    if (!response.ok) {

      backendOnline = false;

      applyFormMode();

      return;

    }


    /*
      The backend response is used only to check
      whether the API is available.

      Do not assign data.email here.

      The local config.js email always has priority.
    */

    await response.json().catch(() => ({}));

    backendOnline = true;

    renderEmail();

    applyFormMode();


  } catch (error) {

    backendOnline = false;

    renderEmail();

    applyFormMode();

    console.warn(
      "Portfolio backend is unavailable:",
      error
    );

  }

}


/* =========================================
   FORM STATUS
   ========================================= */

function setFormStatus(message, type) {

  const hint = $("#formHint");

  if (!hint) return;

  hint.textContent = message;

  hint.classList.remove(
    "ok",
    "err"
  );

  if (type) {
    hint.classList.add(type);
  }

}


/* =========================================
   MAILTO FALLBACK
   ========================================= */

function fallbackToMailto(formData) {

  const t = translations[currentLang];

  const subject =
    t.email_subject || "Project inquiry";


  const body = [

    `Name: ${formData.get("name") || ""}`,

    `Email: ${formData.get("email") || ""}`,

    `Service: ${formData.get("service") || ""}`,

    "",

    "Project overview:",

    formData.get("message") || ""

  ].join("\n");


  // Always use the real configured email.

  const destination =
    email || CONTACT_EMAIL;


  const mailtoURL =
    `mailto:${destination}` +
    `?subject=${encodeURIComponent(subject)}` +
    `&body=${encodeURIComponent(body)}`;


  window.location.href = mailtoURL;

}


/* =========================================
   API CONTACT SUBMISSION
   ========================================= */

async function submitToApi(formData) {

  const response = await fetch(
    apiURL("/api/contact"),
    {

      method: "POST",

      headers: {
        "Content-Type": "application/json",
        "Accept": "application/json"
      },

      body: JSON.stringify({

        name: formData.get("name"),

        email: formData.get("email"),

        service: formData.get("service"),

        message: formData.get("message"),

        lang: currentLang

      })

    }
  );


  const data = await response
    .json()
    .catch(() => ({}));


  return {
    status: response.status,
    data
  };

}


/* =========================================
   CONTACT FORM
   ========================================= */

const contactForm = $("#contactForm");

if (contactForm) {

  contactForm.addEventListener(
    "submit",
    async (event) => {

      event.preventDefault();

      const form = event.currentTarget;


      // Browser validation.

      if (!form.reportValidity()) {
        return;
      }


      const formData =
        new FormData(form);


      /*
        If backend is disabled or unavailable,
        open the user's email application.
      */

      if (
        apiBase === null ||
        !backendOnline
      ) {

        fallbackToMailto(formData);

        return;

      }


      const t = translations[currentLang];

      const button = $(
        "button[type='submit']",
        form
      );


      try {

        if (button) {
          button.disabled = true;
        }


        setFormStatus(
          t.form_sending,
          "ok"
        );


        const result =
          await submitToApi(formData);


        // Successful submission.

        if (
          [200, 201, 202, 204].includes(
            result.status
          )
        ) {

          setFormStatus(
            t.form_success,
            "ok"
          );

          form.reset();

          return;

        }


        // Rate limit.

        if (result.status === 429) {

          setFormStatus(
            t.form_rate_limited,
            "err"
          );

          return;

        }


        // Validation error.

        if (result.status === 422) {

          const detail =
            result.data.detail;


          const validationMessage =
            Array.isArray(detail) &&
            detail[0] &&
            detail[0].msg
              ? detail[0].msg
              : t.form_error;


          setFormStatus(
            validationMessage,
            "err"
          );

          return;

        }


        throw new Error(
          "API responded with " + result.status
        );


      } catch (error) {

        console.error(
          "Contact form error:",
          error
        );


        setFormStatus(
          t.form_error,
          "err"
        );


        window.setTimeout(() => {

          fallbackToMailto(formData);

        }, 1200);


      } finally {

        if (button) {
          button.disabled = false;
        }

      }

    }
  );

}


/* =========================================
   INITIALIZATION
   ========================================= */

// Render configured email immediately.

renderEmail();


// Set initial form state.

applyFormMode();


// Check backend without allowing it to overwrite email.

checkBackend();
