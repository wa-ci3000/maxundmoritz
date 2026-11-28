# Max und Moritz – Mühlenstreiche

Spielbarer HTML5-Stealth-Prototyp: `www/index.html` öffnen. Mobile App via Capacitor.

## Builds
GitHub Actions → Mobile builds → aktueller Lauf → Artifacts. Android: Debug-APK zur Installation, unsigniertes Release-AAB zur späteren Signierung. iOS: generiertes Xcode-Projekt inklusive Webassets; für Geräte/Store eigenes Apple-Team und Signing konfigurieren.

Lokal: `npm install`, `npx cap add android`, `npx cap add ios`, `npx cap sync`. Android Studio bzw. Xcode öffnen. Native Projekte werden im CI generiert. Keine Store-Freigabe oder Gerätetests erfolgt.
