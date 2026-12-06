"""Từ điển teencode / viết tắt khởi đầu. Khóa viết thường, khớp nguyên từ.

Mở rộng: thêm cặp vào TEENCODE, hoặc gọi extend_teencode({...}) trong notebook.
Tránh thêm từ một ký tự dễ nhầm nghĩa (a, e, m, v, h...) nếu chưa kiểm tra trên dữ liệu.
"""

from __future__ import annotations

TEENCODE: dict[str, str] = {
    # phủ định / khẳng định
    "k": "không", "ko": "không", "kh": "không", "khg": "không", "kg": "không",
    "hok": "không", "hem": "không", "kô": "không",
    "dc": "được", "đc": "được", "dk": "được", "đk": "được", "duoc": "được",
    "oke": "ok", "okie": "ok", "okela": "ok", "oki": "ok",
    # đại từ, liên từ
    "mn": "mọi người", "ae": "anh em", "mik": "mình", "mk": "mình", "mjk": "mình",
    "j": "gì", "z": "vậy", "vs": "với", "ms": "mới", "r": "rồi", "rùi": "rồi", "ròi": "rồi",
    "cx": "cũng", "cg": "cũng", "nma": "nhưng mà", "nhg": "nhưng", "ntn": "như thế nào",
    "bn": "bao nhiêu", "bh": "bao giờ", "trc": "trước", "ng": "người", "lm": "làm",
    "đag": "đang", "dag": "đang", "mún": "muốn", "bít": "biết", "thik": "thích", "thjk": "thích",
    "qá": "quá", "wá": "quá", "hqua": "hôm qua", "hnay": "hôm nay",
    # sản phẩm, dịch vụ
    "sp": "sản phẩm", "sd": "sử dụng", "bt": "bình thường", "dt": "điện thoại", "đt": "điện thoại",
    "đth": "điện thoại", "bin": "pin", "wf": "wifi", "nv": "nhân viên", "tgdd": "thế giới di động",
    "ss": "samsung", "ip": "iphone", "tq": "trung quốc", "zin": "nguyên bản",
    # cảm ơn
    "tks": "cảm ơn", "thanks": "cảm ơn", "thank": "cảm ơn", "thanks you": "cảm ơn",
}


def extend_teencode(extra: dict[str, str]) -> dict[str, str]:
    """Thêm mục mới (khóa tự chuyển về chữ thường). Trả về từ điển sau khi cập nhật."""
    TEENCODE.update({k.lower().strip(): v for k, v in extra.items()})
    return TEENCODE
