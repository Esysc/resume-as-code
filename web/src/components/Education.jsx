/**
 * Education & Certifications.

 * Mirrors the print layout: one section holding the certifications, the
 * continuous training and the degrees as compact entries.
 */
export default function Education({
  education,
  certifications,
  training,
  trainingLabel,
  title,
}) {
  return (
    <section id="education" className="section">
      <h2 className="section-title">{title}</h2>

      {(certifications || []).map((cert, index) => (
        <div key={cert.id || index} className="entry">
          <div className="entry-title">{cert.name}</div>
          <div className="entry-meta">
            {cert.issuer}
            {cert.date ? ` (${cert.date})` : ""}
          </div>
        </div>
      ))}

      {Boolean(training?.length) && (
        <div className="entry">
          <div className="entry-title">{trainingLabel}</div>
          <div className="entry-meta">
            {training.map((item, index) => (
              <span key={item.id || index}>
                {item.name}
                {item.issuer || item.date
                  ? ` (${[item.issuer, item.date].filter(Boolean).join(", ")})`
                  : ""}
                {index < training.length - 1 ? " • " : ""}
              </span>
            ))}
          </div>
        </div>
      )}

      {(education || []).map((edu, index) => (
        <div key={edu.id || index} className="entry">
          <div className="entry-title">{edu.degree}</div>
          <div className="entry-meta">
            {edu.institution}
            {edu.location ? `, ${edu.location}` : ""}
            {edu.period ? ` (${edu.period.replace(" - ", " – ")})` : ""}
          </div>
          {Boolean(edu.description) && (
            <div className="entry-description">{edu.description}</div>
          )}
        </div>
      ))}
    </section>
  );
}
