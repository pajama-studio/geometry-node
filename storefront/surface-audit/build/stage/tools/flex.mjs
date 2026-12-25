// Author attachment masks in original asset coordinates. Paint / metal names
// repeat across sets, so moving materials are scoped to their mesh or kit.
export function attachment(key, part, name) {
  const m = name.split(/ \/ | \| /).pop()
  const mask = (kind, f) => (x, y, z) => {
    const a = Math.round(31 * Math.min(1, Math.max(0, f(x, y, z))))
    return a ? kind * 32 + a : 0
  }
  const none = () => 0
  if (/Mallard|Gull|Duckling|Twine-Parcel|Cutter display|Frames display/.test(part)) return none
  if (/Rigging/.test(part)) {
    if (/^(Milk|Mustard|Ivory|Brick)$/.test(m)) return mask(3, (x, y, z) => Math.max(x, 0) * 1.32)
    if (/^(Poppy|Saffron)$/.test(m)) return mask(2, (x) => x)
  }
  if (key === 'lake/Bunting-6m' && !['ParkPine', 'Harp'].includes(m)) {
    return mask(
      2,
      (x, y) => Math.min(x - 0.2, 5.8 - x) * 0.065 + Math.max(0, 3.08 + 0.061 * (x - 3) ** 2 - y) * 2.23,
    )
  }
  if (part.endsWith('| Flags') || part.endsWith('| Cloth')) {
    return mask(
      2,
      (x, y) =>
        Math.min(1, (part.endsWith('Flags') ? 3 : 2.82) - Math.abs(x)) * 0.16 +
        Math.max(0, (part.endsWith('Flags') ? 3.28 + 0.08 * x * x : 3.02 + 0.055 * x * x) - y) * 2.23,
    )
  }
  if (part.endsWith('| Awning') && !/^(Grain|Bronze|Oak|Brass|Iron|Pine|Oiled)$/.test(m))
    return mask(2, (x, y, z) => Math.max(0, 2.03 - y) * Math.min(1, Math.abs(z)) * 4.5)
  if (key === 'lake/Ice-Cream-Trike' && ['IceStripe', 'Towel'].includes(m))
    return mask(2, (x, y) => (y > 2 ? (2.73 - y) * 0.9 : 0))
  if (part.endsWith('| Crown') && m !== 'Teak') return mask(1, (x, y) => Math.min(1, y * 0.36))
  if (/Weeping-willow|Apple-tree|Lombardy-poplar|Orange-tree/.test(part) && !/LakeStone|Soil|Bark/.test(m))
    return mask(1, (x, y) => Math.min(1, y * 0.35))
  if (/Daisy-Bed|Heather-Bed/.test(key) && !/Teak|Mulch|Travertine/.test(m))
    return mask(1, (x, y) => Math.max(0, y - 0.15) * 1.81)
  if (part.endsWith('| Window boxes') && m === 'Rose') return mask(1, () => 0.46)
  if (
    /Rose-trellis|Sunflower-tub/.test(part) &&
    /Olive|Maize|Mustard|FlowerHeart|Rose|Berry|Moss|PineGreen/.test(m)
  )
    return mask(1, (x, y) => y * 0.61)
  if (
    /^(Petal|Fern|Sprout|Leaf|Roses|Bud|Myrtle|Pollen|Daisy|Chive|Sprig|Basil|Vine|Dill|Heather|Crocus|GrassDark)$/.test(
      m,
    ) ||
    (/Cut flowers|Flower-bed|Hedge/.test(part) && !/Iron|Soil|Clay|Stone|Pewter|Delft|Steel/.test(m))
  ) {
    return mask(1, (x, y, z) => (/trough|Rosemary|Bed/.test(key) ? y * 0.83 : 0.46 + 0.2 * Math.sin(y * 3)))
  }
  if (/^(Canvas|Selvedge|Lace|Golden cloth|Sea linen|Curtain)$/.test(m))
    return mask(2, (x, y, z) => Math.min(0.13, 0.09 + 0.06 * Math.sin(y * 4)))
  if (/Price cards/.test(part) && /Linen|Paper|Ink/.test(m)) return mask(2, () => 0.12)
  return none
}
