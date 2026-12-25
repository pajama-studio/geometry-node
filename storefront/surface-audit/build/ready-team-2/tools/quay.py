"""One metre-scale recipe shared by the Cycles reference and the WebGL town."""

from pathlib import Path
from random import Random
import json


def build(place, box, studio=False):
    random = Random(271)
    # Boardwalk, landing and stone quay.
    if studio:
        box(0, 0, -0.86, 420, 420, 0.1, "54adba", 0)
    box(0, -5.6, -0.73, 83.96, 29.18, 0.80, "977768")
    box(0, -28.86, -0.68, 84, 21.8, 1.28, "91a967", 0.26)
    for x in range(-42, 42, 3):
        for z in range(-15, 10, 3):
            place("qb/Pavement-3x3", x, z)
        for i in range(3):
            box(x + i + 0.50, 8.964, -0.14, 0.992, 0.31, 0.31, "d9c4a7")
        for i in range(2):
            box(x + i * 1.5 + 0.75, 8.91, -0.55, 1.48, 0.26, 0.49, "b09682")
        if x % 6 == 0 and x not in (-12, 18):
            place("qb/Mooring-post", x, 8.46, 0.92)

    def deck(x, a, b, w):
        n = round((b - a) * 4)
        for i in range(n):
            box(
                x,
                a + (i + 0.5) * (b - a) / n,
                -0.076,
                w,
                (b - a) / n - 0.007,
                0.152,
                random.choice(["ba815a", "bf8763", "bb835f", "b5805a"]),
            )
        for side in [-1, 1]:
            sx = x + side * (w / 2 - 0.15)
            box(sx, (a + b) / 2, -0.25, 0.2, b - a, 0.22, "805441")
            for z in range(a + 1, b, 3):
                box(sx, z, -0.30, 0.26, 0.26, 1.48, "87543c", 0.03)
                box(sx, z, 0.33, 0.28, 0.28, 0.1, "364957")

    deck(-12, 9, 16, 6)
    deck(17, 9, 18, 3.6)
    deck(18, 18, 26, 12)
    deck(2, 9, 13, 3.3)
    place("light/001-Barber-Cape", 21, 21, 0.397)
    place("light/H46-Lookout-Bench", 14, 24, 0.84, 160)
    place("light/H45-Quay-Lamp", 12.6, 18.5, 0.87)
    place("light/H48-Hill-Signpost", 19.8, 24.6, 0.74)
    place("quay/Pier-lantern", 3.25, 12.47, 1.04)
    place("lake/Quay-Gull", 0.76, 12.55, 1, -65)
    place("market/Rack-of-oars", -14, 12.7, 1, -26)
    place("light/H50-Regatta-Flags", -12, 9.46, 0.85)
    for name, x, z, r, a in [
        ("H17-Blue-Cutter", -21, 12, 0.54, 74),
        ("H21-Little-Tug", -8, 17, 0.58, 52),
        ("H22-Red-Sail", 8, 12.2, 0.55, 68),
        ("H20-Long-Ferry", 30, 14, 0.6, -65),
        ("H19-Lemon-Tender", -2.7, 11.3, 0.63, 135),
        ("H18-Tall-Order", -35, 15, 0.67, 104),
    ]:
        place("light/" + name, x, z, r, a, -0.81)
    for x, z, a in [(5, 15, -64), (-17, 13, 23), (23.8, 13.8, 132), (-25, 10.8, 32)]:
        place("lake/Mute-Swan", x, z, 0.72, a, -0.89)
    for x, z in [(-28, 13), (-5, 20), (12, 17), (2, 18), (30, 21), (0, 22), (24, 28)]:
        place("market/Mooring-buoy", x, z, 0.9, 0, -0.86)
    # The boat shop itself, camera, practical lamps and studio came from the native master.
    for i, x, z in [
        (2, -9, -0.1),
        (3, 12.2, -0.27),
        (4, -15, -0.35),
        (5, 6.1, 0),
        (6, -21, 0),
        (7, 33, -0.14),
        (8, 24, -8.8),
    ]:
        place(f"house/0{i}-*", x, z)
    for k, x, z in [
        ("rail/Juniper-Halt", -41, 0),
        ("rail/Tea-House", -31.7, 0),
        ("lake/Parcel-Post", -3, -8.5),
        ("wheel/Cycle-Works", 23.8, 0),
        ("bell/Lake-Bay", 35, -8),
        ("bell/Engine-Hall", -39, -8),
        ("market/Flower-House", -23, -8),
        ("lake/Palm-House", -16, -8),
        ("market/Coffee-Mill", 7, -8),
        ("lake/Rose-Cottage", 14, -8),
    ]:
        place(k, x, z)
    place("board/Boardwalk-Shop", 20.9, -0.27, 1.24, 0, 0.17)
    place("ferry/Ferry-Stop", -13.6, 12.3, 0.88, 0, 0.003)
    for x in range(-42, 42, 3):
        place("rail/Straight", x, -6.92)
    for i, key in enumerate(["Pine", "Saloon", "Post", "Milk"]):
        place("rail/" + key, -25.6 - 2.68 * i, -6.92, 1, 0, 0.15)
    for i in range(40):
        place(
            "light/"
            + random.choice(
                ["H26-Spruce-Large", "H29-Cypress-Large", "H32-Rowan-Large"]
            ),
            random.uniform(-40, 40),
            random.uniform(-25, -19),
            random.uniform(0.76, 1.42),
            random.randrange(360),
            -0.05,
        )
    for i in range(8):
        place("light/H0" + str(i + 1) + "-*", -38 + 10 * i, -28, 1.04, 0, -0.04)
    for x in [-40, -32, -23, -16, -7, 1, 11, 19, 28, 37]:
        place("lake/Silver-Birch", x, -17.6, 1.23, 0, -0.03)
    # Market square, promenade, flower beds and residents.
    for args in [
        ("qb/Jules", 4.36, 0.97, 1, -22),
        ("qb/Nell", -0.60, -3, 1, -53),
        ("qb/Gaslight", -0.94, 0.22),
        ("rail/Postbox", 0.10, 1.03, 1, -22),
        ("qb/Linden", -2.07, -3.44, 1.02),
        ("garden/Daisy-Bed", -2.55, -0.82, 0.88, -84),
        ("market/Stand-Florist", -5.06, 1.05, 1, -10),
        ("market/Viola-Florist", -6.53, 1.47, 1, 32),
        ("lake/Ice-Cream-Trike", -9.83, 2.06, 1, -12),
        ("lake/Bo-Balloons", -11.49, 1.56),
        ("market/Stand-Orchard", -14.41, 1.23),
        ("market/Stand-Honey", -18, 1.05),
        ("market/Stand-Tea", -20.88, 1.03),
        ("market/Stand-Berry", -23.83, 0.53),
        ("lake/Bunting-6m", -21.6, 2.24),
        ("lake/Bunting-6m", -15.5, 2.24),
        ("lake/Pear-Tree", -7.89, 7.78, 0.9),
        ("qb/Bench", -6.23, 8.22, 1, 180),
        ("market/Flower-cart", -3.64, 7.65, 1, -24),
        ("qb/Gaslight", -1.87, 8.16),
        ("qb/Handcart", 5.94, 1.38, 1, 12),
        ("garden/Pink-Cherry", 6.8, 1.08, 1.18),
        ("market/Price-board", 8.14, 1.12),
        ("quay/Rosemary", 3.1, 0.52),
        ("people/011-Baker", -12.96, 0.96, 0.9, 13),
        ("lake/Shop-Spaniel", 11.58, 1.32, 1, 38),
        ("qb/Flower-trough", 9.67, 0.55),
        ("garden/Gold-Birch", 10.47, 7.78, 1.2),
        ("qb/Linden", 12.17, 1.32),
        ("qb/Bench", 14.15, 1.51),
        ("lake/Dispatch-Bicycle", 16.88, 1.27),
        ("lake/Town-Notices", 18.72, 1.2, 0.8, 31),
        ("play/Bollard", 19.62, 1.63),
        ("play/Bollard", 22.26, 1.63),
        ("wheel/Day-Bell", 24.3, 1.07),
        ("wheel/Deckhand", 27.5, 1.22),
        ("people/037-Bicycle-Mechanic", 26.5, 1.45, 0.93),
        ("rail/Baggage-shelf", -34.44, 0.97),
        ("rail/Ada", -36.6, 1.31),
        ("rail/Suitcase", -35.86, 1.47),
        ("lake/Platform-Clock", -31.45, 1.17),
        ("rail/Park-bench", -39.3, 1),
        ("bell/Quay-Truck", 36, 3, 0.78, 0),
        ("bell/Inez", 33.22, 1),
        ("encore/One-More-Turn", -28.5, 7.21, 1, 158),
        ("lake/Postal-Van", 2.3, -5.14, 0.86, 6),
        ("lake/Iris-Delivery", 0.59, -3.48),
        ("garden/Willow-Fountain", -24.1, 5.97, 1.65),
        ("garden/Curve-Bench", -21.57, 7.57, 0.97, 137),
        ("garden/Curve-Bench", -26.54, 7.52, 0.97, -135),
        ("garden/Heather-Bed", -20.19, 8.42),
        ("garden/Pink-Cherry", -19.31, 7.47, 1.34),
        ("garden/Gold-Birch", -26.84, 1.48, 1.28),
        ("garden/Arch-Trellis", -25.45, -3.0, 0.84, 90),
        ("market/Twin-lantern", -29.51, 1.26),
        ("rail/Shade-tree", -33.53, 7.93),
        ("rail/Shade-tree", -40.36, 6.98),
        ("rail/Shade-tree", 29.43, 7.85),
        ("lake/Pear-Tree", 31.51, 1.54),
        ("qb/Linden", 38.78, 1.65),
        ("garden/Pink-Cherry", 23.52, 1.57, 1.1),
        ("lake/Clipped-Hedge-3m", -39.03, 8.24),
        ("lake/Clipped-Hedge-3m", 24, 8.23),
        ("garden/Willow-Fountain", 20.96, -3.88, 1.15),
        ("light/H45-Quay-Lamp", 15.02, 8.17, 0.84),
        ("light/H45-Quay-Lamp", 19.06, 8.17, 0.84),
        ("qb/Gaslight", 7.25, 8.23),
        ("qb/Bench", 6.02, 8.24, 1, 180),
    ]:
        place(*args)
    place("rail/Street-lamp", -38, 7.93)
    place("qb/Gaslight", 30.98, 8.2)
    place("lake/Letter-Cart", -31.43, 7.58, 0.87, 25)
    place("qb/Bench", 28, 8.2, 1, 180)
    place("qb/Orchard-crates", 32.5, 1.18, 0.9, 20)
    place("market/Stand-Garden", 39.34, 6.77, 1, 161)
    place("qb/Flower-trough", -24.56, 8.46, 1.2)
    place("garden/Gold-Birch", -14.8, 7.84, 0.97, -15)
    place("market/Letter-box", 20.3, 18.76, 1, -56)
    place("garden/Daisy-Bed", 21.3, 23.57, 1.04, 5)
    place("market/Fishing-basket", 16.02, 24.87, 1.2, 12)
    place("lake/Quay-Gull", 16.11, 25.44, 0.93, -55)
    place("lake/Quay-Gull", -11.77, 15.62, 0.89, 120)
    place("market/Dinghy", 13.62, 14.89, 1.5, -57, -0.96)
    place("market/Rack-of-oars", 12.99, 21.16, 1, 86)
    place("market/Mooring-buoy", 18, 29, 1, 0, -0.86)


if __name__ == "__main__":
    props = [["boat", 0, 0, 1, 0, 0]]
    blocks = []

    def item(key, x, z, scale=1, angle=0, y=0):
        props.append([key, x, z, scale, angle, y])

    build(item, lambda *args: blocks.append(args))
    Path("web/quay.json").write_text(
        json.dumps(dict(props=props, blocks=blocks), separators=(",", ":"))
    )
    print(len(props), len(blocks))
