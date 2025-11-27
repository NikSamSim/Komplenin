import flet as ft

# === COLORS === #
PRIMARY = {
    50:  "#E9EAF8",
    100: "#D2D4F1",
    200: "#A5AAE3",
    300: "#777FD6",
    400: "#4A54C9",
    500: "#1D29BB",
    600: "#172196",
    700: "#111970",
    800: "#0C104B",
    900: "#060825",
}

SECONDARY = {
    50:  "#ECF0FF",
    100: "#C5D1FE",
    200: "#8CA3FD",
    300: "#6585FC",
    400: "#4A54C9",
    500: "#3F66FB",
    600: "#3252C9",
    700: "#263D97",
    800: "#192964",
    900: "#0D1432",
}

NEUTRALS = {
    50:  "#F9FAFB",
    100: "#F2F4F7",
    200: "#EBEEF2",
    300: "#B2BBC6",
    400: "#909DAD",
    500: "#546881",
    600: "#47586E",
    700: "#3D4C5E",
    800: "#1D242D",
    900: "#151A20",
}

SUCCESS = {
    50:  "#F0FDF4",
    100: "#DCFCE7",
    200: "#BBF7D0",
    300: "#86EFAC",
    400: "#4ADE80",
    500: "#22C55E",
    600: "#16A34A",
    700: "#15803D",
    800: "#166534",
    900: "#14532D",
}

WARNING = {
    50:  "#FFFBEA",
    100: "#FEF3C7",
    200: "#FDE68A",
    300: "#FBD34D",
    400: "#FBBF24",
    500: "#F59E0B",
    600: "#D97706",
    700: "#B45309",
    800: "#92400E",
    900: "#78350F",
}

ERROR = {
    50:  "#FEF2F2",
    100: "#FEE2E2",
    200: "#FECACA",
    300: "#FCA5A5",
    400: "#F87171",
    500: "#EF4444",
    600: "#DC2626",
    700: "#B91C1C",
    800: "#991B1B",
    900: "#7F1D1D",
}

BASE = {
    "white": "#FFFFFF",
    "black": "#000000",
}

# === FONTS === #
FONT_FAMILY = "Poppins"

FONT_WEIGHT = {
    "regular": ft.FontWeight.W_400,
    "medium": ft.FontWeight.W_500,
    "semibold": ft.FontWeight.W_600,
}

FONT_SIZE = {
    "xxs": 10,
    "xs": 12,
    "s": 16,
    "m": 18,
    "l": 20,
    "xl": 36,
    "xxl": 48,
}

# === TEXT STYLES === #
TEXT_STYLE = {
    # TITLE
    "t1": ft.TextStyle(
        size=48,
        height=1.0,
        font_family="Poppins",
        weight=FONT_WEIGHT["semibold"]
    ),
    "t2": ft.TextStyle(
        size=36,
        height=1.0,
        font_family="Poppins",
        weight=FONT_WEIGHT["semibold"]
    ),
    "t3": ft.TextStyle(
        size=24,
        height=1.0,
        font_family="Poppins",
        weight=FONT_WEIGHT["semibold"]
    ),
    "t4": ft.TextStyle(
        size=20,
        height=1.0,
        font_family="Poppins",
        weight=FONT_WEIGHT["semibold"]
    ),
    "t5": ft.TextStyle(
        size=18,
        height=1.0,
        font_family="Poppins",
        weight=FONT_WEIGHT["semibold"]
    ),
    "t6": ft.TextStyle(
        size=16,
        height=20/15,    
        font_family="Poppins",
        weight=FONT_WEIGHT["semibold"]
    ),

    # PARAGRAPH
    "p1": ft.TextStyle(
        size=18,
        height=1.5,
        font_family="Poppins",
        weight=FONT_WEIGHT["regular"],
        letter_spacing="sm"
    ),
    "p2": ft.TextStyle(
        size=16,
        height=1.5,
        font_family="Poppins",
        weight=FONT_WEIGHT["regular"],
        letter_spacing="sm"
    ),
    "p3": ft.TextStyle(
        size=14,
        height=1.5,
        font_family="Poppins",
        weight=FONT_WEIGHT["regular"],
        letter_spacing="sm"
    ),
    "p4": ft.TextStyle(
        size=12,
        height=1.5,
        font_family="Poppins",
        weight=FONT_WEIGHT["regular"],
        letter_spacing="sm"
    ),

    # BUTTON
    "btn_lg": ft.TextStyle(
        size=20,
        height=24/20,
        font_family="Poppins",
        weight=FONT_WEIGHT["medium"]
    ),
    "btn_normal": ft.TextStyle(
        size=18,
        height=20/18,
        font_family="Poppins",
        weight=FONT_WEIGHT["medium"]
    ),
    "btn_md": ft.TextStyle(
        size=16,
        height=18/16,
        font_family="Poppins",
        weight=FONT_WEIGHT["medium"]
    ),
    "btn_sm": ft.TextStyle(
        size=12,
        height=15/12,
        font_family="Poppins",
        weight=FONT_WEIGHT["medium"]
    ),
    "btn_xs": ft.TextStyle(
        size=10,
        height=13/10,
        font_family="Poppins",
        weight=FONT_WEIGHT["medium"]
    ),
}

# === SHADOWS === #
SHADOWS = {
    "elevation_1": ft.BoxShadow(
        spread_radius=0,
        blur_radius=3,
        color=ft.Colors.with_opacity(0.10, BASE["black"]),
        offset=ft.Offset(3, 3), 
    ),
    "elevation_2": ft.BoxShadow(
        spread_radius=0,
        blur_radius=6,
        color=ft.Colors.with_opacity(0.12, BASE["black"]),
        offset=ft.Offset(6, 6),  
    ),
    "elevation_3": ft.BoxShadow(
        spread_radius=0,
        blur_radius=16,
        color=ft.Colors.with_opacity(0.14, BASE["black"]),
        offset=ft.Offset(10, 10),  
    ),
}

# === PADDING === #
PADDING = {
    "xs": 4,    
    "sm": 8,    
    "md": 12,    
    "lg": 16,    
    "xl": 20,   
    "xxl": 24,   
}

# === RADIUS === #
RADIUS = {
    "sm": 6,
    "md": 12,
    "lg": 20,
}

# === SPACING === #
SPACING = {
    "sm": 8,
    "md": 16,
    "lg": 24,
}
