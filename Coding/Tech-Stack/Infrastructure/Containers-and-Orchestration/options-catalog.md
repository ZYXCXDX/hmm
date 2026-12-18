---
id: coding.tech-stack.infrastructure.containers-and-orchestration.options
title: "Containers-and-Orchestration Options Catalog"
type: options-catalog
domain: Coding
layer: infrastructure
selection_rules: Coding/Tech-Stack/Infrastructure/SELECTION-RULES.md
version: 0.1.0
---

# Containers-and-Orchestration — Options Catalog

Container engine dan orchestration.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Infrastructure/SELECTION-RULES.md`, misalnya:

- Packaging aplikasi, deploy multi-service, auto-scaling

## Pilihan

### 1. Docker + Compose

- **Kapan pilih:** Development dan deploy single host
- **Kelebihan:** Paling dikenal, mudah
- **Kekurangan:** Compose bukan orchestrator cluster; cek lisensi Docker Desktop
- **Use case:** Local dev, VPS kecil
- **Referensi:** <https://docs.docker.com>

### 2. Podman

- **Kapan pilih:** Ingin daemonless dan rootless
- **Kelebihan:** CLI mirip Docker, open source
- **Kekurangan:** Sebagian tooling mengasumsikan Docker
- **Use case:** Server Linux yang ketat keamanan
- **Referensi:** <https://podman.io>

### 3. Kubernetes

- **Kapan pilih:** Banyak service, butuh self-healing dan scaling
- **Kelebihan:** Standar industri, ekosistem luas
- **Kekurangan:** Kompleks dan mahal dioperasikan
- **Use case:** Platform multi-team
- **Referensi:** <https://kubernetes.io>

### 4. k3s

- **Kapan pilih:** Kubernetes ringan
- **Kelebihan:** Binary kecil, mudah dipasang
- **Kekurangan:** Default komponen beda dari distro penuh
- **Use case:** Edge, homelab, cluster kecil
- **Referensi:** <https://k3s.io>

### 5. Managed container (Cloud Run, ECS)

- **Kapan pilih:** Ingin jalankan container tanpa kelola cluster
- **Kelebihan:** Ops rendah, autoscaling
- **Kekurangan:** Lock-in dan batasan platform
- **Use case:** API stateless
- **Referensi:** <https://cloud.google.com/run>

### 6. Nomad

- **Kapan pilih:** Orchestrasi sederhana campuran container dan binary
- **Kelebihan:** Satu binary, mudah
- **Kekurangan:** Lisensi BSL; ekosistem lebih kecil
- **Use case:** Workload campuran
- **Referensi:** <https://developer.hashicorp.com/nomad>

## Perbandingan

| Kriteria | Docker + Compose | Podman | Kubernetes | k3s | Managed container (Cloud Run, ECS) | Nomad |
|---|---|---|---|---|---|---|
| Skala | Single host | Single host | Cluster besar | Cluster kecil | Otomatis | Cluster |
| Ops | Rendah | Rendah | Tinggi | Sedang | Sangat rendah | Sedang |
| Open source | Engine ya | Ya | Ya | Ya | Tidak | BSL |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **Docker + Compose untuk mulai; managed container untuk production**, alasan: pakai Kubernetes hanya jika kompleksitasnya terbayar.

## Catatan Status (per Desember 2026)

- Ingress NGINX (controller komunitas Kubernetes) sudah retired sejak Maret 2026; pakai Gateway API atau controller lain yang masih dirawat.
