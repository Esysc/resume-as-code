import { AVAILABLE_LANGUAGES } from "../utils/cv-data";

function shortUrl(url) {
  return String(url || "")
    .replace(/^https?:\/\/(www\.)?/, "")
    .replace(/\/$/, "");
}

export default function Header({
  personal,
  language = "en",
  cvData,
  t,
  onDownloadPDF,
  generatingPDF = false,
  onLanguageChange,
  onContactClick,
  availableLanguages = AVAILABLE_LANGUAGES,
  theme = "light",
  onThemeChange,
}) {
  const location = personal.location || {};

  return (
    <>
      <header className="header">
        <div className="header-left">
          <h1>{personal.name}</h1>
          <div className="headline">{personal.headline || personal.title}</div>
        </div>

        <div className="contact-right">
          {Boolean(location.city) && (
            <div>
              {location.city}
              {location.region ? `, ${location.region}` : ""}
            </div>
          )}

          {Boolean(personal.linkedin || personal.github) && (
            <div>
              {personal.linkedin && (
                <a
                  href={personal.linkedin}
                  target="_blank"
                  rel="noopener noreferrer"
                >
                  {shortUrl(personal.linkedin)}
                </a>
              )}
              {personal.linkedin && personal.github && " | "}
              {personal.github && (
                <a
                  href={personal.github}
                  target="_blank"
                  rel="noopener noreferrer"
                >
                  {shortUrl(personal.github)}
                </a>
              )}
            </div>
          )}
        </div>
      </header>

      {/* Sticky navigation outside header for proper sticky behavior */}
      <nav
        className="header-nav pdf-hide"
        role="navigation"
        aria-label="Primary"
        aria-hidden={generatingPDF}
      >
        <div className="nav-inner">
          <div className="nav-links">
            <a href="#experience" className="nav-link">
              {t.experience}
            </a>
            <a href="#skills" className="nav-link">
              {t.skills}
            </a>
            <a href="#education" className="nav-link">
              {t.educationCertifications}
            </a>
            {Boolean(cvData?.personal_projects?.length) && (
              <a href="#projects" className="nav-link">
                {t.recentProjects}
              </a>
            )}
          </div>

          <div className="nav-actions">
            <select
              value={language}
              onChange={onLanguageChange}
              className="language-selector"
              aria-label={t.selectLanguage}
            >
              {availableLanguages.map((lang) => (
                <option key={lang.code} value={lang.code}>
                  {lang.name}
                </option>
              ))}
            </select>

            <button
              type="button"
              className="btn-theme-toggle"
              onClick={() =>
                onThemeChange(theme === "light" ? "dark" : "light")
              }
              aria-label={
                theme === "light"
                  ? "Switch to dark mode"
                  : "Switch to light mode"
              }
              title={theme === "light" ? "Dark mode" : "Light mode"}
            >
              {theme === "light" ? "🌙" : "☀️"}
            </button>

            {generatingPDF ? (
              <div className="pdf-spinner-container">
                <div className="pdf-spinner"></div>
              </div>
            ) : (
              <button
                type="button"
                className="btn-download"
                onClick={onDownloadPDF}
                aria-label={t.downloadPDF}
              >
                📥 {t.downloadPDF}
              </button>
            )}

            <button
              type="button"
              className="btn-contact"
              onClick={onContactClick}
              aria-label={t.contact}
            >
              ✉️ {t.contact}
            </button>
          </div>
        </div>
      </nav>
    </>
  );
}
