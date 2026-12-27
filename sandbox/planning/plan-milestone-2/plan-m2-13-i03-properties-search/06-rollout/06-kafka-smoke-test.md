---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, pps]
domain: I03
status: In Progress
created: 2026-12-23
updated: 2026-12-27
---
# 🧪 PLAN-M2-13 - Kiểm Kafka cho I03, I05, I06

> [!abstract] TL;DR
> Script đóng vai CP: gửi tin mẫu, in câu trả lời của PP. Dùng để tự kiểm khi CP chưa nối.
> Đã chạy ở laptop ngày 2026-12-23. Chưa chạy trên server.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/00-index|06-rollout]] · [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/05-release-all-domains|Phát hành I03 đến I06]]

> [!warning] Trước khi chạy trên server
> - Kafka dùng chung với CP: báo kênh squad. Sau khi CP nối thật thì không chạy `book`, `cancel`, `favorite` nữa.
> - `book` tạo một booking thật trong danh sách của `owner.vn`, tên khách `Smoke Test`. Kiểm xong thì chạy `cancel`.
> - Topic của CP đã có đủ. Topic của PP có sau khi chạy `create-topics.sh`.

## Lấy script

Chạy ở thư mục gốc `pps-provider-portal-master`. Lệnh cắt đoạn script ở cuối trang này ra file:

```bash
awk '/^# pps-smoke.sh$/{p=1} /^```$/{p=0} p' sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/06-kafka-smoke-test.md > pps-smoke.sh
smoke() { ssh m4 "cd /opt/pps/m4-shared && docker compose exec -T kafka bash -s $*" < pps-smoke.sh; }
```

File `pps-smoke.sh` chỉ để dùng tạm, đừng commit.

## Chạy và so kết quả

| # | Lệnh | Phải thấy | Kiểm |
|---|---|---|---|
| 1 | `smoke search VN-DAD` | Có `items` với provider mẫu. Trước S5-22 `items` rỗng, vì provider chưa có tên | S5-34, S5-35 |
| 2 | `smoke book` | `QUOTE`, `BOOKED <mã>`, `RESEND  same booking` | S5-43, S5-44 |
| 3 | Mở màn Bookings bằng `owner.vn` | Booking của khách `Smoke Test` ở Chờ duyệt | S5-41 |
| 4 | `smoke cancel <mã> <orderId> <customerId>` (lệnh 2 in sẵn) | `ESCROW_REFUND`, `PENDING`, `cancelledBy` là `CUSTOMER` | S5-45 |
| 5 | `smoke outcome <mã>`, sau vài giây | Hai dòng: `BOOKING_CANCELLED` với `PENDING`, rồi `FUNDS_UPDATED` với `SUCCEEDED` | S5-42, S5-45 |
| 6 | `smoke favorite` | `SENT <favoriteId>`; database có một dòng `SCHEDULED` (câu SQL dưới) | S5-51 |
| 7 | `smoke unfavorite <favoriteId> <eventId>` | Dòng đó biến mất | S5-51 |
| 8 | `smoke room` | Phòng mẫu `Pool Access Double` có `premiumDiscount` với `percentOff` là 15. Phòng khác: `smoke room <roomId> <providerId>` | S5-37, S5-40 |

Muốn thử lễ tân: chạy `book`, rồi bấm Duyệt trên màn thay cho lệnh 4. `outcome` phải in `BOOKING_CONFIRMED`.

Tiền hoàn ở lệnh 4, 5 là PayPal giả lập (TD-07), không có tiền thật.

Câu SQL chỉ đọc cho lệnh 6, 7, chạy trong pgAdmin ở database của Event Notification:

```sql
select status, due_at from event_favorite_schedule where favorite_id = '<favoriteId>';
```

## Khi không đúng

| Thấy | Xem |
|---|---|
| `NO ANSWER on ...` | Service có `healthy` không; `create-topics.sh` đã chạy chưa; log có `Outbox message ... not sent` không |
| `ROOM_NOT_FOUND` | Catalogue đã seed chưa, Booking đã nhận event phòng chưa |
| `INVALID_REQUEST` | Tin sai contract: xem bảng `message_quarantine` của service |

## Chạy ở laptop

```bash
docker exec -i -e BOOTSTRAP_SERVER=localhost:9092 <container kafka> bash -s book < pps-smoke.sh
```

## Script

```bash
# pps-smoke.sh
# Plays CP: sends sample messages to PP and prints the answers. Runs inside the kafka container.
set -u
BIN=/opt/kafka/bin; BS="${BOOTSTRAP_SERVER:-localhost:9090}"
uuid() { cat /proc/sys/kernel/random/uuid; }
day() { date -u -d "@$(( $(date +%s) + $1 * 86400 ))" +%F; }
now() { date -u +%FT%TZ; }
field() { sed -E "s/.*\"$1\":\"?([^\",}]*).*/\1/"; }

send() { # topic key type payload [replyTo] [correlationId]
  echo "$2|{\"messageId\":\"$(uuid)\",\"correlationId\":\"${6:-$(uuid)}\",\"type\":\"$3\",\"version\":1,\"source\":\"CP\",\"replyTo\":\"${5:-}\",\"attempt\":1,\"sentAt\":\"$(now)\",\"payload\":$4}" |
    "$BIN/kafka-console-producer.sh" --bootstrap-server "$BS" --topic "$1" \
      --property parse.key=true --property 'key.separator=|' >/dev/null 2>&1
}
find_in() { # topic text; reads the 3 partitions at the same time
  local p
  for p in 0 1 2; do
    "$BIN/kafka-console-consumer.sh" --bootstrap-server "$BS" --topic "$1" --partition "$p" --offset earliest \
      --timeout-ms 3000 2>/dev/null </dev/null | grep -F -- "$2" &
  done
  wait
}
ask() { # base-topic key type payload
  local id answer; id="$(uuid)"
  send "$1.request" "$2" "$3" "$4" "$1.response" "$id"
  for _ in 1 2 3 4; do
    answer="$(find_in "$1.response" "$id" | head -1)"
    [ -n "$answer" ] && { echo "$answer"; return 0; }
  done
  echo "NO ANSWER on $1.response: is the service healthy, did CP create the topic?" >&2; return 1
}

ROOM="${ROOM:-00000000-0000-4000-8000-120000000050}"   # demo room "Twin Ocean View", Da Nang
MEMBER='{"tier":"STANDARD","validUntil":null}'
case "${1:-}" in
search)
  CITY="${2:-VN-DAD}"
  ask rs.search.providers "$CITY" ProviderSearchRequest "{\"cityCode\":\"$CITY\",\"limit\":5}" ;;
room) # roomId providerId
  PROVIDER="${3:-00000000-0000-4000-8000-000000000101}"   # owner.vn
  answer="$(ask rs.search.rooms "$PROVIDER" RoomListingsRequest "{\"providerId\":\"$PROVIDER\",\"roomId\":\"${2:-00000000-0000-4000-8000-120000000120}\",\"checkIn\":\"$(day 20)\",\"checkOut\":\"$(day 23)\"}")" || exit 1
  echo "$answer" | grep -oE '"error":\{[^}]*|"premiumDiscount":(null|\{[^}]*\})' || echo "$answer" ;;
book)
  IN="$(day 20)"; OUT="$(day 23)"; ORDER="$(uuid)"; CUSTOMER="$(uuid)"
  STAY="\"roomId\":\"$ROOM\",\"checkIn\":\"$IN\",\"checkOut\":\"$OUT\",\"quantity\":1,\"membership\":$MEMBER"
  quote="$(ask rs.booking.quote "$ROOM" QuoteRequest "{$STAY}")" || exit 1
  QUOTE="$(echo "$quote" | field quoteId)"; TOTAL="$(echo "$quote" | grep -oE '"total":\{[^}]*\}' | cut -d: -f2-)"
  [ -n "$TOTAL" ] || { echo "$quote"; exit 1; }
  echo "QUOTE   $TOTAL"
  body="{\"orderId\":\"$ORDER\",\"quoteId\":\"$QUOTE\",$STAY,\"adults\":1,\"children\":0,\"customer\":{\"customerId\":\"$CUSTOMER\",\"fullName\":\"Smoke Test\",\"email\":\"smoke@example.test\",\"phone\":\"+84900000001\",\"countryCode\":\"VN\"},\"payment\":{\"mode\":\"ESCROW\",\"gateway\":\"PAYPAL\",\"reference\":\"SMOKE-1\",\"amount\":$TOTAL,\"status\":\"CAPTURED_HELD\",\"capturedAt\":\"$(now)\",\"payoutReceiver\":null}}"
  first="$(ask rs.booking.create "$ORDER" BookingRequest "$body")" || exit 1
  BOOKING="$(echo "$first" | field bookingId)"
  echo "$first" | grep -q '"status":"PENDING_APPROVAL"' || { echo "$first"; exit 1; }
  echo "BOOKED  $BOOKING"
  again="$(ask rs.booking.create "$ORDER" BookingRequest "$body")" || exit 1
  [ "$(echo "$again" | field bookingId)" = "$BOOKING" ] && echo "RESEND  same booking" || echo "WRONG   resend made another booking"
  echo "Cancel it later with: cancel $BOOKING $ORDER $CUSTOMER" ;;
cancel) # bookingId orderId customerId
  answer="$(ask rs.booking.cancel "$2" CancellationRequest "{\"bookingId\":\"$2\",\"orderId\":\"$3\",\"customerId\":\"$4\",\"reason\":\"Smoke test\"}")" || exit 1
  echo "$answer" | grep -oE '"error":\{[^}]*|"funds":\{[^}]*\}|"cancelledBy":"[^"]*"'
  echo "In a few seconds: outcome $2" ;;
outcome) # bookingId
  find_in rs.booking.outcome "$2" | while read -r line; do
    echo "$line" | grep -oE '"type": ?"(BOOKING_[A-Z]*|FUNDS_UPDATED)"|"movement": ?"[A-Z_]*"|"status": ?"(PENDING|SUCCEEDED|FAILED)"' | tr '\n' ' '; echo
  done ;;
favorite)
  FAVORITE="$(uuid)"; EVENT="$(uuid)"; D="$(day 90)"
  send rs.event.favorite "$EVENT" EventFavorite "{\"favoriteId\":\"$FAVORITE\",\"action\":\"ADDED\",\"event\":{\"eventId\":\"$EVENT\",\"name\":\"Smoke Test Event\",\"summary\":\"Test\",\"city\":{\"cityCode\":\"VN-DAD\",\"name\":\"Da Nang\",\"countryCode\":\"VN\",\"timeZone\":\"Asia/Ho_Chi_Minh\"},\"startDate\":\"$D\",\"endDate\":\"$D\"},\"favoritedAt\":\"$(now)\",\"searchLink\":\"https://example.test/search\"}"
  echo "SENT    $FAVORITE"; echo "Remove it later with: unfavorite $FAVORITE $EVENT" ;;
unfavorite) # favoriteId eventId
  D="$(day 90)"
  send rs.event.favorite "$3" EventFavorite "{\"favoriteId\":\"$2\",\"action\":\"REMOVED\",\"event\":{\"eventId\":\"$3\",\"name\":\"Smoke Test Event\",\"summary\":\"Test\",\"city\":{\"cityCode\":\"VN-DAD\",\"name\":\"Da Nang\",\"countryCode\":\"VN\",\"timeZone\":\"Asia/Ho_Chi_Minh\"},\"startDate\":\"$D\",\"endDate\":\"$D\"},\"favoritedAt\":\"$(now)\",\"searchLink\":\"https://example.test/search\"}"
  echo "REMOVED $2" ;;
*) echo "Use: search [cityCode] | room [roomId] [providerId] | book | outcome <bookingId> | cancel <bookingId> <orderId> <customerId> | favorite | unfavorite <favoriteId> <eventId>" ;;
esac
```

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/03-design/02-api-and-events|I05 API và sự kiện]]
