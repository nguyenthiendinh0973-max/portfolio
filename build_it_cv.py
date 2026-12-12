import os
import base64
import subprocess
import tempfile
from PIL import Image
import pypdf
import pypdfium2 as pdfium

workspace = r"d:\1\slides"
chrome_bin = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
avatar_path = os.path.join(workspace, "avatar.jpg")

avatar_b64 = ""
if os.path.exists(avatar_path):
    with open(avatar_path, "rb") as f:
        avatar_b64 = "data:image/jpeg;base64," + base64.b64encode(f.read()).decode("utf-8")

output_pdf = os.path.join(workspace, "CV Nguyễn Thiên Định - Nhân Viên IT Phần Cứng & Phần Mềm.pdf")

html_template = f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <title>CV Nguyễn Thiên Định - Nhân Viên IT Phần Cứng &amp; Phần Mềm</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    :root {{
      --navy: #0f172a;
      --navy-light: #1e293b;
      --blue: #0284c7;
      --blue-dark: #0369a1;
      --blue-subtle: #f0f9ff;
      --text-main: #0f172a;
      --text-body: #334155;
      --text-muted: #64748b;
      --border: #cbd5e1;
      --border-light: #e2e8f0;
      --bg-soft: #f8fafc;
      --bg-card: #f1f5f9;
      --tag-bg: #e0f2fe;
      --tag-text: #0369a1;
    }}

    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    @page {{
      size: A4;
      margin: 8mm 10mm;
    }}

    body {{
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      color: var(--text-body);
      background-color: #ffffff;
      line-height: 1.35;
      font-size: 7.7pt;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}

    .page-sheet {{
      width: 100%;
      height: 279mm; /* Exact printable height for A4 with 8mm top/bottom margin */
      max-height: 279mm;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      page-break-after: always;
      break-after: page;
      position: relative;
    }}

    .page-sheet:last-child {{
      page-break-after: avoid;
      break-after: avoid;
    }}

    /* HEADER */
    .header {{
      border-bottom: 2px solid var(--navy);
      padding-bottom: 6px;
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
      width: 60px;
      height: 60px;
      border-radius: 6px;
      object-fit: cover;
      border: 2px solid var(--blue);
      box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    }}

    .cand-name {{
      font-size: 19pt;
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
      margin-top: 2px;
      margin-bottom: 3px;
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
      padding: 1.5px 6px;
      border-radius: 3px;
      border: 1px solid #bae6fd;
    }}

    .contact-box {{
      display: grid;
      grid-template-columns: repeat(2, auto);
      gap: 3px 12px;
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
      font-size: 7.55pt;
      line-height: 1.34;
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
      grid-template-columns: 31.5% 1fr;
      gap: 12px;
      align-items: start;
      flex: 1;
    }}

    .section-h {{
      font-size: 8.5pt;
      font-weight: 800;
      color: var(--navy);
      text-transform: uppercase;
      letter-spacing: 0.02em;
      border-bottom: 1.5px solid var(--navy);
      padding-bottom: 2px;
      margin-bottom: 5px;
      display: flex;
      align-items: center;
      gap: 5px;
    }}

    .sidebar-block {{
      margin-bottom: 8px;
    }}

    /* EDUCATION & CERTS */
    .edu-school {{
      font-size: 7.9pt;
      font-weight: 700;
      color: var(--navy);
    }}

    .edu-major {{
      font-size: 7.6pt;
      font-weight: 600;
      color: var(--blue-dark);
      margin-top: 1px;
    }}

    .edu-time {{
      font-size: 7.2pt;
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
      margin-bottom: 2.5px;
      font-size: 7.45pt;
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
      margin-bottom: 4px;
    }}

    .cert-title {{
      font-size: 7.7pt;
      font-weight: 700;
      color: var(--navy);
    }}

    .cert-sub {{
      font-size: 7.1pt;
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
      margin-bottom: 4.5px;
      background: #ffffff;
      border-left: 2px solid var(--blue);
      padding-left: 5px;
    }}

    .skill-cat-title {{
      font-size: 7.5pt;
      font-weight: 700;
      color: var(--navy);
      margin-bottom: 1px;
    }}

    .skill-cat-items {{
      font-size: 7.25pt;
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
      font-size: 8.2pt;
      font-weight: 700;
      color: var(--navy);
    }}

    .exp-date {{
      font-size: 7.4pt;
      font-weight: 700;
      color: var(--blue-dark);
      white-space: nowrap;
    }}

    .exp-company {{
      font-size: 7.3pt;
      font-weight: 700;
      color: var(--text-muted);
      text-transform: uppercase;
      margin-bottom: 2.5px;
    }}

    .duty-box {{
      border-left: 2px solid var(--border);
      padding: 2.5px 0 2.5px 6px;
      margin-bottom: 3px;
      background: #ffffff;
    }}

    .duty-title {{
      font-size: 7.6pt;
      font-weight: 700;
      color: var(--navy);
    }}

    .duty-tech {{
      font-size: 7.1pt;
      font-weight: 600;
      color: var(--blue-dark);
      margin: 1px 0 1.5px 0;
    }}

    .duty-desc {{
      font-size: 7.35pt;
      line-height: 1.3;
      color: var(--text-body);
    }}

    /* PAGE 2 SPECIFIC STYLING */
    .page2-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-bottom: 1.5px solid var(--navy);
      padding-bottom: 4px;
      margin-bottom: 7px;
    }}

    .page2-title {{
      font-size: 9.2pt;
      font-weight: 800;
      color: var(--navy);
      text-transform: uppercase;
      letter-spacing: 0.02em;
    }}

    .page2-cand {{
      font-size: 7.6pt;
      font-weight: 600;
      color: var(--text-muted);
    }}

    .card-grid-2 {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
      margin-bottom: 8px;
    }}

    .project-card {{
      border: 1px solid var(--border-light);
      background: var(--bg-soft);
      border-radius: 4px;
      padding: 6px 8px;
      border-top: 2.5px solid var(--navy);
    }}

    .project-card.highlight {{
      border-top-color: var(--blue);
      background: #ffffff;
      border-color: var(--border);
    }}

    .proj-card-title {{
      font-size: 7.9pt;
      font-weight: 700;
      color: var(--navy);
      margin-bottom: 2px;
      display: flex;
      justify-content: space-between;
      align-items: baseline;
    }}

    .proj-card-tag {{
      font-size: 6.9pt;
      font-weight: 700;
      color: var(--blue-dark);
      background: var(--tag-bg);
      padding: 1px 4px;
      border-radius: 2px;
    }}

    .proj-card-tech {{
      font-size: 7.1pt;
      font-weight: 600;
      color: var(--blue-dark);
      margin-bottom: 3px;
    }}

    .proj-card-body {{
      font-size: 7.3pt;
      line-height: 1.32;
      color: var(--text-body);
    }}

    /* TABLE */
    .proj-table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 7.3pt;
      margin-top: 3px;
      margin-bottom: 8px;
    }}

    .proj-table thead th {{
      background: var(--navy);
      color: #ffffff;
      font-weight: 700;
      text-align: left;
      padding: 3.5px 6px;
      font-size: 7.3pt;
    }}

    .proj-table tbody td {{
      padding: 3.5px 6px;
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
      width: 24%;
    }}

    .proj-role {{
      color: var(--blue-dark);
      font-weight: 600;
      width: 22%;
    }}

    .proj-desc {{
      width: 39%;
    }}

    .proj-res {{
      font-weight: 700;
      color: var(--blue-dark);
      white-space: nowrap;
      width: 15%;
      text-align: right;
    }}

    .bottom-box {{
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 4px;
      padding: 6px 9px;
      margin-top: 6px;
    }}

    .bottom-grid {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 8px;
    }}

    .bottom-item-title {{
      font-size: 7.6pt;
      font-weight: 700;
      color: var(--navy);
      margin-bottom: 2px;
      display: flex;
      align-items: center;
      gap: 4px;
    }}

    .bottom-item-desc {{
      font-size: 7.2pt;
      line-height: 1.3;
      color: var(--text-body);
    }}

    .footer-note {{
      font-size: 6.9pt;
      color: var(--text-muted);
      text-align: center;
      margin-top: 4px;
      padding-top: 4px;
      border-top: 1px dashed var(--border);
    }}
  </style>
</head>
<body>

  <!-- ==================== TRANG 1 ==================== -->
  <div class="page-sheet">
    <div>
      <!-- HEADER -->
      <header class="header">
        <div class="header-row">
          <div class="header-left">
            {"<img src='" + avatar_b64 + "' class='avatar-img' alt='Avatar'>" if avatar_b64 else ""}
            <div>
              <div class="cand-name">NGUYỄN THIÊN ĐỊNH</div>
              <div class="cand-role">KỸ SƯ IT – PHẦN CỨNG, MẠNG, HỆ THỐNG &amp; PHẦN MỀM NỘI BỘ</div>
              <div class="badge-bar">
                <span class="badge">Nam, 27 tuổi (1999)</span>
                <span class="badge">ĐH Kỹ Thuật – Công Nghệ Cần Thơ</span>
                <span class="badge">2 Năm Kinh Nghiệm Thực Chiến</span>
                <span class="badge">Cư Trú: Ninh Kiều, Cần Thơ</span>
                <span class="badge">TOEIC 745</span>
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

      <!-- TÓM TẮT NĂNG LỰC -->
      <div class="summary-box">
        <strong>Mục Tiêu &amp; Năng Lực Cốt Lõi:</strong> Kỹ sư Công nghệ Thông tin tốt nghiệp chính quy tại Cần Thơ với <strong>2 năm kinh nghiệm thực chiến</strong>, sở hữu năng lực đa nhiệm toàn diện (All-in-one IT): làm chủ vận hành <strong>hạ tầng mạng LAN/WAN/VLAN, Router/Firewall, VPN</strong> kết nối nhà máy – văn phòng; quản trị <strong>Windows Server, Active Directory, GPO, ảo hóa VMware/Hyper-V</strong>; quản trị &amp; khắc phục sự cố phần cứng PC, laptop, máy in và hệ thống <strong>Camera IP giám sát</strong>; thành thạo <strong>lập trình website/phần mềm nội bộ</strong> (PHP/Laravel, C#.NET, SQL Server/MySQL) và <strong>thiết kế banner, quay dựng video truyền thông</strong> theo chỉ đạo BGĐ. Phát huy thế mạnh <strong>làm việc độc lập</strong>, kỹ năng lắng nghe và tư duy giải quyết sự cố triệt để nhằm đảm bảo hệ thống IT vận hành an toàn, liên tục 24/7.
      </div>

      <!-- 2-COLUMN BODY TRANG 1 -->
      <div class="main-grid">

        <!-- CỘT TRÁI: HỌC VẤN, CHỨNG CHỈ, MA TRẬN KỸ NĂNG -->
        <aside>
          
          <!-- HỌC VẤN -->
          <div class="sidebar-block">
            <div class="section-h">HỌC VẤN</div>
            <div class="edu-school">ĐH Kỹ Thuật – Công Nghệ Cần Thơ (CTUT)</div>
            <div class="edu-major">Kỹ Sư Kỹ Thuật Phần Mềm / CNTT</div>
            <div class="edu-time">2019 – 2024 · Tốt nghiệp loại <strong>Khá</strong></div>
            <ul class="clean-list">
              <li>Nền tảng vững chắc về kiến trúc máy tính, hệ điều hành, mạng máy tính TCP/IP, cấu trúc dữ liệu và an toàn thông tin.</li>
              <li>Độc lập làm chủ quy trình phân tích nghiệp vụ, lập trình, triển khai và bảo trì hệ thống thực tế.</li>
            </ul>
          </div>

          <!-- CHỨNG CHỈ & ĐÀO TẠO -->
          <div class="sidebar-block">
            <div class="section-h">CHỨNG CHỈ &amp; ĐÀO TẠO</div>
            <div class="cert-card">
              <div class="cert-title">TOEIC 745 Điểm</div>
              <div class="cert-sub">IIG Vietnam cấp</div>
              <div class="cert-desc">Đọc hiểu thông thạo datasheet, tài liệu kỹ thuật quốc tế (Cisco, Microsoft, Fortinet); giao tiếp tốt.</div>
            </div>
            <div class="cert-card">
              <div class="cert-title">Kiến Thức Mạng &amp; Hệ Thống Chuẩn Hóa</div>
              <div class="cert-sub">Định hướng CCNA, MCSA &amp; ITIL</div>
              <div class="cert-desc">Nắm vững quy trình vận hành dịch vụ ITIL, định tuyến/chuyển mạch Cisco và quản trị miền Windows Server.</div>
            </div>
          </div>

          <!-- MA TRẬN KỸ NĂNG IT -->
          <div class="sidebar-block">
            <div class="section-h">MA TRẬN KỸ NĂNG IT</div>
            
            <div class="skill-category">
              <div class="skill-cat-title">Hạ Tầng Mạng &amp; Kết Nối</div>
              <div class="skill-cat-items">LAN/WAN, TCP/IP, Subnetting, DHCP, DNS, VLAN, Wi-Fi; Router, Switch, AP (DrayTek, MikroTik, UniFi, Ruijie); Firewall căn bản; VPN Site-to-Site &amp; Client-to-Site; Bấm cáp Cat5e/Cat6, quản lý patch panel, tủ rack.</div>
            </div>

            <div class="skill-category">
              <div class="skill-cat-title">Máy Chủ, Ảo Hóa &amp; Bảo Mật</div>
              <div class="skill-cat-items">Windows Server (2016-2022), Active Directory (AD DS), Group Policy (GPO), phân quyền File Server; Ảo hóa VMware ESXi &amp; Hyper-V (quản lý VM, phân bổ RAM/CPU); Sao lưu dự phòng Veeam Backup, NAS, Cloud Drive; Thu hồi &amp; ứng cứu dữ liệu.</div>
            </div>

            <div class="skill-category">
              <div class="skill-cat-title">Phần Cứng, Helpdesk &amp; Camera</div>
              <div class="skill-cat-items">Lắp ráp, cài đặt, nâng cấp &amp; sửa chữa PC, Laptop; Xử lý sự cố máy in mạng, máy scan, máy chấm công; Tiếp nhận &amp; xử lý ticket ITSM (Jira, GLPI); Lắp đặt, cấu hình &amp; bảo trì Camera IP, đầu ghi DVR/NVR (Dahua, Hikvision).</div>
            </div>

            <div class="skill-category">
              <div class="skill-cat-title">Lập Trình Web &amp; Phần Mềm Nội Bộ</div>
              <div class="skill-cat-items">Lập trình Website &amp; Portal theo yêu cầu BGĐ: PHP (Laravel, WordPress), ReactJS, Node.js, HTML5/CSS3/JS; C#.NET (WinForms/WPF) kết nối thiết bị ngoại vi; CSDL MySQL, SQL Server (tối ưu query +25%, thiết kế lược đồ, backup DB).</div>
            </div>

            <div class="skill-category">
              <div class="skill-cat-title">Media &amp; Thiết Kế Quảng Cáo</div>
              <div class="skill-cat-items">Thiết kế banner, băng rôn, backdrop, poster theo chỉ đạo (Photoshop, Illustrator, Canva); Quay phim, chụp hình sự kiện nội bộ; Biên tập &amp; dựng video tổng kết, truyền thông (Premiere Pro, CapCut).</div>
            </div>

            <div class="skill-category">
              <div class="skill-cat-title">Phẩm Chất Làm Việc</div>
              <div class="skill-cat-items">Làm việc độc lập cao; Lắng nghe &amp; giao tiếp kiên nhẫn với người dùng; Quản lý tài sản IT; Sẵn sàng hỗ trợ nhà máy khi có sự cố.</div>
            </div>

          </div>

        </aside>

        <!-- CỘT PHẢI: KINH NGHIỆM CHI TIẾT -->
        <main>
          <div class="section-h">KINH NGHIỆM LÀM VIỆC CHI TIẾT (~2 NĂM THỰC CHIẾN)</div>

          <!-- CÔNG VIỆC 1 -->
          <div class="exp-item">
            <div class="exp-header">
              <div class="exp-role">Kỹ Sư Phần Cứng, Mạng &amp; Hệ Thống Nội Bộ (Full-Stack &amp; IT Infra)</div>
              <div class="exp-date">01/2025 – 04/2026</div>
            </div>
            <div class="exp-company">CÔNG TY CỔ PHẦN ĐẦU TƯ GIÁO DỤC GENIUS OPENWIDE GLOBAL</div>

            <div class="duty-box">
              <div class="duty-title">1. Vận Hành Hạ Tầng Mạng, Server &amp; Hệ Thống Nội Bộ Toàn Chi Nhánh</div>
              <div class="duty-tech">Công nghệ: Router/Switch · VPN · Windows Server · VMware ESXi · Nginx · Linux VPS · WebSockets</div>
              <div class="duty-desc">
                • Quản trị hệ thống mạng LAN/Wi-Fi cho văn phòng và các phòng chức năng, phân tách VLAN nội bộ, máy chủ và khách; đảm bảo đường truyền Internet liên tục, không ngắt quãng.<br>
                • Cấu hình VPN kết nối an toàn từ xa cho cán bộ quản lý và nhân viên làm việc bên ngoài.<br>
                • Quản trị máy chủ ảo hóa VMware ESXi, giám sát mức tải CPU/RAM, điều phối tài nguyên máy ảo và thiết lập lịch sao lưu dữ liệu tự động hàng ngày (Daily Auto-Backup).<br>
                • Đóng gói và phát hành ứng dụng Windows Installer nội bộ, trực tiếp quản lý triển khai lên hệ thống máy chủ production.
              </div>
            </div>

            <div class="duty-box">
              <div class="duty-title">2. Lập Trình Phần Mềm Điều Hành Nội Bộ &amp; Cổng Quản Lý Dữ Liệu Theo Yêu Cầu</div>
              <div class="duty-tech">Công nghệ: PHP/Node.js · Flutter Desktop · MySQL · SSO / RBAC · RESTful API · WebSockets</div>
              <div class="duty-desc">
                • Lập trình và vận hành hệ thống phần mềm quản lý nội bộ tích hợp xác thực SSO và phân quyền vai trò (RBAC) chặt chẽ theo từng cấp bậc quản lý.<br>
                • Tích hợp module Chat &amp; Helpdesk hỗ trợ kỹ thuật nội bộ real-time qua WebSockets, giúp ghi nhận và giải quyết yêu cầu kỹ thuật người dùng nhanh chóng.<br>
                • Lập trình hệ thống thi và đánh giá đa nền tảng (PC &amp; Web Admin), tích hợp thuật toán xử lý âm thanh tự động, giảm 80% thời gian tổng hợp báo cáo cho ban điều hành.
              </div>
            </div>

            <div class="duty-box">
              <div class="duty-title">3. Tự Động Hóa Thiết Bị Phần Cứng &amp; Thiết Kế Truyền Thông</div>
              <div class="duty-tech">Công nghệ: ESP32 · MQTT · Máy in nhiệt tự động · Adobe Photoshop · Premiere · Canva</div>
              <div class="duty-desc">
                • Tích hợp vi điều khiển ESP32 giao tiếp máy in qua giao thức MQTT để tự động kích hoạt in phiếu/hóa đơn từ xa khi có sự kiện giao dịch phát sinh trên hệ thống.<br>
                • Phối hợp thiết kế banner, hình ảnh quảng cáo, backdrop hội thảo và chụp ảnh, quay phim dựng clip giới thiệu hoạt động theo chỉ đạo của cấp trên.
              </div>
            </div>
          </div>

          <!-- CÔNG VIỆC 2 -->
          <div class="exp-item">
            <div class="exp-header">
              <div class="exp-role">Chuyên Viên IT, Cơ Sở Dữ Liệu &amp; Hỗ Trợ Kỹ Thuật (Helpdesk)</div>
              <div class="exp-date">06/2024 – 10/2024</div>
            </div>
            <div class="exp-company">TRUNG TÂM GDNN ĐÀO TẠO &amp; SÁT HẠCH LÁI XE CHIẾN THẮNG (CẦN THƠ)</div>
            <ul class="clean-list">
              <li><strong>Hỗ trợ người dùng &amp; phần cứng:</strong> Trực tiếp xử lý các sự cố máy tính bàn, laptop, máy in, máy quét mã vạch và thiết bị chuyên dụng phục vụ phòng thi sát hạch; xử lý triệt để các lỗi hệ điều hành Windows, phần mềm thi và kết nối mạng nội bộ.</li>
              <li><strong>Quản trị mạng &amp; cáp:</strong> Kiểm tra, đo kiểm đường dây cáp mạng LAN, bấm đầu bấm mạng, bảo trì tủ rack thiết bị và xử lý sự cố kết nối với các thiết bị cảm biến ngoài bãi sát hạch.</li>
              <li><strong>Quản trị Cơ sở dữ liệu:</strong> Quản lý, truy vấn và tối ưu hóa CSDL MySQL/SQL Server chứa dữ liệu học viên; cấu hình cơ chế sao lưu tự động định kỳ, đảm bảo toàn vẹn dữ liệu tuyệt đối theo quy định sát hạch. Tái cấu trúc câu truy vấn giúp tăng 25% tốc độ trích xuất báo cáo.</li>
              <li><strong>Website &amp; Thiết kế truyền thông:</strong> Quản trị, cập nhật nội dung website của Trung tâm; thiết kế băng rôn, banner khai giảng khóa học và dựng video hướng dẫn quy trình thi theo yêu cầu BGĐ.</li>
            </ul>
          </div>

          <!-- CÔNG VIỆC 3 -->
          <div class="exp-item">
            <div class="exp-header">
              <div class="exp-role">Kỹ Sư Phần Cứng, Tự Động Hóa &amp; Giải Pháp Mạng (Dự Án Độc Lập)</div>
              <div class="exp-date">06/2023 – Hiện tại</div>
            </div>
            <div class="exp-company">LÀM VIỆC TỰ DO / HỢP ĐỒNG DỰ ÁN KỸ THUẬT DOANH NGHIỆP</div>
            <ul class="clean-list">
              <li><strong>Thiết bị mạng &amp; Camera:</strong> Khảo sát, thi công kéo cáp, cấu hình Router MikroTik, Access Point Ruijie/UniFi và lắp đặt hệ thống Camera an ninh IP (Dahua, Hikvision, KBvision), cấu hình đầu ghi NVR và mở port xem camera từ xa qua mạng cho khách hàng.</li>
              <li><strong>Lập trình phần mềm Desktop C#.NET:</strong> Viết ứng dụng WinForms/WPF điều khiển phần cứng, thu thập dữ liệu qua cổng Serial/COM, Modbus và mạng LAN; vẽ đồ thị giám sát thông số thời gian thực.</li>
              <li><strong>Tự động hóa &amp; Bảo mật:</strong> Lập trình kịch bản Google Apps Script tự động đồng bộ số liệu vào Google Sheets; tư vấn chính sách phân quyền thư mục, bảo mật dữ liệu và phòng chống virus/ransomware cho văn phòng.</li>
            </ul>
          </div>

        </main>

      </div>
    </div>

    <div class="footer-note">Trang 1/2 · Hồ Sơ Ứng Tuyển Vị Trí Nhân Viên IT – Phần Cứng &amp; Phần Mềm (Cần Thơ)</div>
  </div>

  <!-- ==================== TRANG 2 ==================== -->
  <div class="page-sheet">
    <div>
      <!-- PAGE 2 HEADER -->
      <div class="page2-header">
        <div class="page2-title">DỰ ÁN TIÊU BIỂU, NĂNG LỰC TRIỂN KHAI VÀ QUY TRÌNH VẬN HÀNH IT</div>
        <div class="page2-cand">Ứng viên: <strong>Nguyễn Thiên Định</strong> · 0854 243 828</div>
      </div>

      <!-- KHỐI 1: CASE STUDY DỰ ÁN CHUYÊN SÂU THEO JD (4 CARDS) -->
      <div class="section-h">NĂNG LỰC TRIỂN KHAI THỰC TẾ THEO MÔ TẢ CÔNG VIỆC</div>
      <div class="card-grid-2">
        
        <div class="project-card highlight">
          <div class="proj-card-title">
            <span>1. Triển Khai Mạng LAN/Wi-Fi &amp; Kết Nối VPN</span>
            <span class="proj-card-tag">Hạ Tầng &amp; Mạng</span>
          </div>
          <div class="proj-card-tech">Router MikroTik/DrayTek · Switch Managed · UniFi AP · IPsec/SSL VPN</div>
          <div class="proj-card-body">
            • Phân chia VLAN riêng biệt cho khối Văn phòng, Khu vực sản xuất/nhà máy, Thiết bị Camera và Khách vãng lai, hạn chế broadcast storm và ngăn ngừa lây nhiễm mã độc.<br>
            • Cấu hình cân bằng tải đa đường truyền Internet (Multi-WAN Load Balancing &amp; Failover) đảm bảo mạng không gián đoạn trong giờ sản xuất.<br>
            • Thiết lập VPN kết nối chi nhánh (Site-to-Site) và kết nối từ xa cho lãnh đạo/nhân viên làm việc an toàn từ bên ngoài.
          </div>
        </div>

        <div class="project-card highlight">
          <div class="proj-card-title">
            <span>2. Quản Trị Windows Server, AD &amp; Ảo Hóa</span>
            <span class="proj-card-tag">Máy Chủ &amp; Bảo Mật</span>
          </div>
          <div class="proj-card-tech">Windows Server 2019/2022 · AD DS · GPO · VMware ESXi · Hyper-V</div>
          <div class="proj-card-body">
            • Khởi tạo, quản lý User/Group trong Active Directory; áp dụng chính sách Group Policy (GPO) tự động hóa: cài đặt phần mềm, chính sách đổi mật khẩu, vô hiệu hóa cổng USB bảo vệ dữ liệu.<br>
            • Triển khai máy chủ ảo hóa VMware ESXi / Hyper-V, theo dõi mức tiêu thụ RAM, CPU, dung lượng đĩa và snapshot định kỳ trước các đợt nâng cấp hệ thống.<br>
            • Thiết lập phân quyền truy cập File Server chi tiết theo từng phòng ban nghiệp vụ.
          </div>
        </div>

        <div class="project-card highlight">
          <div class="proj-card-title">
            <span>3. Hệ Thống Camera An Ninh &amp; Giám Sát</span>
            <span class="proj-card-tag">Phần Cứng &amp; An Ninh</span>
          </div>
          <div class="proj-card-tech">Camera IP Dahua/Hikvision · Đầu ghi NVR/DVR · Switch PoE · Tủ Rack</div>
          <div class="proj-card-body">
            • Khảo sát góc nhìn, tính toán băng thông và dung lượng lưu trữ ổ cứng; lắp đặt, đấu nối đầu ghi và hệ thống switch PoE phủ sóng các khu vực trọng yếu nhà xưởng.<br>
            • Cấu hình gán IP tĩnh, DDNS, phân quyền tài khoản xem camera theo cấp bậc quản lý.<br>
            • Thường xuyên kiểm tra tình trạng ghi hình, chủ động xử lý sự cố mất hình, chập cáp hoặc đứt dây tín hiệu kịp thời.
          </div>
        </div>

        <div class="project-card highlight">
          <div class="proj-card-title">
            <span>4. Lập Trình Website &amp; Viết Phần Mềm Nội Bộ</span>
            <span class="proj-card-tag">Phần Mềm &amp; CSDL</span>
          </div>
          <div class="proj-card-tech">PHP (Laravel, WordPress) · C#.NET · Node.js · MySQL · SQL Server</div>
          <div class="proj-card-body">
            • Xây dựng và quản trị Website giới thiệu doanh nghiệp, chuẩn hóa giao diện responsive và chuẩn bảo mật HTTPS/SSL.<br>
            • Lập trình các phần mềm, công cụ nội bộ theo yêu cầu Ban Giám Đốc: cổng điều hành nội bộ, module quản lý tài sản thiết bị IT, quản lý hồ sơ và xuất báo cáo tự động.<br>
            • Thiết kế CSDL quan hệ chuẩn hóa, tối ưu hóa truy vấn SQL tăng tốc độ trích xuất dữ liệu.
          </div>
        </div>

      </div>

      <!-- KHỐI 2: BẢNG DỰ ÁN & SẢN PHẨM ĐÃ BÀN GIAO -->
      <div class="section-h">BẢNG SẢN PHẨM &amp; DỰ ÁN TIÊU BIỂU</div>
      <table class="proj-table">
        <thead>
          <tr>
            <th>Sản Phẩm / Dự Án</th>
            <th>Vai Trò &amp; Công Nghệ</th>
            <th>Mô Tả Giải Pháp Kỹ Thuật</th>
            <th style="text-align:right;">Kết Quả Đạt Được</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td class="proj-name">Cổng Quản Trị &amp; Helpdesk Nội Bộ</td>
            <td class="proj-role">Lead Developer &amp; SysAdmin · PHP/Node, MySQL, WebSockets</td>
            <td class="proj-desc">Xây dựng portal quản trị nội bộ tích hợp SSO, module tiếp nhận ticket hỗ trợ kỹ thuật IT và chat nội bộ thời gian thực; đóng gói bộ cài Windows Installer.</td>
            <td class="proj-res">100% On-premise</td>
          </tr>
          <tr>
            <td class="proj-name">Hạ Tầng Mạng &amp; Giám Sát Camera</td>
            <td class="proj-role">Thi công &amp; Quản trị · Router MikroTik, Switch PoE, Camera Dahua</td>
            <td class="proj-desc">Khảo sát, bấm mạng, cấu hình VLAN tách mạng văn phòng và camera, cấu hình VPN truy cập camera từ xa an toàn qua điện thoại/máy tính của ban quản lý.</td>
            <td class="proj-res">Uptime 99.8%</td>
          </tr>
          <tr>
            <td class="proj-name">Tự Động Hóa In Phiếu Thiết Bị IoT</td>
            <td class="proj-role">R&amp;D &amp; Triển khai · ESP32, MQTT, C#.NET, Máy in nhiệt</td>
            <td class="proj-desc">Lập trình bo mạch vi điều khiển kết nối mạng Wi-Fi/LAN, nhận lệnh in tự động từ xa qua server trung tâm, phục vụ in phiếu xuất kho/phiếu thi tự động.</td>
            <td class="proj-res">Vận hành ổn định</td>
          </tr>
          <tr>
            <td class="proj-name">Tối Ưu &amp; Tự Động Sao Lưu CSDL</td>
            <td class="proj-role">Quản trị CSDL · SQL Server, MySQL, Batch Script, Google Drive</td>
            <td class="proj-desc">Thiết kế kịch bản tự động sao lưu CSDL hàng ngày, nén mã hóa và đẩy lên NAS/Cloud; tái cấu trúc Index và Stored Procedures giúp tăng tốc xử lý báo cáo.</td>
            <td class="proj-res">+25% Tốc độ</td>
          </tr>
          <tr>
            <td class="proj-name">Thiết Kế Banner &amp; Video Truyền Thông</td>
            <td class="proj-role">Media Specialist · Photoshop, Illustrator, Premiere Pro</td>
            <td class="proj-desc">Trực tiếp thiết kế hàng chục ấn phẩm banner sự kiện, băng rôn khai giảng, backdrop hội nghị; quay phim và biên tập video tổng kết định kỳ theo chỉ đạo BGĐ.</td>
            <td class="proj-res">Đúng tiến độ 100%</td>
          </tr>
        </tbody>
      </table>

      <!-- KHỐI 3: QUY TRÌNH VẬN HÀNH & KỸ NĂNG MỀM -->
      <div class="section-h">QUY TRÌNH VẬN HÀNH IT OPERATIONS &amp; NĂNG LỰC CÁ NHÂN</div>
      <div class="bottom-box">
        <div class="bottom-grid">
          <div>
            <div class="bottom-item-title">Quản Lý Ticket ITSM &amp; Helpdesk</div>
            <div class="bottom-item-desc">
              Tiếp nhận, phân loại và xử lý sự cố phần cứng, phần mềm, mạng theo chuẩn SLA (First Response &lt; 15 phút). Ghi chép nhật ký sự cố (log/wiki), đào tạo người dùng giảm thiểu lỗi lặp lại.
            </div>
          </div>
          <div>
            <div class="bottom-item-title">Sao Lưu &amp; Ứng Cứu Dữ Liệu</div>
            <div class="bottom-item-desc">
              Áp dụng nguyên tắc sao lưu định kỳ (Daily/Weekly/Monthly) vào NAS cục bộ và Cloud an toàn; định kỳ diễn tập khôi phục hệ thống (Disaster Recovery) đảm bảo an ninh thông tin tuyệt đối.
            </div>
          </div>
          <div>
            <div class="bottom-item-title">Làm Việc Độc Lập &amp; Lắng Nghe</div>
            <div class="bottom-item-desc">
              Khả năng tự nghiên cứu, chẩn đoán nguyên nhân gốc rễ (Root Cause) sự cố kỹ thuật độc lập; kiên nhẫn lắng nghe người dùng, giao tiếp rõ ràng và sẵn sàng hỗ trợ nhà máy khi cần.
            </div>
          </div>
        </div>
      </div>
    </div>

    <div class="footer-note">Trang 2/2 · Hồ Sơ Ứng Tuyển Vị Trí Nhân Viên IT – Phần Cứng &amp; Phần Mềm (Cần Thơ)</div>
  </div>

</body>
</html>
"""

def generate_pdf():
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tmp:
        tmp.write(html_template)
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

            # Render to PNG to check layout
            doc = pdfium.PdfDocument(output_pdf)
            for i, page in enumerate(doc):
                img = page.render(scale=2).to_pil()
                img.save(os.path.join(workspace, f"cv_it_p{i+1}.png"))
            print("Rendered test images cv_it_p1.png and cv_it_p2.png")
    finally:
        if os.path.exists(tmp_html):
            os.remove(tmp_html)

if __name__ == "__main__":
    generate_pdf()
