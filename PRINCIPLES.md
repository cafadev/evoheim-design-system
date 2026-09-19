# Principios

> Por qué el sistema es así y qué no se toca. Cómo se usa está en
> [README.md](README.md); cómo se ve, en el catálogo.

---

## Principios

Cinco, y gobiernan cualquier pantalla nueva:

1. **Ónix, no negro plano.** El lienzo es una escala de grises cálidos y profundos.
   Nunca `#000` de fondo; nunca `#fff` puro como página en claro. Hoy son `#141416`
   (oscuro, carbón mate) y `#faf9f7` (claro, off-white cálido).
2. **Un solo acento, usado con disciplina.** El ámbar es la única voz de color de
   marca. Aparece en lo interactivo, lo activo y lo destacado — no en decoración.
   Los colores de estado son funcionales, no de marca.
3. **Vidrio sobre lienzo.** Las superficies flotan: paneles semitransparentes con
   `backdrop-filter: blur()` y bordes de 1px de bajísimo contraste. Profundidad sin
   sombras pesadas.
4. **Tipografía con peso.** Los títulos son `900` con tracking apretado; los
   metadatos son de 10px, en mayúsculas y con tracking muy abierto. El contraste
   entre ambos crea la jerarquía, no el color.
5. **Movimiento tranquilo.** 300 ms `ease-out` por defecto, no 150 ms. Todo se
   asienta con suavidad; nada rebota ni llama la atención sobre sí mismo.

**Dark-first, light completo.** El tema por defecto es oscuro, pero cada token existe
en ambos modos y el sistema es plenamente funcional en claro.

---

## El acento no es un ajuste por producto

**Decidido el 2026-09-19.** El ámbar es de Evoheim, no de Orkestrr ni de ninguna app
concreta. Todos los productos envían `evoheim.css` sin tocar.

| Capa | ¿Cambia por producto? |
|---|---|
| Neutrales ónix | ❌ No |
| Tokens semánticos | ❌ No |
| Acento ámbar | ❌ **No** |
| Colores de estado | ❌ No |
| Tipografía, radios, movimiento | ❌ No |
| Intensidad del hero glow | ⚙️ Ajustable (fuerte en landing, sutil en app) |

El acento sigue viviendo detrás de una sola variable (`--evh-accent`), pero por otra
razón: ninguna regla de componente contiene un ámbar literal. Todas las superficies
traslúcidas salen de ella con `color-mix()`:

```css
background: var(--evh-accent-bg);        /* acento al 15% */
border-color: var(--evh-accent-border);  /* acento al 30% */
```

Así, el día que el ecosistema retoque su ámbar, se retoca en una línea para todos —
no en cada app.

Si un producto nuevo necesita de verdad otra identidad visual, eso es una
conversación sobre la identidad, no una variable que se pisa en su hoja de estilos.

---

## Qué hacer y qué evitar

**Haz:**
- Consumir tokens semánticos (`--evh-text-heading`, `--evh-surface`…), nunca hex crudos.
- Un solo acento por pantalla; el resto en neutrales.
- Títulos en `900` con tracking apretado; metadatos de 10px en mayúsculas.
- Estados con el patrón *tinted pill*: 15% de fondo, color pleno en el texto, 30% en el borde.
- Foco de inputs en el acento.
- Transiciones de 300 ms, y respetar `prefers-reduced-motion`.
- Verificar cada pantalla en **claro y oscuro**.

**Evita:**
- `#000` de fondo o `#fff` como página.
- Botones de acento sólidos y saturados — el sistema es *tinted*, más sobrio. La
  excepción es el botón que carga la decisión en un diálogo (`.evh-btn--solid`).
- Radios pequeños en tarjetas: las cards usan `2rem`.
- Un segundo color de marca compitiendo con el acento.
- `backdrop-filter` en contenedores que alberguen modales o popovers — atrapa la capa
  superior. Para eso está `.evh-table-card`.
- Sombras duras y negras; prefiere difusas más un glow de color.

---

## Comportamiento

La hoja estiliza estado, no lo gestiona. Cada componente interactivo lee una clase,
así que cualquier framework puede conducirlo: `.is-open`, `.is-selected`,
`.is-loading`, `.is-done`, `.is-disabled`. Los diálogos van sobre `<dialog>` y los
popovers aceptan el atributo `popover` nativo.

El detalle por framework está en [`design-system/README.md`](design-system/README.md).

---

*Fuente de verdad: `design-system/evoheim.css`. El catálogo (`design-system/index.html`)
es su documentación y se valida con `node design-system/check-classes.mjs`.*
