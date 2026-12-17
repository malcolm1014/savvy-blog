"""pixel_budget.py - how many webcam pixels does your screen's reflection get?

Savvy Security LLC. Back-of-envelope optics, not a measurement.
A curved, shiny surface acts as a convex mirror. For a convex mirror with
radius of curvature R, the focal length is f = R/2, and an object at
distance d is shrunk by the magnification m = f / (f + d).

Run: python pixel_budget.py
"""
import math

SCREEN_WIDTH_MM = 350      # a 15-16 inch laptop screen
SCREEN_DIST_MM = 600       # screen to face
CAMERA_FOV_DEG = 70        # typical laptop webcam, horizontal
SURFACES = {
    "cornea (R = 7.8 mm)": 7.8,                 # average adult cornea
    "glasses lens (R ~ 88 mm)": 0.53 / 6 * 1000,  # 6-diopter front curve, n = 1.53
}
WEBCAMS = {"720p": 1280, "1080p": 1920, "4K": 3840}

frame_width_mm = 2 * SCREEN_DIST_MM * math.tan(math.radians(CAMERA_FOV_DEG / 2))

for name, R in SURFACES.items():
    f = R / 2
    m = f / (f + SCREEN_DIST_MM)
    image_mm = SCREEN_WIDTH_MM * m
    print(f"\n{name}: screen shrinks {1/m:,.0f}x to {image_mm:.1f} mm")
    for cam, px in WEBCAMS.items():
        px_per_mm = px / frame_width_mm
        print(f"  {cam:>5}: whole screen = {image_mm * px_per_mm:5.1f} px wide,"
              f" 10 mm headline = {10 * m * px_per_mm:4.2f} px tall")
