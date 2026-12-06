# Builds privacy/index.html from _build/privacy.md using build.py's shared head/nav/footer.
# Run from _build: python3 privacy.py   (needs: pip install markdown)
import os, markdown
import build as b

src = open(os.path.join(os.path.dirname(__file__), 'privacy.md'), encoding='utf-8').read()
body = markdown.markdown(src)
# open external policy links in a new tab
body = body.replace('<a href="https://', '<a target="_blank" rel="noopener" href="https://')

page = (b.head('Privacy Policy | ANMGP Studio',
               'How ANMGP Studio handles personal information on anmgp.com and in Trench League and Automotive Empire.',
               'og-image.jpg', 'privacy/')
        + b.nav('privacy').replace('href="#newsletter"', 'href="/#newsletter"')
        + '<main class="legal"><div class="wrap">\n' + body + '\n</div></main>\n'
        + b.footer())

out = os.path.join(b.R, 'privacy')
os.makedirs(out, exist_ok=True)
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(page)
print('wrote privacy/index.html')
