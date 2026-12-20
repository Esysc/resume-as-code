/**
 * CV data loading for the frontend.
 *
 * Files are served from the app base url, so the same code works on GitHub
 * Pages and when previewing locally.
 */

/**
 * Languages offered by the language selector. Add one entry here when you
 * add a new `cv-data/cv_<code>.yml` file (see README > "Add a language").
 * @returns {Array<{code: string, name: string}>}
 */
export const AVAILABLE_LANGUAGES = [
  { code: "en", name: "English" },
  { code: "fr", name: "Français" },
];

/**
 * Minimal fallback labels, used only when the generated JSON has no `ui`
 * object (the labels normally come from backend/translations.yml).
 * @type {Object<string, Object<string, string>>}
 */
const FALLBACK_LABELS = {
  en: {
    summary: "Summary",
    competencies: "Skills & Competencies",
    experience: "Work Experience",
    educationCertifications: "Education & Certifications",
    skills: "Skills",
    recentProjects: "Recent Projects",
    languages: "Languages",
    certifications: "Certifications",
    training: "Continuous Training",
    environment: "Environment",
    contact: "Contact",
    contactTitle: "Contact",
    contactIntro: "Fill in this form to get in touch.",
    nameLabel: "Your name",
    messageLabel: "Message",
    sendLabel: "Send",
    requiredStatus: "Please fill in your name and your message.",
    mailtoHint:
      "Opening your email app. If nothing happens, copy/paste the address.",
    selectLanguage: "Select language",
    downloadPDF: "Download PDF",
  },
  fr: {
    summary: "Profil",
    competencies: "Competencies",
    experience: "Experience professionnelle",
    educationCertifications: "Formation & Certifications",
    skills: "Competencies",
    recentProjects: "Projects recent",
    languages: "Langues",
    certifications: "Certifications",
    training: "Formation continue",
    environment: "Environment",
    contact: "Contact",
    contactTitle: "Contact",
    contactIntro: "Fill in this form to contact you.",
    nameLabel: "Your name",
    messageLabel: "Message",
    sendLabel: "Send",
    requiredStatus: "Please fill in your name and your message.",
    mailtoHint:
      "Opening the email app. If nothing happens, copy/paste the address.",
    selectLanguage: "Select language",
    downloadPDF: "Download PDF",
  },
};

/**
 * Fetch the resume data of a language.
 * @param {string} language - language code (en, fr)
 * @returns {Promise<Object>} parsed JSON payload
 */
export async function loadCVData(language = "en") {
  const url = `${import.meta.env.BASE_URL}cv_${language}.json`;

  try {
    const response = await fetch(url);
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    return await response.json();
  } catch (error) {
    console.error(`Error loading resume data (${language}):`, error);
    if (language !== "en") {
      return loadCVData("en");
    }
    throw error;
  }
}

/**
 * UI labels for a language: the `ui` object embedded in the JSON, completed
 * with the fallback labels of the same language.
 * @param {string} language - language code (en, fr)
 * @param {Object|null} cvData - loaded payload, may be null
 * @returns {Object<string, string>} flat label map
 */
export function getTranslations(language, cvData = null) {
  const fallback = FALLBACK_LABELS[language] ?? FALLBACK_LABELS.en;
  return { ...fallback, ...(cvData?.ui || {}) };
}

/**
 * Decode the obfuscated email shipped in the public JSON.
 *
 * The backend stores it as `<reversed base64>@<reversed base64>`: each half
 * of the address is reversed, base64 encoded, then reversed again.
 * @param {string} email - obfuscated address
 * @returns {string} clear text address, or an empty string when invalid
 */
export function decodeEmail(email) {
  if (!email || typeof email !== "string" || !email.includes("@")) {
    return "";
  }

  try {
    const [userPart, domainPart] = email.split("@");
    const user = atob(userPart.split("").reverse().join(""))
      .split("")
      .reverse()
      .join("");
    const domain = atob(domainPart.split("").reverse().join(""))
      .split("")
      .reverse()
      .join("");
    return `${user}@${domain}`;
  } catch (error) {
    console.error("Failed to decode email:", error);
    return "";
  }
}
