from enum import Enum


class Platform(str, Enum):
    TIKI = "tiki"
    SHOPEE = "shopee"
    LAZADA = "lazada"


class OutputFormat(str, Enum):
    JSONL = "jsonl"
    CSV = "csv"
