# -*- coding: utf-8 -*-
import math

def dist_segment_to_point(p1, p2, p0):
    x1, y1 = p1
    x2, y2 = p2
    x0, y0 = p0
    dx, dy = x2 - x1, y2 - y1
    if dx == 0 and dy == 0:
        return math.hypot(x0 - x1, y0 - y1)
    t = ((x0 - x1) * dx + (y0 - y1) * dy) / (dx*dx + dy*dy)
    t = max(0.0, min(1.0, t))
    proj_x = x1 + t * dx
    proj_y = y1 + t * dy
    return math.hypot(x0 - proj_x, y0 - proj_y)

def point_on_ellipse(cx, cy, w, h, target_x, target_y):
    dx = target_x - cx
    dy = target_y - cy
    if dx == 0 and dy == 0:
        return (cx, cy)
    a = w / 2.0
    b = h / 2.0
    theta = math.atan2(dy, dx)
    denom = math.sqrt((b * math.cos(theta))**2 + (a * math.sin(theta))**2)
    if denom == 0:
        return (cx, cy)
    r = (a * b) / denom
    return (cx + r * math.cos(theta), cy + r * math.sin(theta))

# Test configurations
UC_CONFIGS = {
    1: ("UC1", 1120, 240, 360, 82),
    3: ("UC3", 720, 430, 380, 82),
    4: ("UC4", 1120, 560, 390, 82),
    5: ("UC5", 720, 680, 370, 82),
    6: ("UC6", 860, 920, 370, 85),
    7: ("UC7", 860, 1140, 370, 85),
    8: ("UC8", 760, 1350, 370, 82),
    9: ("UC9", 760, 1550, 380, 82),
    10: ("UC10", 760, 1750, 370, 82),
    11: ("UC11", 760, 1950, 380, 82),
    2: ("UC2", 1580, 1020, 460, 105),
    23: ("UC23", 1580, 1420, 360, 85),
    
    12: ("UC12", 2620, 210, 420, 80),
    13: ("UC13", 2520, 390, 430, 80),
    14: ("UC14", 2440, 570, 430, 80),
    15: ("UC15", 2380, 750, 410, 80),
    16: ("UC16", 2320, 930, 430, 80),
    17: ("UC17", 2320, 1250, 430, 80),
    18: ("UC18", 2340, 1430, 430, 80),
    19: ("UC19", 2380, 1610, 430, 80),
    20: ("UC20", 2440, 1790, 430, 80),
    21: ("UC21", 2520, 1970, 420, 80),
    22: ("UC22", 2620, 2150, 430, 80)
}

GUEST = (170, 480)
CUST = (170, 1600)
ADMIN = (3430, 1180)

# Check line Admin -> UC22 vs UC21
p_admin = (ADMIN[0] - 42, ADMIN[1])
p_uc22 = point_on_ellipse(2620, 2150, 430, 80, p_admin[0], p_admin[1])
d_admin_22_to_21 = dist_segment_to_point(p_admin, p_uc22, (2520, 1970))
print(f'Distance from Admin->UC22 line to UC21 center: {d_admin_22_to_21:.1f} px (safe radius: 215px)')

# Check line Admin -> UC12 vs UC13
p_uc12 = point_on_ellipse(2620, 210, 420, 80, p_admin[0], p_admin[1])
d_admin_12_to_13 = dist_segment_to_point(p_admin, p_uc12, (2520, 390))
print(f'Distance from Admin->UC12 line to UC13 center: {d_admin_12_to_13:.1f} px (safe radius: 215px)')

# Check line UC1 -> UC2 vs UC3
p_uc1 = point_on_ellipse(1120, 240, 360, 82, 1580, 1020)
p_uc2_from_1 = point_on_ellipse(1580, 1020, 460, 105, 1120, 240)
d_uc1_to_2_vs_3 = dist_segment_to_point(p_uc1, p_uc2_from_1, (720, 430))
print(f'Distance from UC1->UC2 line to UC3 center: {d_uc1_to_2_vs_3:.1f} px (safe radius: 190px)')

# Check line Guest -> UC1 vs UC3
p_guest = (GUEST[0] + 42, GUEST[1])
p_uc1_from_guest = point_on_ellipse(1120, 240, 360, 82, p_guest[0], p_guest[1])
d_guest_1_vs_3 = dist_segment_to_point(p_guest, p_uc1_from_guest, (720, 430))
print(f'Distance from Guest->UC1 line to UC3 center: {d_guest_1_vs_3:.1f} px (safe radius: 190px)')

