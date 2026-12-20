export default function Experience({
  experience,
  title,
  language = "en",
  environmentLabel = "Environment",
}) {
  const colon = language === "fr" ? " :" : ":";

  return (
    <section id="experience" className="section">
      <h2 className="section-title">{title}</h2>

      {(experience || []).map((exp, index) => (
        <div key={exp.id || index} className="experience-item">
          <div className="exp-head">
            <div className="exp-heading">
              <span className="exp-title">{exp.title}</span>
              <span className="exp-separator"> — </span>
              <span className="exp-company">{exp.company}</span>
              {Boolean(exp.location) && (
                <span className="exp-location">, {exp.location}</span>
              )}
            </div>
            <div className="exp-period">
              {(exp.period || "").replace(" - ", " – ")}
            </div>
          </div>

          {Boolean(exp.highlights?.length) && (
            <ul className="highlights">
              {exp.highlights.map((highlight, i) => (
                <li key={i}>
                  {typeof highlight === "string" ? (
                    highlight
                  ) : (
                    <>
                      {Boolean(highlight.label) && (
                        <strong>
                          {highlight.label}
                          {colon}
                        </strong>
                      )}{" "}
                      {highlight.text}
                    </>
                  )}
                </li>
              ))}
            </ul>
          )}

          {(!exp.highlights || exp.highlights.length === 0) &&
            exp.description && (
              <div className="highlights">
                <span>{exp.description}</span>
              </div>
            )}

          {Boolean(exp.environment) && (
            <div className="environment">
              {environmentLabel}
              {colon} {exp.environment}
            </div>
          )}
        </div>
      ))}
    </section>
  );
}
