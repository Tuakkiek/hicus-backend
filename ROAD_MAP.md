# HICUS — DEVELOPMENT ROADMAP

> **Hicus = Hi + Customer** · *It all starts with Hi.*
>
> Omnichannel AI Commerce Platform — nền tảng AI bán hàng và chăm sóc khách hàng đa kênh.

| Thuộc tính | Thông tin |
|---|---|
| Dự án | HICUS |
| Repository hiện tại | `hicus-backend` |
| Thư mục DEV | `C:\Hicus\hicus-backend` |
| Ngày cập nhật roadmap | 11/12/2026 |
| Giai đoạn hiện tại | Phase 0 — Bước 00.6; đã chuẩn bị trước một phần Phase 1 |
| Phương pháp phát triển | Tự viết code, hiểu từng thành phần, kiểm thử trước khi chuyển bước |

## 1. Mục tiêu dự án

Xây dựng một backend chung để tiếp nhận, chuẩn hóa và xử lý hội thoại từ Telegram, Facebook Messenger và Zalo Official Account (OA). HICUS hỗ trợ tư vấn sản phẩm bằng AI, quản lý khách hàng, hội thoại, đơn hàng, tiền đặt cọc và xác thực giao dịch thanh toán từ nguồn đáng tin cậy.

Mục tiêu ban đầu là phục vụ một cửa hàng nhỏ, không triển khai microservices hoặc kiến trúc SaaS nhiều cửa hàng khi chưa có nhu cầu thực tế. Ưu tiên một hệ thống dễ học, dễ bảo trì, có dữ liệu nhất quán và có thể mở rộng.

### Phạm vi sản phẩm mục tiêu

- [ ] Tiếp nhận và gửi tin nhắn đa kênh từ một backend chung.
- [ ] Quản lý khách hàng, danh tính theo từng kênh và lịch sử hội thoại.
- [ ] Quản lý danh mục sản phẩm, phiên bản, giá và tồn kho nếu cần.
- [ ] AI tư vấn dựa trên dữ liệu sản phẩm có thật; chuyển cho nhân viên khi cần.
- [ ] Quản lý đơn hàng, đặt cọc, thanh toán một phần hoặc toàn bộ.
- [ ] Xác thực giao dịch qua API/webhook chính thức của nhà cung cấp thanh toán.
- [ ] Hicus Studio — giao diện quản trị, hộp thư đa kênh và thống kê.
- [ ] Triển khai, sao lưu, giám sát và vận hành an toàn.

## 2. Kiến trúc và công nghệ

### 2.1. Quyết định hiện tại

| Thành phần | Công nghệ / nền tảng | Trạng thái |
|---|---|---|
| Kiến trúc backend | Modular Monolith | Định hướng đã chọn |
| Ngôn ngữ | Python 3.13.14 tại DEV | Đã thiết lập theo người dùng |
| Terminal DEV | Windows Git Bash; sử dụng `py` | Đã xác nhận |
| Virtual environment | `.venv` | Đã thiết lập |
| Backend | FastAPI + Uvicorn | Đang phát triển |
| Backend hosting | Render Web Service | Đã chọn; chưa xác minh triển khai HICUS |
| Database | PostgreSQL 17 | Đã tạo |
| Database hosting | Northflank Developer Sandbox Free | Đã tạo |
| Driver | psycopg 3 (`psycopg[binary]`) | Đã cài và từng kết nối thành công |
| ORM | SQLAlchemy 2.x | Dự kiến |
| Migration | Alembic | Dự kiến |
| Validation / Settings | Pydantic / Pydantic Settings | Đang thực hành |
| HTTP client | HTTPX | Đã yêu cầu cài đặt |
| Testing / Lint | Pytest, pytest-asyncio, Ruff | Đã yêu cầu cài đặt; chưa xác minh test suite |
| Frontend | React + TypeScript + Vite, Render Static Site | Dự kiến |
| LLM | API bên ngoài | Chưa chốt nhà cung cấp/model |
| Thanh toán | API/webhook từ nhà cung cấp hợp lệ | Chưa chốt |
| Object storage | R2 hoặc Cloudinary nếu cần | Chưa chốt |
| Realtime | SSE hoặc WebSocket | Chưa chốt |
| Version control | Git + GitHub | Repository backend đã tạo |

### 2.2. Kiến trúc mục tiêu

```mermaid
flowchart TD
    TG[Telegram Bot] -->|Webhook HTTPS| API
    FB[Facebook Messenger] -->|Webhook HTTPS| API
    ZA[Zalo OA] -->|Webhook HTTPS| API
    FE[Hicus Studio - Render] -->|HTTPS API| API
    PAY[Payment Provider] -->|Verified Webhook| API
    subgraph BE[FastAPI Backend - Render]
        API[API Routes and Webhooks] --> AD[Channel Adapters]
        AD --> CONV[Conversation Service]
        API --> BIZ[Customer, Product, Order and Payment Services]
        CONV --> BIZ
        CONV --> AI[AI Sales Service]
        AI --> BIZ
        BIZ --> DATA[Repositories and Transactions]
        CONV --> DATA
    end
    DATA -->|PostgreSQL over TLS| PG[(Northflank PostgreSQL)]
    AI -->|HTTPS| LLM[External LLM API]
    BIZ -.-> OBJ[Optional Object Storage]
    CONV -->|Outbound messages via adapters| CH[Channel APIs]
```

Đây là sơ đồ mục tiêu, không phải sơ đồ chức năng đã triển khai. Việc xử lý nền có thể bổ sung bằng hàng đợi bền vững/outbox khi tích hợp webhook và AI; chưa chọn công nghệ queue.

### 2.3. Database đã provision

| Thuộc tính | Giá trị |
|---|---|
| Team | `hicus` |
| Project | `default` |
| Addon | `hicus-db` |
| Engine | PostgreSQL 17 |
| Region | Europe – West (London) |
| CPU / RAM | 0,2 vCPU / 512 MB |
| Storage | 6 GB NVMe |
| Instance | 1; không HA |
| TLS | Enabled |
| Public networking | Enabled |
| IP policies | Không khả dụng trên project Free (theo thông báo giao diện) |
| Plan | Developer Sandbox Free |
| Backend region | Ưu tiên Frankfurt nếu Render cho phép; chưa xác nhận |

**An toàn:** Không ghi URI, username/password thật, token, API key hoặc thông tin thẻ vào tài liệu/repository. Gói Sandbox không phải lựa chọn production có bảo đảm độ sẵn sàng. Render Free có thể sleep; cần đánh giá gói backend always-on trước khi nhận webhook và thanh toán thật.

## 3. Quy ước tiến độ và checkpoint hiện tại

- `[x]`: người dùng đã xác nhận hoặc có bằng chứng từ trao đổi; không thay thế kiểm thử độc lập.
- `[ ]`: chưa hoàn thành, chưa có xác nhận, hoặc cần kiểm tra lại.
- Không tự động đánh dấu PASS dựa trên kết quả mong đợi. Không có kiểm tra trực tiếp repository trong lần tạo roadmap này.

### Checkpoint cần xử lý trước khi tiếp tục

Lần kiểm thử psycopg ban đầu đã thành công theo xác nhận của người dùng. Lần chạy mới nhất của `py -m scripts.check_database` sau khi chuyển sang Pydantic Settings thất bại ở bước parse URI: chuỗi bắt đầu bằng `Ypostgresql://` thay vì `postgresql://`. Traceback cũng đã làm lộ credential; không sao chép credential vào tài liệu.

- [ ] Đổi/thu hồi credential đã lộ trên Northflank bằng cơ chế được nhà cung cấp hỗ trợ; nếu chưa thực hiện được, hạn chế truy cập công khai trong thời gian xử lý.
- [ ] Cập nhật `DATABASE_URL` trong `.env` bằng External PostgreSQL URI mới, đúng định dạng.
- [ ] Xác minh `.env` không được Git theo dõi; nếu từng commit secret thì phải xử lý cả lịch sử và đổi secret.
- [ ] Chạy lại `py -m scripts.check_database`; không in hoặc chia sẻ URI và exception chứa secrets.
- [ ] Xác nhận `/`, `/api/v1/system/info`, `/api/v1/system/health` hoạt động với Settings.
- [ ] Hoàn tất kiểm thử bước 00.6 rồi chuyển sang 00.7.

## 4. Tổng quan roadmap

| Phase | Nội dung | Trạng thái |
|---|---|---|
| 00 | Backend Foundation | Đang thực hiện |
| 01 | PostgreSQL & Data Foundation | Đã provision DB; chưa hoàn thành lớp dữ liệu |
| 02 | Conversation Engine | Chưa bắt đầu |
| 03 | Telegram Integration | Chưa bắt đầu |
| 04 | Facebook Messenger Integration | Chưa bắt đầu |
| 05 | Zalo OA Integration | Chưa bắt đầu |
| 06 | Product Catalog & AI Sales Engine | Chưa bắt đầu |
| 07 | Customer & Order Management | Chưa bắt đầu |
| 08 | Payment Automation | Chưa bắt đầu |
| 09 | Hicus Studio | Chưa bắt đầu |
| 10 | Production Readiness & Deployment | Chưa bắt đầu |

Thứ tự là định hướng phát triển, không phải lịch cam kết. Bảo mật, kiểm thử và triển khai DEV được thực hiện xuyên suốt, không chờ đến Phase 10. Các kênh có thể đổi thứ tự nếu việc phê duyệt từ nhà cung cấp bị chậm.

---

## Phase 00 — Backend Foundation

**Mục tiêu:** Hiểu cơ chế FastAPI và xây dựng ứng dụng nền tảng trước khi đưa nghiệp vụ vào database.

| Bước | Kiến thức / công việc | Kết quả cần đạt | Trạng thái |
|---|---|---|---|
| 00.1 | Python, pip, virtual environment, Git Bash | Interpreter đúng `.venv`, dependencies cài đặt | Đã xác nhận |
| 00.2 | Cấu trúc package và thư mục | Tạo cấu trúc source | Đã xác nhận |
| 00.3 | FastAPI, Uvicorn, decorator, JSON | API root hoạt động | Đã học; chuyển bước |
| 00.4 | HTTP methods, path/query/body, status code, Pydantic | API GET/POST và bộ lọc sản phẩm mẫu | Đã học; chuyển bước |
| 00.5 | APIRouter, include_router, prefix, tags, versioning | Router trung tâm `/api/v1` | Đã học; chuyển bước |
| 00.6 | `.env`, BaseSettings, SecretStr, Literal, lru_cache | Quản lý cấu hình; script DB đọc URI từ Settings | Đang xử lý lỗi URI |
| 00.7 | Application Factory, lifespan, async context manager | `create_app()`, hiểu startup/shutdown | Chưa bắt đầu |
| 00.8 | Middleware, request lifecycle, request ID | Request ID hợp lệ, truy vết request/response | Chưa bắt đầu |
| 00.9 | Logging | Log tập trung, không lộ secrets | Chưa bắt đầu |
| 00.10 | Exception handling | HTTP errors có cấu trúc, 500 không lộ nội bộ | Chưa bắt đầu |
| 00.11 | Automated testing | TestClient, pytest, Ruff, cấu hình test riêng | Chưa bắt đầu |
| 00.12 | Documentation & Git | README, architecture, verification report, commit | Chưa bắt đầu |

### Công việc thực hành

- [x] Khởi tạo repository, môi trường Python, cấu trúc thư mục.
- [ ] Rà soát lại các endpoint đã học: root, system info/health, products GET/POST; customers router nếu đã làm bài tập.
- [ ] Hoàn thiện cấu hình tập trung trong `app/core/config.py`.
- [ ] Application factory để có thể tạo ứng dụng độc lập cho test.
- [ ] Lifespan dùng `@asynccontextmanager` để quản lý startup/shutdown; chưa cần kết nối DB trong health liveness.
- [ ] Middleware request ID và logging có kiểm soát; không log body, headers xác thực, URI database hoặc dữ liệu khách hàng tùy tiện.
- [ ] Exception handlers cho lỗi nghiệp vụ, validation và lỗi bất ngờ; không trả stack trace cho client.
- [ ] Tách runtime/dev dependencies nếu phù hợp; pin phiên bản thực tế.
- [ ] Test các endpoint, Settings, lifecycle, request ID, 404/422/500.
- [ ] Smoke test HTTP, cập nhật README, Git commit sau khi tự review.

**Tiêu chí hoàn thành:** Server chạy thành công; endpoint và Swagger hoạt động; test suite, Ruff và pip check PASS; secrets không nằm trong file được commit. Các endpoint sản phẩm giả lập chỉ dùng học tập, chưa phải API production.

## Phase 01 — PostgreSQL & Data Foundation

**Mục tiêu:** Hiểu SQL, transaction, database driver và ORM; chuyển dữ liệu mẫu trong RAM sang PostgreSQL.

| Bước | Nội dung | Trạng thái |
|---|---|---|
| 01.1 | Đăng ký Northflank, tạo Team/Project | Đã xác nhận |
| 01.2 | Tạo PostgreSQL 17, xem resource metrics | Đã xác nhận |
| 01.3 | Public endpoint và TLS | Đã bật; IP policies không hỗ trợ Free |
| 01.4 | Cài psycopg và kiểm thử kết nối | Từng PASS; cần kiểm tra lại sau sửa Settings và credential |
| 01.5 | SQL trực tiếp với psycopg: SELECT/INSERT/UPDATE/DELETE, tham số hóa, transaction | Chưa bắt đầu |
| 01.6 | SQLAlchemy Engine và database URL | Chưa bắt đầu |
| 01.7 | Session, connection pool, dependency injection | Chưa bắt đầu |
| 01.8 | Declarative models, PK, FK, constraints | Chưa bắt đầu |
| 01.9 | Relationships, JOIN, index, pagination | Chưa bắt đầu |
| 01.10 | Alembic migration, upgrade/downgrade | Chưa bắt đầu |
| 01.11 | Repository và Service layer | Chưa bắt đầu |
| 01.12 | CRUD thật, readiness, backup/restore DEV | Chưa bắt đầu |

### Yêu cầu triển khai

- [ ] Thực hành SQL với bảng sandbox hoặc dữ liệu thử riêng; không thực hiện SQL phá hủy trên dữ liệu thật.
- [ ] Sử dụng parameterized queries, không ghép chuỗi SQL từ dữ liệu nhập.
- [ ] Hiểu khác biệt URI `postgresql://` cho psycopg và `postgresql+psycopg://` cho SQLAlchemy; chuyển đổi đúng khi cần, không sửa chuỗi mật khẩu tùy tiện.
- [ ] Xác minh TLS server bằng `verify-full` và CA/trust store phù hợp theo hướng dẫn Northflank trước production; `require` hiện chỉ là kiểm thử mã hóa DEV.
- [ ] Tạo tài khoản ứng dụng quyền tối thiểu nếu khả dụng; tách quyền migration/quản trị.
- [ ] Thiết lập pool nhỏ để phù hợp 512 MB RAM (ví dụ bắt đầu `pool_size=3`, `max_overflow=2` cho một process, sau đó đo); session đóng đúng cách.
- [ ] Dùng Alembic để quản lý schema; không tự động chạy migration tùy tiện ở mọi worker.
- [ ] Có `/health` hoặc liveness không truy vấn DB, readiness riêng có timeout và kiểm tra phụ thuộc cần thiết.
- [ ] Kiểm tra backup và restore vào môi trường thử; chưa có production data.

**Tiêu chí hoàn thành:** CRUD lưu bền vững qua lần restart; transaction rollback đúng; migration tái tạo được schema; test dữ liệu không tác động production; kết nối được đóng/trả pool; backup/restore được kiểm chứng.

## Phase 02 — Unified Conversation Engine

**Mục tiêu:** Xây dựng mô hình hội thoại dùng chung, độc lập với Telegram, Messenger, Zalo.

- [ ] Thiết kế `Channel`, `ChannelIdentity`, `Customer`, `Conversation`, `Message`, `WebhookEvent` và quy tắc định danh.
- [ ] Định nghĩa schema message chuẩn: channel, external ID, sender, content/type, timestamp, direction.
- [ ] Xây dựng interface channel adapter nhận/gửi tin nhắn; business logic không phụ thuộc SDK từng kênh.
- [ ] Xây dựng conversation service: tìm hoặc tạo hội thoại, lưu tin đến/đi, lấy lịch sử theo trang.
- [ ] Dedupe bằng unique constraints trên định danh sự kiện/tin nhắn phù hợp từng kênh; xử lý retry và event đến không đúng thứ tự.
- [ ] Thiết kế lưu sự kiện bền vững và xử lý nền/outbox khi cần; phân biệt received, processing, sent, failed.
- [ ] Thực hành dependency injection, service/repository, transaction boundary, idempotency.
- [ ] Kiểm thử bằng adapter giả lập, không gọi API bên ngoài.

**Tiêu chí hoàn thành:** Nhiều kênh giả lập dùng cùng pipeline; gửi lại sự kiện không tạo tin trùng; lỗi có trạng thái và có thể phục hồi; truy vấn hội thoại đúng phạm vi tài khoản.

## Phase 03 — Telegram Integration

**Mục tiêu:** Hoàn thiện kênh thực tế đầu tiên để xác nhận luồng hội thoại end-to-end.

- [ ] Tạo bot qua BotFather, lưu token trong cấu hình bí mật.
- [ ] Tìm hiểu Bot API, webhook và long polling; ưu tiên webhook cho triển khai.
- [ ] Tạo Telegram adapter: chuẩn hóa update và gọi API gửi tin bằng HTTPX.
- [ ] Xác minh webhook secret token, giới hạn payload và deduplicate update ID theo bot.
- [ ] Triển khai endpoint HTTPS DEV; phản hồi webhook đúng hạn sau khi lưu sự kiện bền vững, không chờ AI lâu trong request.
- [ ] Xử lý timeout, retry có giới hạn, rate limit và lỗi API.
- [ ] Smoke test bot thực tế: nhận tin, lưu DB, gửi phản hồi, xử lý tin trùng.

**Tiêu chí hoàn thành:** Một tin nhắn thật từ Telegram đi qua backend chung, lưu DB và nhận phản hồi; token không lộ; webhook giả hoặc trùng được xử lý an toàn. Chưa cần AI trong phase này.

## Phase 04 — Facebook Messenger Integration

**Mục tiêu:** Thêm Messenger thông qua Meta Messenger Platform mà không viết lại conversation engine.

- [ ] Chuẩn bị tài khoản Meta hợp lệ, Facebook Page và Meta App; kiểm tra quyền/quy trình phê duyệt hiện hành.
- [ ] Thiết lập webhook verification/challenge, kiểm tra chữ ký webhook theo tài liệu Meta.
- [ ] Quản lý page access token, page ID, PSID; không giả định PSID dùng chung giữa các Page.
- [ ] Chuẩn hóa event và gửi phản hồi qua Messenger adapter.
- [ ] Tuân thủ messaging window, quyền gửi tin và rate limit hiện hành; xử lý echo/duplicate.
- [ ] Kiểm thử trong chế độ DEV trước khi xin quyền hoặc chuyển sang live mode.

**Tiêu chí hoàn thành:** Page thử nghiệm nhận/gửi tin hợp lệ; webhook chữ ký sai bị từ chối; dữ liệu hội thoại dùng chung Phase 02. Việc vận hành live phụ thuộc quyền và phê duyệt thực tế từ Meta.

## Phase 05 — Zalo Official Account Integration

**Mục tiêu:** Thêm kênh Zalo OA bằng API chính thức.

- [ ] Đăng ký OA/App phù hợp; xác minh yêu cầu, quyền, gói và chi phí API hiện hành.
- [ ] Cấu hình OA webhook, cơ chế kiểm tra tính xác thực và event ID theo tài liệu Zalo.
- [ ] Quản lý access/refresh token và vòng đời token an toàn; xử lý refresh đồng thời nếu được hỗ trợ.
- [ ] Xây dựng Zalo adapter, mapping user/OA ID và gửi phản hồi.
- [ ] Tuân thủ hạn mức, loại tin và chính sách gửi tin; kiểm thử text và attachment nếu cần.
- [ ] Kiểm thử cả ba kênh trên pipeline chung; bảo đảm không gửi nhầm kênh/khách hàng.

**Tiêu chí hoàn thành:** Tin nhắn Zalo OA thực tế được nhận và gửi đúng; lỗi quyền/token/rate limit được xử lý; không sử dụng API không chính thức của Zalo cá nhân.

## Phase 06 — Product Catalog & AI Sales Engine

**Mục tiêu:** AI tư vấn dựa trên danh mục và dữ liệu nghiệp vụ thực tế thay vì tự tạo giá, tồn kho hoặc chính sách.

- [ ] Hoàn thiện model và CRUD danh mục: product, variant, giá, trạng thái/tồn kho nếu cần; dùng số nguyên VND hoặc NUMERIC phù hợp, không dùng float cho tiền.
- [ ] Xây dựng lớp LLM provider độc lập; lựa chọn API/model sau khi đánh giá chi phí, độ trễ, chất lượng và quyền riêng tư.
- [ ] Xây dựng context từ lịch sử hội thoại và dữ liệu sản phẩm; giới hạn context và chi phí mỗi lượt.
- [ ] Cho AI sử dụng các công cụ đọc sản phẩm/giá/tồn kho thông qua API hoặc service kiểm soát; ưu tiên tra cứu có cấu trúc trước khi bổ sung RAG/vector search.
- [ ] Xử lý prompt injection từ tin nhắn/tài liệu; không cung cấp secrets hoặc quyền SQL tùy ý cho mô hình.
- [ ] Hỗ trợ AI không biết thì nói rõ, chuyển nhân viên; không tự xác nhận thanh toán hoặc thay đổi đơn hàng nếu chưa có luồng nghiệp vụ xác thực.
- [ ] Timeout, retry, giới hạn đồng thời, ngân sách LLM, đo token usage, fallback khi AI lỗi.
- [ ] Tạo tập câu hỏi kiểm thử tư vấn tiếng Việt: giá, phiên bản, màu, tồn kho, bảo hành, không có dữ liệu, câu hỏi ngoài phạm vi.

**Tiêu chí hoàn thành:** AI trả lời dựa trên dữ liệu hệ thống; không bịa giá hoặc tồn kho; lỗi LLM không làm mất tin nhắn; có kiểm thử chất lượng và đo chi phí thực tế.

## Phase 07 — Customer & Order Management

**Mục tiêu:** Chuyển hội thoại thành nghiệp vụ bán hàng có kiểm soát và lịch sử rõ ràng.

- [ ] Hoàn thiện khách hàng và danh tính đa kênh; chỉ liên kết các danh tính khi có căn cứ xác minh, không tự gộp theo tên.
- [ ] Thiết kế order, order item, giá tại thời điểm đặt, số lượng, tổng tiền, trạng thái giao hàng/đơn hàng.
- [ ] Thiết kế quy tắc chuyển trạng thái, hủy đơn, cập nhật tồn kho trong transaction nếu có quản lý kho.
- [ ] Hỗ trợ AI đề xuất đơn hàng nháp; xác nhận theo quyền và quy trình kinh doanh.
- [ ] Xây dựng authentication và authorization trước khi cung cấp API quản trị thật: password hash an toàn, session/token, phân quyền admin/nhân viên, rate limit.
- [ ] Ghi audit trail cho thay đổi nghiệp vụ quan trọng; giới hạn dữ liệu cá nhân và quyền truy cập.
- [ ] Kiểm thử giá không âm, số lượng hợp lệ, xung đột đồng thời, đơn hàng không tồn tại và truy cập trái quyền.

**Tiêu chí hoàn thành:** Đơn hàng có dữ liệu nhất quán; thao tác quản trị cần xác thực; trạng thái hợp lệ, không bán vượt tồn nếu quản lý tồn kho; truy vết được thay đổi.

## Phase 08 — Payment Automation

**Mục tiêu:** Xác thực đặt cọc hoặc thanh toán toàn bộ qua dữ liệu giao dịch đáng tin cậy, không dựa trên lời khách hoặc ảnh chuyển khoản.

- [ ] Chọn nhà cung cấp payment/bank API hoặc webhook có hỗ trợ hợp lệ; đánh giá phí, điều khoản và khả năng sandbox.
- [ ] Thiết kế payment intent/reference, transaction record, payment allocation và tổng tiền đã thanh toán/còn thiếu.
- [ ] Hỗ trợ tiền cọc, thanh toán nhiều lần, thanh toán đủ; xử lý thiếu/thừa tiền và giao dịch không khớp.
- [ ] Xác minh webhook bằng cơ chế do nhà cung cấp quy định; đối chiếu tài khoản nhận, mã giao dịch, số tiền, đơn vị tiền và reference; kiểm tra chống replay.
- [ ] Unique transaction ID theo provider/account, idempotency và transaction atomically cập nhật payment/order; không ghi nhận hai lần khi webhook retry.
- [ ] Đối soát giao dịch, xử lý webhook thất lạc, manual review và audit trail; cơ chế hoàn tiền nếu có là nghiệp vụ riêng cần quyền phù hợp.
- [ ] Kiểm thử chữ ký sai, giao dịch trùng, sai số tiền, sai tài khoản, sai reference, nhiều khoản cọc, timeout và lỗi đồng thời.
- [ ] Xác minh backup/restore, access controls, backend always-on và khả năng phục hồi trước bật thanh toán thật.

**Tiêu chí hoàn thành:** Chỉ giao dịch được xác thực từ nguồn tin cậy mới cập nhật thanh toán; xử lý trùng an toàn; số dư đơn hàng chính xác; có đối soát và quy trình xử lý ngoại lệ. Chưa bật live nếu chưa đáp ứng production gate ở Phase 10.

## Phase 09 — Hicus Studio (Frontend)

**Mục tiêu:** Trang quản trị tập trung dành cho chủ cửa hàng và nhân viên.

- [ ] Tạo repository `hicus-frontend`; React + TypeScript + Vite dự kiến.
- [ ] Xây dựng API client, authentication, route guard và hiển thị lỗi.
- [ ] Inbox đa kênh, lịch sử chat, tìm kiếm, lọc, phân trang; hiển thị trạng thái gửi tin.
- [ ] Nhân viên tiếp quản cuộc hội thoại và bật/tắt AI theo phạm vi; tránh AI và người cùng phản hồi ngoài ý muốn.
- [ ] Giao diện quản lý sản phẩm, khách hàng, đơn hàng, thanh toán và đối soát.
- [ ] Realtime bằng SSE/WebSocket nếu phù hợp; reconnect, quyền truy cập và không polling DB liên tục.
- [ ] Dashboard thống kê theo dữ liệu thực tế; responsive, loading/empty/error states.
- [ ] Cấu hình CORS chính xác theo frontend origin và bảo vệ token/session; không đưa database URI/API secrets vào frontend bundle.
- [ ] Kiểm thử frontend, API contract và luồng browser end-to-end.

**Tiêu chí hoàn thành:** Nhân viên thao tác được các chức năng chính qua UI, quyền truy cập đúng, trạng thái đồng bộ và luồng bán hàng end-to-end hoạt động.

## Phase 10 — Production Readiness & Deployment

**Mục tiêu:** Triển khai HICUS ổn định và an toàn, có thể vận hành và phục hồi khi xảy ra lỗi.

- [ ] Tạo Render DEV/staging deployment trước khi bật webhook thật; chọn region gần Northflank London (Frankfurt nếu khả dụng).
- [ ] Cấu hình Python tương thích 3.13, dependencies pin, start command sử dụng `$PORT`, HTTPS và secrets từ Environment Variables.
- [ ] Kiểm tra kết nối Render → Northflank qua TLS xác minh danh tính; quyền tối thiểu và chính sách IP nếu nâng cấp/hỗ trợ.
- [ ] Quản lý migration, release version, rollback, health/readiness và log redaction.
- [ ] Thiết lập backup PostgreSQL định kỳ, lưu ngoài DB, kiểm thử restore; xác định RPO/RTO phù hợp nghiệp vụ.
- [ ] Kiểm thử tải với dữ liệu giả: 5, 10, 20, 50 người đồng thời theo từng cấp; webhook burst, timeout, retries và mất kết nối.
- [ ] Theo dõi CPU, RAM, storage, query latency, pool exhaustion, lỗi webhook, backlog, AI latency/chi phí, sai lệch đối soát.
- [ ] Kiểm thử authorization, replay, idempotency, injection, rate limits, secrets scan, dependency audit và CORS.
- [ ] Hoàn thiện runbook vận hành, cảnh báo, incident handling, rotation credential và phục hồi sau restart.
- [ ] Đánh giá Render Free cold start, Northflank Free không HA/IP policies; chọn hạ tầng phù hợp production, không mặc định gói Free đủ tin cậy cho tiền thật.
- [ ] Pilot với phạm vi giới hạn; review kết quả trước khi mở rộng và bật thanh toán live.

**Production gate:** Không mở thanh toán thật cho đến khi xác minh kết nối TLS, bảo mật webhook, phân quyền, idempotency, đối soát, backup/restore, khả năng xử lý retry và hạ tầng always-on phù hợp. Cần người phụ trách nghiệp vụ chấp thuận các quy tắc tiền cọc, hoàn tiền và xử lý sự cố.

---

## 5. Cấu trúc repository mục tiêu

```text
hicus-backend/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── api/
│   │   └── v1/
│   │       ├── router.py
│   │       └── endpoints/
│   │           ├── system.py
│   │           ├── products.py
│   │           ├── customers.py
│   │           ├── conversations.py
│   │           ├── orders.py
│   │           ├── payments.py
│   │           └── webhooks/
│   ├── core/
│   │   ├── config.py
│   │   ├── logging.py
│   │   ├── exceptions.py
│   │   └── security.py
│   ├── db/
│   ├── models/
│   ├── schemas/
│   ├── repositories/
│   ├── services/
│   ├── channels/
│   │   ├── base.py
│   │   ├── telegram/
│   │   ├── messenger/
│   │   └── zalo/
│   └── integrations/
│       ├── ai/
│       └── payments/
├── alembic/                     # Phase 01
├── scripts/
│   └── check_database.py
├── tests/
├── docs/
│   ├── ROAD_MAP.md
│   ├── ARCHITECTURE.md
│   ├── IMPLEMENTATION_STATUS.md
│   └── verification/
├── .env                         # local only, không commit
├── .env.example
├── .gitignore
├── requirements.txt
├── requirements-dev.txt
├── pyproject.toml
└── README.md
```

Bổ sung `__init__.py` tại các package Python phù hợp. Chỉ tạo module khi cần triển khai thực tế, không tạo hàng loạt placeholder. Tách Router (HTTP), Schema (validation), Service (nghiệp vụ), Repository (truy vấn), Model (ánh xạ database), Adapter (giao tiếp bên ngoài).

## 6. Mô hình dữ liệu dự kiến

| Nhóm | Bảng ứng viên | Mục đích |
|---|---|---|
| Quản trị | `users`, `roles` hoặc trường role phù hợp | Tài khoản và phân quyền |
| Khách hàng | `customers`, `channel_identities` | Khách hàng và định danh theo kênh |
| Kênh | `channels` | Cấu hình kênh và định danh tài khoản/OA/bot |
| Hội thoại | `conversations`, `messages` | Lịch sử hội thoại và tin nhắn |
| Sự kiện | `webhook_events`, `outbox_events` nếu cần | Idempotency, retry, xử lý nền |
| Sản phẩm | `products`, `product_variants` | Danh mục, phiên bản, giá |
| Đơn hàng | `orders`, `order_items` | Đơn hàng và giá tại thời điểm đặt |
| Thanh toán | `payment_intents`, `payments`, `payment_allocations` nếu cần | Đặt cọc, giao dịch, đối soát |
| Kiểm toán | `audit_logs` | Lịch sử thao tác nghiệp vụ quan trọng |

Đây là các ứng viên thiết kế, chưa phải schema chính thức. Quyết định khóa chính, foreign keys, unique constraints, index, retention và quy tắc xóa dữ liệu sẽ được học và xác nhận ở Phase 01–08. Không lưu secrets dạng rõ trong bảng cấu hình kênh.

## 7. Kế hoạch năng lực và ngân sách ban đầu

Mục tiêu thiết kế tham khảo (chưa phải kết quả benchmark): 20–50 khách hoạt động/ngày trong pilot nhỏ; 100 khách/ngày là mục tiêu kiểm thử tiếp theo. Số khách hoạt động khác số khách đăng ký và số người đồng thời.

Giả định 10 tin nhắn khách gửi mỗi ngày, 10 phản hồi tương ứng, 12 SQL operations/lượt hỏi đáp, mỗi bản ghi tin nhắn 2 KB, 30 ngày/tháng:

| Khách/ngày | Lượt hỏi đáp/tháng | SQL operations/tháng | Dữ liệu tin nhắn/tháng |
|---:|---:|---:|---:|
| 20 | 6.000 | 72.000 | 24 MB |
| 50 | 15.000 | 180.000 | 60 MB |
| 100 | 30.000 | 360.000 | 120 MB |
| 200 | 60.000 | 720.000 | 240 MB |
| 500 | 150.000 | 1.800.000 | 600 MB |

Các phép tính chưa bao gồm index, PostgreSQL overhead, logs, dashboard, thanh toán và tác vụ nền; MB tính theo hệ thập phân. Không suy ra sức tải thực tế chỉ từ số ops. Northflank Free hiện cấp 6 GB, 0,2 vCPU, 512 MB; CPU/RAM, tải đột biến, latency và backup có thể là điểm nghẽn. Không giả định 20 USD tài nguyên Sandbox là credit phân bổ tự do.

Chi phí database DEV mục tiêu là $0 trong gói Free; backend/frontend dự kiến dùng Render theo gói phù hợp. Không cam kết chi phí production bằng $0; LLM, thanh toán, tên miền, backup và các tài nguyên trả phí chưa được chốt.

## 8. Quy trình học và phát triển

1. Chọn đúng một bước trong roadmap, đọc khái niệm và mục tiêu.
2. Tự gõ code từng phần; giải thích được dòng code mới trước khi chuyển bước.
3. Thử nghiệm bằng Swagger/curl/Python và viết test phù hợp.
4. Kiểm tra lỗi và sửa nguyên nhân; không chỉ sao chép code để chạy.
5. Ghi kết quả thực tế, giới hạn và các lỗi còn tồn tại.
6. Review thay đổi, cập nhật roadmap/status, commit khi sẵn sàng.
7. Chỉ chuyển bước khi đạt tiêu chí; không giao Codex viết thay toàn bộ giai đoạn đầu.

### Lệnh DEV thường dùng

Chạy từ thư mục gốc repository trên Windows Git Bash:

```bash
cd /c/Hicus/hicus-backend
source .venv/Scripts/activate
py --version
py -c "import sys; print(sys.executable)"
py -m pip check
py -m uvicorn app.main:app --reload
```

Kiểm thử DB từ terminal khác đã kích hoạt `.venv` (sau khi sửa URI và đổi credential):

```bash
py -m scripts.check_database
```

Khi các công cụ và test đã được cấu hình:

```bash
py -m pytest -v
py -m ruff check .
py -m ruff format --check .
git check-ignore -v .env
git ls-files -- .env
git status
```

Sau khi kích hoạt virtual environment, dùng `py` không chỉ định `-3.13` và xác minh interpreter thuộc `.venv`. Không đưa output chứa credentials vào báo cáo hoặc GitHub.

## 9. Quy ước ghi nhận và quyết định chưa chốt

Mỗi phase nên có báo cáo trong `docs/verification/PHASE_XX_REPORT.md`: phạm vi, file thay đổi, câu lệnh thực tế, kết quả test, lỗi/giới hạn, quyết định, công việc tiếp theo. `IMPLEMENTATION_STATUS.md` theo dõi trạng thái thực tế, còn `ROAD_MAP.md` là kế hoạch và checklist. Cập nhật ngày và trạng thái khi có bằng chứng.

Các quyết định cần xác nhận trước khi triển khai phần tương ứng: schema chi tiết, chính sách tồn kho/giữ hàng, quy trình xác thực và phân quyền, LLM provider/model, payment provider, cách xử lý nền, realtime, object storage, retention dữ liệu khách hàng, chi phí và SLA production. Các phase sau là đề xuất, có thể điều chỉnh khi biết ràng buộc thực tế của cửa hàng và API từng kênh.

**Hành động tiếp theo:** hoàn thành checkpoint 00.6 (đổi credential đã lộ, sửa URI, chạy lại script và kiểm thử Settings), sau đó tự viết Application Factory & Lifespan ở bước 00.7. Không cần cài SQLAlchemy/Alembic trước khi quay lại Phase 01.
