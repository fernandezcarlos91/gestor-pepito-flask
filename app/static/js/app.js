/**
 * Lógica cliente base para Gestor Pepito.
 * Gestiona la visualización del tema activo y utilidades de interfaz.
 */
document.addEventListener("DOMContentLoaded", () => {
    // Sincronizar la etiqueta del tema activo en la barra lateral
    const rootHtml = document.documentElement;
    const themeLabel = document.getElementById("currentThemeLabel");

    if (rootHtml && themeLabel) {
        const activeTheme = rootHtml.getAttribute("data-theme") || "default";
        themeLabel.textContent = activeTheme;
    }
});
