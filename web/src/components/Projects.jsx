/**
 * Recent projects, rendered as compact lines like the print layout.
 * The project name links to its repository when one is defined.
 */
export default function Projects({ projects, title, language = "en" }) {
  if (!projects || projects.length === 0) {
    return null;
  }

  const colon = language === "fr" ? " :" : ":";

  return (
    <section id="projects" className="section">
      <h2 className="section-title">{title}</h2>

      {projects.map((project, index) => (
        <div key={project.id || index} className="project-line">
          <strong>
            {project.repository ? (
              <a
                href={project.repository}
                target="_blank"
                rel="noopener noreferrer"
              >
                {project.name}
              </a>
            ) : (
              project.name
            )}{" "}
            {project.date ? `(${project.date})` : ""}
            {colon}
          </strong>{" "}
          {project.description}
        </div>
      ))}
    </section>
  );
}
