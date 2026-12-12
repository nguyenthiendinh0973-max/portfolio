import os
import base64
import subprocess
import tempfile
import pypdf
import pypdfium2 as pdfium
from PIL import Image

workspace = r"d:\1\slides"
chrome_bin = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
avatar_path = os.path.join(workspace, "avatar.jpg")

avatar_b64 = ""
if os.path.exists(avatar_path):
    with open(avatar_path, "rb") as f:
        avatar_b64 = "data:image/jpeg;base64," + base64.b64encode(f.read()).decode("utf-8")

# The exact requested file
output_pdf = os.path.join(workspace, "CV Nguyễn Thiên Định - Nhân Viên IT.pdf")

html_content = f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <title>CV Nguyễn Thiên Định - Nhân Viên IT</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600&display=swap');

    :root {{
      --navy: #0f172a;
      --navy-light: #1e293b;
      --blue: #0284c7;
      --blue-dark: #0369a1;
      --text-main: #0f172a;
      --text-body: #334155;
      --text-muted: #64748b;
      --border: #cbd5e1;
      --border-light: #e2e8f0;
      --bg-soft: #f8fafc;
      --tag-bg: #e0f2fe;
      --tag-text: #0369a1;
      --emerald: #059669;
      --emerald-bg: #ecfdf5;
    }}

    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    @page {{
      size: A4 portrait;
      margin: 6mm 8mm 6mm 8mm;
    }}

    body {{
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      color: var(--text-body);
      background-color: #ffffff;
      line-height: 1.34;
      font-size: 7.65pt;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}

    .cv-container {{
      width: 100%;
      background: #ffffff;
    }}

    /* HEADER */
    .header {{
      border-bottom: 2px solid var(--navy);
      padding-bottom: 5px;
      margin-bottom: 6px;
    }}

    .header-row {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
    }}

    .header-left {{
      display: flex;
      align-items: center;
      gap: 12px;
    }}

    .avatar-img {{
      width: 58px;
      height: 58px;
      border-radius: 6px;
      object-fit: cover;
      border: 2px solid var(--blue);
      box-shadow: 0 1px 4px rgba(0,0,0,0.12);
    }}

    .cand-name {{
      font-size: 18.5pt;
      font-weight: 800;
      color: var(--navy);
      letter-spacing: -0.01em;
      line-height: 1.1;
      text-transform: uppercase;
    }}

    .cand-role {{
      font-size: 9.6pt;
      font-weight: 700;
      color: var(--blue-dark);
      margin-top: 1.5px;
      margin-bottom: 3.5px;
    }}

    .badge-bar {{
      display: flex;
      flex-wrap: wrap;
      gap: 4px;
    }}

    .badge {{
      background: var(--tag-bg);
      color: var(--tag-text);
      font-size: 7.1pt;
      font-weight: 600;
      padding: 1.5px 5.5px;
      border-radius: 3px;
      border: 1px solid #bae6fd;
    }}

    .badge.green {{
      background: var(--emerald-bg);
      color: var(--emerald);
      border-color: #a7f3d0;
    }}

    .contact-box {{
      display: grid;
      grid-template-columns: repeat(2, auto);
      gap: 2.5px 12px;
      font-size: 7.4pt;
      color: var(--text-body);
      background: var(--bg-soft);
      padding: 5px 8px;
      border-radius: 5px;
      border: 1px solid var(--border-light);
      white-space: nowrap;
    }}

    .contact-box strong {{
      color: var(--navy);
    }}

    .contact-box a {{
      color: var(--blue-dark);
      text-decoration: none;
    }}

    /* SUMMARY */
    .summary-box {{
      background: var(--bg-soft);
      border-left: 3.5px solid var(--blue);
      padding: 5px 8px;
      margin-bottom: 7px;
      font-size: 7.45pt;
      line-height: 1.35;
      color: var(--text-body);
      border-radius: 0 4px 4px 0;
    }}

    .summary-box strong {{
      color: var(--navy);
      font-weight: 700;
    }}

    /* 2-COLUMN GRID */
    .main-grid {{
      display: grid;
      grid-template-columns: 31% 1fr;
      gap: 12px;
      align-items: start;
    }}

    .section-h {{
      font-size: 8.3pt;
      font-weight: 800;
      color: var(--navy);
      text-transform: uppercase;
      letter-spacing: 0.02em;
      border-bottom: 1.5px solid var(--navy);
      padding-bottom: 2px;
      margin-bottom: 4.5px;
    }}

    .sidebar-block {{
      margin-bottom: 6px;
    }}

    /* EDUCATION & CERTS */
    .edu-school {{
      font-size: 7.7pt;
      font-weight: 700;
      color: var(--navy);
    }}

    .edu-major {{
      font-size: 7.4pt;
      font-weight: 600;
      color: var(--blue-dark);
      margin-top: 1px;
    }}

    .edu-time {{
      font-size: 7.1pt;
      color: var(--text-muted);
      margin-bottom: 2px;
    }}

    .clean-list {{
      list-style: none;
      padding-left: 0;
    }}

    .clean-list li {{
      position: relative;
      padding-left: 8px;
      margin-bottom: 2px;
      font-size: 7.35pt;
      line-height: 1.32;
    }}

    .clean-list li::before {{
      content: "▪";
      position: absolute;
      left: 0;
      top: 0;
      color: var(--blue);
      font-size: 6.5pt;
    }}

    .cert-card {{
      border: 1px solid var(--border-light);
      background: var(--bg-soft);
      border-radius: 4px;
      padding: 4px 6px;
      margin-bottom: 3.5px;
    }}

    .cert-title {{
      font-size: 7.6pt;
      font-weight: 700;
      color: var(--navy);
    }}

    .cert-sub {{
      font-size: 7pt;
      font-weight: 600;
      color: var(--blue-dark);
      margin-bottom: 1px;
    }}

    .cert-desc {{
      font-size: 7.1pt;
      line-height: 1.25;
      color: var(--text-body);
    }}

    /* SKILLS MATRIX */
    .skill-category {{
      margin-bottom: 4px;
      background: #ffffff;
      border-left: 2px solid var(--blue);
      padding-left: 4.5px;
    }}

    .skill-cat-title {{
      font-size: 7.45pt;
      font-weight: 700;
      color: var(--navy);
      margin-bottom: 1px;
    }}

    .skill-cat-items {{
      font-size: 7.15pt;
      line-height: 1.28;
      color: var(--text-body);
    }}

    /* EXPERIENCE STYLING */
    .exp-item {{
      margin-bottom: 6px;
    }}

    .exp-header {{
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      gap: 6px;
    }}

    .exp-role {{
      font-size: 8.1pt;
      font-weight: 700;
      color: var(--navy);
    }}

    .exp-date {{
      font-size: 7.3pt;
      font-weight: 700;
      color: var(--blue-dark);
      white-space: nowrap;
    }}

    .exp-company {{
      font-size: 7.2pt;
      font-weight: 700;
      color: var(--text-muted);
      text-transform: uppercase;
      margin-bottom: 2.5px;
    }}

    /* PROJECTS TABLE */
    .proj-table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 7.2pt;
      margin-top: 3px;
    }}

    .proj-table thead th {{
      background: var(--navy);
      color: #ffffff;
      font-weight: 700;
      text-align: left;
      padding: 3px 5px;
      font-size: 7.2pt;
    }}

    .proj-table tbody td {{
      padding: 3px 5px;
      border-bottom: 1px solid var(--border-light);
      vertical-align: top;
      line-height: 1.28;
    }}

    .proj-table tbody tr:nth-child(even) td {{
      background: var(--bg-soft);
    }}

    .proj-name {{
      font-weight: 700;
      color: var(--navy);
      width: 25%;
    }}

    .proj-tech {{
      color: var(--blue-dark);
      font-weight: 600;
      width: 23%;
    }}

    .proj-desc {{
      width: 37%;
    }}

    .proj-res {{
      font-weight: 700;
      color: var(--blue-dark);
      white-space: nowrap;
      width: 15%;
      text-align: right;
    }}
  </style>
</head>
<body>
  <div class="cv-container">

    <!-- HEADER -->
    <header class="header">
      <div class="header-row">
        <div class="header-left">
          {"<img src='" + avatar_b64 + "' class='avatar-img' alt='Avatar'>" if avatar_b64 else ""}
          <div>
            <div class="cand-name">NGUYỄN THIÊN ĐỊNH</div>
            <div class="cand-role">NHÂN VIÊN IT – PHẦN MỀM &amp; VẬN HÀNH HỆ THỐNG</div>
            <div class="badge-bar">
              <span class="badge">Nam, 25 tuổi (Sinh năm 2001)</span>
              <span class="badge">ĐH Kỹ Thuật – Công Nghệ Cần Thơ</span>
              <span class="badge">Gần 2 Năm Kinh Nghiệm Phần Mềm &amp; IT</span>
              <span class="badge">Ninh Kiều, TP. Cần Thơ</span>
              <span class="badge green">TOEIC 745</span>
            </div>
          </div>
        </div>
        <div class="contact-box">
          <div><strong>Điện thoại:</strong> 0854 243 828</div>
          <div><strong>Email:</strong> nguyenthiendinh.dev@gmail.com</div>
          <div><strong>Địa chỉ:</strong> Ninh Kiều, TP. Cần Thơ</div>
          <div><strong>Portfolio:</strong> <a href="https://nguyenthiendinh0973-max.github.io/portfolio/">nguyenthiendinh.github.io</a></div>
        </div>
      </div>
    </header>

    <!-- MỤC TIÊU NGHỀ NGHIỆP & TÓM TẮT THỰC TẾ -->
    <div class="summary-box">
      <strong>Mục Tiêu &amp; Năng Lực Cốt Lõi:</strong> Kỹ sư Kỹ thuật Phần mềm (ĐH Kỹ Thuật – Công Nghệ Cần Thơ) với gần <strong>2 năm kinh nghiệm thực chiến</strong>, tự tin đảm nhận xuất sắc vị trí <strong>Nhân Viên IT (Phần mềm &amp; Vận hành Hệ thống)</strong>: sở hữu thế mạnh chuyên sâu về <strong>nghiên cứu, xây dựng và phát triển phần mềm nội bộ</strong> (PHP/Laravel, Node.js, C#.NET, ReactJS, tự động hóa quy trình với Google Apps Script); quản trị và tối ưu CSDL SQL Server, MySQL (+25% tốc độ truy vấn); thành thạo <strong>quản trị website, cấu hình tên miền, hosting và cập nhật thông tin</strong>; hỗ trợ kỹ thuật nhanh chóng cho các phòng ban về mạng nội bộ, máy tính PC/laptop, <strong>theo dõi, bảo trì và nạp mực máy in</strong>, quét virus bảo mật định kỳ và quản lý vật tư thiết bị IT. Có tác phong làm việc độc lập, lắng nghe tốt và sẵn sàng làm việc lâu dài tại Cần Thơ.
    </div>

    <!-- 2-COLUMN MAIN BODY -->
    <div class="main-grid">

      <!-- CỘT TRÁI (31%): HỌC VẤN, CHỨNG CHỈ, KỸ NĂNG -->
      <aside>
        
        <!-- HỌC VẤN (100% THẬT) -->
        <div class="sidebar-block">
          <div class="section-h">HỌC VẤN</div>
          <div class="edu-school">ĐH Kỹ Thuật – Công Nghệ Cần Thơ (CTUT)</div>
          <div class="edu-major">Kỹ Sư Kỹ Thuật Phần Mềm</div>
          <div class="edu-time">2020 – 2024 · Tốt nghiệp loại <strong>Khá</strong></div>
          <ul class="clean-list">
            <li><strong>Đồ án tốt nghiệp đạt điểm 9.0</strong>: Nghiên cứu, thiết kế kiến trúc và làm chủ toàn bộ vòng đời phát triển ứng dụng.</li>
            <li>Nền tảng vững chắc về kiến trúc phần mềm, hệ điều hành máy tính, mạng TCP/IP và bảo mật dữ liệu.</li>
          </ul>
        </div>

        <!-- CHỨNG CHỈ (100% THẬT) -->
        <div class="sidebar-block">
          <div class="section-h">CHỨNG CHỈ &amp; NGOẠI NGỮ</div>
          <div class="cert-card">
            <div class="cert-title">TOEIC 745 Điểm</div>
            <div class="cert-sub">Do IIG Vietnam cấp</div>
            <div class="cert-desc">Đọc hiểu tài liệu kỹ thuật chuyên sâu, tra cứu giải pháp phần mềm/hệ thống và giao tiếp tốt.</div>
          </div>
        </div>

        <!-- MA TRẬN KỸ NĂNG (100% THẬT) -->
        <div class="sidebar-block">
          <div class="section-h">KỸ NĂNG CHUYÊN MÔN</div>

          <div class="skill-category">
            <div class="skill-cat-title">Phát Triển Phần Mềm Nội Bộ</div>
            <div class="skill-cat-items">PHP (Laravel), Node.js (Express), ReactJS, C# (.NET WinForms/WPF), RESTful API, JWT, WebSockets; Xây dựng công cụ điều hành và quản trị dữ liệu nội bộ.</div>
          </div>

          <div class="skill-category">
            <div class="skill-cat-title">Cơ Sở Dữ Liệu &amp; Tự Động Hóa</div>
            <div class="skill-cat-items">SQL Server, MySQL: Thiết kế CSDL, tối ưu hóa câu truy vấn (Query Optimization +25%), sao lưu dữ liệu; Tự động hóa quy trình với Google Apps Script.</div>
          </div>

          <div class="skill-category">
            <div class="skill-cat-title">Website, Tên Miền &amp; Hosting</div>
            <div class="skill-cat-items">Quản trị Website WordPress; Xử lý cấu hình tên miền (DNS), chứng chỉ SSL, hosting cPanel/Linux; Cập nhật thông tin &amp; tối ưu tốc độ tải trang.</div>
          </div>

          <div class="skill-category">
            <div class="skill-cat-title">Hỗ Trợ Kỹ Thuật &amp; Máy In</div>
            <div class="skill-cat-items">Hỗ trợ nhanh sự cố mạng, máy tính, email, điện thoại; Kiểm tra, theo dõi, sửa chữa và nạp mực máy in; Quản lý linh kiện, vật tư máy tính &amp; đề xuất mua sắm.</div>
          </div>

          <div class="skill-category">
            <div class="skill-cat-title">Bảo Mật &amp; Quét Virus</div>
            <div class="skill-cat-items">Kiểm tra tình trạng an ninh máy tính; Thiết lập lịch quét virus định kỳ; Bảo vệ dữ liệu, phòng chống mã độc và rủi ro thất thoát thông tin.</div>
          </div>

          <div class="skill-category">
            <div class="skill-cat-title">Media &amp; Thiết Kế (Cơ Bản)</div>
            <div class="skill-cat-items">Hỗ trợ thiết kế banner thông báo, hình ảnh nội bộ (Photoshop, Canva); Dựng video ngắn truyền thông nội bộ khi có yêu cầu (Premiere Pro).</div>
          </div>

          <div class="skill-category">
            <div class="skill-cat-title">Kỹ Năng &amp; Tác Phong</div>
            <div class="skill-cat-items">Làm việc độc lập cao; Kỹ năng lắng nghe &amp; hỗ trợ tận tâm; Nhạy bén xử lý sự cố; Tinh thần trách nhiệm và bảo mật thông tin.</div>
          </div>

        </div>

      </aside>

      <!-- CỘT PHẢI (69%): KINH NGHIỆM CHI TIẾT & DỰ ÁN THỰC TẾ -->
      <main>
        <div class="section-h">KINH NGHIỆM LÀM VIỆC THỰC CHIẾN (GẦN 2 NĂM)</div>

        <!-- CÔNG VIỆC 1 (100% THẬT) -->
        <div class="exp-item">
          <div class="exp-header">
            <div class="exp-role">Lập Trình Viên Full-Stack &amp; Phát Triển Hệ Thống</div>
            <div class="exp-date">03/2024 – Hiện tại</div>
          </div>
          <div class="exp-company">CÔNG TY CNTT &amp; GIẢI PHÁP SỐ</div>
          <ul class="clean-list">
            <li>Nghiên cứu, xây dựng và phát triển các Dashboard quản trị nội bộ sử dụng ReactJS, Node.js và PHP (Laravel), hỗ trợ quản lý dữ liệu vận hành và giám sát số liệu thời gian thực.</li>
            <li>Thiết kế hệ thống RESTful API chuẩn bảo mật cao tích hợp cơ chế xác thực Token / JWT cho các ứng dụng phục vụ doanh nghiệp.</li>
            <li>Xây dựng công cụ chuyển đổi &amp; đồng bộ dữ liệu (Data Migration) giữa SQL Server và MySQL, <strong>nâng cao tốc độ truy vấn lên 25%</strong>, đảm bảo toàn vẹn dữ liệu.</li>
            <li>Lập trình các kịch bản tự động hóa quy trình (Automation Scripts) với Google Apps Script kết nối hai chiều giữa Google Sheets và hệ thống cơ sở dữ liệu.</li>
          </ul>
        </div>

        <!-- CÔNG VIỆC 2 (100% THẬT) -->
        <div class="exp-item">
          <div class="exp-header">
            <div class="exp-role">Kỹ Sư Lập Trình &amp; Tự Động Hóa (Freelance / Dự Án Kỹ Thuật)</div>
            <div class="exp-date">06/2023 – 02/2024</div>
          </div>
          <div class="exp-company">LÀM VIỆC TỰ DO / DỰ ÁN KỸ THUẬT &amp; PHẦN CỨNG NGOẠI VI</div>
          <ul class="clean-list">
            <li>Lập trình ứng dụng Desktop PC (C# .NET, WinForms/WPF) giao tiếp trực tiếp thiết bị ngoại vi, hiển thị đồ thị đo lường thông số kỹ thuật và cảnh báo vận hành tự động.</li>
            <li>Phát triển hệ thống Web Application &amp; Dashboard giám sát điều khiển từ xa qua RESTful API, MQTT và WebSockets.</li>
            <li>Phụ trách quản trị website WordPress: cấu hình hosting, tên miền, tối ưu hóa tốc độ tải trang (load time) và xử lý sự cố hạ tầng IT/Mạng nội bộ cho các khách hàng dự án.</li>
          </ul>
        </div>

        <!-- CÔNG VIỆC 3 (100% THẬT) -->
        <div class="exp-item">
          <div class="exp-header">
            <div class="exp-role">Nhân Viên IT &amp; Quản Trị Hệ Thống Nội Bộ</div>
            <div class="exp-date">09/2022 – 05/2023</div>
          </div>
          <div class="exp-company">TRUNG TÂM ĐÀO TẠO &amp; SÁT HẠCH LÁI XE CHIẾN THẮNG (CẦN THƠ)</div>
          <ul class="clean-list">
            <li><strong>Hỗ trợ phòng ban &amp; máy in:</strong> Hỗ trợ kỹ thuật nhanh cho các phòng ban khi có sự cố về máy tính, mạng LAN, email; trực tiếp theo dõi, kiểm tra, sửa chữa và nạp mực máy in cho toàn bộ trung tâm.</li>
            <li><strong>Quản lý vật tư &amp; an ninh:</strong> Quản lý các thiết bị, linh kiện, vật tư máy tính và máy in, chủ động đề xuất vật tư thay thế kịp thời; định kỳ kiểm tra, quét virus bảo mật hệ thống máy tính.</li>
            <li><strong>Quản trị CSDL &amp; sao lưu:</strong> Quản trị dữ liệu học viên trên hệ thống SQL Server; thực hiện sao lưu dữ liệu định kỳ đảm bảo an toàn tuyệt đối.</li>
            <li><strong>Website &amp; Truyền thông:</strong> Quản trị website đơn vị, cập nhật thông tin và hỗ trợ thiết kế banner, băng rôn thông báo mức cơ bản theo yêu cầu cấp trên.</li>
          </ul>
        </div>

        <!-- BẢNG DỰ ÁN NỔI BẬT (100% THẬT) -->
        <div class="section-h" style="margin-top: 4px;">DỰ ÁN &amp; SẢN PHẨM TIÊU BIỂU</div>
        <table class="proj-table">
          <thead>
            <tr>
              <th>Dự Án / Sản Phẩm</th>
              <th>Công Nghệ Sử Dụng</th>
              <th>Mô Tả Giải Pháp Kỹ Thuật</th>
              <th style="text-align:right;">Hiện Trạng</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td class="proj-name">Dashboard Vận Hành &amp; Automation API</td>
              <td class="proj-tech">ReactJS · Node.js · PHP · SQL Server · MySQL</td>
              <td class="proj-desc">Hệ thống giám sát dữ liệu vận hành real-time, đồng bộ hóa CSDL và tự động hóa quy trình qua Google Apps Script.</td>
              <td class="proj-res">+25% Tốc Độ</td>
            </tr>
            <tr>
              <td class="proj-name">Phần Mềm Desktop Giám Sát Thiết Bị</td>
              <td class="proj-tech">C# .NET (WinForms) · MQTT · WebSockets · Modbus</td>
              <td class="proj-desc">Ứng dụng PC kết nối phần cứng/cảm biến qua cổng Serial/Mạng LAN, hiển thị biểu đồ telemetry và cảnh báo tự động.</td>
              <td class="proj-res">Vận Hành Tốt</td>
            </tr>
            <tr>
              <td class="proj-name">SafeVault — Quản Lý Mật Khẩu Offline-First</td>
              <td class="proj-tech">Flutter · Drift (SQLite) · Argon2id · AES-256-GCM</td>
              <td class="proj-desc">App bảo mật offline hoàn toàn (Zero-Cloud), mã hóa AES-256 đa lớp, mở khóa sinh trắc học, quản lý khóa an toàn.</td>
              <td class="proj-res">Hoàn Tất R&amp;D</td>
            </tr>
            <tr>
              <td class="proj-name">Hạ Tầng IT, Máy In &amp; CSDL TT Chiến Thắng</td>
              <td class="proj-tech">SQL Server · Mạng LAN · Máy In/Mực · WordPress</td>
              <td class="proj-desc">Vận hành máy tính, máy in, nạp mực, mạng LAN phòng thi, quản trị CSDL học viên, quản trị website và cập nhật tin tức.</td>
              <td class="proj-res">Hoàn Thành</td>
            </tr>
          </tbody>
        </table>

      </main>

    </div>

  </div>
</body>
</html>
"""

def generate_pdf():
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tmp:
        tmp.write(html_content)
        tmp_html = tmp.name

    try:
        cmd = [
            chrome_bin,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            f"--print-to-pdf={output_pdf}",
            "--no-pdf-header-footer",
            tmp_html,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        print("Chrome return code:", res.returncode)
        if os.path.exists(output_pdf):
            size = os.path.getsize(output_pdf)
            reader = pypdf.PdfReader(output_pdf)
            print(f"Generated: {output_pdf}")
            print(f"File size: {size} bytes")
            print(f"Total pages: {len(reader.pages)}")

            doc = pdfium.PdfDocument(output_pdf)
            for i, page in enumerate(doc):
                img = page.render(scale=2).to_pil()
                img.save(os.path.join(workspace, f"cv_nv_it_p{i+1}.png"))
            print(f"Rendered {len(doc)} test images.")
    finally:
        if os.path.exists(tmp_html):
            os.remove(tmp_html)

if __name__ == "__main__":
    generate_pdf()
