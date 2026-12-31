import os
import subprocess
import pypdf
import pypdfium2 as pdfium

WORKSPACE = r"d:\1\slides"
CHROME_BIN = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
CV_DIR = os.path.join(WORKSPACE, "cv")
SCRATCH_DIR = r"C:\Users\THU HUONG\.gemini\antigravity\brain\df43682c-8542-42dc-8ac6-3681300dbf31\scratch"

SHARED_CSS = """
    @page {
      size: A4 portrait;
      margin: 11.5mm 13.5mm;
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
      font-size: 9.2pt;
      line-height: 1.4;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }

    .container {
      width: 100%;
      max-width: 780px;
      margin: 0 auto;
    }

    header {
      border-bottom: 2px solid #0f172a;
      padding-bottom: 9px;
      margin-bottom: 11px;
    }

    .name {
      font-size: 20pt;
      font-weight: 800;
      color: #0f172a;
      letter-spacing: 0.35px;
      line-height: 1.12;
    }

    .headline {
      font-size: 10.6pt;
      font-weight: 700;
      color: #3730a3;
      margin-top: 3px;
      margin-bottom: 2px;
    }

    .positioning-sub {
      font-size: 8.9pt;
      color: #475569;
      margin-bottom: 6px;
    }

    .contact-line {
      font-size: 8.5pt;
      color: #334155;
      line-height: 1.52;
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

    section {
      margin-bottom: 10.5px;
    }

    h2, .section-title {
      font-size: 9.9pt;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.65px;
      color: #0f172a;
      border-bottom: 1.2px solid #cbd5e1;
      padding-bottom: 2.5px;
      margin-bottom: 6.5px;
      page-break-after: avoid;
      break-after: avoid;
    }

    .summary-text {
      font-size: 9pt;
      color: #334155;
      line-height: 1.44;
      text-align: justify;
    }

    /* 2x2 Core Competencies Grid */
    .comp-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 6px 10px;
    }

    .comp-card {
      border: 1px solid #e2e8f0;
      border-left: 3px solid #3730a3;
      background: #f8fafc;
      padding: 5.5px 8px;
      border-radius: 3px;
      page-break-inside: avoid;
      break-inside: avoid;
    }

    .comp-title {
      font-size: 8.8pt;
      font-weight: 700;
      color: #0f172a;
      margin-bottom: 1.5px;
    }

    .comp-desc {
      font-size: 8.2pt;
      color: #475569;
      line-height: 1.35;
    }

    /* Tiered Technical Skills */
    .skills-table {
      width: 100%;
      border-collapse: collapse;
    }

    .skills-table td {
      padding: 2.5px 0;
      vertical-align: top;
      font-size: 8.8pt;
      line-height: 1.38;
    }

    .skill-cat {
      width: 175px;
      font-weight: 700;
      color: #0f172a;
      padding-right: 10px;
      white-space: nowrap;
    }

    .skill-items {
      color: #334155;
    }

    .skill-tier-note {
      font-weight: 600;
      color: #3730a3;
    }

    /* Experience & Projects */
    .entry {
      margin-bottom: 9px;
      page-break-inside: avoid;
      break-inside: avoid;
    }

    .entry:last-child {
      margin-bottom: 0;
    }

    .entry-header {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      gap: 10px;
    }

    .entry-title {
      font-size: 9.6pt;
      font-weight: 700;
      color: #0f172a;
    }

    .entry-date {
      font-size: 8.5pt;
      font-weight: 700;
      color: #3730a3;
      white-space: nowrap;
    }

    .entry-org {
      font-size: 8.8pt;
      font-weight: 600;
      color: #475569;
      margin-bottom: 3px;
    }

    ul {
      padding-left: 15px;
      margin-top: 2px;
    }

    li {
      font-size: 8.85pt;
      color: #334155;
      margin-bottom: 2.8px;
      line-height: 1.38;
    }

    li strong {
      color: #0f172a;
    }

    .proj-item {
      margin-bottom: 8.5px;
      page-break-inside: avoid;
      break-inside: avoid;
    }

    .proj-item:last-child {
      margin-bottom: 0;
    }

    .proj-header {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      gap: 10px;
    }

    .proj-head {
      font-size: 9.4pt;
      font-weight: 700;
      color: #0f172a;
    }

    .proj-cat {
      font-size: 8.3pt;
      font-weight: 600;
      color: #3730a3;
      white-space: nowrap;
    }

    .proj-tech {
      font-size: 8.3pt;
      color: #475569;
      font-style: italic;
      margin-top: 1px;
      margin-bottom: 2px;
    }

    .edu-row {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      gap: 10px;
      font-size: 9pt;
      margin-bottom: 2px;
    }

    .edu-sub {
      font-size: 8.6pt;
      color: #475569;
      margin-bottom: 5px;
      line-height: 1.36;
    }

    .page-break {
      page-break-before: always;
      break-before: page;
    }
"""

HTML_EN = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>CV - Nguyen Thien Dinh | Software Engineer (Application Development &amp; System Integration)</title>
  <style>{SHARED_CSS}</style>
</head>
<body>
  <div class="container">
    <header>
      <div class="name">NGUYỄN THIÊN ĐỊNH</div>
      <div class="headline">Software Engineer — Application Development &amp; System Integration</div>
      <div class="positioning-sub">Building cross-platform applications, backend systems, and integrated hardware, data, and infrastructure solutions.</div>
      <div class="contact-line">
        <span class="item">Ninh Kiều, Cần Thơ, Vietnam (On-site / Hybrid / Remote)</span><span class="sep">|</span>
        <span class="item">Phone / Zalo: 0854 243 828</span><span class="sep">|</span>
        <span class="item">Email: <a href="mailto:nguyenthiendinh.dev@gmail.com">nguyenthiendinh.dev@gmail.com</a></span><br>
        <span class="item">Portfolio: <a href="https://nguyenthiendinh0973-max.github.io/portfolio/">nguyenthiendinh0973-max.github.io/portfolio</a></span><span class="sep">|</span>
        <span class="item">GitHub: <a href="https://github.com/nguyenthiendinh0973-max">github.com/nguyenthiendinh0973-max</a></span><span class="sep">|</span>
        <span class="item">English: TOEIC 745/990 (IIG)</span>
      </div>
    </header>

    <section>
      <h2>Professional Summary</h2>
      <p class="summary-text">
        Software Engineering graduate (Can Tho University of Technology, 2019–2024) with full-time industry experience (01/2025–04/2026), technical internship (06/2024–10/2024), and ongoing freelance engineering projects (06/2023–Present). Rather than focusing solely on isolated UI screens, I specialize in connecting multiple layers of a software system—from Flutter Mobile/Desktop and ReactJS/C# .NET clients to Node.js/Laravel REST APIs, relational SQL databases, payment webhooks, and real-time IoT hardware (ESP32, PLC, MQTT, Modbus) deployed on Linux VPS infrastructure.
      </p>
    </section>

    <section>
      <h2>Core Competencies</h2>
      <div class="comp-grid">
        <div class="comp-card">
          <div class="comp-title">1. Cross-platform Application Development</div>
          <div class="comp-desc">Flutter (Android, Windows Desktop, Web), ReactJS, C# .NET (WinForms/WPF) with modular state management and offline-first persistence.</div>
        </div>
        <div class="comp-card">
          <div class="comp-title">2. Backend &amp; Database Engineering</div>
          <div class="comp-desc">Node.js/Express, PHP/Laravel, REST API design, JWT/SSO/RBAC authorization, MySQL &amp; SQL Server query tuning (+25% speed).</div>
        </div>
        <div class="comp-card">
          <div class="comp-title">3. System Integration &amp; Automation</div>
          <div class="comp-desc">VNPay/Stripe signature-verified webhooks, ESP32/PLC telemetry via MQTT, WebSockets &amp; Modbus, Google Apps Script &amp; SpeechAce AI.</div>
        </div>
        <div class="comp-card">
          <div class="comp-title">4. Deployment &amp; Infrastructure</div>
          <div class="comp-desc">Linux VPS administration, Nginx SSL reverse proxy, Codemagic CI/CD, Windows Installer packaging, Git PR workflows, Docker service basics.</div>
        </div>
      </div>
    </section>

    <section>
      <h2>Technical Skills (Prioritized by Depth)</h2>
      <table class="skills-table">
        <tr>
          <td class="skill-cat">Primary App &amp; Backend:</td>
          <td class="skill-items"><span class="skill-tier-note">Flutter &amp; Dart</span> (Riverpod, GoRouter, Drift/SQLite, local_auth), <span class="skill-tier-note">Node.js / Express</span>, <span class="skill-tier-note">MySQL &amp; SQL Server</span> (Stored Procedures, Composite Indexing), REST API, JWT / SSO / RBAC.</td>
        </tr>
        <tr>
          <td class="skill-cat">Secondary Web &amp; Desktop:</td>
          <td class="skill-items">ReactJS, PHP / Laravel, C# / .NET (WinForms / WPF) for enterprise dashboards and industrial desktop monitoring tools.</td>
        </tr>
        <tr>
          <td class="skill-cat">Integration &amp; Hardware:</td>
          <td class="skill-items">VNPay &amp; Stripe Webhooks (HMAC/signature verification), ESP32, Arduino, PLC, MQTT, WebSockets, Modbus, Google Apps Script, Audio DSP / SpeechAce AI.</td>
        </tr>
        <tr>
          <td class="skill-cat">DevOps &amp; Quality:</td>
          <td class="skill-items">Linux VPS, Nginx SSL, Git/GitHub (branching &amp; PRs), QA/QC debugging, Codemagic CI/CD, Windows Installer, Docker (basic service containerization).</td>
        </tr>
      </table>
    </section>

    <section>
      <h2>Work Experience</h2>

      <div class="entry">
        <div class="entry-header">
          <div class="entry-title">Software Engineer (Application Development &amp; System Integration)</div>
          <div class="entry-date">01/2025 – 04/2026</div>
        </div>
        <div class="entry-org">Genius Openwide Global Education Investment JSC • Full-time</div>
        <ul>
          <li><strong>EduPortal Enterprise Workspace (01/2025 – 10/2025):</strong> Built unified Web, Windows Desktop, and Mobile clients in <strong>Flutter</strong> using <strong>Riverpod</strong> state isolation and <strong>GoRouter</strong> role guards, backed by layered <strong>Node.js/Express + MySQL</strong> APIs. Implemented centralized <strong>SSO &amp; granular RBAC</strong> middleware, real-time <strong>WebSocket</strong> Chat/Helpdesk channels, Windows Installer packaging, and production VPS deployment.</li>
          <li><strong>Digital Learning &amp; Payment / Hardware Bridge (11/2025 – 01/2026):</strong> Developed multi-role backend services verifying <strong>VNPay &amp; Stripe</strong> webhook signatures with transactional order updates. Bridged confirmed payments to <strong>ESP32 thermal printers via MQTT</strong> (with reconnect/retry handling on link drops), configured <strong>Linux VPS / Nginx SSL</strong>, and automated mobile builds via <strong>Codemagic CI/CD</strong>.</li>
          <li><strong>Cross-Platform English Speaking Exam System (01/2026 – 04/2026):</strong> Delivered a Flutter Desktop exam client and Web Admin dashboard integrating <strong>Audio DSP</strong> normalization, <strong>SpeechAce AI</strong> pronunciation scoring APIs, question banks, and automated batch <strong>Excel export</strong>—eliminating manual score compilation and reducing result aggregation time by <strong>80%</strong>.</li>
        </ul>
      </div>

      <div class="page-break"></div>

      <div class="entry">
        <div class="entry-header">
          <div class="entry-title">Freelance Software &amp; System Integration Engineer</div>
          <div class="entry-date">06/2023 – Present</div>
        </div>
        <div class="entry-org">Independent Engineering &amp; Technical Contracts • Freelance</div>
        <ul>
          <li><strong>Hardware &amp; Telemetry Integration:</strong> Connected measurement sensors, <strong>ESP32/Arduino</strong> MCUs, and industrial <strong>PLCs</strong> over <strong>MQTT, WebSockets, and Modbus</strong>; implemented reconnect backoff and local message buffering to prevent telemetry loss during transient network drops.</li>
          <li><strong>Multi-Platform Client Delivery:</strong> Built <strong>C# .NET (WinForms/WPF)</strong> desktop control/charting apps, Web Dashboards (Node.js, PHP/Laravel, ReactJS), and Flutter mobile tools for remote monitoring.</li>
          <li><strong>Database &amp; Automation Engineering:</strong> Built <strong>SQL Server ↔ MySQL</strong> migration workflows and refactored heavy reporting queries via <strong>execution plan analysis, Stored Procedures, and composite indexes</strong>—eliminating table scans and achieving <strong>+25% measured query speedup</strong>. Automated Google Sheets ↔ SQL sync via Google Apps Script and managed Linux VPS / Nginx SSL servers.</li>
        </ul>
      </div>

      <div class="entry">
        <div class="entry-header">
          <div class="entry-title">Software Developer Intern</div>
          <div class="entry-date">06/2024 – 10/2024</div>
        </div>
        <div class="entry-org">Chien Thang Vocational Driver Training &amp; Testing Center • On-site</div>
        <ul>
          <li>Developed core modules for student profile management, exam scheduling, and verification report exports; refactored slow MySQL queries to improve dashboard responsiveness.</li>
          <li>Executed structured QA/QC functional testing, issue reproduction, defect fixing, and Git branching / Pull Request code reviews.</li>
        </ul>
      </div>
    </section>

    <section>
      <h2>Selected Engineering Projects (Architecture &amp; Depth)</h2>

      <div class="proj-item">
        <div class="proj-header">
          <div class="proj-head">1. SafeVault — Offline-First Zero-Cloud Encrypted Password Manager</div>
          <div class="proj-cat">Mobile &amp; Security Architecture</div>
        </div>
        <div class="proj-tech">Flutter, Dart, Riverpod, GoRouter (StatefulShellRoute), Drift/SQLite, AES-256-GCM, Argon2id, local_auth, fl_chart</div>
        <ul>
          <li><strong>Key Hierarchy &amp; Management:</strong> Master Password derives a KEK via <strong>Argon2id</strong> to wrap a random <strong>256-bit DEK</strong>; DEK is never stored in plaintext and unlocks in-memory via KEK or hardware-backed OS Keystore/Keychain biometrics (<code>local_auth</code>).</li>
          <li><strong>Data Recovery &amp; Lost-Device Handling:</strong> A <strong>120-bit Recovery Key</strong> independently wraps a backup copy of the DEK for master password reset without data loss; zero-cloud <strong>encrypted local backup/restore</strong> enables safe migration if a device is lost or replaced.</li>
          <li><strong>Local Protection &amp; Verification:</strong> Per-record <strong>AES-256-GCM</strong> (unique nonce + auth tag) in Drift/SQLite, clipboard auto-clear, screen-capture protection, Security Dashboard (<code>fl_chart</code>), and tested tamper rejection (GCM MAC failure), wrong-key recovery denial, and clean-install backup restore (Android APK ready).</li>
        </ul>
      </div>

      <div class="proj-item">
        <div class="proj-header">
          <div class="proj-head">2. Factory IoT Telemetry &amp; GAS Automation Suite</div>
          <div class="proj-cat">System Integration &amp; Automation</div>
        </div>
        <div class="proj-tech">ESP32, PLC, C# .NET (WinForms/WPF), MQTT, WebSockets, Modbus, Google Apps Script, MySQL / SQL Server</div>
        <ul>
          <li>Designed bidirectional device-to-cloud data pipelines linking PLC/ESP32 edge nodes with C# .NET desktop stations and web dashboards, handling disconnect recovery, threshold alerting, and real-time state sync.</li>
          <li>Implemented <strong>Google Apps Script</strong> (<code>SpreadsheetApp</code>, <code>UrlFetchApp</code>) triggers synchronizing Google Sheets and SQL databases bi-directionally for automated order tracking and scheduled reporting.</li>
        </ul>
      </div>

      <div class="proj-item">
        <div class="proj-header">
          <div class="proj-head">3. Cross-Engine Data Migration &amp; SQL Query Optimizer</div>
          <div class="proj-cat">Backend &amp; Database Engineering</div>
        </div>
        <div class="proj-tech">SQL Server, MySQL, Stored Procedures, Composite Indexing, Execution Plan Profiling</div>
        <ul>
          <li>Built schema mapping and batch validation utilities bridging SQL Server and MySQL, paired with Stored Procedure refactoring and covering composite indexes—replacing full table scans with index seeks for <strong>+25% faster query execution</strong>.</li>
        </ul>
      </div>
    </section>

    <section>
      <h2>Education &amp; Certifications</h2>
      <div class="edu-row">
        <div><strong>Can Tho University of Technology (CTUT)</strong> — B.S. in Software Engineering (Good standing)</div>
        <div class="entry-date">2019 – 2024</div>
      </div>
      <div class="edu-sub">Software engineering foundation spanning requirements analysis, relational database design, OOP, networking, and end-to-end deployment.</div>
      <div class="edu-row">
        <div><strong>TOEIC 745 / 990</strong> — Issued by IIG Vietnam (ETS Official Representative)</div>
        <div class="entry-date">English Proficiency</div>
      </div>
      <div class="edu-sub" style="margin-bottom: 0;">Proficient in reading English technical specifications, API documentation, and collaborating in international engineering workflows.</div>
    </section>
  </div>
</body>
</html>
"""

HTML_VI = f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <title>CV - Nguyễn Thiên Định | Kỹ sư Phần mềm (Phát triển Ứng dụng &amp; Tích hợp Hệ thống)</title>
  <style>{SHARED_CSS}</style>
</head>
<body>
  <div class="container">
    <header>
      <div class="name">NGUYỄN THIÊN ĐỊNH</div>
      <div class="headline">Software Engineer — Phát triển Ứng dụng &amp; Tích hợp Hệ thống</div>
      <div class="positioning-sub">Xây dựng ứng dụng đa nền tảng, phát triển hệ thống Backend và tích hợp các giải pháp phần cứng, dữ liệu và hạ tầng.</div>
      <div class="contact-line">
        <span class="item"><strong>SĐT / Zalo:</strong> 0854 243 828</span><span class="sep">|</span>
        <span class="item"><strong>Email:</strong> <a href="mailto:nguyenthiendinh.dev@gmail.com">nguyenthiendinh.dev@gmail.com</a></span><span class="sep">|</span>
        <span class="item"><strong>Khu vực:</strong> Ninh Kiều, Cần Thơ (On-site / Hybrid / Remote)</span><br>
        <span class="item"><strong>Portfolio:</strong> <a href="https://nguyenthiendinh0973-max.github.io/portfolio/">nguyenthiendinh0973-max.github.io/portfolio</a></span><span class="sep">|</span>
        <span class="item"><strong>GitHub:</strong> <a href="https://github.com/nguyenthiendinh0973-max">github.com/nguyenthiendinh0973-max</a></span><span class="sep">|</span>
        <span class="item"><strong>TOEIC:</strong> 745/990 (IIG)</span>
      </div>
    </header>

    <section>
      <div class="section-title">Tóm tắt chuyên môn</div>
      <p class="summary-text">
        Kỹ sư Phần mềm tốt nghiệp ngành Kỹ thuật Phần mềm (ĐH Kỹ thuật - Công nghệ Cần Thơ, 2019–2024) với kinh nghiệm thực chiến full-time (01/2025–04/2026), thực tập kỹ thuật (06/2024–10/2024) và các dự án freelance từ 06/2023 đến nay. Thế mạnh cốt lõi là khả năng làm việc xuyên suốt nhiều lớp của một hệ thống: từ ứng dụng đa nền tảng (Flutter Mobile/Desktop, ReactJS, C# .NET) đến Backend API (Node.js/Express, PHP/Laravel), tối ưu CSDL SQL (+25% tốc độ), tích hợp thanh toán (VNPay/Stripe) và kết nối phần cứng IoT (ESP32, PLC, MQTT, Modbus) trên hạ tầng Linux VPS.
      </p>
    </section>

    <section>
      <div class="section-title">Năng lực cốt lõi</div>
      <div class="comp-grid">
        <div class="comp-card">
          <div class="comp-title">1. Cross-platform Application Development</div>
          <div class="comp-desc">Phát triển ứng dụng Flutter (Android, Windows Desktop, Web), ReactJS, C# .NET (WinForms/WPF) với kiến trúc tách lớp và lưu trữ offline-first.</div>
        </div>
        <div class="comp-card">
          <div class="comp-title">2. Backend &amp; Database Engineering</div>
          <div class="comp-desc">Thiết kế REST API (Node.js/Express, PHP/Laravel), xác thực JWT/SSO/RBAC và tối ưu truy vấn MySQL / SQL Server (+25% tốc độ).</div>
        </div>
        <div class="comp-card">
          <div class="comp-title">3. System Integration &amp; Automation</div>
          <div class="comp-desc">Tích hợp VNPay/Stripe Webhook xác thực chữ ký, kết nối ESP32/PLC qua MQTT, WebSockets, Modbus, Google Apps Script và SpeechAce AI.</div>
        </div>
        <div class="comp-card">
          <div class="comp-title">4. Deployment &amp; Infrastructure</div>
          <div class="comp-desc">Vận hành Linux VPS, Nginx SSL, Codemagic CI/CD, đóng gói Windows Installer, quy trình Git PR và đóng gói service với Docker cơ bản.</div>
        </div>
      </div>
    </section>

    <section>
      <div class="section-title">Kỹ năng chuyên môn (Phân tầng theo độ sâu)</div>
      <table class="skills-table">
        <tr>
          <td class="skill-cat">Thế mạnh chính (Core):</td>
          <td class="skill-items"><span class="skill-tier-note">Flutter &amp; Dart</span> (Riverpod, GoRouter, Drift/SQLite, local_auth), <span class="skill-tier-note">Node.js / Express</span>, <span class="skill-tier-note">MySQL &amp; SQL Server</span> (Stored Procedures, Composite Index), REST API, JWT / SSO / RBAC.</td>
        </tr>
        <tr>
          <td class="skill-cat">Mở rộng Web &amp; Desktop:</td>
          <td class="skill-items">ReactJS, PHP / Laravel, C# / .NET (WinForms / WPF) phục vụ Web Dashboard quản trị và phần mềm giám sát công nghiệp trên PC.</td>
        </tr>
        <tr>
          <td class="skill-cat">Tích hợp &amp; Phần cứng:</td>
          <td class="skill-items">VNPay / Stripe Webhook (xác thực HMAC/chữ ký), ESP32, Arduino, PLC, MQTT, WebSockets, Modbus, Google Apps Script, Audio DSP / SpeechAce AI.</td>
        </tr>
        <tr>
          <td class="skill-cat">Hạ tầng &amp; Quy trình:</td>
          <td class="skill-items">Linux VPS, Nginx SSL, Git/GitHub (branching &amp; PR), QA/QC debugging, Codemagic CI/CD, Windows Installer, Docker (đóng gói service cơ bản).</td>
        </tr>
      </table>
    </section>

    <section>
      <div class="section-title">Kinh nghiệm làm việc</div>

      <div class="entry">
        <div class="entry-header">
          <div class="entry-title">Software Engineer (Phát triển Ứng dụng &amp; Tích hợp Hệ thống)</div>
          <div class="entry-date">01/2025 – 04/2026</div>
        </div>
        <div class="entry-org">CÔNG TY CP ĐẦU TƯ GIÁO DỤC GENIUS OPENWIDE GLOBAL • Full-time</div>
        <ul>
          <li><strong>EduPortal Enterprise Workspace (01/2025 – 10/2025):</strong> Phát triển ứng dụng đa nền tảng Web, Windows Desktop &amp; Mobile bằng <strong>Flutter</strong> (quản lý state bằng <strong>Riverpod</strong>, điều hướng phân quyền theo vai trò bằng <strong>GoRouter</strong>) kết nối Backend phân tầng <strong>Node.js/Express + MySQL</strong>. Triển khai xác thực tập trung <strong>SSO + RBAC</strong> kiểm tra quyền theo API/tài nguyên, Chat/Helpdesk real-time qua <strong>WebSockets</strong>, đóng gói Windows Installer và vận hành production.</li>
          <li><strong>Học Liệu Số &amp; Tích Hợp Thanh Toán / Phần Cứng (11/2025 – 01/2026):</strong> Xây dựng Backend đa vai trò, xác thực chữ ký bảo mật <strong>VNPay / Stripe Webhook</strong> và cập nhật giao dịch nguyên tử (transactional). Kết nối sự kiện thanh toán tới máy in nhiệt <strong>ESP32 qua MQTT</strong> (có xử lý reconnect/retry khi rớt mạng), cấu hình <strong>Linux VPS / Nginx SSL</strong> và tự động hóa build qua <strong>Codemagic CI/CD</strong>.</li>
          <li><strong>Hệ Thống Thi Tiếng Anh Đa Nền Tảng (01/2026 – 04/2026):</strong> Xây dựng App PC Flutter Desktop + Web Admin Dashboard, tích hợp xử lý âm thanh <strong>Audio DSP</strong> + API <strong>SpeechAce AI</strong> chấm phát âm, quản lý ngân hàng đề và xuất báo cáo Excel hàng loạt — thay thế tổng hợp thủ công, giúp <strong>giảm 80% thời gian tổng hợp kết quả</strong>.</li>
        </ul>
      </div>

      <div class="page-break"></div>

      <div class="entry">
        <div class="entry-header">
          <div class="entry-title">Kỹ sư Phần mềm &amp; Tích hợp Hệ thống Tự do</div>
          <div class="entry-date">06/2023 – Hiện nay</div>
        </div>
        <div class="entry-org">Freelance / Hợp đồng dự án kỹ thuật</div>
        <ul>
          <li><strong>Tích hợp phần cứng &amp; xử lý mất kết nối:</strong> Kết nối cảm biến, vi điều khiển (<strong>ESP32/Arduino</strong>) và <strong>PLC</strong> qua <strong>MQTT, WebSockets, Modbus</strong>; xử lý tự kết nối lại (reconnect backoff) và bộ đệm cục bộ nhằm tránh mất dữ liệu telemetry khi mạng chập chờn.</li>
          <li><strong>Phát triển đa nền tảng:</strong> Xây dựng phần mềm PC <strong>C# .NET (WinForms/WPF)</strong> giám sát biểu đồ real-time, Web Dashboard (Node.js, PHP/Laravel, ReactJS) và Mobile App (Flutter) điều khiển từ xa.</li>
          <li><strong>CSDL &amp; Tự động hóa:</strong> Triển khai chuyển đổi dữ liệu <strong>SQL Server ↔ MySQL</strong> và tối ưu truy vấn báo cáo bằng phân tích <strong>Execution Plan, Stored Procedures và Composite Index</strong> (chuyển Table Scan sang Index Seek, <strong>tăng +25% tốc độ truy vấn đo được</strong>). Viết Google Apps Script đồng bộ Google Sheets ↔ SQL và quản trị Linux VPS / Nginx SSL.</li>
        </ul>
      </div>

      <div class="entry">
        <div class="entry-header">
          <div class="entry-title">Thực tập sinh Lập trình</div>
          <div class="entry-date">06/2024 – 10/2024</div>
        </div>
        <div class="entry-org">TRUNG TÂM GDNN ĐÀO TẠO &amp; SÁT HẠCH LÁI XE CHIẾN THẮNG • On-site</div>
        <ul>
          <li>Phát triển module quản lý hồ sơ học viên, lịch biểu sát hạch, xuất báo cáo kiểm định và tái cấu trúc truy vấn MySQL cải thiện tốc độ phản hồi.</li>
          <li>Thực hiện kiểm thử QA/QC chức năng, tái hiện lỗi, bug fixing và làm việc theo quy trình Git branching / Pull Request.</li>
        </ul>
      </div>
    </section>

    <section>
      <div class="section-title">Dự án tiêu biểu (Kiến trúc &amp; Chiều sâu triển khai)</div>

      <div class="proj-item">
        <div class="proj-header">
          <div class="proj-head">1. SafeVault — Ứng dụng Quản lý Mật khẩu Offline-First &amp; Mã hóa Cục bộ</div>
          <div class="proj-cat">Mobile &amp; Security Architecture</div>
        </div>
        <div class="proj-tech">Flutter, Dart, Riverpod, GoRouter (StatefulShellRoute), Drift/SQLite, AES-256-GCM, Argon2id, local_auth, fl_chart</div>
        <ul>
          <li><strong>Quản lý khóa mã hóa:</strong> Master Password dẫn xuất khóa KEK qua <strong>Argon2id</strong> để bọc (wrap) khóa dữ liệu ngẫu nhiên <strong>256-bit DEK</strong>; DEK không bao giờ lưu dạng thô và chỉ giải mã trong bộ nhớ qua KEK hoặc sinh trắc học gắn phần cứng Keystore/Keychain (<code>local_auth</code>).</li>
          <li><strong>Khôi phục dữ liệu &amp; Mất thiết bị:</strong> <strong>120-bit Recovery Key</strong> bọc độc lập bản sao DEK giúp đặt lại Master Password không mất dữ liệu; cơ chế <strong>sao lưu/khôi phục mã hóa cục bộ</strong> (Zero-Cloud) cho phép chuyển dữ liệu an toàn khi đổi hoặc mất thiết bị.</li>
          <li><strong>Bảo vệ cục bộ &amp; Kiểm thử:</strong> Mã hóa từng bản ghi bằng <strong>AES-256-GCM</strong> (nonce riêng + MAC tag) trên Drift/SQLite, tự xóa clipboard, chống chụp màn hình, Security Dashboard (<code>fl_chart</code>); đã kiểm thử từ chối sai mật khẩu/Recovery Key, phát hiện sửa đổi dữ liệu (GCM MAC fail), fallback sinh trắc học và khôi phục bản sao lưu trên máy sạch (có APK cài đặt).</li>
        </ul>
      </div>

      <div class="proj-item">
        <div class="proj-header">
          <div class="proj-head">2. Hệ thống IoT Nhà máy &amp; Bộ công cụ Tự động hóa GAS</div>
          <div class="proj-cat">System Integration &amp; Automation</div>
        </div>
        <div class="proj-tech">ESP32, PLC, C# .NET (WinForms/WPF), MQTT, WebSockets, Modbus, Google Apps Script, MySQL / SQL Server</div>
        <ul>
          <li>Thiết kế luồng thu thập &amp; điều khiển hai chiều giữa PLC/ESP32 với phần mềm PC C# .NET và Web Dashboard, xử lý cảnh báo ngưỡng nhiệt độ/tốc độ và đồng bộ trạng thái khi thiết bị tái kết nối.</li>
          <li>Xây dựng <strong>Google Apps Script</strong> (<code>SpreadsheetApp</code>, <code>UrlFetchApp</code>) đồng bộ dữ liệu hai chiều Google Sheets ↔ SQL phục vụ theo dõi đơn hàng và xuất báo cáo định kỳ.</li>
        </ul>
      </div>

      <div class="proj-item">
        <div class="proj-header">
          <div class="proj-head">3. Công cụ Chuyển đổi Dữ liệu &amp; Tối ưu Truy vấn SQL</div>
          <div class="proj-cat">Backend &amp; Database Engineering</div>
        </div>
        <div class="proj-tech">SQL Server, MySQL, Stored Procedures, Composite Indexing, Execution Plan Profiling</div>
        <ul>
          <li>Xây dựng quy trình chuyển đổi &amp; đối soát dữ liệu SQL Server ↔ MySQL kết hợp tái cấu trúc Stored Procedure và đánh Composite Index — loại bỏ Full Table Scan, <strong>tăng +25% tốc độ thực thi truy vấn</strong>.</li>
        </ul>
      </div>
    </section>

    <section>
      <div class="section-title">Học vấn &amp; Chứng chỉ</div>
      <div class="edu-row">
        <div><strong>Đại học Kỹ thuật - Công nghệ Cần Thơ (CTUT)</strong> — Kỹ sư Kỹ thuật Phần mềm (Xếp loại: Khá)</div>
        <div class="entry-date">2019 – 2024</div>
      </div>
      <div class="edu-sub">Nền tảng phân tích yêu cầu, thiết kế CSDL quan hệ, OOP, hệ thống mạng và triển khai phần mềm trọn vòng đời đến production.</div>
      <div class="edu-row">
        <div><strong>Chứng chỉ Tiếng Anh TOEIC 745 / 990</strong> — Cấp bởi IIG Vietnam (Đại diện chính thức ETS)</div>
        <div class="entry-date">Ngoại ngữ</div>
      </div>
      <div class="edu-sub" style="margin-bottom: 0;">Đọc hiểu thành thạo tài liệu kỹ thuật, đặc tả API và giao tiếp phối hợp công việc bằng tiếng Anh.</div>
    </section>
  </div>
</body>
</html>
"""

def build_cv(html_path, pdf_path, html_content, prefix):
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)

    file_url = "file:///" + html_path.replace(os.sep, "/")
    cmd = [
        CHROME_BIN,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--run-all-compositor-stages-before-draw",
        f"--print-to-pdf={pdf_path}",
        "--no-pdf-header-footer",
        file_url,
    ]
    subprocess.run(cmd, check=True)

    reader = pypdf.PdfReader(pdf_path)
    print(f"PDF generated: {pdf_path} | Pages: {len(reader.pages)} | Size: {os.path.getsize(pdf_path)} bytes")

    doc = pdfium.PdfDocument(pdf_path)
    for i in range(len(doc)):
        img = doc[i].render(scale=2).to_pil()
        out_img = os.path.join(SCRATCH_DIR, f"{prefix}_p{i+1}.png")
        img.save(out_img)
        print(f"Rendered: {out_img}")

def main():
    os.makedirs(CV_DIR, exist_ok=True)
    os.makedirs(SCRATCH_DIR, exist_ok=True)

    build_cv(
        os.path.join(CV_DIR, "CV_NguyenThienDinh_Software_Engineer.html"),
        os.path.join(CV_DIR, "CV_NguyenThienDinh_Software_Engineer.pdf"),
        HTML_EN,
        "new_en",
    )
    build_cv(
        os.path.join(CV_DIR, "CV_NguyenThienDinh_Software_Engineer_VI.html"),
        os.path.join(CV_DIR, "CV_NguyenThienDinh_Software_Engineer_VI.pdf"),
        HTML_VI,
        "new_vi",
    )

if __name__ == "__main__":
    main()
