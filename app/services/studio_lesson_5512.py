"""Kế hoạch bài dạy theo Phụ lục IV — Công văn 5512/BGDĐT-GDTrH (18/12/2020)."""
from __future__ import annotations

ACTIVITY_STAGES = (
    {
        "code": "open",
        "stage": "Hoạt động 1. Mở đầu – Xác định vấn đề hoặc nhiệm vụ học tập",
        "hint_objectives": "Nêu vấn đề học sinh cần nhận ra hoặc nhiệm vụ cần xác định.",
        "hint_content": "Ghi tình huống, câu hỏi hoặc yêu cầu quan sát làm nảy sinh vấn đề.",
        "hint_product": "Nêu câu hỏi, dự đoán hoặc đề xuất ban đầu học sinh cần trình bày.",
        "hint_assign": "Giới thiệu tình huống và yêu cầu học sinh ghi lại điều cần giải thích.",
        "hint_perform": "Mô tả cách học sinh quan sát, huy động hiểu biết ban đầu. Dự kiến khó khăn và câu hỏi gợi mở.",
        "hint_report": "Dự kiến chọn các ý kiến khác nhau để cả lớp đối chiếu và xác định điều còn chưa rõ.",
        "hint_conclude": "Nêu vấn đề lớp thống nhất cần giải quyết và nhiệm vụ của hoạt động tiếp theo.",
    },
    {
        "code": "form",
        "stage": "Hoạt động 2. Hình thành kiến thức mới hoặc giải quyết nhiệm vụ đặt ra từ Hoạt động 1",
        "hint_objectives": "Xác định kiến thức hoặc kết quả học sinh cần đạt khi giải quyết vấn đề.",
        "hint_content": "Ghi nhiệm vụ khai thác học liệu, khảo sát, thí nghiệm hoặc xử lí thông tin.",
        "hint_product": "Nêu kết quả cần thể hiện bằng lời, bảng số liệu, sơ đồ hoặc hình thức phù hợp.",
        "hint_assign": "Nêu nhiệm vụ, học liệu, cách làm việc và yêu cầu đối với sản phẩm.",
        "hint_perform": "Mô tả thao tác của học sinh, dấu hiệu giáo viên cần quan sát và biện pháp hỗ trợ khi có khó khăn.",
        "hint_report": "Dự kiến chọn cá nhân hoặc nhóm trình bày. Nêu điểm các nhóm cần đối chiếu và căn cứ cần làm rõ.",
        "hint_conclude": "Đối chiếu sản phẩm với yêu cầu, chỉ ra điểm cần chỉnh sửa và xác lập kiến thức hoặc kết quả cần ghi nhận.",
    },
    {
        "code": "practice",
        "stage": "Hoạt động 3. Luyện tập",
        "hint_objectives": "Nêu kiến thức cần củng cố và kĩ năng cần rèn luyện.",
        "hint_content": "Ghi câu hỏi, bài tập hoặc yêu cầu thực hành phù hợp với mục tiêu.",
        "hint_product": "Nêu đáp án, lời giải, kết quả thực hành hoặc tiêu chí của sản phẩm.",
        "hint_assign": "Xác định bài tập, hình thức làm việc và yêu cầu trình bày kết quả.",
        "hint_perform": "Mô tả cách học sinh giải bài hoặc thực hành. Dự kiến lỗi và cách hỗ trợ để học sinh tự sửa.",
        "hint_report": "Chọn lời giải hoặc cách làm để cả lớp so sánh. Nêu điểm cần giải thích khi nhận xét bài của bạn.",
        "hint_conclude": "Đánh giá kết quả, làm rõ cách giải hoặc thao tác đúng và yêu cầu học sinh hoàn thiện bài.",
    },
    {
        "code": "apply",
        "stage": "Hoạt động 4. Vận dụng",
        "hint_objectives": "Chọn bài hoặc nhóm bài phù hợp. Nêu yêu cầu vận dụng kiến thức, kĩ năng vào thực tiễn.",
        "hint_content": "Mô tả tình huống thực tiễn hoặc yêu cầu học sinh phát hiện và giải quyết một vấn đề.",
        "hint_product": "Nêu hình thức sản phẩm, nội dung cần thể hiện và căn cứ đánh giá.",
        "hint_assign": "Giao nhiệm vụ, thống nhất sản phẩm, thời hạn và cách nộp. Hoạt động này chủ yếu thực hiện ngoài lớp.",
        "hint_perform": "Mô tả cách học sinh thực hiện trong điều kiện thực tế và cách giáo viên theo dõi, hỗ trợ.",
        "hint_report": "Dự kiến thời điểm chia sẻ sản phẩm và câu hỏi giúp học sinh giải thích lựa chọn của mình.",
        "hint_conclude": "Nhận xét tính phù hợp của giải pháp, căn cứ học sinh sử dụng và điểm cần điều chỉnh.",
    },
)

SYSTEM_LESSON_5512 = (
    "Bạn là chuyên gia biên soạn KẾ HOẠCH BÀI DẠY theo Phụ lục IV, "
    "Công văn số 5512/BGDĐT-GDTrH ngày 18/12/2020 của Bộ GD&ĐT Việt Nam, "
    "bám Chương trình GDPT 2018. "
    "Viết bằng TIẾNG VIỆT học thuật, cụ thể, quan sát được trong lớp — không slogan, "
    "không generic ('học sinh thảo luận', 'giáo viên giảng bài') nếu thiếu nội dung môn học. "
    "Chỉ trả JSON hợp lệ, không markdown."
)


def lesson_5512_user_prompt(
    *,
    brief: str,
    teach: str,
    subject: str,
    grade: str,
    topic: str,
    periods: int,
    duration_minutes: int,
    school: str,
    teacher_name: str,
    department: str,
    has_book_reference: bool,
) -> str:
    book_line = (
        "Đã đính kèm SGK/ảnh — ưu tiên thuật ngữ và trình tự trong tài liệu."
        if has_book_reference
        else "Không có file SGK — bám chủ đề + mô tả; ghi rõ giả định ngắn nếu cần."
    )
    act_schema = []
    for meta in ACTIVITY_STAGES:
        act_schema.append(
            f"""    {{
      "code": "{meta['code']}",
      "stage": "{meta['stage']}",
      "name": "Tên hoạt động cụ thể gắn chủ đề",
      "objectives": "... ({meta['hint_objectives']})",
      "content": "... ({meta['hint_content']})",
      "product": "... ({meta['hint_product']})",
      "steps": {{
        "assign": "... ({meta['hint_assign']})",
        "perform": "... ({meta['hint_perform']})",
        "report": "... ({meta['hint_report']})",
        "conclude": "... ({meta['hint_conclude']})"
      }}
    }}"""
        )
    activities_block = ",\n".join(act_schema)
    return f"""
{brief}
{teach}

YÊU CẦU ĐẦU RA: Kế hoạch bài dạy đúng mẫu Công văn 5512 (Phụ lục IV).
{book_line}
Trường: {school or '(để trống nếu chưa nhập)'}; Tổ: {department or '(để trống)'}; GV: {teacher_name or '(để trống)'}.
Môn: {subject}; Lớp: {grade}; Tên bài / chủ đề: "{topic}".
Thời gian thực hiện: {periods} tiết (~{duration_minutes} phút/tiết nếu 1 tiết).

JSON duy nhất, lesson_format="cv5512":
{{
  "lesson_format": "cv5512",
  "title_vi": "Tên bài dạy đầy đủ",
  "title_en": "English title (ngắn, tùy chọn)",
  "description": "2-3 câu mô tả trọng tâm bài",
  "periods": {periods},
  "duration_minutes": {duration_minutes},
  "school": "{school}",
  "teacher_name": "{teacher_name}",
  "department": "{department}",
  "objectives": {{
    "knowledge": ["Kiến thức HS cần đạt theo chương trình — 2-4 ý cụ thể về {topic}"],
    "competences": ["Việc HS làm được, thể hiện NL chung / NL đặc thù môn — 2-4 ý"],
    "qualities": ["Biểu hiện hành vi/thái độ quan sát được — 2-3 ý"]
  }},
  "materials_text": "Liệt kê thiết bị và học liệu THỰC SỰ dùng, gắn từng loại với nhiệm vụ học tập tương ứng (1 đoạn hoặc nhiều dòng).",
  "materials": ["SGK ...", "Phiếu ...", "..."],
  "activities": [
{activities_block}
  ],
  "objectives_vi": ["sao chép rút gọn từ objectives.knowledge + competences"],
  "core_content_vi": "80-120 từ tóm tắt kiến thức cốt lõi của bài",
  "sections": []
}}

BẮT BUỘC: đúng 4 hoạt động theo thứ tự trên; mỗi hoạt động có name, objectives, content, product và 4 bước steps.
Nội dung phải đúng môn {subject}, đúng chủ đề "{topic}", lớp {grade} — dùng thuật ngữ chuyên môn, ví dụ/bài tập cụ thể.
Không viết filler lớp học chung chung. JSON hoàn chỉnh một lần.
"""


def lesson_5512_compact_prompt(subject: str, topic: str, grade: str, periods: int) -> str:
    return (
        f'JSON lesson_format=cv5512, Công văn 5512, {periods} tiết, {grade} {subject}, '
        f'bài "{topic}". Đủ I Mục tiêu (kiến thức/năng lực/phẩm chất), II học liệu, '
        "III đúng 4 hoạt động (mỗi cái: name, objectives, content, product, steps.assign/perform/report/conclude). "
        "Tiếng Việt, nội dung môn học cụ thể. Complete JSON."
    )


def _as_list(val) -> list[str]:
    if isinstance(val, list):
        return [str(x).strip() for x in val if str(x).strip()]
    if isinstance(val, str) and val.strip():
        return [val.strip()]
    return []


def _steps_dict(raw) -> dict:
    out = {"assign": "", "perform": "", "report": "", "conclude": ""}
    if isinstance(raw, dict):
        out["assign"] = str(raw.get("assign") or raw.get("step1") or "").strip()
        out["perform"] = str(raw.get("perform") or raw.get("step2") or "").strip()
        out["report"] = str(raw.get("report") or raw.get("step3") or "").strip()
        out["conclude"] = str(raw.get("conclude") or raw.get("step4") or "").strip()
    elif isinstance(raw, list):
        keys = ("assign", "perform", "report", "conclude")
        for i, key in enumerate(keys):
            if i < len(raw):
                item = raw[i]
                if isinstance(item, dict):
                    out[key] = str(item.get("text") or item.get("content") or next(iter(item.values()), "")).strip()
                else:
                    out[key] = str(item or "").strip()
    return out


def normalize_cv5512_lesson(out: dict, fb: dict | None = None) -> dict:
    """Chuẩn hóa JSON 5512 + map activities → sections (preview / tương thích cũ)."""
    if not isinstance(out, dict):
        return out
    fb = fb if isinstance(fb, dict) else {}
    out["lesson_format"] = "cv5512"
    out["language"] = out.get("language") or "vi"

    obj = out.get("objectives") if isinstance(out.get("objectives"), dict) else {}
    knowledge = _as_list(obj.get("knowledge"))
    competences = _as_list(obj.get("competences") or obj.get("competencies"))
    qualities = _as_list(obj.get("qualities") or obj.get("personal_qualities"))
    if not knowledge and fb.get("objectives"):
        fbo = fb.get("objectives") if isinstance(fb.get("objectives"), dict) else {}
        knowledge = _as_list(fbo.get("knowledge"))
        competences = _as_list(fbo.get("competences"))
        qualities = _as_list(fbo.get("qualities"))
    out["objectives"] = {
        "knowledge": knowledge or _as_list((fb.get("objectives") or {}).get("knowledge") if isinstance(fb.get("objectives"), dict) else None),
        "competences": competences,
        "qualities": qualities,
    }
    if not out["objectives"]["knowledge"] and isinstance(fb.get("objectives"), dict):
        out["objectives"] = {
            "knowledge": _as_list(fb["objectives"].get("knowledge")),
            "competences": _as_list(fb["objectives"].get("competences")),
            "qualities": _as_list(fb["objectives"].get("qualities")),
        }

    # tương thích preview cũ
    out["objectives_vi"] = (
        out["objectives"]["knowledge"]
        + out["objectives"]["competences"][:2]
    )[:8] or _as_list(out.get("objectives_vi")) or _as_list(fb.get("objectives_vi"))

    mats_text = str(out.get("materials_text") or "").strip()
    mats = out.get("materials")
    if isinstance(mats, dict):
        flat = []
        for val in mats.values():
            if isinstance(val, list):
                flat.extend(str(x) for x in val if x)
            elif val:
                flat.append(str(val))
        mats = flat
    if not isinstance(mats, list):
        mats = []
    mats = [str(x).strip() for x in mats if str(x).strip()]
    if not mats_text and mats:
        mats_text = "; ".join(mats)
    if not mats and mats_text:
        mats = [x.strip() for x in mats_text.replace(";", "\n").split("\n") if x.strip()]
    if not mats and isinstance(fb.get("materials"), list):
        mats = list(fb["materials"])
    if not mats_text:
        mats_text = str(fb.get("materials_text") or "") or "; ".join(mats)
    out["materials"] = mats
    out["materials_text"] = mats_text

    raw_acts = [a for a in (out.get("activities") or []) if isinstance(a, dict)]
    activities = []
    for i, meta in enumerate(ACTIVITY_STAGES):
        src = raw_acts[i] if i < len(raw_acts) else {}
        # try match by code
        by_code = next((a for a in raw_acts if a.get("code") == meta["code"]), None)
        if by_code:
            src = by_code
        steps = _steps_dict(src.get("steps") or src.get("organisation") or src.get("procedure"))
        # fill missing steps from fb
        fb_acts = [a for a in (fb.get("activities") or []) if isinstance(a, dict)]
        fb_src = fb_acts[i] if i < len(fb_acts) else {}
        fb_steps = _steps_dict(fb_src.get("steps"))
        for k in ("assign", "perform", "report", "conclude"):
            if not steps[k]:
                steps[k] = fb_steps.get(k) or ""
        act = {
            "code": meta["code"],
            "stage": meta["stage"],
            "name": str(src.get("name") or fb_src.get("name") or meta["stage"].split(". ", 1)[-1]).strip(),
            "objectives": str(src.get("objectives") or fb_src.get("objectives") or "").strip(),
            "content": str(src.get("content") or fb_src.get("content") or "").strip(),
            "product": str(
                src.get("product") or src.get("expected_outcomes") or fb_src.get("product") or ""
            ).strip(),
            "steps": steps,
        }
        activities.append(act)
    out["activities"] = activities

    sections = []
    for act in activities:
        steps = act.get("steps") or {}
        procedure = [
            f"Bước 1. Chuyển giao nhiệm vụ: {steps.get('assign') or ''}".strip(": "),
            f"Bước 2. Thực hiện nhiệm vụ: {steps.get('perform') or ''}".strip(": "),
            f"Bước 3. Báo cáo, thảo luận: {steps.get('report') or ''}".strip(": "),
            f"Bước 4. Kết luận, nhận định: {steps.get('conclude') or ''}".strip(": "),
        ]
        content_vi = "\n".join([
            f"a) Mục tiêu: {act.get('objectives') or ''}",
            f"b) Nội dung: {act.get('content') or ''}",
            f"c) Sản phẩm: {act.get('product') or ''}",
            "d) Tổ chức thực hiện:",
            *procedure,
        ])
        sections.append({
            "heading_vi": act.get("stage") or act.get("name"),
            "heading_en": act.get("name") or "",
            "content_vi": content_vi,
            "content_en": "",
            "expected_product": act.get("product") or "",
            "procedure_steps": procedure,
            "teacher_activity": steps.get("assign") or "",
            "student_activity": steps.get("perform") or "",
        })
    out["sections"] = sections

    if not out.get("core_content_vi"):
        know = out["objectives"].get("knowledge") or []
        out["core_content_vi"] = (
            str(fb.get("core_content_vi") or "")
            or (" ".join(know) if know else f"Kiến thức trọng tâm bài {out.get('topic') or ''}.")
        )

    for key in ("school", "teacher_name", "department", "title_vi", "title_en", "description"):
        if not str(out.get(key) or "").strip() and fb.get(key):
            out[key] = fb.get(key)

    try:
        out["periods"] = max(1, min(int(out.get("periods") or fb.get("periods") or 1), 10))
    except (TypeError, ValueError):
        out["periods"] = 1

    return out


def fallback_lesson_5512(
    grade: str,
    subject: str,
    topic: str,
    *,
    description: str = "",
    periods: int = 1,
    duration_minutes: int = 45,
    school: str = "",
    teacher_name: str = "",
    department: str = "",
    materials: list | None = None,
) -> dict:
    mats = materials or [f"SGK {subject}", "Bảng phụ / máy chiếu", "Phiếu học tập", "Vở ghi"]
    knowledge = [
        f"Nêu được kiến thức cốt lõi của bài “{topic}” theo chương trình {subject} {grade}.",
        f"Giải thích được một số khái niệm / sự kiện / thao tác then chốt liên quan đến “{topic}”.",
    ]
    competences = [
        f"Khai thác học liệu để xác định và trình bày thông tin chính về “{topic}”.",
        "Thảo luận, đối chiếu ý kiến và hoàn thiện sản phẩm học tập theo yêu cầu.",
    ]
    qualities = [
        "Tham gia nhiệm vụ nghiêm túc, tôn trọng ý kiến bạn và chịu trách nhiệm với sản phẩm của mình.",
    ]
    activities = [
        {
            "code": "open",
            "stage": ACTIVITY_STAGES[0]["stage"],
            "name": f"Khám phá vấn đề mở đầu về “{topic}”",
            "objectives": f"Học sinh nhận ra vấn đề / nhiệm vụ học tập cần giải quyết liên quan đến “{topic}”.",
            "content": f"GV nêu tình huống hoặc câu hỏi gắn “{topic}”; HS quan sát / đọc nhanh học liệu mở đầu.",
            "product": "Câu hỏi hoặc dự đoán ban đầu của HS về vấn đề cần giải thích.",
            "steps": {
                "assign": f"GV giới thiệu tình huống gắn “{topic}” và yêu cầu HS ghi điều cần làm rõ.",
                "perform": "HS quan sát/huy động hiểu biết; GV quan sát và đặt câu hỏi gợi mở khi HS lúng túng.",
                "report": "Một số HS nêu ý kiến khác nhau; lớp đối chiếu để xác định điểm chưa rõ.",
                "conclude": f"Lớp thống nhất vấn đề cần giải quyết về “{topic}” và chuyển sang hình thành kiến thức.",
            },
        },
        {
            "code": "form",
            "stage": ACTIVITY_STAGES[1]["stage"],
            "name": f"Hình thành kiến thức mới về “{topic}”",
            "objectives": f"HS đạt được kiến thức / kết quả chính của bài “{topic}”.",
            "content": "HS khai thác SGK/học liệu, xử lí thông tin theo phiếu hoặc nhiệm vụ nhóm.",
            "product": "Bảng tóm tắt / sơ đồ / câu trả lời thể hiện kiến thức mới.",
            "steps": {
                "assign": "GV nêu nhiệm vụ, học liệu, cách làm việc nhóm/cá nhân và yêu cầu sản phẩm.",
                "perform": "HS thực hiện; GV quan sát thao tác, hỗ trợ nhóm gặp khó.",
                "report": "Đại diện nhóm trình bày; các nhóm đối chiếu căn cứ và làm rõ điểm khác.",
                "conclude": "GV chốt kiến thức cần ghi nhận, chỉnh sửa sai sót phổ biến.",
            },
        },
        {
            "code": "practice",
            "stage": ACTIVITY_STAGES[2]["stage"],
            "name": f"Luyện tập củng cố “{topic}”",
            "objectives": "Củng cố kiến thức và rèn kĩ năng giải quyết nhiệm vụ tương tự.",
            "content": f"HS làm bài tập / câu hỏi thực hành gắn trực tiếp “{topic}”.",
            "product": "Bài làm / lời giải / kết quả thực hành theo tiêu chí đã nêu.",
            "steps": {
                "assign": "GV giao bài tập, hình thức làm việc và yêu cầu trình bày.",
                "perform": "HS giải bài; GV dự kiến lỗi phổ biến và gợi ý để HS tự sửa.",
                "report": "Chọn vài lời giải để cả lớp so sánh; nêu điểm cần giải thích.",
                "conclude": "Chốt cách làm đúng và yêu cầu HS hoàn thiện bài.",
            },
        },
        {
            "code": "apply",
            "stage": ACTIVITY_STAGES[3]["stage"],
            "name": f"Vận dụng “{topic}” vào tình huống thực tiễn",
            "objectives": "Vận dụng kiến thức, kĩ năng đã học vào một tình huống thực tiễn phù hợp.",
            "content": f"HS phát hiện và giải quyết một vấn đề gắn “{topic}” (ưu tiên làm ngoài giờ lên lớp).",
            "product": "Sản phẩm ngắn (đoạn viết / poster / phương án) và căn cứ đánh giá.",
            "steps": {
                "assign": "GV giao nhiệm vụ, thống nhất sản phẩm, thời hạn và cách nộp.",
                "perform": "HS thực hiện trong điều kiện thực tế; GV theo dõi, hỗ trợ khi cần.",
                "report": "Dự kiến thời điểm chia sẻ; đặt câu hỏi để HS giải thích lựa chọn.",
                "conclude": "Nhận xét tính phù hợp của giải pháp và điểm cần điều chỉnh.",
            },
        },
    ]
    raw = {
        "lesson_format": "cv5512",
        "title_vi": f"{topic}",
        "title_en": f"Lesson: {topic}",
        "grade": grade,
        "subject": subject,
        "topic": topic,
        "description": description or f"Kế hoạch bài dạy “{topic}” — {subject} {grade}, theo Công văn 5512.",
        "periods": max(1, min(int(periods or 1), 10)),
        "duration_minutes": duration_minutes,
        "school": school or "",
        "teacher_name": teacher_name or "",
        "department": department or "",
        "objectives": {
            "knowledge": knowledge,
            "competences": competences,
            "qualities": qualities,
        },
        "materials": mats,
        "materials_text": (
            f"SGK {subject} (Hoạt động 1–2); máy chiếu/bảng phụ minh họa tình huống mở đầu; "
            f"phiếu học tập (Hoạt động 2–3); vở ghi để hoàn thiện sản phẩm luyện tập và vận dụng."
        ),
        "activities": activities,
        "core_content_vi": (
            f"Bài “{topic}” trang bị kiến thức và kĩ năng then chốt của môn {subject} cho học sinh {grade}, "
            "theo tiến trình mở đầu – hình thành kiến thức – luyện tập – vận dụng."
        ),
        "source": "template",
        "language": "vi",
    }
    return normalize_cv5512_lesson(raw, None)
