---
id: coding.tech-stack.infrastructure.networking.options
title: "Networking Options Catalog"
type: options-catalog
domain: Coding
layer: infrastructure
selection_rules: Coding/Tech-Stack/Infrastructure/SELECTION-RULES.md
version: 0.1.0
---

# Networking — Options Catalog

Reverse proxy, load balancer, gateway, CDN, DNS, dan private network.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Infrastructure/SELECTION-RULES.md`, misalnya:

- TLS, routing domain, load balancing, expose service, akses privat

## Pilihan

### 1. Caddy

- **Kapan pilih:** Reverse proxy sederhana dengan HTTPS otomatis
- **Kelebihan:** Konfigurasi ringkas, sertifikat otomatis
- **Kekurangan:** Ekosistem lebih kecil dari NGINX
- **Use case:** VPS, side project
- **Referensi:** <https://caddyserver.com>

### 2. NGINX

- **Kapan pilih:** Web server/proxy serbaguna
- **Kelebihan:** Matang, performa tinggi
- **Kekurangan:** TLS otomatis butuh konfigurasi atau tool tambahan
- **Use case:** Static file, reverse proxy
- **Referensi:** <https://nginx.org>

### 3. Traefik

- **Kapan pilih:** Service dinamis di Docker/Kubernetes
- **Kelebihan:** Auto-discovery, ACME bawaan
- **Kekurangan:** Konfigurasi label bisa membingungkan
- **Use case:** Compose stack, ingress
- **Referensi:** <https://traefik.io>

### 4. HAProxy

- **Kapan pilih:** Load balancing L4/L7 performa tinggi
- **Kelebihan:** Sangat andal, observabilitas bagus
- **Kekurangan:** Bukan web server
- **Use case:** Traffic besar, database proxy
- **Referensi:** <https://www.haproxy.org>

### 5. Envoy Gateway

- **Kapan pilih:** Kubernetes Gateway API
- **Kelebihan:** Fitur L7 modern
- **Kekurangan:** Lebih kompleks
- **Use case:** API gateway cluster
- **Referensi:** <https://gateway.envoyproxy.io>

### 6. Cloudflare

- **Kapan pilih:** CDN, DNS, WAF, tunnel terkelola
- **Kelebihan:** Cepat diaktifkan, proteksi DDoS
- **Kekurangan:** Ketergantungan vendor, traffic lewat pihak ketiga
- **Use case:** Situs publik
- **Referensi:** <https://www.cloudflare.com>

### 7. Tailscale

- **Kapan pilih:** Akses privat antar device/server
- **Kelebihan:** Berbasis WireGuard, mudah
- **Kekurangan:** Control plane dikelola vendor
- **Use case:** Admin access, internal tool
- **Referensi:** <https://tailscale.com>

## Perbandingan

| Kriteria | Caddy | NGINX | Traefik | HAProxy | Envoy Gateway | Cloudflare | Tailscale |
|---|---|---|---|---|---|---|---|
| Lapisan | L7 | L4/L7 | L7 | L4/L7 | L7 | Edge | VPN mesh |
| Auto TLS | Ya | Perlu tool | Ya | Perlu setup | Via cert-manager | Ya | Privat |
| Ops | Rendah | Sedang | Sedang | Sedang | Tinggi | Rendah | Rendah |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **Caddy untuk single server; Gateway API controller untuk Kubernetes**, alasan: HTTPS wajib dengan konfigurasi sesedikit mungkin.
