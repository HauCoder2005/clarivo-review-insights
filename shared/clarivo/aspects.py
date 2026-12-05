"""Khía cạnh và cực cảm xúc theo bộ nhãn UIT-ViSFD.

Danh sách lấy từ nhãn thật của dữ liệu (xem data-science/notebooks/uit/03_label_parsing.ipynb):
10 khía cạnh có cực cảm xúc + thẻ OTHERS (không có cực, nghĩa là câu không nói về khía cạnh nào trong 10 cái).
"""

from __future__ import annotations

from enum import Enum


class Aspect(str, Enum):
    SCREEN = "SCREEN"
    CAMERA = "CAMERA"
    FEATURES = "FEATURES"
    BATTERY = "BATTERY"
    PERFORMANCE = "PERFORMANCE"
    STORAGE = "STORAGE"
    DESIGN = "DESIGN"
    PRICE = "PRICE"
    GENERAL = "GENERAL"
    SER_ACC = "SER&ACC"

    @classmethod
    def parse(cls, value: str) -> "Aspect":
        value = value.strip().upper()
        for member in cls:
            if member.value == value:
                return member
        raise ValueError(f"Khía cạnh không hợp lệ: {value!r}")


class Polarity(str, Enum):
    POSITIVE = "positive"
    NEUTRAL = "neutral"
    NEGATIVE = "negative"

    @classmethod
    def parse(cls, value: str) -> "Polarity":
        return cls(value.strip().lower())


OTHERS_TAG = "OTHERS"
NONE_LABEL = "none"  # dùng trong dạng wide: câu không nhắc khía cạnh đó

ASPECT_ORDER: list[Aspect] = list(Aspect)
POLARITY_ORDER: list[Polarity] = list(Polarity)
WIDE_VALUES: list[str] = [NONE_LABEL] + [p.value for p in POLARITY_ORDER]

ASPECT_DESCRIPTIONS_VI: dict[Aspect, str] = {
    Aspect.SCREEN: "Màn hình: độ sáng, màu sắc, kích thước, cảm ứng",
    Aspect.CAMERA: "Camera: chất lượng ảnh, quay video, chụp đêm, camera trước/sau",
    Aspect.FEATURES: "Tính năng: vân tay, Face ID, wifi, bluetooth, sóng, loa, các chức năng khác",
    Aspect.BATTERY: "Pin: thời lượng pin, tốc độ sạc, nóng khi sạc",
    Aspect.PERFORMANCE: "Hiệu năng: tốc độ, chơi game, lag, đơ, nóng máy khi dùng",
    Aspect.STORAGE: "Bộ nhớ: dung lượng lưu trữ, thẻ nhớ",
    Aspect.DESIGN: "Thiết kế: kiểu dáng, màu sắc vỏ, chất liệu, cầm nắm",
    Aspect.PRICE: "Giá: giá cả, đáng tiền, khuyến mãi",
    Aspect.GENERAL: "Tổng quan: nhận xét chung về sản phẩm",
    Aspect.SER_ACC: "Dịch vụ & phụ kiện: nhân viên, giao hàng, bảo hành, phụ kiện đi kèm",
}
