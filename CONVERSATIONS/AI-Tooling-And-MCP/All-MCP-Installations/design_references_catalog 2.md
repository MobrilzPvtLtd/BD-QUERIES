# High-Professional & Catchy Design References Library

All 5 reference repositories are saved locally and indexed into persistent memory. Whenever you request **"high professional but catchy designs"**, **"cinematic portfolio"**, **"interactive 3D experience"**, or **"agency-level polish"**, these repositories will serve as our blueprint.

---

### Local Storage Location
All repositories are available at:
[`/Users/kumarutkarsh/.gemini/antigravity/scratch/design-references/`](file:///Users/kumarutkarsh/.gemini/antigravity/scratch/design-references/)

---

### Repository Matrix & Reference Guide

```mermaid
flowchart TD
    Prompt["User Request: 'High professional but catchy designs'"] --> Decision{"Choose Design Archetype"}
    
    Decision -->|"Full 3D Cinematic & Shaders"| R1["5araang Cinematic Portfolio\n(Three.js, R3F, GSAP, Lenis, Postprocessing)"]
    Decision -->|"Interactive 3D Room / Model"| R2["Hasnain Irfan 3D Portfolio\n(R3F, Drei, Maath, Orbit Controls)"]
    Decision -->|"Modern SaaS Bento Grid & Glow"| R3["Eldora UI Portfolio\n(Tailwind, Framer Motion, Radix, Glowing Borders)"]
    Decision -->|"Agency Typography & Parallax"| R4["Evans Smiles Portfolio\n(GSAP ScrollTrigger, Lenis, Text Splits, Masks)"]
    Decision -->|"Tactile Micro-Interactions"| R5["Sabin Paudel Portfolio\n(Framer Motion Spring Physics, Confetti, Dock)"]
```

---

### 1. 5araang Cinematic Portfolio
- **Repository:** [5araang/Nextjs-cinematic-portfolio](https://github.com/5araang/Nextjs-cinematic-portfolio)
- **Local Path:** [`design-references/5araang-cinematic-portfolio`](file:///Users/kumarutkarsh/.gemini/antigravity/scratch/design-references/5araang-cinematic-portfolio)
- **Tech Stack:** Next.js, Three.js, `@react-three/fiber`, `@react-three/drei`, `@react-three/postprocessing`, `gsap`, `lenis`, `ogl`, `maath`
- **When to Reference:**
  - Full-canvas cinematic backdrops with custom GLSL shaders and fluid camera movements.
  - Film-grade post-processing (bloom, subtle chromatic aberration, vignette, depth-of-field).
  - Synchronizing smooth momentum scrolling (`lenis`) with 3D camera timeline scrubbers (`gsap` ScrollTrigger).

---

### 2. Hasnain Irfan 3D Portfolio
- **Repository:** [HasnainIrfan/3d-portfolio](https://github.com/HasnainIrfan/3d-portfolio)
- **Local Path:** [`design-references/HasnainIrfan-3d-portfolio`](file:///Users/kumarutkarsh/.gemini/antigravity/scratch/design-references/HasnainIrfan-3d-portfolio)
- **Tech Stack:** Next.js, Three.js, `@react-three/fiber`, `@react-three/drei`, `maath`, Tailwind CSS
- **When to Reference:**
  - Interactive 3D room/workspace scenes with responsive camera orbits.
  - GLTF/GLB model loading with realistic materials, shadows, and environment reflection maps.
  - Physics damping (`maath.damping`), interactive mouse tilt, and hover-triggered 3D animations.

---

### 3. Eldora UI Portfolio Website
- **Repository:** [eldorauiofficial/portfolio-website](https://github.com/eldorauiofficial/portfolio-website)
- **Local Path:** [`design-references/eldoraui-portfolio-website`](file:///Users/kumarutkarsh/.gemini/antigravity/scratch/design-references/eldoraui-portfolio-website)
- **Tech Stack:** Next.js, Tailwind CSS, `framer-motion`, `@radix-ui/*`, `tailwindcss-animate`, Shiki
- **When to Reference:**
  - High-craft modern SaaS styling: Bento grids, glowing border gradients, and glassmorphism.
  - Tactile micro-components: interactive dock, copy-code feedback, smooth tab switchers.
  - Dark-mode aesthetics with high typographic contrast and crisp borders.

---

### 4. Evans Smiles Portfolio Template
- **Repository:** [evanssmiles/portfolio-template](https://github.com/evanssmiles/portfolio-template)
- **Local Path:** [`design-references/evanssmiles-portfolio-template`](file:///Users/kumarutkarsh/.gemini/antigravity/scratch/design-references/evanssmiles-portfolio-template)
- **Tech Stack:** Next.js, `gsap`, `lenis`, React Icons
- **When to Reference:**
  - Kinetic typography: character and word reveal animations, heading velocity skewing on scroll.
  - Horizontal scroll pinning, pinned section transitions, and sticky gallery presentations.
  - Parallax image reveals using clip-path masks and magnetic cursor snapping.

---

### 5. Sabin Paudel Portfolio Template
- **Repository:** [sabin-paudel/portfolio-template](https://github.com/sabin-paudel/portfolio-template)
- **Local Path:** [`design-references/sabin-paudel-portfolio-template`](file:///Users/kumarutkarsh/.gemini/antigravity/scratch/design-references/sabin-paudel-portfolio-template)
- **Tech Stack:** Next.js, Tailwind CSS, `framer-motion`, `canvas-confetti`, Lucide Icons
- **When to Reference:**
  - Tactile spring physics and playful interactions that do not require heavy WebGL bundles.
  - Floating navigation docks with fluid layout animations.
  - Snappy, accessible, mobile-first design with micro-feedback (e.g., confetti on contact form submit).

---

### Memory & Agent Integration
This catalog is recorded in **Claude-Mem** (Memory #28) under `global-design-intelligence`. Whenever you ask for a page, portfolio, landing page, or UI with "high professional but catchy designs", the agent will inspect these local implementations to build code that matches this level of visual craft.
