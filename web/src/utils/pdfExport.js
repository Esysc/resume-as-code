import html2pdf from "html2pdf.js";

/**
 * Render the resume as a client-side PDF download.
 *
 * The layout is already print-friendly, so html2pdf only has to walk the
 * DOM: `pdf-export` forces the multi-column blocks into a single column.
 *
 * @param {Object} options
 * @param {string} options.selector - root element of the resume
 * @param {string} options.filename - name of the downloaded file
 */
export async function generateClientPDF({
  selector = "#cv-root",
  filename = "resume.pdf",
} = {}) {
  const target = document.querySelector(selector);
  if (!target) {
    throw new Error(`PDF generation failed: selector ${selector} not found`);
  }

  target.classList.add("pdf-export");

  try {
    const options = {
      margin: [10, 12, 12, 12],
      filename,
      image: { type: "jpeg", quality: 0.98 },
      html2canvas: { scale: 2, useCORS: true },
      jsPDF: { unit: "mm", format: "a4", orientation: "portrait" },
      pagebreak: { mode: ["avoid-all", "css", "legacy"] },
    };

    await html2pdf().from(target).set(options).save();
  } finally {
    target.classList.remove("pdf-export");
  }
}
