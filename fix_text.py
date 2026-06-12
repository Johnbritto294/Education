import os
import re

for file in os.listdir('.'):
    if file.endswith('.html'):
        with open(file, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        # Update CSS
        content = re.sub(
            r'\.section-desc\{font-size:[^}]+}',
            r'.section-desc{font-size:1.35rem;color:#FFF;max-width:760px;margin:0 auto;line-height:1.6;font-weight:500;text-shadow:0 2px 4px rgba(0,0,0,0.5);letter-spacing:0.3px}',
            content
        )

        # Fix corrupted characters
        content = re.sub(r'Built for learners and educators alike [\?\-\]+"? a platform', 'Built for learners and educators alike &mdash; a platform', content)
        content = re.sub(r'Every feature [\?\-\]+"? from interactive modules to live whiteboards [\?\-\]+"? is built', 'Every feature &mdash; from interactive modules to live whiteboards &mdash; is built', content)
        content = re.sub(r'Used by individuals, universities, and Fortune 500 companies [\?\-\]+"? all with', 'Used by individuals, universities, and Fortune 500 companies &mdash; all with', content)
        content = re.sub(r'Active recall, spaced repetition, and interleaving [\?\-\]+"? baked into', 'Active recall, spaced repetition, and interleaving &mdash; baked into', content)
        content = re.sub(r'Built by educators who believe online learning should be human, visual, and deeply practical [\?\-\]+"? not just a', 'Built by educators who believe online learning should be human, visual, and deeply practical &mdash; not just a', content)
        content = re.sub(r'From beginner to expert [\?\-\]+"? explore courses', 'From beginner to expert &mdash; explore courses', content)
        content = re.sub(r'From signup to certification [\?\-\]+"? your journey', 'From signup to certification &mdash; your journey', content)
        content = re.sub(r'Full offline mode, downloadable notes, and a mobile app built from the ground up [\?\-\]+"? so your commute', 'Full offline mode, downloadable notes, and a mobile app built from the ground up &mdash; so your commute', content)
        
        # Make sure GSAP animation is stronger for section desc
        content = content.replace("y: 30, opacity: 0, duration: 0.8, ease: 'power3.out', stagger: 0.1", "y: 40, opacity: 0, duration: 1, ease: 'power3.out', stagger: 0.15")

        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
print("Updated text sizing, fixed symbols, and enhanced GSAP animation!")
