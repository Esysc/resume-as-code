export default function Languages({ languages, title, language = "en" }) {
  const colon = language === "fr" ? " :" : ":";

  return (
    <section id="languages" className="section">
      <h2 className="section-title">{title}</h2>

      {(languages || []).map((lang, index) => (
        <div key={lang.id || index} className="language-line">
          <strong>
            {lang.language}
            {colon}
          </strong>{" "}
          {lang.level}
        </div>
      ))}
    </section>
  );
}
