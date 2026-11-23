/**
 * Lógica cliente para Gestor Pepito.
 * Gestiona:
 * 1. Sincronización de la etiqueta del tema activo en la barra lateral.
 * 2. Formulario dinámico de subtareas (agregar, reordenar, marcar y eliminar pasos).
 * 3. Actualización interactiva vía AJAX del checklist de subtareas en el listado/modal de tareas.
 */
document.addEventListener("DOMContentLoaded", () => {
    // 1. Sincronizar la etiqueta del tema activo en la barra lateral
    const rootHtml = document.documentElement;
    const themeLabel = document.getElementById("currentThemeLabel");

    if (rootHtml && themeLabel) {
        const activeTheme = rootHtml.getAttribute("data-theme") || "default";
        themeLabel.textContent = activeTheme;
    }

    // 2. Gestión dinámica de subtareas en el formulario de creación / edición de tareas
    const subtasksContainer = document.getElementById("subtasksContainer");
    const addSubtaskBtn = document.getElementById("addSubtaskBtn");
    const subtaskRowTemplate = document.getElementById("subtaskRowTemplate");
    const subtasksEmptyHint = document.getElementById("subtasksEmptyHint");

    function refreshSubtaskRows() {
        if (!subtasksContainer) return;
        const rows = subtasksContainer.querySelectorAll(".subtask-input-row");
        rows.forEach((row, index) => {
            const badge = row.querySelector(".subtask-order-badge");
            if (badge) {
                badge.textContent = `#${index + 1}`;
            }
            const upBtn = row.querySelector(".move-subtask-up");
            const downBtn = row.querySelector(".move-subtask-down");
            if (upBtn) upBtn.disabled = index === 0;
            if (downBtn) downBtn.disabled = index === rows.length - 1;
        });

        if (subtasksEmptyHint) {
            subtasksEmptyHint.classList.toggle("d-none", rows.length > 0);
        }
    }

    function addNewSubtaskRow(focusInput = true) {
        if (!subtasksContainer || !subtaskRowTemplate) return null;
        const clone = subtaskRowTemplate.content.cloneNode(true);
        const rowElement = clone.querySelector(".subtask-input-row");
        if (rowElement) {
            rowElement.classList.add("subtask-row-anim-enter");
        }
        subtasksContainer.appendChild(clone);
        refreshSubtaskRows();

        const rows = subtasksContainer.querySelectorAll(".subtask-input-row");
        const lastRow = rows[rows.length - 1];
        if (focusInput && lastRow) {
            const input = lastRow.querySelector(".subtask-title-input");
            if (input) input.focus();
        }
        return lastRow;
    }

    if (addSubtaskBtn && subtasksContainer) {
        refreshSubtaskRows();

        addSubtaskBtn.addEventListener("click", () => {
            addNewSubtaskRow(true);
        });

        subtasksContainer.addEventListener("change", (event) => {
            const target = event.target;
            if (target && target.classList.contains("subtask-completed-check")) {
                const row = target.closest(".subtask-input-row");
                if (!row) return;
                const hiddenInput = row.querySelector(".subtask-completed-hidden");
                const titleInput = row.querySelector(".subtask-title-input");
                const isChecked = target.checked;

                if (hiddenInput) {
                    hiddenInput.value = isChecked ? "1" : "0";
                }
                if (titleInput) {
                    titleInput.classList.toggle("text-decoration-line-through", isChecked);
                    titleInput.classList.toggle("text-muted", isChecked);
                }
            }
        });

        subtasksContainer.addEventListener("click", (event) => {
            const removeBtn = event.target.closest(".remove-subtask-btn");
            if (removeBtn) {
                const row = removeBtn.closest(".subtask-input-row");
                if (row) {
                    const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
                    if (prefersReducedMotion) {
                        row.remove();
                        refreshSubtaskRows();
                    } else {
                        row.style.transition = "opacity 0.16s ease, transform 0.16s ease";
                        row.style.opacity = "0";
                        row.style.transform = "translateX(10px)";
                        setTimeout(() => {
                            row.remove();
                            refreshSubtaskRows();
                        }, 160);
                    }
                }
                return;
            }

            const upBtn = event.target.closest(".move-subtask-up");
            if (upBtn) {
                const row = upBtn.closest(".subtask-input-row");
                if (row && row.previousElementSibling) {
                    subtasksContainer.insertBefore(row, row.previousElementSibling);
                    refreshSubtaskRows();
                }
                return;
            }

            const downBtn = event.target.closest(".move-subtask-down");
            if (downBtn) {
                const row = downBtn.closest(".subtask-input-row");
                if (row && row.nextElementSibling) {
                    subtasksContainer.insertBefore(row.nextElementSibling, row);
                    refreshSubtaskRows();
                }
            }
        });

        subtasksContainer.addEventListener("keydown", (event) => {
            if (
                event.key === "Enter" &&
                event.target &&
                event.target.classList.contains("subtask-title-input")
            ) {
                event.preventDefault();
                addNewSubtaskRow(true);
            }
        });
    }

    // 3. Checklist interactivo de subtareas (AJAX con degradación elegante a envío de formulario)
    document.addEventListener("change", async (event) => {
        const checkbox = event.target;
        if (!checkbox || !checkbox.classList.contains("subtask-toggle-checkbox")) {
            return;
        }

        const subtaskId = checkbox.getAttribute("data-subtask-id");
        const taskId = checkbox.getAttribute("data-task-id");
        const toggleUrl = checkbox.getAttribute("data-toggle-url");
        const desiredState = checkbox.checked;

        if (!toggleUrl) {
            const form = checkbox.closest("form");
            if (form) form.submit();
            return;
        }

        checkbox.disabled = true;

        try {
            const response = await fetch(toggleUrl, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    "X-Requested-With": "XMLHttpRequest",
                    "Accept": "application/json",
                },
                body: JSON.stringify({ is_completed: desiredState }),
            });

            if (!response.ok) {
                throw new Error(`HTTP ${response.status}`);
            }

            const data = await response.json();
            if (!data.ok) {
                throw new Error("Respuesta inválida del servidor");
            }

            // Sincronizar todos los checkboxes y etiquetas de la misma subtarea (tarjeta y modal)
            document
                .querySelectorAll(`.subtask-toggle-checkbox[data-subtask-id="${subtaskId}"]`)
                .forEach((cb) => {
                    cb.checked = data.is_completed;
                    cb.disabled = false;
                });

            document
                .querySelectorAll(`[data-subtask-label="${subtaskId}"]`)
                .forEach((lbl) => {
                    lbl.classList.toggle("text-decoration-line-through", data.is_completed);
                    lbl.classList.toggle("text-muted", data.is_completed);
                });

            // Actualizar textos de progreso ("X/Y completadas")
            document
                .querySelectorAll(`[data-task-progress-text="${taskId}"]`)
                .forEach((el) => {
                    el.textContent = data.summary_text;
                });

            // Actualizar barras de progreso
            const allDone = data.total_count > 0 && data.completed_count === data.total_count;
            document
                .querySelectorAll(`[data-task-progress-bar="${taskId}"]`)
                .forEach((bar) => {
                    bar.style.width = `${data.progress_percent}%`;
                    bar.setAttribute("aria-valuenow", String(data.progress_percent));
                    bar.classList.toggle("bg-success", allDone);
                    bar.classList.toggle("bg-primary", !allDone);
                });

            // Actualizar color del badge de progreso en la tarjeta
            document
                .querySelectorAll(`[data-task-progress-badge="${taskId}"]`)
                .forEach((badge) => {
                    badge.classList.toggle("bg-success", allDone);
                    badge.classList.toggle("text-success", allDone);
                    badge.classList.toggle("border-success", allDone);
                    badge.classList.toggle("bg-primary", !allDone);
                    badge.classList.toggle("text-primary", !allDone);
                    badge.classList.toggle("border-primary", !allDone);
                });
        } catch (err) {
            checkbox.disabled = false;
            const fallbackForm = checkbox.closest("form");
            if (fallbackForm) {
                fallbackForm.submit();
            }
        }
    });

    // 4. Interfaz del Asistente Pepito IA (desplazamiento automático, chips y estado de envío)
    const chatMessagesContainer = document.getElementById("chatMessagesContainer");
    const chatMessageInput = document.getElementById("chatMessageInput");
    const chatSendForm = document.getElementById("chatSendForm");
    const chatSendBtn = document.getElementById("chatSendBtn");
    const chatSendText = document.getElementById("chatSendText");

    if (chatMessagesContainer) {
        chatMessagesContainer.scrollTop = chatMessagesContainer.scrollHeight;
    }

    document.querySelectorAll(".chat-suggestion-chip").forEach((chip) => {
        chip.addEventListener("click", () => {
            const promptText = chip.getAttribute("data-prompt");
            if (chatMessageInput && promptText) {
                chatMessageInput.value = promptText;
                chatMessageInput.focus();
            }
        });
    });

    if (chatSendForm && chatSendBtn) {
        chatSendForm.addEventListener("submit", () => {
            if (chatMessageInput && chatMessageInput.value.trim() !== "") {
                chatSendBtn.disabled = true;
                if (chatSendText) {
                    chatSendText.textContent = "Pensando...";
                }
            }
        });
    }

    // 5. Garantizar que los modales se monten directamente en <body> al abrirse
    // para evitar que contextos de apilamiento (stacking context) generados por animaciones
    // o transformaciones en contenedores padres dejen el modal detrás del backdrop.
    document.addEventListener("show.bs.modal", (event) => {
        const modal = event.target;
        if (modal && modal.parentElement !== document.body) {
            document.body.appendChild(modal);
        }
    });
});
