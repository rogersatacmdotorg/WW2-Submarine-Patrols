
import csv
from pathlib import Path

INPUT_FILE = Path("Date_Departed.txt")
OUTPUT_FILE = Path("Date_Departed.csv")

# Command codes from Date_Departed_Key.txt (Column 32)
COMMAND_NAMES = {
    "A": "Atlantic",
    "B": "Brisbane",
    "D": "Dutch Harbor",
    "F": "Fremantle",
    "P": "Pearl Harbor",
    "T": "Two Commands",
}

# 0-based Python slice definitions matching 1-indexed columns in Date_Departed_Key.txt
FIELD_SLICES = {
    "submarine_name": (0, 12),        # Cols 01-12
    "co_initials": (12, 14),          # Cols 13-14
    # Col 15: blank separator
    "co_last_name": (15, 29),         # Cols 16-29
    "successful_flag": (29, 30),      # Col 30 (S, N, or blank)
    # Col 31: blank separator
    "command_code": (31, 32),         # Col 32 (A, B, D, F, P, T)
    # Col 33: blank separator
    "depart_month": (33, 35),         # Cols 34-35
    "depart_day": (35, 37),           # Cols 36-37
    "depart_year_digit": (37, 38),    # Col 38 (1=1941 .. 5=1945)
    # Col 39: blank separator
    "return_month": (39, 41),         # Cols 40-41 (or " *")
    "return_day": (41, 43),           # Cols 42-43 (or " *")
    "return_year_digit": (43, 44),    # Col 44 (1=1941 .. 5=1945)
    # Col 45: blank separator
    "days_at_sea": (45, 47),          # Cols 46-47
    "ships_attacked": (47, 51),       # Cols 48-51 (>499 tons)
    "ships_sunk": (51, 55),           # Cols 52-55 (>499 tons)
    # Col 56: blank separator
    "tons_sunk": (56, 63),            # Cols 57-63
    # Col 64: blank separator
    "ships_damaged": (64, 67),        # Cols 65-67 (>499 tons)
    # Col 68: blank separator
    "tons_damaged": (68, 76),         # Cols 69-76
    # Col 77: blank separator
    "aviators_rescued": (77, 79),     # Cols 78-79
    # Col 80: blank separator
    "hull_number": (80, 83),          # Cols 81-83
    "patrol_number": (83, 85),        # Cols 84-85
}

CSV_HEADERS = [
    "submarine_name",
    "hull_number",
    "patrol_number",
    "co_initials",
    "co_last_name",
    "successful_flag",
    "command_code",
    "command_name",
    "depart_month",
    "depart_day",
    "depart_year",
    "depart_date_iso",
    "return_month",
    "return_day",
    "return_year",
    "return_date_iso",
    "lost_on_patrol",
    "days_at_sea",
    "ships_attacked",
    "ships_sunk",
    "tons_sunk",
    "ships_damaged",
    "tons_damaged",
    "aviators_rescued"
]


def expand_year(digit_str: str) -> str:
    """Convert 1-digit year code ('1'-'5') to 4-digit year ('1941'-'1945')."""
    digit_str = digit_str.strip()
    if digit_str.isdigit():
        return str(1940 + int(digit_str))
    return ""


def format_iso_date(year: str, month: str, day: str) -> str:
    """Build YYYY-MM-DD when all 3 date parts are numeric; otherwise return blank."""
    if year.isdigit() and month.isdigit() and day.isdigit():
        return f"{int(year):04d}-{int(month):02d}-{int(day):02d}"
    return ""


def parse_line(raw_line: str) -> dict:
    # Preserve exact 85-character width (pad right if trailing spaces were stripped)
    line = raw_line.rstrip("\r\n").ljust(85)

    extracted = {
        field: line[start:end].strip()
        for field, (start, end) in FIELD_SLICES.items()
    }

    # Expand departure date
    dep_month = extracted["depart_month"].zfill(2) if extracted["depart_month"].isdigit() else ""
    dep_day = extracted["depart_day"].zfill(2) if extracted["depart_day"].isdigit() else ""
    dep_year = expand_year(extracted["depart_year_digit"])
    dep_iso = format_iso_date(dep_year, dep_month, dep_day)

    # Check for lost-on-patrol marker ("*") in return date columns (40-44)
    raw_return_field = line[39:44]
    lost_on_patrol = "Y" if "*" in raw_return_field else "N"

    if lost_on_patrol == "Y":
        ret_month, ret_day, ret_year, ret_iso = "", "", "", ""
    else:
        ret_month = extracted["return_month"].zfill(2) if extracted["return_month"].isdigit() else ""
        ret_day = extracted["return_day"].zfill(2) if extracted["return_day"].isdigit() else ""
        ret_year = expand_year(extracted["return_year_digit"])
        ret_iso = format_iso_date(ret_year, ret_month, ret_day)

    cmd_code = extracted["command_code"]

    return {
        "submarine_name": extracted["submarine_name"],
        "hull_number": extracted["hull_number"],
        "patrol_number": extracted["patrol_number"],
        "co_initials": extracted["co_initials"],
        "co_last_name": extracted["co_last_name"],
        "successful_flag": extracted["successful_flag"],
        "command_code": cmd_code,
        "command_name": COMMAND_NAMES.get(cmd_code, ""),
        "depart_month": dep_month,
        "depart_day": dep_day,
        "depart_year": dep_year,
        "depart_date_iso": dep_iso,
        "return_month": ret_month,
        "return_day": ret_day,
        "return_year": ret_year,
        "return_date_iso": ret_iso,
        "lost_on_patrol": lost_on_patrol,
        "days_at_sea": extracted["days_at_sea"],
        "ships_attacked": extracted["ships_attacked"],
        "ships_sunk": extracted["ships_sunk"],
        "tons_sunk": extracted["tons_sunk"],
        "ships_damaged": extracted["ships_damaged"],
        "tons_damaged": extracted["tons_damaged"],
        "aviators_rescued": extracted["aviators_rescued"]
    }


def main():
    rows = []
    with INPUT_FILE.open("r", encoding="utf-8") as infile:
        for line_num, line in enumerate(infile, start=1):
            if not line.strip():
                continue
            # Warn if any line exceeds 85 characters
            clean_len = len(line.rstrip("\r\n"))
            if clean_len > 85:
                print(f"Warning: Line {line_num} is {clean_len} chars (expected <= 85)")
            rows.append(parse_line(line))

    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=CSV_HEADERS)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Converted {len(rows)} patrol records into {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
