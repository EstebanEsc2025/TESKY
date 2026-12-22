# Bitácora de construcción — plan: docs/superpowers/plans/2026-12-22-tesky-tienda.md

Ruling: la bitácora vive en este archivo y no en el espacio de trabajo de scripts — el trabajo ocurre en los servidores de Shopify, no en git — si falla, se pierde el formato automático de registro, no el contenido.
Ruling: la verificación por tarea es validación JSON + captura móvil revisada (lo que define el plan), no pruebas unitarias — un tema Liquid no tiene corredor de pruebas en el entorno de Shopify — costo: errores de lógica solo se ven en captura.
Pre-flight: tk-cuota (Tarea 5) la consumen Tareas 6 y 7; tk-whatsapp-link (Tarea 2) la consumen 4, 6, 7; ajustes tk_* (Tarea 1) los consumen todas. Sin conflictos.
