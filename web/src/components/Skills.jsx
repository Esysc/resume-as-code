export default function Skills({ skills, groups, title }) {
  const hasGroups = Array.isArray(groups) && groups.length > 0;

  return (
    <section id="skills" className="section">
      <h2 className="section-title">{title}</h2>

      {hasGroups ? (
        <div className="competency-table">
          {groups.map((group, index) => (
            <div key={group.id || index} className="competency-row">
              <div className="competency-label">{group.title}</div>
              <div className="competency-text">
                {(group.items || []).map((item, itemIndex) => (
                  <p key={itemIndex}>{item}</p>
                ))}
              </div>
            </div>
          ))}
        </div>
      ) : (
        Boolean(skills?.length) && (
          <div className="skills-grid">
            {skills.map((skill, index) => (
              <div key={index} className="skill-item">
                {skill}
              </div>
            ))}
          </div>
        )
      )}
    </section>
  );
}
