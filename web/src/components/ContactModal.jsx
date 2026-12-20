import { decodeEmail } from "../utils/cv-data";

/**
 * Contact panel, opened by the ✉️ button of the sticky navigation.
 *
 * The public JSON only carries the obfuscated address: it is decoded here,
 * when the visitor decides to get in touch, and used as the mailto target.
 * No data leaves the browser.
 */
export default function ContactModal({ open, onClose, t, email }) {
  if (!open) {
    return null;
  }

  const clearEmail = decodeEmail(email);

  return (
    <div className="modal-overlay" role="dialog" aria-modal="true">
      <form
        className="modal-content"
        onSubmit={(event) => event.preventDefault()}
      >
        <div className="modal-header">
          <h3>{t.contactTitle}</h3>
          <button
            type="button"
            className="modal-close"
            onClick={onClose}
            aria-label="Close"
          >
            ×
          </button>
        </div>

        <p className="modal-intro">{t.contactIntro}</p>

        <label className="modal-field">
          {t.nameLabel}
          <input type="text" name="visitorName" autoComplete="off" />
        </label>

        <label className="modal-field">
          {t.messageLabel}
          <textarea
            name="message"
            rows={4}
            autoComplete="off"
            aria-label={t.messageLabel}
          />
        </label>

        <div className="modal-actions-bottom">
          <button
            type="button"
            className="btn-primary"
            onClick={(event) => {
              const form = event.currentTarget.closest("form");
              const name = form.elements.visitorName.value.trim();
              const message = form.elements.message.value.trim();
              const status = form.querySelector(".form-status");

              if (!name || !message || !clearEmail) {
                if (status) {
                  status.textContent = t.requiredStatus;
                  status.className = "form-status error";
                }
                return;
              }

              const mailto = [
                "mailto:",
                clearEmail,
                `?subject=${encodeURIComponent(
                  `${name} wants to get in touch`,
                )}`,
                `&body=${encodeURIComponent(message)}`,
              ].join("");

              window.location.href = mailto;

              if (status) {
                status.textContent = t.mailtoHint;
                status.className = "form-status";
              }
            }}
          >
            {t.sendLabel}
          </button>
        </div>

        <p className="form-status" aria-live="polite"></p>
      </form>
    </div>
  );
}
