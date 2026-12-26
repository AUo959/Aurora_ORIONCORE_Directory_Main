"""Generate a dimension comparison only. No hull or deck layout inferred."""
from math import pi

G = 9.80665


def radius(gravity, rpm):
    if min(gravity, rpm) <= 0:
        raise ValueError("positive gravity and rate required")
    return gravity*G/(rpm*pi/30)**2


def diagram():
    small, large = radius(.3, 2), radius(.9, 2)
    equivalent = (6*18500/pi)**(1/3)
    sphere = 4*pi*60**3/3
    rings = [(large, "#58d9cc"), (small, "#ffc96c")]
    lines = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="690" viewBox="0 0 1160 690" role="img" aria-labelledby="title desc">
<title id="title">Orion | Two scale questions</title>
<desc id="desc">Two alternative spin radii share an axis. Separate circles compare a reported chamber to a sphere equal in volume to all reported habitable space.</desc>
<rect width="1160" height="690" fill="#0b1b2d"/>
<g font-family="DejaVu Sans, sans-serif" fill="#eef5f8" font-size="17">
<text x="42" y="49" fill="#9fbad0" letter-spacing="3">ORION   /   PHYSICAL DESIGN     01</text>
<text x="42" y="97" font-size="34" font-weight="bold">Two questions that change the silhouette</text>
<path d="M42 123H1118 M605 150V606 M42 621H1118" stroke="#38516a"/>
<text x="42" y="160" font-size="21">01   Where is the walking surface?</text>
<text x="640" y="160" font-size="21">02   What does 120 m measure?</text>
<text x="42" y="190" fill="#9fbad0">Alternative radii at 2 RPM, seen along the axis</text>
<text x="640" y="190" fill="#9fbad0">Sphere diameters at a separate scale</text>''']
    for r, color in rings:
        lines.append(f'<circle cx="264" cy="408" r="{r:.4f}" fill="none" stroke="{color}" stroke-width="3"/>')
    lines.append(f'''<path d="M254 408h20 M264 398v20 M264 408H{264+small:.3f} M264 408V{408-large:.3f}" stroke="#9fbad0" stroke-dasharray="4 3"/>
<text x="284" y="289" fill="#58d9cc">0.9 g</text>
<text x="284" y="314" fill="#58d9cc">{large:.1f} m radius</text>
<path d="M{264+small:.3f} 408H345" stroke="#ffc96c"/>
<text x="350" y="402" fill="#ffc96c">0.3 g</text>
<text x="350" y="427" font-size="14" fill="#ffc96c">{small:.1f} m radius</text>
<path d="M446 562v10h100v-10" stroke="#9fbad0" fill="none"/>
<text x="470" y="596">100 m</text>
<circle cx="780" cy="351" r="120" fill="#123c49" stroke="#58d9cc" stroke-width="2"/>
<circle cx="1024" cy="351" r="{equivalent:.4f}" fill="#493e32" stroke="#ffc96c" stroke-width="2"/>
<text x="780" y="358" font-size="24" text-anchor="middle">120 m</text>
<text x="1024" y="413" text-anchor="middle">{equivalent:.1f} m</text>
<text x="640" y="511" fill="#58d9cc">Reported sphere   /   {sphere:,.0f} m³</text>
<text x="640" y="543" fill="#ffc96c">Habitable volume equivalent   /   18,500 m³</text>
<text x="640" y="589" font-size="21">Volume ratio   {sphere/18500:.1f} ×</text>
<text x="42" y="660" fill="#9fbad0">Conditional comparisons only. No second habitat ring, chamber placement or hull envelope is implied.</text>
</g></svg>''')
    return "\n".join(lines)


if __name__ == "__main__":
    print(diagram())
