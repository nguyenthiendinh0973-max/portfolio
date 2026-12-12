import os
import subprocess
import pypdf
import pypdfium2 as pdfium

WORKSPACE = r"d:\1\slides"
CHROME_BIN = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
CV_DIR = os.path.join(WORKSPACE, "cv")
HTML_PATH = os.path.join(CV_DIR, "CV_NguyenThienDinh_Software_Engineer.html")
PDF_PATH = os.path.join(CV_DIR, "CV_NguyenThienDinh_Software_Engineer.pdf")
SCRATCH_DIR = r"C:\Users\THU HUONG\.gemini\antigravity\brain\c83b1e9e-ca6e-49ad-b11f-d0e9acd961ab\scratch"

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>CV - Nguyen Thien Dinh | Software Engineer</title>
  <style>
    @page {
      size: A4 portrait;
      margin: 12mm 14mm;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: "Segoe UI", "Inter", -apple-system, BlinkMacSystemFont, Roboto, Arial, sans-serif;
      color: #1e293b;
      background: #ffffff;
      font-size: 9.6pt;
      line-height: 1.42;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }

    .container {
      width: 100%;
      max-width: 780px;
      margin: 0 auto;
    }

    /* Header - Single column, ATS friendly */
    header {
      border-bottom: 2px solid #0f172a;
      padding-bottom: 10px;
      margin-bottom: 12px;
    }

    .name {
      font-size: 20pt;
      font-weight: 800;
      color: #0f172a;
      letter-spacing: 0.3px;
      line-height: 1.15;
    }

    .headline {
      font-size: 10.5pt;
      font-weight: 700;
      color: #3730a3;
      margin-top: 3px;
      margin-bottom: 6px;
    }

    .contact-line {
      font-size: 8.7pt;
      color: #334155;
      line-height: 1.55;
    }

    .contact-line span.item {
      white-space: nowrap;
    }

    .contact-line a {
      color: #1d4ed8;
      text-decoration: none;
    }

    .sep {
      color: #94a3b8;
      margin: 0 5px;
    }

    /* Sections */
    section {
      margin-bottom: 11px;
    }

    h2 {
      font-size: 10.2pt;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.7px;
      color: #0f172a;
      border-bottom: 1px solid #cbd5e1;
      padding-bottom: 2px;
      margin-bottom: 6px;
      page-break-after: avoid;
      break-after: avoid;
    }

    .summary-text {
      font-size: 9.3pt;
      color: #334155;
      line-height: 1.45;
    }

    /* Skills list - single column key-value rows */
    .skill-row {
      margin-bottom: 4px;
      font-size: 9.1pt;
      line-height: 1.4;
    }

    .skill-label {
      font-weight: 700;
      color: #0f172a;
    }

    /* Experience items */
    .entry {
      margin-bottom: 9px;
      page-break-inside: avoid;
      break-inside: avoid;
    }

    .entry-header {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      gap: 10px;
    }

    .entry-title {
      font-size: 9.8pt;
      font-weight: 700;
      color: #0f172a;
    }

    .entry-date {
      font-size: 8.8pt;
      font-weight: 600;
      color: #3730a3;
      white-space: nowrap;
    }

    .entry-org {
      font-size: 9pt;
      font-weight: 600;
      color: #475569;
      margin-bottom: 3px;
    }

    ul {
      padding-left: 16px;
      margin-top: 2px;
    }

    li {
      font-size: 9pt;
      color: #334155;
      margin-bottom: 2.5px;
      line-height: 1.38;
    }

    .tech-line {
      font-size: 8.6pt;
      color: #475569;
      margin-top: 2px;
    }

    .tech-line strong {
      color: #0f172a;
    }

    .proj-item {
      margin-bottom: 6px;
      page-break-inside: avoid;
      break-inside: avoid;
    }

    .proj-head {
      font-size: 9.3pt;
      font-weight: 700;
      color: #0f172a;
    }

    .proj-cat {
      font-size: 8.5pt;
      font-weight: 600;
      color: #3730a3;
    }

    .proj-desc {
      font-size: 8.9pt;
      color: #334155;
      line-height: 1.38;
      margin-top: 1px;
    }

    .edu-row {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      gap: 10px;
      font-size: 9.2pt;
      margin-bottom: 3px;
    }
  </style>
</head>
<body>
  <div class="container">
    <header>
      <div class="name">NGUYỄN THIÊN ĐỊNH</div>
      <div class="headline">Software Engineer | Mobile Development | Full-stack | IoT &amp; System Integration</div>
      <div class="contact-line">
        <span class="item">Ninh Kiều, Cần Thơ, Vietnam</span><span class="sep">|</span>
        <span class="item">Phone / Zalo: 0854 243 828</span><span class="sep">|</span>
        <span class="item">Email: <a href="mailto:nguyenthiendinh.dev@gmail.com">nguyenthiendinh.dev@gmail.com</a></span><br>
        <span class="item">Portfolio: <a href="https://nguyenthiendinh0973-max.github.io/portfolio/">nguyenthiendinh0973-max.github.io/portfolio</a></span><span class="sep">|</span>
        <span class="item">GitHub: <a href="https://github.com/nguyenthiendinh0973-max">github.com/nguyenthiendinh0973-max</a></span><span class="sep">|</span>
        <span class="item">English: TOEIC 745/990 (IIG Vietnam)</span>
      </div>
    </header>

    <section>
      <h2>Professional Summary</h2>
      <p class="summary-text">
        Software Engineering graduate (Can Tho University of Technology, 2019–2024) with full-time industry experience (01/2025–04/2026), software internship background (06/2024–10/2024), and ongoing freelance engineering work (06/2023–Present). I build practical software products, cross-platform applications, backend systems, and connected solutions that interact with real-world hardware—delivering end-to-end systems from requirements and architecture to deployment and maintenance.
      </p>
    </section>

    <section>
      <h2>Technical Skills</h2>
      <div class="skill-row"><span class="skill-label">Mobile Development:</span> Flutter, Dart, OOP, Riverpod, GoRouter, Drift / SQLite, Local Authentication, Android / Windows Desktop, RESTful API Integration</div>
      <div class="skill-row"><span class="skill-label">Backend &amp; Full-stack:</span> Node.js / Express, PHP / Laravel, C# / .NET, ReactJS, MySQL, SQL Server, REST API, JWT / SSO / RBAC, Payment Webhooks (VNPay / Stripe)</div>
      <div class="skill-row"><span class="skill-label">IoT &amp; System Integration:</span> ESP32, Arduino, PLC, MQTT, WebSockets, Modbus, Hardware and sensor integration, Real-time device communication</div>
      <div class="skill-row"><span class="skill-label">Engineering &amp; DevOps:</span> Git / GitHub, QA/QC, Debugging, Codemagic CI/CD, Docker basics, Linux VPS, Nginx, Google Apps Script</div>
    </section>

    <section>
      <h2>Work Experience</h2>

      <div class="entry">
        <div class="entry-header">
          <div class="entry-title">Software Engineer (Full-Stack, Cross-Platform &amp; IoT)</div>
          <div class="entry-date">01/2025 – 04/2026</div>
        </div>
        <div class="entry-org">Genius Openwide Global Education Investment JSC • Full-time</div>
        <ul>
          <li><strong>EduPortal Enterprise Workspace (01/2025 – 10/2025):</strong> Built cross-platform Flutter apps (Web, Windows App, and Mobile App) and Node.js Express + MySQL backend featuring SSO + RBAC authorization, real-time WebSocket Chat/Helpdesk, Windows Installer packaging, and production server deployment.</li>
          <li><strong>Digital Learning &amp; Payment / Hardware Integration (11/2025 – 01/2026):</strong> Implemented multi-role backend APIs, VNPay and Stripe webhook verification, automated receipt printing via ESP32 &amp; MQTT, Linux VPS / Nginx SSL configuration, and Codemagic CI/CD pipelines.</li>
          <li><strong>Cross-Platform English Speaking Exam System (01/2026 – 04/2026):</strong> Built Flutter Desktop exam app and Web Admin dashboard integrating Audio DSP, SpeechAce AI pronunciation scoring, exam banks, and Excel export—reducing result aggregation time by 80%.</li>
        </ul>
      </div>

      <div class="entry">
        <div class="entry-header">
          <div class="entry-title">Freelance Software &amp; System Integration Engineer</div>
          <div class="entry-date">06/2023 – Present</div>
        </div>
        <div class="entry-org">Independent Engineering &amp; Technical Projects • Freelance / Contract</div>
        <ul>
          <li>Integrated measurement sensors, ESP32/Arduino microcontrollers, and PLCs into automated systems via MQTT, WebSockets, and Modbus for real-time telemetry and remote hardware control.</li>
          <li>Developed C# .NET (WinForms/WPF) desktop monitoring apps, Full-stack Web Dashboards (Node.js, PHP/Laravel, ReactJS), and cross-platform Flutter mobile applications.</li>
          <li>Built SQL Server &amp; MySQL data migration/query tuning workflows (+25% query execution speed), Google Apps Script Sheets-to-Database sync tools, and managed Linux VPS / Nginx SSL infrastructure.</li>
        </ul>
      </div>

      <div class="entry">
        <div class="entry-header">
          <div class="entry-title">Software Developer Intern</div>
          <div class="entry-date">06/2024 – 10/2024</div>
        </div>
        <div class="entry-org">Chien Thang Vocational Driver Training &amp; Testing Center • On-site</div>
        <ul>
          <li>Developed core management modules for student records, exam scheduling, and verification report generation; refactored MySQL queries to improve response performance.</li>
          <li>Executed QA/QC functional testing, bug reproduction, issue logging, bug fixing, and Git branching/Pull Request workflows.</li>
        </ul>
      </div>
    </section>

    <section>
      <h2>Selected Projects</h2>

      <div class="proj-item">
        <div class="proj-head">1. SafeVault — Offline-First Encrypted Password Manager <span class="proj-cat">[Mobile Development]</span></div>
        <div class="proj-desc">Zero-cloud Flutter application with Argon2id key derivation, AES-256-GCM authenticated encryption on Drift (SQLite), 256-bit DEK wrapping, 120-bit Recovery Key, biometric unlock (local_auth + Keystore/Keychain), clipboard auto-clear, screen-capture protection, Security Dashboard (fl_chart), encrypted local backup/restore, and Dark/Light UI.</div>
        <div class="tech-line"><strong>Tech:</strong> Flutter, Dart, Riverpod, GoRouter, Drift, SQLite, AES-256-GCM, Argon2id, Biometric Authentication</div>
      </div>

      <div class="proj-item">
        <div class="proj-head">2. EduPortal Enterprise Workspace <span class="proj-cat">[Full-stack &amp; Cross-Platform]</span></div>
        <div class="proj-desc">Cross-platform enterprise education and operations workspace (Web, Windows App, Mobile App) integrating SSO, RBAC, real-time WebSocket Chat/Helpdesk, Windows Installer packaging, and production server deployment.</div>
        <div class="tech-line"><strong>Tech:</strong> Flutter (Web / Windows / Mobile), Node.js / Express, MySQL, WebSockets, SSO / RBAC</div>
      </div>

      <div class="proj-item">
        <div class="proj-head">3. Learning Materials &amp; Payment / Hardware System <span class="proj-cat">[Backend &amp; IoT Integration]</span></div>
        <div class="proj-desc">Multi-role backend with secure VNPay/Stripe payment webhooks, automated ESP32/MQTT receipt printing upon payment confirmation, VPS/Nginx SSL, Docker basics, and Codemagic CI/CD.</div>
        <div class="tech-line"><strong>Tech:</strong> Node.js, Flutter, VNPay, Stripe Webhooks, ESP32, MQTT, Docker, Nginx</div>
      </div>

      <div class="proj-item">
        <div class="proj-head">4. Cross-Platform English Speaking Exam System <span class="proj-cat">[Software Engineering]</span></div>
        <div class="proj-desc">Desktop exam client and Web Admin dashboard with Audio DSP, SpeechAce AI pronunciation scoring, question bank management, and automated Excel reporting (80% aggregation time saved).</div>
        <div class="tech-line"><strong>Tech:</strong> Flutter Desktop, Web Admin, Audio DSP, SpeechAce AI, MySQL, Excel Engine</div>
      </div>

      <div class="proj-item">
        <div class="proj-head">5. Factory IoT &amp; Automation System <span class="proj-cat">[IoT &amp; System Integration]</span></div>
        <div class="proj-desc">Real-time sensor, PLC, and microcontroller telemetry system with C# .NET desktop control software, WebSockets/MQTT messaging, and Modbus communication.</div>
        <div class="tech-line"><strong>Tech:</strong> ESP32, Arduino, PLC, C# .NET (WinForms/WPF), MQTT, WebSockets, Modbus</div>
      </div>

      <div class="proj-item">
        <div class="proj-head">6. GAS Automation Suite <span class="proj-cat">[System Integration &amp; Automation]</span></div>
        <div class="proj-desc">Google Apps Script automation suite synchronizing Google Sheets and SQL databases bi-directionally, automating order tracking, report generation, and webhook notifications.</div>
        <div class="tech-line"><strong>Tech:</strong> Google Apps Script, SpreadsheetApp, UrlFetchApp, REST API, MySQL</div>
      </div>

      <div class="proj-item">
        <div class="proj-head">7. Data Migration &amp; Query Optimizer <span class="proj-cat">[Backend &amp; Database Engineering]</span></div>
        <div class="proj-desc">Automated data migration tool bridging SQL Server and MySQL, combined with Stored Procedure refactoring and composite indexing—delivering +25% query execution speedup.</div>
        <div class="tech-line"><strong>Tech:</strong> SQL Server, MySQL, Stored Procedures, Composite Indexing, Data Migration</div>
      </div>
    </section>

    <section>
      <h2>Education &amp; Certifications</h2>
      <div class="edu-row">
        <div><strong>Can Tho University of Technology (CTUT)</strong> — B.S. in Software Engineering (Good standing)</div>
        <div class="entry-date">2019 – 2024</div>
      </div>
      <div class="proj-desc" style="margin-bottom: 6px;">Full-cycle software engineering foundation: requirements analysis, relational database design, OOP, network systems, and end-to-end delivery from implementation to production deployment.</div>
      <div class="edu-row">
        <div><strong>TOEIC 745 / 990</strong> — Issued by IIG Vietnam (ETS Official Representative)</div>
        <div class="entry-date">English Proficiency</div>
      </div>
      <div class="proj-desc">Fluent technical documentation reading comprehension, API specification analysis, and effective written/verbal collaboration in English.</div>
    </section>
  </div>
</body>
</html>
"""

def main():
    os.makedirs(CV_DIR, exist_ok=True)
    os.makedirs(SCRATCH_DIR, exist_ok=True)

    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write(HTML_CONTENT)

    file_url = "file:///" + HTML_PATH.replace(os.sep, "/")
    cmd = [
        CHROME_BIN,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--run-all-compositor-stages-before-draw",
        f"--print-to-pdf={PDF_PATH}",
        "--no-pdf-header-footer",
        file_url,
    ]
    subprocess.run(cmd, check=True)

    reader = pypdf.PdfReader(PDF_PATH)
    print(f"PDF generated: {PDF_PATH}")
    print(f"Pages: {len(reader.pages)}, Size: {os.path.getsize(PDF_PATH)} bytes")

    extracted = []
    for i, page in enumerate(reader.pages):
        txt = page.extract_text() or ""
        extracted.append(f"--- PAGE {i+1} ---\n{txt}")
    full_txt = "\n".join(extracted)
    print(f"Extracted text length: {len(full_txt)} chars")
    print(full_txt[:800])

    doc = pdfium.PdfDocument(PDF_PATH)
    for i in range(len(doc)):
        img = doc[i].render(scale=2).to_pil()
        out_img = os.path.join(SCRATCH_DIR, f"unified_cv_p{i+1}.png")
        img.save(out_img)
        print(f"Rendered: {out_img}")

if __name__ == "__main__":
    main()
