# 🚀 Django Freelance Developer Portfolio — 12-Phase Build Plan

> **Stack:** Django + HTMX + Alpine.js + Tailwind CSS  
> **Deploy Target:** Fly.io / Railway  
> **Design:** Dark/light mode, bento grid, case-study projects, micro-interactions

---

## PHASE 1: Django Project Scaffolding

- [ ] Create virtual environment and install dependencies:
  - `python -m venv venv && source venv/bin/activate`
  - `pip install django django-htmx python-decouple whitenoise gunicorn psycopg2-binary django-markdownify`
- [ ] Start Django project: `django-admin startproject config .`
- [ ] Create portfolio apps:
  - `python manage.py startapp portfolio`
  - `python manage.py startapp blog`
  - `python manage.py startapp contact`
- [ ] Set up base templates directory, static files, and media files config
- [ ] Install & configure **Tailwind CSS** (standalone CLI — download from tailwindcss.com)
- [ ] Configure `django-htmx` middleware in `settings.py`
- [ ] Add `whitenoise` for static file serving
- [ ] Set up `.env` for secrets (`SECRET_KEY`, `DEBUG`, `DATABASE_URL`) using `python-decouple`
- [ ] Update `.gitignore` for Django standards (`.env`, `db.sqlite3`, `media/`, `staticfiles/`, `__pycache__/`, `venv/`)

---

## PHASE 2: Design System & Base Templates

- [ ] Create `base.html` template with:
  - Responsive meta viewport and SEO meta tags
  - Tailwind CSS + custom CSS
  - Dark/light mode via `prefers-color-scheme` + manual toggle (Alpine.js)
  - Custom CSS properties for design tokens (colors, spacing, fonts, radii)
  - Google Fonts (Inter or similar modern sans-serif)
- [ ] Build reusable **navigation component** (template partial):
  - Logo/brand link
  - Nav links: Home, Services, Projects, Blog, Contact
  - Dark/light mode toggle button with Alpine.js
  - Mobile hamburger menu with Alpine.js toggle
  - Active link highlighting based on current URL
- [ ] Build reusable **footer**:
  - Social links (GitHub, LinkedIn, Twitter/X)
  - Copyright + "Built with Django + AI" tagline
  - Quick nav links
- [ ] Create reusable template partials:
  - Section headers, cards, buttons, badges, stats strips
- [ ] Add structured data snippets (JSON-LD for Person, WebSite)

---

## PHASE 3: Home Page — Hero & Stats

- [ ] Create `HomePage` view (`TemplateView` or function-based)
- [ ] Build **hero section** — full-viewport, above-the-fold:
  - Headline: "AI-Assisted Full-Stack Developer"
  - Subheadline: "I build modern websites, web apps, and APIs — faster with AI assistance"
  - CTA buttons: "View My Work" (`#projects` scroll) + "Let's Talk" (`/contact`)
  - Animated gradient or particle background (CSS-only or lightweight JS)
  - Stats bar: "50+ Projects Delivered", "3x Faster via AI", "100% Client Satisfaction"
- [ ] Build **"How It Works"** animated process timeline:
  - Step 1: Discovery — Understand your needs
  - Step 2: Build — AI-accelerated development
  - Step 3: Launch — Ship with confidence

---

## PHASE 4: Value Proposition — Bento Grid

- [ ] Build **bento grid layout** with 4-6 tiles:
  - **AI-Accelerated Development** — "I use agentic workflows to deliver production-ready code 3x faster"
  - **Production-Ready Architecture** — "Django + PostgreSQL + Docker — built to scale from day one"
  - **Transparent Communication** — "Weekly updates, live demos, and full visibility into progress"
  - **Long-Term Maintainability** — "Clean code, thorough tests, and documentation you can actually use"
  - *(Optional)* **Design-Led Approach** / **Results-Driven**
- [ ] Add hover effects and entrance animations to each tile

---

## PHASE 5: Models & Admin Configuration

- [ ] Create **Project model** in the `portfolio` app:
  - `title`, `slug` (unique), `thumbnail` (ImageField), `short_description`
  - `content` (Markdown or RichTextField via `django-markdownify`)
  - `technologies` (CharField or ManyToMany with Tech model)
  - `live_url`, `github_url` (optional URLFields)
  - `featured` (BooleanField for home page showcase)
  - `ai_assisted` (BooleanField — badge for AI-built projects)
  - `challenge`, `solution`, `results` (TextField — STAR case study fields)
  - `created_at`, `order` (ordering field)
- [ ] Create **Testimonial model**:
  - `name`, `title`, `company`, `avatar`, `content`, `rating`, `order`
- [ ] Create **Blog Post model** in the `blog` app:
  - `title`, `slug`, `author`, `content` (Markdown), `excerpt`
  - `cover_image`, `published_at`, `is_published`, `tags`
- [ ] Create **Contact model** (optional — for storing submissions):
  - `name`, `email`, `subject`, `message`, `created_at`, `is_read`
- [ ] Create **Technology model** (optional for reusable tech list):
  - `name`, `icon_class`, `category`
- [ ] Register all models in `admin.py` with custom admin config
- [ ] Create and run migrations

---

## PHASE 6: Services Page

- [ ] Create `ServicesPage` view
- [ ] Build services listing with cards:
  - **Custom Web Development** — Django-powered websites and web apps
  - **REST API Development** — Scalable APIs with Django REST Framework
  - **Frontend with HTMX + Alpine.js** — Dynamic UIs without the JS fatigue
  - **Legacy Migration & Modernization** — Upgrade old Django/Flask apps
  - **AI Integrations** — Add LLM capabilities to existing apps
- [ ] For each service: icon, short description, CTA link to contact
- [ ] Add a **pricing section** with tiered options:
  - Starter: Single page / landing page
  - Growth: Multi-page web app
  - Enterprise: Full SaaS or API platform

---

## PHASE 7: Portfolio / Projects Page

- [ ] Create `ProjectsListView` — filterable grid of all projects
- [ ] Build filter buttons: All | AI-Assisted | Web Apps | APIs
- [ ] Build project card component: thumbnail, title, tech badges, AI badge, "View Case Study" link
- [ ] Create `ProjectDetailView` — full **case study page** using STAR method:
  - Hero image with project title
  - **Situation** — The client's problem
  - **Task** — What needed to be done
  - **Action** — How you solved it (with AI-assistance callouts)
  - **Result** — Measurable outcomes (metrics, testimonials)
  - Tech stack badges, live link, GitHub link
- [ ] Use HTMX for project filtering (no page reload)
- [ ] Previous/Next navigation between projects

---

## PHASE 8: Blog

- [ ] Create `BlogListView` — paginated list of blog posts
- [ ] Create `BlogDetailView` — full post with:
  - Cover image, author, date, reading time estimate
  - Table of contents (Alpine.js auto-generate from headings)
  - Social share buttons
- [ ] Create tags filtering
- [ ] Add RSS feed
- [ ] Write **2 sample blog posts** (data migration or fixture):
  1. "How AI-Assisted Development Delivers Production-Ready Code 3x Faster"
  2. "Why Django + HTMX is the Perfect Stack for Modern Web Apps"

---

## PHASE 9: About Page

- [ ] Create `AboutPage` view
- [ ] Build sections:
  - **Professional photo/avatar** + personal bio
  - **My Story** — how you got into development + AI-assisted workflow
  - **Skills & Technologies** — visual skill bars or icon grid
  - **Approach** — "How I work with clients" (process + values)
  - **Testimonials carousel** — Alpine.js-driven sliding carousel
  - **Resume Download** — link to downloadable PDF
- [ ] Add personal touch: hobbies, interests, fun fact

---

## PHASE 10: Contact Page

- [ ] Create `ContactView` with Django form
- [ ] Build contact form fields:
  - Name, Email, Subject (dropdown: General Inquiry, Project Quote, Collaboration)
  - Message (textarea), Budget range (optional)
- [ ] Use **HTMX** for AJAX form submission:
  - On submit → POST via HTMX → return success/error message partial
  - Server-side validation with error display
- [ ] Add contact info sidebar: email, location (optional), social links
- [ ] Optional: Calendly or Cal.com embed for booking discovery calls

---

## PHASE 11: Interactivity & Animations

- [ ] Implement **scroll-triggered entrance animations**:
  - Fade-up, scale-in, slide-in on section visibility
  - Use Intersection Observer API (vanilla JS or lightweight)
- [ ] Build **smooth scroll navigation** — clicking nav links scrolls to section
- [ ] Implement **theme persistence** — save dark/light preference to `localStorage`
- [ ] Add **custom animated cursor** (optional — signals senior-level polish)
- [ ] Add hover micro-interactions on cards, buttons, and links

---

## PHASE 12: SEO, Performance & Deployment

- [ ] Configure **sitemap.xml** (`django.contrib.sitemaps`)
- [ ] Add **robots.txt** view
- [ ] Add per-page meta descriptions and OG tags (custom template tag)
- [ ] Add **structured data** (JSON-LD) for:
  - Person schema (your profile)
  - WebSite schema
  - Article schema (blog posts)
- [ ] Optimize images (use `{% thumbnail %}` or `django-imagekit`)
- [ ] Configure **Dockerfile**:
  - Multi-stage build for Tailwind compilation
  - Gunicorn as WSGI server
  - Whitenoise for static files
- [ ] Create **docker-compose.yml** with:
  - `web` service (Django + Gunicorn)
  - `db` service (PostgreSQL)
  - Volume mounts for media + static
- [ ] Add health check endpoint
- [ ] Deploy to **Fly.io** or **Railway**:
  - Set environment variables
  - Run migrations on deploy
  - Set up custom domain (optional)
- [ ] Add placeholder content (3 sample projects, 2 blog posts, 3 testimonials)
- [ ] Final cleanup: remove unused imports, debug logs, commented code

---

## 📦 Final Deliverables

| Deliverable | Description |
|---|---|
| 🐍 Django project | Fully functional portfolio with 4 apps |
| 🎨 Design system | Dark/light mode, Tailwind utilities, design tokens |
| 🏠 Home page | Hero, stats, bento grid, featured projects |
| 🛠️ Services page | Service cards with pricing tiers |
| 💼 Projects | Filterable grid + STAR case study pages |
| 📝 Blog | Paginated listing + detail with TOC |
| 👤 About | Bio, skills, testimonials carousel, resume |
| 📬 Contact | Django form with HTMX AJAX submission |
| 🐳 Docker | Dockerfile + docker-compose.yml for PostgreSQL |
| 🚀 Deploy config | Fly.io or Railway ready |

---

## 📝 Notes

- Use `django-htmx` for AJAX interactions (form submission, project filtering)
- Use `Alpine.js` via CDN for client-side interactivity (theme toggle, mobile menu, carousel, animations)
- Use Tailwind CSS (standalone CLI) for styling — no extra npm step needed
- All sample content (projects, posts, testimonials) should be in data migrations
- Every page should have proper meta tags and OG tags for SEO
- Keep views thin, models fat — business logic in model methods
- Use `class-based views` where appropriate for consistency
