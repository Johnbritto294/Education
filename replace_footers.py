import os
import re

new_footer = """
<style>
  .stackly-footer {
    background-color: #121212;
    color: #e0e0e0;
    padding: 60px 5%;
    font-family: 'Inter', sans-serif;
    border-top: 1px solid #333;
    position: relative;
    z-index: 10;
  }
  .stackly-footer-inner {
    display: grid;
    grid-template-columns: 1.5fr 1fr 1fr 1.5fr;
    gap: 40px;
    max-width: 1200px;
    margin: 0 auto;
  }
  .footer-brand img {
    height: 40px;
    margin-bottom: 20px;
    filter: url(#logo-recolor);
  }
  .footer-brand p {
    font-size: 14px;
    color: #9e9e9e;
    line-height: 1.6;
    margin-bottom: 24px;
    padding-right: 20px;
  }
  .footer-socials {
    display: flex;
    gap: 12px;
  }
  .footer-socials a {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    background-color: #1a1a1a;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #e0e0e0;
    text-decoration: none;
    transition: 0.3s;
    border: 1px solid #333;
  }
  .footer-socials a:hover {
    background-color: var(--primary, #00FF9D);
    color: #000;
  }
  .footer-socials svg {
    width: 16px;
    height: 16px;
    fill: currentColor;
  }
  .footer-col h4 {
    color: #fff;
    font-size: 18px;
    font-family: 'Sora', sans-serif;
    margin-bottom: 24px;
    position: relative;
    padding-bottom: 12px;
  }
  .footer-col h4::after {
    content: '';
    position: absolute;
    left: 0;
    bottom: 0;
    width: 30px;
    height: 2px;
    background-color: var(--primary, #00FF9D);
  }
  .footer-col ul {
    list-style: none;
    padding: 0;
    margin: 0;
  }
  .footer-col ul li {
    margin-bottom: 16px;
  }
  .footer-col ul li a {
    color: #e0e0e0;
    text-decoration: none;
    font-size: 14px;
    transition: 0.3s;
  }
  .footer-col ul li a:hover {
    color: var(--primary, #00FF9D);
  }
  .footer-contact-list {
    list-style: none;
    padding: 0;
    margin: 0;
  }
  .footer-contact-list li {
    display: flex;
    align-items: flex-start;
    gap: 12px;
    margin-bottom: 20px;
    font-size: 14px;
    color: #e0e0e0;
  }
  .footer-contact-list li svg {
    width: 18px;
    height: 18px;
    fill: var(--primary, #00FF9D);
    flex-shrink: 0;
    margin-top: 2px;
  }
  @media (max-width: 900px) {
    .stackly-footer-inner {
      grid-template-columns: 1fr 1fr;
    }
  }
  @media (max-width: 600px) {
    .stackly-footer-inner {
      grid-template-columns: 1fr;
    }
  }
</style>
<footer class="stackly-footer">
  <div class="stackly-footer-inner">
    <div class="footer-brand">
      <a href="index.html"><img src="logo.png" alt="Stackly Logo"/></a>
      <p>Empowering students and professionals with high-quality online learning programs, certifications, and career-focused training.</p>
      <div class="footer-socials">
        <a href="#" aria-label="Facebook">
          <svg viewBox="0 0 24 24"><path d="M12 2.04c-5.5 0-9.96 4.46-9.96 9.96 0 4.96 3.63 9.07 8.41 9.83v-6.95h-2.53v-2.88h2.53V9.82c0-2.5 1.49-3.89 3.77-3.89 1.1 0 2.24.2 2.24.2v2.46h-1.26c-1.24 0-1.63.77-1.63 1.56v1.88h2.78l-.44 2.88h-2.34v6.95c4.78-.76 8.41-4.87 8.41-9.83 0-5.5-4.46-9.96-9.96-9.96z"/></svg>
        </a>
        <a href="#" aria-label="Instagram">
          <svg viewBox="0 0 24 24"><path d="M7.8 2h8.4C19.4 2 22 4.6 22 7.8v8.4a5.8 5.8 0 0 1-5.8 5.8H7.8C4.6 22 2 19.4 2 16.2V7.8A5.8 5.8 0 0 1 7.8 2zm-.2 2A3.6 3.6 0 0 0 4 7.6v8.8C4 18.4 5.6 20 7.6 20h8.8a3.6 3.6 0 0 0 3.6-3.6V7.6C20 5.6 18.4 4 16.4 4H7.6zm9.65 1.5a1.25 1.25 0 0 1 1.25 1.25A1.25 1.25 0 0 1 17.25 8 1.25 1.25 0 0 1 16 6.75a1.25 1.25 0 0 1 1.25-1.25zM12 7a5 5 0 0 1 5 5 5 5 0 0 1-5 5 5 5 0 0 1-5-5 5 5 0 0 1 5-5zm0 2a3 3 0 0 0-3 3 3 3 0 0 0 3 3 3 3 0 0 0 3-3 3 3 0 0 0-3-3z"/></svg>
        </a>
        <a href="#" aria-label="LinkedIn">
          <svg viewBox="0 0 24 24"><path d="M19 3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14m-.5 15.5v-5.3a3.26 3.26 0 0 0-3.16-3.66c-1.14 0-1.66.63-1.95 1.08v-.92h-2.14v8.8h2.14v-4.9c0-1.3.25-2.57 1.87-2.57 1.6 0 1.6 1.5 1.6 2.65v4.82h2.14M6.55 7.64c.73 0 1.3-.57 1.3-1.3S7.28 5 6.55 5s-1.3.57-1.3 1.3.57 1.3 1.3 1.3m1.07 10.86V9.7H5.48v8.8h2.14z"/></svg>
        </a>
        <a href="#" aria-label="YouTube">
          <svg viewBox="0 0 24 24"><path d="M21.58 7.19c-.23-.86-.91-1.54-1.77-1.77C18.25 5 12 5 12 5s-6.25 0-7.81.42c-.86.23-1.54.91-1.77 1.77C2 8.75 2 12 2 12s0 3.25.42 4.81c.23.86.91 1.54 1.77 1.77C5.75 19 12 19 12 19s6.25 0 7.81-.42c.86-.23 1.54-.91 1.77-1.77C22 15.25 22 12 22 12s0-3.25-.42-4.81zM10 15V9l5.2 3z"/></svg>
        </a>
      </div>
    </div>
    
    <div class="footer-col">
      <h4>Quick Links</h4>
      <ul>
        <li><a href="index.html">Home</a></li>
        <li><a href="about.html">About</a></li>
        <li><a href="courses.html">Courses</a></li>
        <li><a href="blog.html">Blog</a></li>
        <li><a href="contact.html">Contact</a></li>
      </ul>
    </div>
    
    <div class="footer-col">
      <h4>Popular Courses</h4>
      <ul>
        <li><a href="#">Python Programming</a></li>
        <li><a href="#">Java Full Stack</a></li>
        <li><a href="#">Advanced Excel</a></li>
        <li><a href="#">Web Development</a></li>
        <li><a href="#">Data Analytics</a></li>
      </ul>
    </div>
    
    <div class="footer-col">
      <h4>Contact Us</h4>
      <ul class="footer-contact-list">
        <li>
          <svg viewBox="0 0 24 24"><path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5a2.5 2.5 0 0 1 0-5 2.5 2.5 0 0 1 0 5z"/></svg>
          <span>Salem, Tamil Nadu, India</span>
        </li>
        <li>
          <svg viewBox="0 0 24 24"><path d="M6.62 10.79a15.053 15.053 0 0 0 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/></svg>
          <span>+91 98765 43210</span>
        </li>
        <li>
          <svg viewBox="0 0 24 24"><path d="M20 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4l-8 5-8-5V6l8 5 8-5v2z"/></svg>
          <span>stackly@learningplatform.com</span>
        </li>
        <li>
          <svg viewBox="0 0 24 24"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 17.93c-3.95-.49-7-3.85-7-7.93 0-.62.08-1.21.21-1.79L9 15v1c0 1.1.9 2 2 2v1.93zm6.9-2.54c-.26-.81-1-1.39-1.9-1.39h-1v-3c0-.55-.45-1-1-1H8v-2h2c.55 0 1-.45 1-1V7h2c1.1 0 2-.9 2-2v-.41c2.93 1.19 5 4.06 5 7.41 0 2.08-.8 3.97-2.1 5.39z"/></svg>
          <span>www.stacklylearningplatform.com</span>
        </li>
      </ul>
    </div>
  </div>
</footer>
"""

pattern = re.compile(r'<footer[^>]*>.*?</footer>', re.IGNORECASE | re.DOTALL)

for file in os.listdir('.'):
    if file.endswith('.html') and not file.endswith('dashboard.html'):
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()
            
        if '<footer' in content:
            updated_content = pattern.sub(new_footer.strip(), content)
            if updated_content != content:
                with open(file, 'w', encoding='utf-8') as f:
                    f.write(updated_content)
                print(f"Updated footer in {file}")

