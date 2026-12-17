// Update these values with your real contact details before publishing.
// The email shown on the site is also fetched from the backend (/api/site-config),
// so once the FastAPI backend runs, you can change it via the admin API too.
window.PORTFOLIO_CONFIG = {
  email: "morteza.karani66@gmail.com",
  whatsapp: "", // Optional: international format without +, e.g. 491234567890

  // Backend API base URL:
  //   ""    -> same origin; FastAPI serves both the site and the API (default)
  //   "https://api.example.com" -> use when frontend and backend are on different domains
  //   null  -> disable the API; the contact form always falls back to mailto
  apiBase: ""
};
