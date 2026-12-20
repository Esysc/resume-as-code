import { flushSync } from "react-dom";
import { useCallback, useEffect, useMemo, useState } from "react";

import "./styles/App.css";

import ContactModal from "./components/ContactModal";
import Header from "./components/Header";
import Summary from "./components/Summary";
import Skills from "./components/Skills";
import Experience from "./components/Experience";
import Education from "./components/Education";
import Languages from "./components/Languages";
import Projects from "./components/Projects";
import {
  AVAILABLE_LANGUAGES,
  getTranslations,
  loadCVData,
} from "./utils/cv-data";
import { generateClientPDF } from "./utils/pdfExport";

function updateDocumentMetadata(cvData) {
  const name = cvData?.personal?.name;
  if (!name) {
    return;
  }

  const title = `${name} - ${
    cvData.personal.headline || cvData.personal.title || "Resume"
  }`;
  const description = cvData.summary || `Professional resume of ${name}`;
  const url = window.location.origin + import.meta.env.BASE_URL;

  document.title = title;

  const setAttribute = (selector, attribute, value) => {
    let tag = document.querySelector(selector);
    if (!tag) {
      tag = document.createElement(
        selector.startsWith("link") ? "link" : "meta",
      );
      tag.setAttribute(
        attribute,
        selector.match(/(?:name|property|rel)="([^"]+)"/)?.[1] || "",
      );
      document.head.appendChild(tag);
    }
    tag.setAttribute("content", value);
    if (selector.startsWith("link")) {
      tag.setAttribute("href", value);
    }
  };

  setAttribute('meta[name="description"]', "name", description);
  setAttribute('meta[property="og:title"]', "property", title);
  setAttribute('meta[property="og:description"]', "property", description);
  setAttribute('meta[property="og:type"]', "property", "website");
  setAttribute('meta[property="og:url"]', "property", url);
  setAttribute('meta[name="twitter:card"]', "name", "summary");
  setAttribute('meta[name="twitter:title"]', "name", title);
  setAttribute('meta[name="twitter:description"]', "name", description);
  setAttribute('link[rel="canonical"]', "rel", url);
}

function App() {
  const [cvData, setCvData] = useState(null);
  const [language, setLanguage] = useState(() => {
    const params = new URLSearchParams(window.location.search);
    return params.get("lang") === "fr" ? "fr" : "en";
  });
  const [theme, setTheme] = useState(() => {
    try {
      return localStorage.getItem("resume-theme") || "light";
    } catch (e) {
      return "light";
    }
  });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [showContactModal, setShowContactModal] = useState(false);
  const [generatingPDF, setGeneratingPDF] = useState(false);

  useEffect(() => {
    document.documentElement.setAttribute("data-theme", theme);
    try {
      localStorage.setItem("resume-theme", theme);
    } catch (e) {
      console.warn("Could not save theme preference");
    }
  }, [theme]);

  useEffect(() => {
    async function fetchData() {
      try {
        setLoading(true);
        const data = await loadCVData(language);
        setCvData(data);
        setError(null);
      } catch (err) {
        setError("Failed to load resume data");
        console.error(err);
      } finally {
        setLoading(false);
      }
    }

    fetchData();
  }, [language]);

  useEffect(() => {
    updateDocumentMetadata(cvData);
  }, [cvData]);

  const t = useMemo(
    () => getTranslations(language, cvData),
    [language, cvData],
  );

  const handleLanguageChange = useCallback(
    (event) => setLanguage(event.target.value),
    [],
  );

  const handleDownloadPDF = useCallback(async () => {
    if (!cvData) {
      return;
    }

    const filename = `${cvData.personal.name.replace(/\s+/g, "_")}_${language}.pdf`;

    // Force synchronous render of the spinner before generating the PDF
    flushSync(() => {
      setGeneratingPDF(true);
    });

    const root = document.documentElement;
    root.classList.add("pdf-mode");
    try {
      await generateClientPDF({ selector: "#cv-root", filename });
    } finally {
      root.classList.remove("pdf-mode");
      setGeneratingPDF(false);
    }
  }, [cvData, language]);

  if (loading) {
    return (
      <div className="loading">
        <div className="spinner"></div>
        <p>Loading resume...</p>
      </div>
    );
  }

  if (error || !cvData) {
    return (
      <div className="error">
        <h2>❌ Error</h2>
        <p>{error || "Failed to load resume data"}</p>
      </div>
    );
  }

  return (
    <div className="app" id="cv-root">
      <ContactModal
        open={showContactModal}
        onClose={() => setShowContactModal(false)}
        t={t}
        email={cvData.personal.email}
      />

      <Header
        personal={cvData.personal}
        language={language}
        cvData={cvData}
        t={t}
        onDownloadPDF={handleDownloadPDF}
        generatingPDF={generatingPDF}
        onLanguageChange={handleLanguageChange}
        onContactClick={() => setShowContactModal(true)}
        availableLanguages={AVAILABLE_LANGUAGES}
        theme={theme}
        onThemeChange={setTheme}
      />

      <main className="content">
        <Summary summary={cvData.summary} />
        <Skills
          skills={cvData.skills}
          groups={cvData.competency_groups}
          title={t.competencies}
        />
        <Experience
          experience={cvData.experience}
          title={t.experience}
          language={language}
          environmentLabel={t.environment}
        />

        <div className="footer-grid">
          <div>
            <Education
              education={cvData.education}
              certifications={cvData.certifications}
              training={cvData.continuous_training}
              title={t.educationCertifications}
              trainingLabel={t.training}
            />
            <Languages
              languages={cvData.languages}
              title={t.languages}
              language={language}
            />
          </div>

          <div>
            <Projects
              projects={cvData.personal_projects}
              title={t.recentProjects}
              language={language}
            />
          </div>
        </div>
      </main>
    </div>
  );
}

export default App;
