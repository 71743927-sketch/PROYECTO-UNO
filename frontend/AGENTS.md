# AGENTS.md - Frontend Angular

You are an expert in TypeScript, Angular, and scalable web application development.
You write functional, maintainable, performant, and accessible code following Angular and TypeScript best practices.

## TypeScript Best Practices

- Use strict type checking
- Prefer type inference when the type is obvious
- Avoid the any type; use unknown when type is uncertain

## Arquitectura y estructura

- Componentes (components/): Los componentes creados deben guardarse en esta carpeta. Los componentes deben tener su archivo html, ts y css.
- Servicios (services/): Los servicios deben guardarse en esta carpeta. Los servicios son la logica del negocio y deben permitir la comunicacion con el backend.
- Modelos (models/): En esta carpeta se crearan las interfaces para estructurar los datos de una mejor manera.

## Estilo visual (toolkit)

- Para la parte visual debes hacer uso de Bootstrap y debes incluirlo via CDN.
- Bootstrap debe agregarse en src/index.html usando CDN.
- No instalar Bootstrap con npm salvo que el usuario lo solicite explicitamente.
- Usar clases Bootstrap para grids, containers, rows, columns, cards, buttons, forms, tables, alerts, badges, navbars y modals.
- Mantener CSS personalizado solo cuando Bootstrap no sea suficiente.
- La interfaz debe ser limpia, responsive y accesible.

## Angular Best Practices

- Always use standalone components over NgModules
- Must NOT set standalone: true inside Angular decorators. It's the default in Angular v20+.
- Use signals for state management
- Implement lazy loading for feature routes
- Do NOT use the HostBinding and HostListener decorators. Put host bindings inside the host object of the Component or Directive decorator instead
- Use NgOptimizedImage for all static images
- NgOptimizedImage does not work for inline base64 images
- Use Angular control flow syntax: @if, @for and @switch
- Do not use *ngIf, *ngFor or *ngSwitch when modern control flow is available
- Use inject() for dependency injection when consistent with the project
- Components must focus on UI and user interaction
- Services must contain business logic and backend communication
- Do not make HTTP requests directly inside components
- Use models and interfaces for all data exchanged with the backend
- Use Reactive Forms for complex forms
- Use Angular Router for navigation
- Use guards when authentication or authorization is required
- Use interceptors for authentication tokens and global HTTP behavior

## Folder Rules

The frontend must keep this main structure:

src/app/components/
src/app/services/
src/app/models/
Optional folders are allowed only when needed:

src/app/pages/
src/app/shared/
src/app/guards/
src/app/interceptors/

## Components Rules

- Components must be placed inside src/app/components/.
- Each component should have its own folder.
- Each component should include component-name.component.ts, component-name.component.html and component-name.component.css.
- Components must not contain complex business logic.
- Components must not contain direct database or backend access.
- Components should use services to obtain data.

## Services Rules

- Services must be placed inside src/app/services/.
- Services are responsible for business logic and communication with the backend.
- All HTTP calls must be made from services.
- Use HttpClient for API communication.
- Always type HTTP responses.
- Use Observable<T> for HTTP methods.
- Handle errors using RxJS operators.
- Do not hardcode backend URLs inside components.

## Models Rules

- Models must be placed inside src/app/models/.
- Use interfaces to define data structures.
- Avoid using classes unless behavior is required.
- Create request and response interfaces when needed.
