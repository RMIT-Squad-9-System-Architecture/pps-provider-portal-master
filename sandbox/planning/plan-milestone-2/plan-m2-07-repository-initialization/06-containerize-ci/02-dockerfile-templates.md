---
id: PLAN-M2-07
tags: [planning, milestone-2, repository, docker]
aliases: [Dockerfile Templates]
created: 2026-12-12
updated: 2026-12-12
---
# 🐳 Mẫu Dockerfile (§6.2, §6.3)

> [!abstract] Tóm tắt
> Dockerfile multi-stage cho Spring Boot (layered jar, user không phải root, healthcheck) và cho frontend (nginx).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/06-containerize-ci/00-index|Task 4 Containerize]] · [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/00-index|🏠 PLAN-M2-07]] · [[sandbox/status-tracking|Status Tracking]]

## 6.2. Mẫu Dockerfile cho Spring Boot (9 repo backend và `pms-master`)

```dockerfile
# ---- build ----
FROM eclipse-temurin:21-jdk-alpine AS build
WORKDIR /app
COPY .mvn/ .mvn/
COPY mvnw pom.xml ./
RUN ./mvnw -q dependency:go-offline
COPY src/ src/
RUN ./mvnw -q package -DskipTests \
 && java -Djarmode=tools -jar target/*.jar extract --layers --launcher --destination extracted

# ---- runtime ----
FROM eclipse-temurin:21-jre-alpine
RUN addgroup -S app && adduser -S app -G app
WORKDIR /app
COPY --from=build /app/extracted/dependencies/ ./
COPY --from=build /app/extracted/spring-boot-loader/ ./
COPY --from=build /app/extracted/snapshot-dependencies/ ./
COPY --from=build /app/extracted/application/ ./
USER app
ENV SERVER_PORT=8080
ENV JAVA_TOOL_OPTIONS="-XX:MaxRAMPercentage=75 -XX:+ExitOnOutOfMemoryError"
EXPOSE 8080
HEALTHCHECK --interval=15s --timeout=3s --start-period=60s --retries=5 \
  CMD wget -qO- http://localhost:${SERVER_PORT}/actuator/health | grep -q UP || exit 1
ENTRYPOINT ["java", "org.springframework.boot.loader.launch.JarLauncher"]
```

| Lựa chọn | Lý do |
|---|---|
| Layered jar | Chỉ đổi code thì layer dependency dùng lại cache, build lại nhanh (và push nhanh khi có task deploy) |
| Image `alpine` | Có sẵn `wget` cho healthcheck, image nhỏ |
| `MaxRAMPercentage=75` | Heap theo `mem_limit` của Compose; máy cá nhân chạy cả chục container nên đặt `mem_limit` khoảng 512 MB mỗi service |
| `SERVER_PORT` | Mỗi repo đổi `ENV SERVER_PORT` và `EXPOSE` theo port ở §2 |

Cú pháp `-Djarmode=tools ... extract --layers --launcher` có từ Boot 3.3. Sau khi generate, chạy thử một lần với bản Boot đã chọn.

## 6.3. Mẫu Dockerfile cho frontend

```dockerfile
FROM node:22-alpine AS build
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM nginx:1.27-alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/dist /usr/share/nginx/html
EXPOSE 80
HEALTHCHECK CMD wget -qO- http://localhost/ >/dev/null || exit 1
```

- `nginx.conf` có `try_files $uri /index.html;` để route của React Router không trả 404 khi F5.
- Tuần này dùng `VITE_API_BASE_URL` truyền lúc build (`--build-arg`), trỏ Gateway local. Runtime config để một image chạy nhiều môi trường làm ở task deploy (§10).
- Khi code hằng ngày dùng `npm run dev` (5173); container dùng để kiểm cả stack trong Compose.
