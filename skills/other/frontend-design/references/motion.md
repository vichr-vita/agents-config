<!-- The timing and hover rules are adapted from Impeccable `animate.md` (Apache-2.0). Changed; see ../licenses/NOTICE.md. -->
# Motion

Motion runs once or answers an interaction. Loading skeletons stay static, and a running request says so in text, such as "Saving…". A pattern that would loop runs once, on interaction, or tied to scroll, and is still the rest of the time.

`apple-design` owns gestures, springs, interruption, and the reduced-motion and reduced-transparency variants. This file covers entrances, state changes, and scroll.

## Decide

- **Give every animation a reason you can say in one sentence:** it shows what matters first, reveals a sequence the story needs, confirms an action, or shows that something changed. "It looked cool" is not a reason. Leave informational sections still.
- **Motion you claim must exist.** If the plan or your reply says something moves, it moves in the browser. When you cannot finish it, ship a clean static page instead of half-built motion with cut-off triggers, jumpy entrances, or missing cleanup.

## Timing

| Duration | Use |
| --- | --- |
| 100 to 150 ms | Direct feedback to a press or toggle |
| 150 to 300 ms | Routine state changes and view transitions |
| 300 to 500 ms | A large overlay or a layout that rearranges |
| 500 to 800 ms | The one entrance the page is built around |

- An exit is faster than its entrance.
- Arrivals slow down naturally, for example with `cubic-bezier(0.16, 1, 0.3, 1)`.
- On hover, keep the pointer target still and move a child inside it: `.card:hover .card-surface { transform: translateY(-2px) }`. An element that moves itself slips out from under the pointer and flickers.

## Implement

- Animate `transform` and `opacity`, never `top`, `left`, `width`, or `height`.
- Read scroll position through Motion's `useScroll()`, GSAP's `ScrollTrigger`, `IntersectionObserver`, or CSS scroll-driven animations (`animation-timeline: view()`). Never use `window.addEventListener("scroll", ...)`, and never compute progress from `window.scrollY` in React state. Both do work on every scroll frame.
- Keep continuous values, such as pointer position, scroll progress, and drag, in Motion values (`useMotionValue`, `useTransform`), never in `useState`. No `requestAnimationFrame` loop may set React state.
- Use Motion's `layout` and `layoutId` for visible state changes, such as reordering a list, expanding a card, or an element shared between routes. Static content gets no `layout` prop, because each one costs measurement work.
- Stagger with `staggerChildren` or `animation-delay: calc(var(--index) * 100ms)` where the order matters. With `staggerChildren`, the parent and its children share one client component tree.
- A spring outside a gesture uses `stiffness: 100, damping: 20`, which is critically damped at Motion's default mass, so it does not overshoot.
- Use Motion (`motion/react`) for interface state, GSAP with ScrollTrigger for pinned or scrubbed scroll, and Three.js for canvas scenes. Never drive one component tree with two of them.
- Put animated code in a small client component (`"use client"` in Next.js), and return a cleanup function from every effect that starts an animation.
- Put grain or noise on a fixed layer with `pointer-events: none`, never on a scrolling container.
- Under `prefers-reduced-motion: reduce`, parallax, scroll effects, and pointer physics become static.

## Skeletons

Reach for the lightest one that does the job. Each pinned or revealed section needs its own reason.

### Reveal on enter

For lists and grids that only need to appear as they enter the viewport. It needs no GSAP.

```tsx
"use client";
import { motion, useReducedMotion } from "motion/react";

export function RevealStagger({ items }: { items: string[] }) {
  const reduce = useReducedMotion();
  return (
    <ul className="grid gap-6">
      {items.map((item, i) => (
        <motion.li
          key={item}
          initial={reduce ? false : { opacity: 0, y: 24 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, amount: 0.3 }}
          transition={{
            duration: 0.6,
            delay: i * 0.06,
            ease: [0.16, 1, 0.3, 1],
          }}
        >
          {item}
        </motion.li>
      ))}
    </ul>
  );
}
```

### Sticky stack

Cards pin at the top of the viewport and the next one slides over. Every card except the last is pinned, and the next card's trigger drives the scale and opacity of the one before it. Use `start: "top top"`. With `"top center"` or `"top 80%"` the effect fires before the card reaches the top.

```tsx
"use client";
import { useRef, useEffect } from "react";
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { useReducedMotion } from "motion/react";

gsap.registerPlugin(ScrollTrigger);

export function StickyStack({ cards }: { cards: React.ReactNode[] }) {
  const ref = useRef<HTMLDivElement>(null);
  const reduce = useReducedMotion();

  useEffect(() => {
    if (reduce || !ref.current) return;
    const ctx = gsap.context(() => {
      const cardEls = gsap.utils.toArray<HTMLElement>(".stack-card");
      cardEls.forEach((card, i) => {
        if (i === cardEls.length - 1) return;
        ScrollTrigger.create({
          trigger: card,
          start: "top top",                              // pin at viewport top
          endTrigger: cardEls[cardEls.length - 1],
          end: "top top",
          pin: true,
          pinSpacing: false,
        });
        gsap.to(card, {
          scale: 0.92,
          opacity: 0.55,
          ease: "none",
          scrollTrigger: {
            trigger: cardEls[i + 1],
            start: "top bottom",
            end: "top top",
            scrub: true,
          },
        });
      });
    }, ref);
    return () => ctx.revert();
  }, [reduce]);

  return (
    <div ref={ref} className="relative">
      {cards.map((card, i) => (
        <div
          key={i}
          className="stack-card sticky top-0 min-h-[100dvh] flex items-center justify-center"
        >
          {card}
        </div>
      ))}
    </div>
  );
}
```

### Horizontal pan, on request only

It turns vertical scrolling into sideways movement, so use it only when the user asks for it, and only on desktop. Below 1024 px and under reduced motion the panels stack and nothing is clipped. The media query in the script and the `lg:motion-safe:` classes must describe the same condition. The scroll distance equals the track's width minus the viewport, and each panel sets its own desktop width.

```tsx
"use client";
import { useRef, useEffect } from "react";
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";

gsap.registerPlugin(ScrollTrigger);

export function HorizontalPan({ children }: { children: React.ReactNode }) {
  const wrap = useRef<HTMLDivElement>(null);
  const track = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!wrap.current || !track.current) return;
    const media = gsap.matchMedia();
    media.add("(min-width: 1024px) and (prefers-reduced-motion: no-preference)", () => {
      const distance = () => track.current!.scrollWidth - window.innerWidth;
      gsap.to(track.current, {
        x: () => -distance(),
        ease: "none",
        scrollTrigger: {
          trigger: wrap.current,
          start: "top top",                              // pin starts when section top hits viewport top
          end: () => `+=${distance()}`,                  // scroll distance = track width minus viewport
          pin: true,
          scrub: 1,
          invalidateOnRefresh: true,
        },
      });
    });
    return () => media.revert();
  }, []);

  return (
    <section ref={wrap} className="relative lg:motion-safe:overflow-hidden">
      <div
        ref={track}
        className="flex flex-col lg:motion-safe:h-[100dvh] lg:motion-safe:flex-row lg:motion-safe:items-center lg:motion-safe:*:shrink-0"
      >
        {children}
      </div>
    </section>
  );
}
```
