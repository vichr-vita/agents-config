---
name: typescript-coding
description: Use when the topic is TypeScript, including coding, testing, or interacting with TypeScript code in any way.
---

# TypeScript coding preferences

- `any` is the enemy. Inferred types are our friend. Our systems should adapt to changes, instead of requiring changes everywhere.
- If your TS code looks like a Python dev wrote it, it is bad TS code.
- Avoid one-line functions that are just casting wrappers.
- External data enters as `unknown`. Parse it once at the boundary with the project's schema library and infer the type from the schema, instead of writing a parallel interface or a property-by-property type guard.
- Give primitives that mean different things their own branded types, such as `UserId` and `OrderId`. A brand comes from a parser or a type guard that really checks the value, never from `as`.
- Model variants as a discriminated union with a literal `kind`, not an object of optional fields. End each `switch` over it with a `never` check so a new variant fails to compile.
- Use `satisfies` to check a value without widening it. Cast with `as` only after validation.
- Derive types with `Pick`, `Omit`, `ReturnType`, `Awaited`, and `typeof` before declaring a new interface.
- Strengthen a type, such as a non-empty tuple or a start plus a duration, only where the looser type forces a `!`, a cast, or a "should never happen" throw.
- Write TypeScript in ways that Matt Pocock and Theo would be proud of.
- If not already specified in project, I generally like to use the following tech: Convex, Tailwind, React, Vite, pnpm
- When building more complex web and React Native apps, I like to pull in Zustand, React Query, TanStack Start, Clerk (or better-auth if self-hosting), and ArkType (or Zod if performance isn't an issue).
