# Copilot instructions for this repo

## Big picture
- Angular 21 standalone app; `App` imports `Home`, which embeds `Projects` that renders `ProjectsTab` and `ProjectsItem`. See [src/app/app.ts](src/app/app.ts), [src/app/home/home.ts](src/app/home/home.ts), and [src/app/projects/projects.ts](src/app/projects/projects.ts).
- Templates use built-in control flow (`@for`, `@if`) rather than structural directives. Examples in [src/app/projects/projects.html](src/app/projects/projects.html) and [src/app/projects-item/projects-item.html](src/app/projects-item/projects-item.html).
- Component inputs/outputs use `input()` and `output()` signals instead of decorators. See [src/app/projects-tab/projects-tab.ts](src/app/projects-tab/projects-tab.ts) and [src/app/projects-item/projects-item.ts](src/app/projects-item/projects-item.ts).
- State is local to components (no services yet). `Projects` uses a signal to track the selected category and mutates lists in `setCategory()`. See [src/app/projects/projects.ts](src/app/projects/projects.ts).
- Routing is configured but currently empty. See [src/app/app.routes.ts](src/app/app.routes.ts) and [src/app/app.config.ts](src/app/app.config.ts).
- Root template contains full document markup (html/head/body). See [src/app/app.html](src/app/app.html).

## Data flow patterns
- `ProjectsTab` emits label via `onClick`, parent handles `onTabClick()` and updates `categories` and `projects` visibility. See [src/app/projects-tab/projects-tab.ts](src/app/projects-tab/projects-tab.ts) and [src/app/projects/projects.ts](src/app/projects/projects.ts).
- Visibility is driven by data, then the template gates on `visible()` with `@if`. See [src/app/projects-item/projects-item.html](src/app/projects-item/projects-item.html).

## Developer workflows
- Dev server: `npm start` (Angular CLI `ng serve`). See scripts in [package.json](package.json).
- Build: `npm run build`. See [package.json](package.json).
- Tests: `npm test` (Vitest via `ng test`). See [README.md](README.md) and [package.json](package.json).

## Project-specific conventions
- Styles are per-component with external CSS files (e.g., [src/app/projects/projects.css](src/app/projects/projects.css)).
- Prettier is configured with 100 char print width and Angular HTML parser. See [package.json](package.json).
- Use `styleUrl` or `styleUrls` consistently per component (existing code uses both; mirror the local file). Examples: [src/app/home/home.ts](src/app/home/home.ts), [src/app/projects/projects.ts](src/app/projects/projects.ts).

## External dependencies
- Core Angular packages only (`@angular/*`, `rxjs`, `tslib`). See [package.json](package.json).
