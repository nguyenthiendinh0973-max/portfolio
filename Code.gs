/**
 * =========================================================================
 * GOOGLE APPS SCRIPT BACKEND CHO CHATBOT PORTFOLIO - NGUYỄN THIÊN ĐỊNH
 * =========================================================================
 * 
 * HƯỚNG DẪN CẤU HÌNH & DEPLOY:
 * 1. Truy cập https://script.google.com -> Tạo "Dự án mới" (New Project).
 * 2. Dán toàn bộ mã nguồn này vào file Code.gs.
 * 3. Điền GEMINI_API_KEY (lấy miễn phí tại https://aistudio.google.com/app/apikey).
 * 4. Tạo một file trên Google Drive (hoặc Google Doc / text) chứa nội dung file 'knowledge_base.txt'.
 *    - Lấy File ID từ đường link Drive: https://drive.google.com/file/d/[DRIVE_FILE_ID]/view
 *    - Gán vào biến DRIVE_FILE_ID bên dưới.
 *    - (Nếu để trống DRIVE_FILE_ID, bot sẽ tự động dùng dữ liệu fallback CV mặc định đã tích hợp sẵn bên dưới).
 * 5. Bấm "Triển khai" (Deploy) -> "Mới" (New deployment).
 *    - Chọn loại: "Ứng dụng web" (Web App).
 *    - Mô tả: Portfolio Chatbot API.
 *    - Thực thi với tư cách: "Tôi" (Me).
 *    - Ai có quyền truy cập: "Bất kỳ ai" (Anyone).
 * 6. Copy URL Web App nhận được và dán vào biến `APPS_SCRIPT_URL` trong file index.html!
 */

// CẤU HÌNH API KEY BẢO MẬT QUA SCRIPT PROPERTIES (KHÔNG HARDCODE KEY TRONG MÃ NGUỒN)
// Vào Project Settings -> Script Properties -> Thêm key GEMINI_API_KEY
const GEMINI_API_KEY = PropertiesService.getScriptProperties().getProperty("GEMINI_API_KEY") || "";
const DRIVE_FILE_ID = ""; // Điền ID file text trên Google Drive nếu muốn cập nhật thông tin động từ Drive

// Xử lý yêu cầu GET (phục vụ kiểm tra kết nối & đọc số người truy cập)
function doGet(e) {
  const props = PropertiesService.getScriptProperties();
  const uniqueVisitors = parseInt(props.getProperty("UNIQUE_VISITORS") || "0", 10);
  return ContentService.createTextOutput(JSON.stringify({
    status: "online",
    message: "Google Apps Script API Nguyễn Thiên Định đang hoạt động!",
    uniqueVisitors: uniqueVisitors,
    timestamp: new Date().toISOString()
  })).setMimeType(ContentService.MimeType.JSON);
}

/**
 * Đếm số người truy cập duy nhất (Unique Visitors) theo visitorId, không đếm lặp lượt tải lại.
 * Lưu danh sách hash 10 ký tự phân mảnh theo bucket (< 5KB/property) để không vượt giới hạn 9KB của ScriptProperties.
 */
function recordUniqueVisitor(visitorId) {
  const lock = LockService.getScriptLock();
  lock.waitLock(5000);
  try {
    const props = PropertiesService.getScriptProperties();
    let uniqueCount = parseInt(props.getProperty("UNIQUE_VISITORS") || "0", 10);
    const cleanId = String(visitorId || "").trim().slice(0, 64);
    if (!cleanId) {
      return { uniqueVisitors: uniqueCount, counted: false };
    }

    const digest = Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, cleanId);
    const token = digest.slice(0, 5).map(function(b) {
      return ("0" + ((b + 256) % 256).toString(16)).slice(-2);
    }).join("");

    const bucketCount = Math.max(1, parseInt(props.getProperty("VISITOR_BUCKET_COUNT") || "1", 10));
    let seen = false;
    let targetBucketIdx = bucketCount - 1;

    for (let i = 0; i < bucketCount; i++) {
      const bucketStr = props.getProperty("VISITOR_BUCKET_" + i) || "";
      if (("," + bucketStr + ",").indexOf("," + token + ",") !== -1) {
        seen = true;
        break;
      }
      if (i === bucketCount - 1 && bucketStr.length >= 4400) {
        targetBucketIdx = bucketCount;
      }
    }

    if (!seen) {
      const key = "VISITOR_BUCKET_" + targetBucketIdx;
      const prev = props.getProperty(key) || "";
      props.setProperty(key, prev ? (prev + "," + token) : token);
      if (targetBucketIdx >= bucketCount) {
        props.setProperty("VISITOR_BUCKET_COUNT", String(targetBucketIdx + 1));
      }
      uniqueCount += 1;
      props.setProperty("UNIQUE_VISITORS", String(uniqueCount));
    }

    return { uniqueVisitors: uniqueCount, counted: !seen };
  } finally {
    lock.releaseLock();
  }
}

/**
 * Giới hạn tần suất request chống lạm dụng API bằng CacheService (server-side).
 */
function checkRateLimit(bucketKey, maxRequests, windowSeconds) {
  const cache = CacheService.getScriptCache();
  const raw = cache.get(bucketKey);
  const count = raw ? parseInt(raw, 10) : 0;
  if (count >= maxRequests) {
    return false;
  }
  cache.put(bucketKey, String(count + 1), windowSeconds);
  return true;
}
function doPost(e) {
  try {
    let requestData;
    if (e.postData && e.postData.contents) {
      requestData = JSON.parse(e.postData.contents);
    } else {
      requestData = e.parameter;
    }

// Xử lý yêu cầu POST (nhận tin nhắn liên hệ, đếm visitor hoặc câu hỏi từ frontend)
function doPost(e) {
  try {
    let requestData;
    if (e.postData && e.postData.contents) {
      requestData = JSON.parse(e.postData.contents);
    } else {
      requestData = e.parameter || {};
    }

    const clientTag = String(requestData.visitorId || "anon").replace(/[^a-zA-Z0-9_\-]/g, "").slice(0, 40) || "anon";

    // 0. Xử lý đếm số người truy cập duy nhất (Unique Visitors)
    if (requestData.action === "visit") {
      if (!checkRateLimit("rl_visit_" + clientTag, 30, 60)) {
        const props = PropertiesService.getScriptProperties();
        return createCorsResponse({
          success: true,
          uniqueVisitors: parseInt(props.getProperty("UNIQUE_VISITORS") || "0", 10),
          counted: false,
          rateLimited: true
        });
      }
      const stats = recordUniqueVisitor(requestData.visitorId);
      return createCorsResponse({
        success: true,
        uniqueVisitors: stats.uniqueVisitors,
        counted: stats.counted
      });
    }

    // 1. Xử lý khi nhận Form Liên hệ từ Portfolio
    if (requestData.action === "contact" || requestData.type === "contact") {
      if (!checkRateLimit("rl_contact_" + clientTag, 5, 600)) {
        return createCorsResponse({
          success: false,
          message: "Bạn gửi quá nhanh, vui lòng thử lại sau vài phút."
        });
      }
      const name = String(requestData.name || "Khách liên hệ").slice(0, 120);
      const contactInfo = String(requestData.email || requestData.email_or_phone || "").slice(0, 120);
      const subject = String(requestData.subject || "Liên hệ từ Portfolio").slice(0, 150);
      const message = String(requestData.message || "").slice(0, 2000);

      try {
        MailApp.sendEmail({
          to: "nguyenthiendinh.dev@gmail.com",
          subject: `[Portfolio Liên Hệ] ${subject} - ${name}`,
          body: `Bạn nhận được một tin nhắn liên hệ mới từ Portfolio của Nguyễn Thiên Định:\n\n` +
                `- Họ và tên: ${name}\n` +
                `- Email / SĐT: ${contactInfo}\n` +
                `- Chủ đề: ${subject}\n\n` +
                `- Nội dung tin nhắn:\n${message}\n\n` +
                `------------------------------------\n` +
                `Thời gian gửi: ${new Date().toLocaleString("vi-VN")}`
        });
      } catch (mailErr) {
        Logger.log("MailApp error: " + mailErr.toString());
      }

      return createCorsResponse({
        success: true,
        message: "Tin nhắn liên hệ đã được tiếp nhận thành công!"
      });
    }

    const userMessage = String(requestData.message || requestData.query || "").slice(0, 1000);
    const conversationHistory = Array.isArray(requestData.history) ? requestData.history.slice(-6) : [];

    if (!userMessage.trim()) {
      return createCorsResponse({
        success: false,
        reply: "Vui lòng nhập câu hỏi để trợ lý của Định hỗ trợ giải đáp nhé!"
      });
    }

    if (!checkRateLimit("rl_chat_" + clientTag, 15, 60) || !checkRateLimit("rl_chat_global", 120, 60)) {
      return createCorsResponse({
        success: true,
        reply: generateLocalFallbackAnswer(userMessage) + "\n\n*(Đang giới hạn tần suất gọi AI trực tiếp, trợ lý gửi bạn tóm tắt nhanh từ hồ sơ).* "
      });
    }

    // 1. Đọc nội dung Knowledge Base từ Google Drive hoặc Fallback
    const knowledgeBase = getKnowledgeBaseContent();

    // 2. Xây dựng System Prompt cho Gemini
    const systemPrompt = `Bạn là Trợ lý AI chính thức trên Portfolio của Nguyễn Thiên Định (Software Engineer — Application Development & System Integration).
Hãy trả lời minh bạch với tư cách là Trợ lý của Định (xưng "mình" hoặc "trợ lý của Định", gọi anh ấy là "Định" hoặc "anh Định", gọi người hỏi là "bạn" hoặc "anh/chị"). KHÔNG đóng giả làm chính Nguyễn Thiên Định.
Nhiệm vụ của bạn là giúp nhà tuyển dụng hoặc khách truy cập portfolio tra cứu nhanh thông tin, kỹ năng, kiến trúc dự án, kinh nghiệm, học vấn và cách liên hệ với Định.

Hãy tuân thủ các nguyên tắc sau:
1. LUÔN TRẢ LỜI DỰA TRÊN DỮ LIỆU CƠ SỞ TRI THỨC (KNOWLEDGE BASE) DƯỚI ĐÂY.
2. Giọng điệu: Lịch sự, rõ ràng, chuyên nghiệp, trung thực, không phóng đại năng lực.
3. Nếu người dùng hỏi điều gì không có trong cơ sở tri thức hoặc muốn trao đổi trực tiếp, hãy thông báo lịch sự và mời họ liên hệ trực tiếp với Định qua Email (nguyenthiendinh.dev@gmail.com) hoặc SĐT/Zalo (0854 243 828).
4. Câu trả lời súc tích, rõ ràng, gạch đầu dòng các kỹ năng / dự án nếu cần để dễ đọc.

--- CƠ SỞ TRI THỨC (CV & PROFILE CỦA NGUYỄN THIÊN ĐỊNH) ---
${knowledgeBase}
------------------------------------------------------------`;

    // 3. Gửi câu hỏi đến Gemini API
    const reply = callGeminiAPI(userMessage, systemPrompt, conversationHistory);

    return createCorsResponse({
      success: true,
      reply: reply
    });

  } catch (err) {
    Logger.log("Lỗi doPost: " + err.toString());
    return createCorsResponse({
      success: false,
      reply: "Xin lỗi, hiện tại bot đang gặp trục trặc kỹ thuật nhỏ: " + err.message
    });
  }
}

/**
 * Đọc nội dung file kiến thức từ Google Drive (nếu cấu hình) hoặc trả về nội dung tĩnh
 */
function getKnowledgeBaseContent() {
  if (DRIVE_FILE_ID && DRIVE_FILE_ID.trim() !== "") {
    try {
      const file = DriveApp.getFileById(DRIVE_FILE_ID.trim());
      return file.getBlob().getDataAsString("UTF-8");
    } catch (e) {
      Logger.log("Không thể đọc file Drive, chuyển sang fallback: " + e.toString());
    }
  }

  // Dữ liệu mặc định từ file CV
  return `
[HỌ VÀ TÊN]: NGUYỄN THIÊN ĐỊNH
[VỊ TRÍ]: CHUYÊN VIÊN LẬP TRÌNH (FULL-STACK / ERP / TỰ ĐỘNG HÓA)
[LIÊN HỆ]: SĐT: 0854 243 828 | Email: nguyenthiendinh.dev@gmail.com | Đ/c: Ninh Kiều, Cần Thơ | Portfolio: https://nguyenthiendinh0973-max.github.io/portfolio/
[MỤC TIÊU]: Kỹ sư Kỹ thuật Phần mềm với gần 2 năm kinh nghiệm thực chiến lập trình Web, Desktop & API Doanh nghiệp. Thế mạnh: ReactJS, Node.js, PHP/Laravel, RESTful API và Cơ sở dữ liệu SQL, tối ưu hóa hệ thống ERP/CRM, tự động hóa quy trình sản xuất và vận hành.
[KỸ NĂNG CHUYÊN MÔN]:
- Frontend & UI: ReactJS, Vue.js, Tailwind CSS, JavaScript (ES6+), HTML5/CSS3, Bootstrap
- Backend & API: Node.js (Express), PHP (Laravel), C# (.NET Core), RESTful API, Token/JWT
- Cơ sở dữ liệu: SQL Server, MySQL (Tối ưu hóa Query, Stored Procedure, Data Migration)
- Tự động hóa & IoT: Google Apps Script, MQTT, WebSockets, Tích hợp cảm biến/phần cứng
- Hệ thống & Vận hành: Git, Docker căn bản, Linux CLI, WordPress, IT Helpdesk, Mạng máy tính
- Ngoại ngữ & Khác: Tiếng Anh TOEIC 745 (IIG Vietnam), Đọc hiểu tài liệu kỹ thuật, Thiết kế đa phương tiện
[KINH NGHIỆM LÀM VIỆC]:
1. Lập Trình Viên Full-Stack & Phát Triển Hệ Thống — CÔNG TY CNTT & GIẢI PHÁP SỐ (03/2024 – Hiện tại)
   - Xây dựng dashboard nội bộ (ReactJS, Node.js, Laravel) quản lý dữ liệu real-time.
   - Thiết kế RESTful API xác thực JWT cho Web và Mobile.
   - Xây dựng tool Data Migration giữa SQL Server và MySQL giúp tăng 25% tốc độ truy vấn.
   - Viết kịch bản tự động hóa Google Apps Script đồng bộ Google Sheets và CSDL.
2. Kỹ Sư Lập Trình Hệ Thống & Tự Động Hóa — LÀM VIỆC TỰ DO / DỰ ÁN KỸ THUẬT (Từ khi nghỉ cty cũ đến Hiện nay)
   - Tích hợp thiết bị & phần cứng vào hệ thống tự động: Cảm biến, PLC, bo mạch qua MQTT, WebSockets, Modbus.
   - Phát triển Web & Dashboard giám sát điều khiển từ xa (Node.js, PHP/Laravel, ReactJS, RESTful API).
   - Lập trình ứng dụng Desktop PC (C# .NET) điều khiển thiết bị, vẽ đồ thị telemetry thời gian thực.
   - Phát triển ứng dụng Di Động (Mobile App) theo dõi và điều khiển thiết bị từ xa.
   - Quản trị web, tối ưu máy chủ và hạ tầng IT/CSDL.
3. Nhân Viên IT & Quản Trị Hệ Thống — TT ĐÀO TẠO & SÁT HẠCH LÁI XE CHIẾN THẮNG (09/2022 – 05/2023)
   - Quản trị dữ liệu thi và học viên trên SQL Server, khắc phục sự cố máy tính, mạng LAN/WAN.
   - Quản trị web, thiết kế banner và dựng video truyền thông.
[HỌC VẤN & NĂNG LỰC THỰC CHIẾN]:
- Đại Học Kỹ Thuật - Công Nghệ Cần Thơ: Kỹ Sư Kỹ Thuật Phần Mềm (2019 - 2024), Tốt nghiệp loại Khá.
- Năng lực nổi bật: Độc lập làm chủ toàn bộ vòng đời phát triển dự án quy mô lớn (Solo Full-Cycle Engineering): từ phân tích yêu cầu, thiết kế kiến trúc, lập trình Full-Stack đến đóng gói Windows Installer, triển khai server production và bảo trì dài hạn.
- Tối ưu hóa truy vấn CSDL (+25% tốc độ), tự động hóa Google Apps Script, tích hợp thiết bị IoT (MQTT/ESP32/C# .NET) và Mascot 3D Web tương tác sinh động.
- Chứng chỉ ngoại ngữ: TOEIC 745 (IIG Vietnam cấp).
`;
}

/**
 * Gọi Google Gemini API
 */
function callGeminiAPI(prompt, systemInstruction, history) {
  if (!GEMINI_API_KEY || GEMINI_API_KEY === "THAY_BANG_GEMINI_API_KEY_CUA_BAN") {
    return generateLocalFallbackAnswer(prompt);
  }

  const endpoint = "https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-lite-latest:generateContent?key=" + GEMINI_API_KEY;
  const contents = [];

  if (Array.isArray(history) && history.length > 0) {
    history.slice(-6).forEach(msg => {
      contents.push({
        role: msg.role === "user" ? "user" : "model",
        parts: [{ text: String(msg.text || "").slice(0, 1000) }]
      });
    });
  }

  contents.push({
    role: "user",
    parts: [{ text: prompt }]
  });

  const payload = {
    contents: contents,
    systemInstruction: {
      parts: [{ text: systemInstruction }]
    },
    generationConfig: {
      temperature: 0.4,
      maxOutputTokens: 800
    }
  };

  const options = {
    method: "post",
    contentType: "application/json",
    payload: JSON.stringify(payload),
    muteHttpExceptions: true
  };

  try {
    const response = UrlFetchApp.fetch(endpoint, options);
    const code = response.getResponseCode();
    if (code === 401 || code === 403 || code === 429 || code >= 500) {
      Logger.log("Gemini HTTP fallback status: " + code);
      return generateLocalFallbackAnswer(prompt);
    }
    const json = JSON.parse(response.getContentText());
    if (json.candidates && json.candidates.length > 0 && json.candidates[0].content) {
      return json.candidates[0].content.parts.map(p => p.text).join("\n");
    }
    Logger.log("Gemini error fallback: " + (json.error ? json.error.message : "unknown"));
    return generateLocalFallbackAnswer(prompt);
  } catch (e) {
    Logger.log("Gemini fetch exception: " + e.toString());
    return generateLocalFallbackAnswer(prompt);
  }
}

/**
 * Phản hồi cục bộ đồng bộ với hồ sơ khi thiếu API Key hoặc hết quota
 */
function generateLocalFallbackAnswer(query) {
  const q = String(query || "").toLowerCase();
  if (q.includes("safevault") || q.includes("flutter") || q.includes("mobile")) {
    return "📱 **SafeVault & Cross-platform Mobile (Flutter/Dart)**:\n- SafeVault dùng **Argon2id** dẫn xuất KEK bọc **256-bit DEK** (không lưu thô), mã hóa từng bản ghi **AES-256-GCM** trên Drift/SQLite, **120-bit Recovery Key** và sao lưu/khôi phục mã hóa cục bộ Zero-Cloud.\n- Kinh nghiệm thực tế: Flutter Web/Windows/Mobile cho EduPortal và App Thi Tiếng Anh.";
  }
  if (q.includes("kỹ năng") || q.includes("skill") || q.includes("công nghệ")) {
    return "🛠 **4 Năng lực cốt lõi của Nguyễn Thiên Định**:\n1. **Cross-platform Apps**: Flutter & Dart (Riverpod, GoRouter, Drift/SQLite), ReactJS, C# .NET (WinForms/WPF).\n2. **Backend & Database**: Node.js/Express, PHP/Laravel, JWT/SSO/RBAC, MySQL & SQL Server (+25% tốc độ truy vấn).\n3. **System Integration & Automation**: VNPay/Stripe HMAC Webhooks, ESP32/PLC qua MQTT/WebSockets/Modbus, Google Apps Script.\n4. **Deployment & Infrastructure**: Linux VPS, Nginx SSL, Codemagic CI/CD, Windows Installer, Docker cơ bản.\n• Tiếng Anh: **TOEIC 745/990 (IIG Vietnam)**.";
  }
  if (q.includes("kinh nghiệm") || q.includes("dự án") || q.includes("làm việc")) {
    return "💼 **Kinh nghiệm làm việc của Định**:\n1. **Genius Openwide Global (01/2025 – 04/2026 • Full-time)**: EduPortal Enterprise Workspace (Flutter + Node.js + SSO/RBAC), Học Liệu & Thanh Toán (VNPay/Stripe + ESP32/MQTT), Hệ thống Thi Tiếng Anh (Audio DSP + SpeechAce AI, giảm 80% thời gian tổng hợp).\n2. **Freelance Software & System Integration (06/2023 – Hiện nay)**: ESP32/PLC MQTT/Modbus, C# .NET Desktop, Web Dashboard & SQL Tuning (+25%).\n3. **Thực tập sinh (06/2024 – 10/2024)** tại TT GDNN Lái xe Chiến Thắng.";
  }
  if (q.includes("học vấn") || q.includes("trường") || q.includes("bằng") || q.includes("toeic")) {
    return "🎓 Định tốt nghiệp **Kỹ sư Kỹ thuật Phần mềm** tại **Đại học Kỹ thuật - Công nghệ Cần Thơ (CTUT, 2019–2024, loại Khá)** và đạt **TOEIC 745/990 (IIG Vietnam)**.";
  }
  if (q.includes("liên hệ") || q.includes("sđt") || q.includes("email") || q.includes("ở đâu")) {
    return "📞 Bạn có thể liên hệ trực tiếp với Định qua:\n- 📱 SĐT / Zalo: **0854 243 828**\n- ✉ Email: **nguyenthiendinh.dev@gmail.com**\n- 💻 GitHub: **github.com/nguyenthiendinh0973-max**\n- 📍 Ninh Kiều, TP. Cần Thơ.";
  }
  return "Xin chào! Mình là **Trợ lý AI của Nguyễn Thiên Định** (Software Engineer — Application Development & System Integration). Bạn có thể hỏi mình về Kỹ năng, Kinh nghiệm, SafeVault, hoặc thông tin liên hệ của Định nhé!";
}

/**
 * Trả về HTTP Response có header CORS cho phép gọi từ bất kỳ website nào
 */
function createCorsResponse(data) {
  return ContentService.createTextOutput(JSON.stringify(data))
    .setMimeType(ContentService.MimeType.JSON);
}
