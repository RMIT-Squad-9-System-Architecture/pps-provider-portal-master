---
id: PLAN-M2-11
tags: [planning, milestone-2, domain, pps]
domain: I01
status: In Progress
created: 2026-12-21
updated: 2026-12-25
---
# PLAN-M2-11 - I01 Deploy và migration

> [!abstract] TL;DR
> Runbook đưa I01 lên `main`, người làm Luong Chi Bach. Phải làm đúng thứ tự. Chưa chạy trên VM thật.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/06-rollout/00-index|06-rollout]]

Người làm: Luong Chi Bach. Viết ngày 2026-12-22, cập nhật 2026-12-24 (CI và deploy chạy trên runner tự host).

Runbook này đổi ba thứ cùng lúc: mỗi service có user Eureka riêng, mỗi service có user Redis riêng (user `default` bị tắt), và Account, Gateway, frontend bản mới. **Phải làm đúng thứ tự từ bước 1 tới bước 9.** Làm sai thứ tự thì container vẫn báo `healthy` nhưng Gateway không tìm thấy service.

Đã thử trên laptop với container tạm: user Redis, cập nhật Discovery từ bản cũ lên bản mới, đăng nhập, đăng xuất. Image `linux/arm64` của Account, Gateway, web và 6 PR security filter đã build được trong CI (Discovery build lần đầu khi merge). **Chưa thử** trên VM thật, gửi mail, R2, Google và Kafka ACL.

## 0. Trước khi bắt đầu

### Quy ước

Mọi lệnh chạy bằng Git Bash trên laptop, trong thư mục `codebase/pps-deploy`. Không dán nội dung `.secrets/` vào chat, issue hay PR. Lệnh `docker` trên Máy 4 hoặc Máy 6 báo `permission denied` thì thêm `sudo` trước `docker`.

```bash
ORG=RMIT-Squad-9-System-Architecture
D=$ORG/pps-deploy
source ../../.local/hosts.env      # cần TS_M4 cho phần kiểm Eureka

# deploy lại một service và chờ xong: redeploy <service> <tag>
redeploy() {
  [ -n "$2" ] || { echo "thiếu tag cho $1"; return 1; }
  gh workflow run deploy.yml -R $D -f service=$1 -f tag=$2 || return 1
  sleep 15
  gh run watch -R $D --exit-status "$(gh run list -R $D -w deploy.yml -L 1 --json databaseId -q '.[0].databaseId')"
}

# sau khi merge: chờ CI trên main của repo, rồi lượt deploy nó gọi: wait_merge <repo>
wait_merge() {
  sleep 15
  gh run watch -R $ORG/$1 --exit-status "$(gh run list -R $ORG/$1 -b main -w CI -L 1 --json databaseId -q '.[0].databaseId')" || return 1
  sleep 15
  gh run watch -R $D --exit-status "$(gh run list -R $D -w deploy.yml -L 1 --json databaseId -q '.[0].databaseId')"
}

# danh sách service đang đăng ký trên cả hai Eureka (dùng từ bước 4 trở đi)
eureka_list() {
  ssh -fN -o ExitOnForwardFailure=yes -L 18771:$TS_M4:8771 -L 18772:$TS_M4:8772 m4 2>/dev/null || true
  local pw; pw="$(grep '^EUREKA_PP_GATEWAY_PASSWORD=' .secrets/m4.env | cut -d= -f2-)"
  for p in 18771 18772; do echo "== $p"
    printf 'user = "eureka-pp-gateway:%s"\n' "$pw" |
      curl -s -K - -H 'Accept: application/json' "http://localhost:$p/eureka/apps" |
      grep -oE '"app":"[A-Z-]+"' | sort | uniq -c
  done
}
```

> [!note] Sau khi Eureka đóng HTTP
> `eureka_list` và lệnh gọi `http://localhost:$p` ở bước 8 đọc Eureka bằng HTTP, nên không còn chạy được khi công tắc `EUREKA_PLAIN_OFF=on` (Eureka HTTPS, nhánh `feature/minh/eureka-tls`, chưa merge, mặc định tắt). Khi đó dùng `scripts/check-eureka.sh m1`.

### CI và deploy chạy trên runner tự host

Từ 2026-12-23, CI và deploy chạy trên runner `pp-m3-runner` ở Máy 3 (PLAN-M2-18), không tốn phút GitHub Actions. Merge vào `main` của một repo service là test, đẩy image và tự deploy.

- Runner chạy mỗi lúc một job: nhiều merge cùng lúc thì job xếp hàng (`Queued`). Chờ deploy xanh rồi mới merge PR kế tiếp.
- Máy 3 hỏng: đổi về runner GitHub theo [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/09-runbook-switch-runner|Runbook đổi runner]] (tốn phút GitHub), hoặc dùng `scripts/deploy-manual.sh <service>` (không có `--go` thì chỉ in lệnh). Script cần `docker login ghcr.io` (quyền `write:packages`), `PACKAGES_TOKEN` (`read:packages`), đủ `.secrets/env-m1` tới `env-m4` và alias SSH `m1d` tới `m4d` vào được user `deploy`; nó ghi đè `~/pps/.env` bằng file trong `.secrets/`.

### Việc phải xong trước

- [ ] CI xanh và đã review: `pps-deploy` #27, `pps-discovery-service` #4, `pps-gateway-service` #5, `pps-account-service` #4, `pps-provider-client` #8.
- [ ] Năm PR chứa đúng commit sắp deploy (người push điền SHA). Lệch một dòng thì **dừng**, vì Discovery hay Account bản cũ đi với Compose mới sẽ làm service rớt khỏi Eureka:

```bash
for x in "pps-deploy 27 6b39d25" "pps-discovery-service 4 44be816" "pps-gateway-service 5 d3d86b6" \
         "pps-account-service 4 8fb5a66" "pps-provider-client 8 243564e"; do
  set -- $x; echo "$1 #$2: cần $3, đang $(gh pr view $2 -R $ORG/$1 --json headRefOid -q '.headRefOid[0:7]')"; done
```
- [ ] Từ bây giờ tới hết bước 9, **không merge** 6 PR security filter (S5-09) và PR service của Tran Dinh Hai: merge là tự deploy. PR filter của Rating, Search, PMS Integration vào trước `pps-deploy` #27 thì service không khởi động được (thiếu `GATEWAY_SERVICE_SECRET_*`). Catalogue #4, Booking #5, Search #5 của Hải cần biến database VN, TH mà chỉ `pps-deploy` #26 khai.
- [x] Google Console, client `pp-web`, có hai redirect URI mới (Account không còn dùng địa chỉ callback cũ ở backend; người dùng xác nhận 2026-12-25):
  - `https://app-pp.roomscanner.me/auth/google/callback`
  - `http://localhost:3000/auth/google/callback`
- [ ] Báo kênh squad trước 30 phút vì có đụng Máy 4 dùng chung. Eureka của CP là bản riêng, không bị ảnh hưởng.
- [ ] Có đủ file gốc. **Thiếu một file thì dừng**, lấy lại từ env pool. Nếu chạy script khi thiếu, script sẽ sinh khóa mới, lệch với khóa đang chạy.

```bash
ls .secrets/m4.env .secrets/m6.env .secrets/app-keys.env .secrets/env-m1 .secrets/env-m2 .secrets/env-m3 .secrets/env-m4 .secrets/env-m6
```

- [ ] Sao lưu, và ghi lại tag đang chạy:

```bash
mkdir -p ../../.local/bak-i01 && cp .secrets/*.env .secrets/env-m? ../../.local/bak-i01/
ls ../../.local/bak-i01                          # phải thấy m4.env, app-keys.env, env-m1 tới env-m6
scripts/status.sh | tee ../../.local/i01-tags-truoc.txt
ssh m4 'sudo cat /home/deploy/pps/tags.env' | tee -a ../../.local/i01-tags-truoc.txt   # status.sh không đọc được tag trên Máy 4
```

## 1. Tạo biến mới (chưa ảnh hưởng máy nào)

```bash
git fetch origin && git switch feature/minh/s5-25-i01-infra && git pull
scripts/gen-secrets.sh m4       # mật khẩu Eureka của từng service, giữ nguyên mật khẩu cũ
scripts/gen-app-keys.sh         # thêm GATEWAY_SERVICE_SECRET_* còn thiếu và PP_ACCOUNT_ROUTE_HMAC_KEY
for m in m1 m2 m3 m4; do echo "=== $m"; scripts/build-env.sh $m; done
```

Điền tay vào file `.secrets/env-mN`, rồi chạy lại dòng `for` tới khi cả bốn máy in `complete`:

| File | Biến | Giá trị |
|---|---|---|
| `env-m1`, `env-m2` | `PP_FE_ORIGIN` | **Bắt buộc, luôn phải điền tay**: `https://app-pp.roomscanner.me`. Chỉ **một** địa chỉ, không ghi danh sách |
| `env-m1`, `env-m2` | `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` | Env pool. Để trống thì đăng nhập Google bị tắt |
| `env-m1`, `env-m2` | `PP_SEED_OWNER_PASSWORD` | Mật khẩu của ba tài khoản mẫu: ít nhất 8 ký tự, có số, chữ hoa, ký tự đặc biệt. Để trống thì không tạo tài khoản mẫu |
| `env-m3` | `GOOGLE_CLIENT_ID` | Giống Máy 1 |
| `env-m3` | `R2_ROOM_IMAGES_PUBLIC_URL`, `R2_PROVIDER_LOGOS_PUBLIC_URL` | Giống Máy 1 |
| `env-m1`, `env-m2`, `env-m4` | `EUREKA_USERNAME` | Tên user dùng chung cũ, giữ nguyên. Chỉ điền từ env pool nếu script báo thiếu |

**Còn báo thiếu thì chưa được đi tiếp.** `build-env.sh` thoát với mã 3 khi còn biến bắt buộc bị trống. Chỉ sang bước 3 khi lệnh này in `DU, duoc upload`:

```bash
ok=1; for m in m1 m2 m3 m4; do scripts/build-env.sh $m || ok=0; done
[ $ok = 1 ] && echo "DU, duoc upload" || echo "CON THIEU, dung lai"
```

**Kiểm:**

```bash
# mỗi dòng phải là OK
for n in PP_ACCOUNT_ROUTE_HMAC_KEY JWE_ENC_KEYS JWT_SIGNING_PRIVATE_KEY EUREKA_ACCOUNT_PASSWORD PP_FE_ORIGIN; do
  [ "$(grep "^$n=" .secrets/env-m1)" = "$(grep "^$n=" .secrets/env-m2)" ] && echo "OK   $n" || echo "KHAC $n"; done
for m in m1 m2 m4; do for n in EUREKA_USERNAME EUREKA_PASSWORD; do
  grep -qE "^$n=.+" .secrets/env-$m && echo "OK   $m $n" || echo "THIEU $m $n"; done; done
```

`EUREKA_USERNAME` và `EUREKA_PASSWORD` còn cần tới bước 8. Script có thể in `EUREKA_CP_PASSWORD` ở mục "optional and empty": đúng như vậy, vì CP dùng Eureka riêng.

**Quay lại:** `cp ../../.local/bak-i01/* .secrets/`

## 2. Thêm user Redis trên Máy 6 (không gián đoạn)

```bash
scripts/create-redis-users.sh m6
```

**Kiểm:** đúng 5 dòng `OK`, không có `FAIL`. Chạy lại bao nhiêu lần cũng được.

**Lưu ý:** các user này chỉ nằm trong bộ nhớ. Nếu Redis hoặc Máy 6 khởi động lại trước bước 7 thì phải chạy lại lệnh này ngay. Đừng chạy `check-m6.sh` ở đây: tới bước 7 nó mới xanh hết.

**Quay lại:** không cần. Service cũ vẫn dùng user `default`.

## 3. Khóa merge, đưa biến lên GitHub

**Từ lúc này tới hết bước 8, không ai merge vào `main` của bất kỳ repo nào có deploy, và không ai bấm chạy workflow deploy.** Nhắn vào kênh squad. Đặc biệt không merge `pps-deploy` #26 (xem mục cuối).

```bash
for m in 1 2 3 4; do gh secret set ENV_M$m -R $D < .secrets/env-m$m; done
```

**`ENV_M1` và `ENV_M2` phải lên GitHub trước khi merge `pps-deploy` ở bước 4.** Từ lần merge đó, mọi lần deploy bất kỳ service nào trên Máy 1 và Máy 2 đều dừng với thông báo `required variable PP_FE_ORIGIN is missing a value: set it in the env file` nếu giá trị này còn trống. Container đang chạy không bị ảnh hưởng. Gặp thông báo đó thì điền giá trị, đưa secret lên lại, rồi deploy lại.

**Kiểm:** `gh secret list -R $D | grep ENV_M` cho thấy `ENV_M1` tới `ENV_M4` vừa được cập nhật.

**Quay lại:** `for m in 1 2 3 4; do gh secret set ENV_M$m -R $D < ../../.local/bak-i01/env-m$m; done`. Chỉ làm vậy khi chưa merge `pps-deploy`: Compose cũ trên `main` chạy được với cả biến cũ và biến mới.

## 4. pps-deploy, rồi Discovery ngay sau đó

1. Merge `pps-deploy` #27. Việc này chưa deploy gì.
2. Merge `pps-discovery-service` #4 **ngay sau đó**. CI build image rồi tự deploy `eureka-1`, `eureka-2` trên Máy 4.

Giữa hai việc này không được deploy service nào: service sẽ mang user mới, còn Eureka cũ không nhận.

```bash
wait_merge pps-discovery-service   # CI hoặc deploy đỏ thì lệnh báo lỗi: dừng lại
```

Có thể có vài giây `503` lúc hai Eureka đổi bản.

**Kiểm:** chờ 1 phút rồi chạy `eureka_list`. Cả hai cổng phải có: `ACCOUNT-SERVICE` 2, `BOOKING-SERVICE` 2, `SEARCH-SERVICE` 2, và 1 cho `CATALOGUE-SERVICE`, `RATING-SERVICE`, `EVENT-NOTIFICATION-SERVICE`, `PMS-INTEGRATION-SERVICE`. Ngoài ra có `DISCOVERY-SERVICE` và `GATEWAY-SERVICE` (Gateway biến mất ở bước 5, đúng như thiết kế).

**Quay lại (phải làm cả hai):** nếu Discovery hỏng, `remote-deploy.sh` tự chạy lại image cũ, nhưng image cũ với Compose mới thì hai Eureka không đồng bộ được với nhau. Vì vậy:

1. Bấm **Revert** trên `pps-deploy` #27 và merge PR revert. Khi làm lại thì Revert chính PR revert đó; #27 không merge lại được.
2. `redeploy discovery <tag cũ của discovery>`, rồi xem lại bảng Eureka.

## 4b. Tạo topic ProviderChanged (trước khi merge Account)

Broker không tự tạo topic. Thiếu topic thì Account vẫn chạy nhưng sự kiện hồ sơ nằm chờ trong outbox, tới khi có topic mới gửi.

```bash
git switch main && git pull
scp machines/m4-shared/kafka/create-topics.sh machines/m4-shared/kafka/topics.txt m4:/opt/pps/m4-shared/kafka/
ssh m4 'cd /opt/pps/m4-shared && docker compose exec -T kafka sh -c "$(cat kafka/create-topics.sh)" < kafka/topics.txt'
```

**Kiểm:** dòng cuối là `OK 2/2` (nhiều hơn nếu `pps-deploy` #26 đã vào `main`), không có `WRONG`. Script chỉ tạo và chỉnh topic, không xóa, không khởi động lại broker; chạy lại được.

## 5. Account, rồi Gateway, rồi frontend

Đúng thứ tự này. Gateway mới mà chưa có Account mới thì mọi API cần đăng nhập trả `503 AUTH_STATE_UNAVAILABLE`.

**5a. Account.** Merge `pps-account-service` #4, rồi `wait_merge pps-account-service` (deploy Máy 1 rồi Máy 2).

**Kiểm:** `scripts/status.sh m1d m2d` thấy account `healthy`, và `eureka_list` vẫn có `ACCOUNT-SERVICE` 2. Nếu Account không lên vì sai mật khẩu `account_vn`, `account_th`: chạy lại `scripts/create-db-users.sh m6` (an toàn khi chạy lại). Lượt deploy hỏng đã tự quay về bản cũ, nên sau đó phải `redeploy account sha-<7 ký tự đầu của commit merge>`.

**5b. Gateway.** Merge `pps-gateway-service` #5, rồi `wait_merge pps-gateway-service`.

**Kiểm:**

```bash
curl -s https://api-pp.roomscanner.me/actuator/health; echo
curl -s -X POST -H 'Content-Type: application/json' -d '{"email":"nobody@example.com","password":"x"}' \
  https://api-pp.roomscanner.me/api/v1/auth/login; echo
```

Dòng một có `UP`. Dòng hai có mã `INVALID_CREDENTIALS`. Nếu là `AUTH_SERVICE_UNAVAILABLE` thì Gateway chưa thấy Account: xem lại `eureka_list`.

Từ đây Gateway không còn cổng 8080 trên Máy 4, chỉ gọi được qua `api-pp`. Trước đây ai gọi thẳng cổng này có thể giả địa chỉ IP của mình.

**5c. Frontend.** Merge `pps-provider-client` #8, rồi `wait_merge pps-provider-client`.

**Kiểm:**

```bash
curl -s https://app-pp.roomscanner.me/config.json; echo     # có PP_API_BASE_URL và PP_GOOGLE_CLIENT_ID
```

Sau đó mở `https://app-pp.roomscanner.me`: đăng nhập bằng một tài khoản mẫu, mở trang Profile, đăng xuất, thử đăng nhập Google.

**Quay lại:** `redeploy <service> <tag cũ>`, theo thứ tự ngược: `provider-client`, `gateway`, `account`. Gateway và Account bản cũ khởi động được với Compose mới. Chưa thử Account bản cũ sau khi bản mới đã cập nhật schema database, nên ưu tiên sửa tiến. `main` của repo vẫn giữ code mới: lần merge kế tiếp vào repo đó sẽ deploy lại nó, nên quay lại lâu thì Revert PR.

## 6. Deploy lại sáu service còn lại bằng tag đang chạy

Mục đích là để chúng nhận user Eureka và Redis mới. Không cần code mới.

```bash
tag() { ssh "$1" 'cat ~/pps/tags.env' | grep "^TAG_$2=" | cut -d= -f2; }
redeploy booking            "$(tag m1d BOOKING)"
redeploy search             "$(tag m1d SEARCH)"
redeploy catalogue          "$(tag m1d CATALOGUE)"
redeploy rating             "$(tag m1d RATING)"
redeploy event-notification "$(tag m2d EVENT_NOTIFICATION)"
redeploy pms-integration    "$(tag m2d PMS_INTEGRATION)"
```

**Kiểm (bắt buộc trước bước 7 và 8):** phải có đủ **10 dòng**, dòng nào cũng là `eureka-<tên service>`. Lệnh chỉ in tên user, không in mật khẩu.

```bash
for h in m1d m2d; do ssh $h 'for c in $(docker ps --format "{{.Names}}" | grep -E "^pps-m[12]-"); do
  echo "$c $(docker inspect -f "{{range .Config.Env}}{{println .}}{{end}}" $c | grep -oE "^EUREKA_URLS=http://[^:]+" | cut -d/ -f3)"; done'; done
```

Dòng nào còn hiện user dùng chung cũ thì deploy lại service đó. Bỏ sót một service: khoảng 90 giây sau bước 8 nó biến mất khỏi Eureka, dù container vẫn `healthy`.

Các service chưa merge code I01 sẽ trả `401` khi gọi qua Gateway mới. Điều này bình thường.

**Quay lại:** `redeploy` lại đúng tag đó sau khi sửa biến.

## 7. Tắt user `default` trên bốn Redis của Máy 6

Có khoảng 3 giây `503` với người đang đăng nhập.

```bash
git switch main && git pull
ssh m6 'cd /opt/pps/m6 && cp compose.yaml compose.yaml.bak-i01 && cp -p .env .env.bak-i01'
scripts/build-env.sh m6                                   # phải in complete
scp machines/m6/compose.yaml m6:/opt/pps/m6/compose.yaml
scp .secrets/env-m6 m6:/opt/pps/m6/.env
ssh m6 'cd /opt/pps/m6 && chmod 600 .env && docker compose config --quiet && echo valid'
ssh m6 'cd /opt/pps/m6 && docker compose up -d redis-account-routing redis-revocation redis-search-cache redis-booking-routing'
```

Chỉ bật lại đúng bốn Redis này. **Không** chạy `docker compose down -v`: lệnh đó xóa dữ liệu.

**Kiểm:** chờ 15 giây cho health check, rồi:

```bash
ssh m6 'cd /opt/pps/m6 && docker compose ps | grep redis'  # bốn dòng healthy
scripts/check-m6.sh m1                                     # mọi dòng OK, có "default off" ở 6381 tới 6384
```

Sau đó đăng nhập, đăng xuất lại một lần trên `app-pp`.

**Quay lại:**

```bash
ssh m6 'cd /opt/pps/m6 && cp compose.yaml.bak-i01 compose.yaml && cp -p .env.bak-i01 .env &&
  docker compose up -d redis-account-routing redis-revocation redis-search-cache redis-booking-routing'
scripts/create-redis-users.sh m6     # chạy ngay, vì service đã dùng user mới
```

## 8. Tắt user Eureka dùng chung cũ

Chỉ làm khi bước 6 đã đủ 10 dòng. Sau bước này, revert `pps-deploy` không còn chạy được nếu chưa trả lại mật khẩu cũ.

```bash
sed -i.bak-i01-b8 's/^EUREKA_PASSWORD=.*/EUREKA_PASSWORD=/' .secrets/m4.env .secrets/env-m1 .secrets/env-m2 .secrets/env-m4
for m in 1 2 4; do gh secret set ENV_M$m -R $D < .secrets/env-m$m; done
redeploy discovery "$(ssh m4 'sudo cat /home/deploy/pps/tags.env' | grep '^TAG_DISCOVERY=' | cut -d= -f2)"
```

**Kiểm:** chờ 2 phút rồi chạy `eureka_list`: số lượng như bước 4, không còn `GATEWAY-SERVICE`. Sau đó thử user dùng chung cũ, phải in `401` **hai lần**:

```bash
U=$(grep '^EUREKA_USERNAME=' ../../.local/bak-i01/env-m4 | cut -d= -f2-)
P=$(grep '^EUREKA_PASSWORD=' ../../.local/bak-i01/env-m4 | cut -d= -f2-)
[ -n "$U" ] && [ -n "$P" ] || echo "THIẾU user cũ: sai thư mục hoặc không có bak-i01, kết quả 401 bên dưới không có nghĩa"
for p in 18771 18772; do printf 'user = "%s:%s"\n' "$U" "$P" |
  curl -s -o /dev/null -w '%{http_code}\n' -K - "http://localhost:$p/eureka/apps"; done
```

**Quay lại:** chép các file `.bak-i01-b8` về tên cũ, chạy lại `gh secret set` ở trên, rồi `redeploy discovery` với cùng tag.

## 9. Kết thúc

- [ ] `scripts/status.sh`: mọi container `healthy`.
- [ ] Báo squad được merge lại. Lúc này mới merge 6 PR security filter. Catalogue #4, Booking #5, Search #5 của Hải chờ thêm: `pps-deploy` #26 gỡ xung đột và merge, `ENV_M1`, `ENV_M2` có biến mới.
- [ ] Cập nhật env pool với các biến mới.
- [ ] Theo dõi 24 giờ, rồi xóa `compose.yaml.bak-i01`, `.env.bak-i01` trên Máy 6 và các bản sao trên laptop.
- [ ] Mở PR nhỏ xóa `EUREKA_USERNAME`, `EUREKA_PASSWORD` khỏi `machines/m1`, `m2`, `m4`: cả `env.example`, hai dòng `EUREKA_*` trong `machines/m4/compose.yaml`, và vòng kiểm "EUREKA_USERNAME must be a required name" trong `tests/scripts-smoke.sh` (thiếu một chỗ thì CI đỏ).

**`pps-deploy` #26 (shard của Catalogue, Booking, Search):** xung đột với #27 ở `machines/m1/compose.yaml` và `machines/m2/compose.yaml`. Khi giải quyết xung đột phải giữ các dòng `rediss://pp-account`, `rediss://pp-search`, `rediss://pp-booking` và `EUREKA_URLS` riêng của từng service. Nếu lấy lại `rediss://default` thì sau bước 7 service không vào được Redis.

## Phụ lục: GitHub secrets của `pps-deploy`

Không có secret tên mới. Chỉ nội dung của `ENV_M1` tới `ENV_M4` thay đổi. `ENV_M5`, `DEPLOY_SSH_*`, `GHCR_READ_*` giữ nguyên. Máy 6 không có secret trên GitHub, chép tay ở bước 7.

| Secret | Biến mới so với `main` | Tự sinh hay điền tay |
|---|---|---|
| `ENV_M1` | `EUREKA_{ACCOUNT,BOOKING,SEARCH,CATALOGUE,RATING}_PASSWORD` | Tự (`gen-secrets.sh m4`) |
| | `PP_ACCOUNT_ROUTE_HMAC_KEY`, `GATEWAY_SERVICE_SECRET_{ACCOUNT,RATING,SEARCH}` | Tự (`gen-app-keys.sh`) |
| | `PP_DB_ACCOUNT_{VN,TH}_{APP,MIGRATION}_PASSWORD` | Tự (lấy từ `.secrets/m6.env`) |
| | `PP_FE_ORIGIN`, `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `PP_SEED_OWNER_PASSWORD` | Điền tay |
| `ENV_M2` | Như `ENV_M1`, nhưng `EUREKA_EVENT_NOTIFICATION_PASSWORD`, `EUREKA_PMS_INTEGRATION_PASSWORD` thay cho `CATALOGUE`, `RATING`, và `GATEWAY_SERVICE_SECRET_PMS_INTEGRATION` thay cho `RATING` | Như trên |
| `ENV_M3` | `PP_API_BASE_URL` | Có sẵn giá trị |
| | `GOOGLE_CLIENT_ID`, `R2_ROOM_IMAGES_PUBLIC_URL`, `R2_PROVIDER_LOGOS_PUBLIC_URL` | Điền tay |
| `ENV_M4` | `EUREKA_<SERVICE>_PASSWORD` của cả 7 service, `EUREKA_PP_GATEWAY_PASSWORD`, `EUREKA_PEER_PASSWORD` | Tự (`gen-secrets.sh m4`) |
| | `GATEWAY_SERVICE_SECRET_{ACCOUNT,RATING,SEARCH,PMS_INTEGRATION}` | Tự (`gen-app-keys.sh`) |
| | `EUREKA_CP_PASSWORD` | Để trống |
| Máy 6, `.env` | Không có biến mới; bỏ `REVOCATION_REDIS_PASSWORD` | Tự (`build-env.sh m6`) |

## Migration

Flyway tự chạy khi Account khởi động: `global` V1 → V6 (V3: danh sách mọi nước; V6: bảng `publish_mark`), `shard` V1 → V3 (V2: cột `activation_token.purpose`). ERD chưa vẽ `publish_mark` và cột `purpose`.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/06-rollout/01-config-and-secrets|Cấu hình và secret]]
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/06-rollout/03-verify-on-main|Kiểm trên main]]
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/06-rollout/04-rollback|Rollback]]
