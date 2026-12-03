---
id: PLAN-M2-02
tags: [planning, milestone-2, backlog, user-story, pps]
aliases: [PLAN-M2-02 User Stories, M2 User Stories]
---
# 📋 PLAN-M2-02 User Stories

> [!abstract] Tóm tắt
> Toàn bộ 67 User Story của Milestone 2, nhóm theo 14 Epic. Mỗi US có issue trên board (sub-issue của Epic), requirement ID, wave ưu tiên (W1 Simplex và nền móng, W2 Medium, W3 Ultimo; 🎁 là bonus) và acceptance criteria. Nội dung US viết tiếng Anh, giống hệt issue trên board.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/00-index|🏠 PLAN-M2-02]] · [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/01-overview|Overview]]

## 📑 Mục lục

| # | Epic |
|---|---|
| 1 | [[#1. M2-01 API Gateway]] |
| 2 | [[#2. M2-02 Account Service]] |
| 3 | [[#3. M2-03 i18n (en / vi / th) on the web app]] |
| 4 | [[#4. M2-04 PMS Integration Service]] |
| 5 | [[#5. M2-05 Room Catalogue Service]] |
| 6 | [[#6. M2-06 Search Service]] |
| 7 | [[#7. M2-07 Booking Service (Reservation + Payment/Escrow)]] |
| 8 | [[#8. M2-08 Rating Service]] |
| 9 | [[#9. M2-09 Event Notification Service]] |
| 10 | [[#10. M2-10 Discovery Service]] |
| 11 | [[#11. M2-11 Web app foundation and headless components]] |
| 12 | [[#12. M2-12 Deployment (PLAN-M2-01 stages GD0 to GD7)]] |
| 13 | [[#13. M2-13 Seed data and partner integration tests]] |
| 14 | [[#14. M2-14 M2 report, GitHub statistics and contribution]] |

## 1. M2-01 API Gateway

Epic [#145](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/145) · Owner: **Luong Chi Bach** · Design: D07, D08

Single REST entry for the web app and CP: routing, identity check, rate limit, breakers.

| US | Issue | User story | Requirement | Wave | Acceptance criteria |
|---|---|---|---|---|---|
| M2-01.1 | [#159](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/159) | **Route portal API calls through the Gateway**<br>As a provider, I want every web-app call to go through one Gateway that finds a live service instance, so that services stay private and can scale. | BE-U05, BE-U07 | W1 | • Routes to Account, Catalogue, Booking, Rating, PMS Integration as in D08<br>• Instances resolved through Discovery<br>• No route to a service without a REST API in D08 |
| M2-01.2 | [#160](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/160) | **Check JWE and revoked tokens at the Gateway**<br>As a provider, I want requests with an invalid, expired or revoked token to be rejected before they reach a service, so that stolen or logged-out sessions cannot be used. | PP-LOGIN-M03, PP-LOGIN-M04, BE-U05 | W2 | • JWE checked on every protected route<br>• Reads revoked:* from Token Revocation Store only<br>• 503 AUTH_STATE_UNAVAILABLE when the store does not answer |
| M2-01.3 | [#161](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/161) | **Partner key for CP REST calls**<br>As a Customer Portal (CP), I want to call the city list and booking status APIs with my partner key, so that only the partner team can use them. | INT-M03, PP-API-01, PP-API-09 | W1 | • Missing or wrong key returns 401<br>• Key stored as a secret, not in the repository |
| M2-01.4 | [#162](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/162) | **Rate limit by IP, partner key and provider**<br>As a provider, I want the portal to stay responsive when one client sends too many requests, so that one client cannot slow down everyone. | BE-U04 | W3 | • In-memory limits per IP, partner key and providerId<br>• 429 with Retry-After when exceeded<br>• Limits match the API contract |
| M2-01.5 | [#163](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/163) | **Per-instance circuit breakers and single retry**<br>As a provider, I want login and booking to keep working when one instance fails, so that I do not see errors during a failover. | BE-U07, BE-U08, PP-LOGIN-U06, PP-BOOK-U01 | W3 | • One breaker per Account and Booking instance<br>• Retry once on another instance only when the request surely did not arrive<br>• 503 at once when no instance is healthy<br>• Failover drill recorded (PLAN-M2-01 T-list) |

## 2. M2-02 Account Service

Epic [#146](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/146) · Owner: **Luong Chi Bach** · Design: D04 cluster A, D05, D07, D08, D19

Provider registration, login, sessions, SSO, profile and logo, account sharding.

| US | Issue | User story | Requirement | Wave | Acceptance criteria |
|---|---|---|---|---|---|
| M2-02.1 | [#164](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/164) | **Register with email and password**<br>As a provider, I want to register with email, phone, country of residence, company name, address and password, so that I can use the portal. | PP-REG-S01, PP-REG-S02, PP-REG-S04, PP-REG-M01, PP-REG-M02, PP-REG-M03 | W1 | • All fields required; country of residence is a select list<br>• Duplicate email rejected<br>• Password, email and phone rules checked on client and server |
| M2-02.2 | [#165](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/165) | **Activate the account by email**<br>As a provider, I want to receive an activation email, so that I can log in only after activation. | PP-REG-S03 | W1 | • Activation link with expiry sent through SMTP<br>• Password login refused before activation |
| M2-02.3 | [#166](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/166) | **Log in with email or phone and get a JWE**<br>As a provider, I want to log in with my email or phone number and password, so that I can manage my property. | PP-LOGIN-S01, PP-LOGIN-M01 | W1 | • Phone login uses the country code<br>• Account Service is the only JWE issuer<br>• Identity (user ID, role) is encrypted in the token |
| M2-02.4 | [#167](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/167) | **Lock the account after 5 failed logins in 60 seconds**<br>As a provider, I want my account to be locked after repeated wrong passwords, so that nobody can guess my password. | PP-LOGIN-M02 | W2 | • Email and phone attempts share one counter<br>• Lock time and recovery policy recorded and shown |
| M2-02.5 | [#168](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/168) | **Log out and revoke the token**<br>As a provider, I want to log out so my token stops working, so that my session is safe on a shared computer. | PP-LOGIN-M03, PP-LOGIN-M04 | W2 | • Logout writes the token to the separate Redis revocation store<br>• Revoked or expired token refused |
| M2-02.6 | [#169](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/169) | **Short access token and long refresh token**<br>As a provider, I want my session to renew without typing my password again, so that I stay logged in safely. | PP-LOGIN-U02 | W3 | • Short-lived access token, long-lived refresh token for local and SSO sessions<br>• Reused refresh token revokes the session |
| M2-02.7 | [#170](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/170) | **Register and log in with Google SSO**<br>As a provider, I want to register and log in with Google, so that I do not need another password. | PP-REG-U01, PP-REG-U02, PP-LOGIN-U01 | W3 | • Missing required fields asked after SSO<br>• SSO accounts have no password login<br>• App JWE issued after SSO |
| M2-02.8 | [#171](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/171) | **Account shards and email to shard routing**<br>As a developer, I want accounts stored in the right shard and logins routed straight to it, so that login does not scan every shard. | PP-REG-U03, PP-LOGIN-U03, PP-LOGIN-U04, BE-M07 | W3 | • Shard key as decided in D05<br>• Redis email -> shard map, used only for routing<br>• Cache miss handled as in D14 WT-02 |
| M2-02.9 | [#172](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/172) | **View and edit my profile**<br>As a provider, I want to view and edit my contact details and country of residence, so that my information stays correct. | PP-PROFILE-S01, PP-PROFILE-U01 | W1 | • Same validation as registration<br>• Saved values shown on next read from the right shard |
| M2-02.10 | [#173](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/173) | **Upload a logo that is resized and compressed**<br>As a provider, I want to upload my logo and see it resized, so that my brand shows in search results. | PP-PROFILE-M01 | W2 | • Logo stored in R2 bucket pp-provider-logos as WebP 256x256<br>• Only the object key is stored in PostgreSQL<br>• Flow as in D19 |
| M2-02.11 | [#174](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/174) | **Move the account when the shard key changes**<br>As a provider, I want to change details that move my account to another shard, so that I can still log in and see my profile. | PP-PROFILE-U02 | W3 | • Whole account record moved<br>• Email and phone login still work after the move (D14 WT-03) |
| M2-02.12 | [#175](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/175) | **Publish provider snapshots to Kafka**<br>As a developer, I want provider changes published as ProviderChanged events, so that Search, Booking, Event Notification and PMS Integration stay in sync. | BE-U02 | W1 | • Event schema as in the Kafka message catalog, includes logoObjectKey<br>• Published through an outbox |

## 3. M2-03 i18n (en / vi / th) on the web app

Epic [#147](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/147) · Owner: **Luong Chi Bach** · Design: D09 F11 (design by Tran Dinh Hai, PR #125)

Every page of the web app is available in English, Vietnamese and Thai.

| US | Issue | User story | Requirement | Wave | Acceptance criteria |
|---|---|---|---|---|---|
| M2-03.1 | [#176](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/176) | **Language in the URL and a language switcher**<br>As a provider, I want to pick English, Vietnamese or Thai and keep it in the URL, so that I can share a link in my language. | D09 F11 | W1 | • Routes prefixed with /en, /vi, /th<br>• Switcher keeps the current page<br>• Default language when the prefix is missing |
| M2-03.2 | [#177](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/177) | **Translate every page with locale message files**<br>As a provider, I want all labels, messages, dates and prices in my language, so that the portal is easy to use. | D09 F11 | W2 | • en.ts, vi.ts, th.ts with the same keys<br>• No hard-coded label left in components<br>• Dates and currency formatted per locale |

## 4. M2-04 PMS Integration Service

Epic [#148](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/148) · Owner: **Tran Nhat Minh + Tran Dinh Hai** · Design: D11, D18, pms-master contract

PMS subscription and room sharing with the Shared PMS, bookings from partner platforms.

| US | Issue | User story | Requirement | Wave | Acceptance criteria |
|---|---|---|---|---|---|
| M2-04.1 | [#178](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/178) | **Buy the PMS subscription (200 USD per year)**<br>As a provider, I want to pay 200 USD per year for the PMS package, so that my rooms can be booked from partner platforms. | PP-PMS-S01 | W1 | • Payment through the PayPal sandbox<br>• Subscription period stored and shown |
| M2-04.2 | [#179](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/179) | **Keep provider, branch and listing replicas**<br>As a developer, I want PMS Integration to keep its own copies of provider, branch and listing data from Kafka, so that it can publish without calling other services. | BE-U02, D18-7 | W1 | • Consumes ProviderChanged and catalogue events<br>• Replicas rebuilt from events |
| M2-04.3 | [#180](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/180) | **Share a room with the Shared PMS**<br>As a provider, I want to mark a room as shared and have it published or withdrawn on the Shared PMS, so that partner platforms can see it. | PP-PMS-S02, BE-U09 | W2 | • Publish and withdraw over Kafka as in the pms-master contract<br>• Only while the subscription is active |
| M2-04.4 | [#181](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/181) | **Forward partner bookings to Booking and return outcomes**<br>As a partner platform, I want my quote, create and cancel requests for a shared room handled by the provider, so that guests on other platforms can book. | INT-U01, INT-U02, INT-U03, BE-U09 | W2 | • Three request / response pairs with Booking<br>• Correlation ID and resend as in D06<br>• Outcome sent back to the Shared PMS |
| M2-04.5 | [#182](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/182) | **Block PMS operations when the subscription has expired**<br>As a provider, I want partner operations stopped when my subscription ends, so that the rule of the PMS package holds. | PP-PMS-S02 | W3 | • Expired subscription withdraws shared rooms<br>• Partner requests refused with a clear reason |

## 5. M2-05 Room Catalogue Service

Epic [#149](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/149) · Owner: **Tran Nhat Minh** · Design: D20, D04 cluster B, D19

Branches, room listings, images, amenities and discount packages.

| US | Issue | User story | Requirement | Wave | Acceptance criteria |
|---|---|---|---|---|---|
| M2-05.1 | [#183](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/183) | **Create branches in Vietnam and Thailand**<br>As a provider, I want to create several branches, each at one address, so that I can list rooms per location. | PP-ROOM-S01 | W1 | • City and country from the squad sub-region only (VN, TH)<br>• Branch events published to Kafka |
| M2-05.2 | [#184](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/184) | **Create room listings with a quantity**<br>As a provider, I want to create a room listing with a quantity for a branch, so that guests can book it. | PP-ROOM-S02 | W1 | • One listing = one room type with a quantity<br>• Listing events published to Kafka |
| M2-05.3 | [#185](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/185) | **List, view and update rooms and availability**<br>As a provider, I want to see my rooms and update their details and availability, so that my listings stay correct. | PP-ROOM-S03 | W1 | • List and detail pages<br>• Only the owner can edit |
| M2-05.4 | [#186](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/186) | **Archive a room**<br>As a provider, I want to delete a room without losing its history, so that past bookings still make sense. | PP-ROOM-S04 | W1 | • Record moved to the archive table, ID and references kept<br>• Blocked while active bookings exist<br>• Search and PMS told to remove it |
| M2-05.5 | [#187](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/187) | **Upload several images per room**<br>As a provider, I want to upload several images for each room, so that guests see what they book. | PP-ROOM-S05 | W1 | • Images in R2 bucket pp-room-images, WebP 1600 px plus 400 px thumbnail<br>• Images returned with room details<br>• Flow as in D19 |
| M2-05.6 | [#188](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/188) | **Set amenities and provider type**<br>As a provider, I want to assign the fixed amenities and my provider type, so that guests can filter by them. | PP-ROOM-S06, PP-ROOM-M01 | W2 | • Amenities: Free Wifi, Kitchen, Washing Machine, Pets Allowed<br>• Types: Resort, Hotel, Motel/Hostel, Home Stay<br>• No free-text tags |
| M2-05.7 | [#189](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/189) | **Define discount packages for Premium guests**<br>As a front-desk staff, I want to define discount packages and choose one per room listing, so that Premium guests get a better price. | PP-DISCOUNT-S01 | W2 | • Several packages per provider<br>• Policy valid until the programme ends |
| M2-05.8 | [#190](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/190) | **City list API for CP**<br>As a Customer Portal (CP), I want to get the list of supported cities, so that my search form offers the same cities. | PP-API-01 | W1 | • REST through the Gateway with partner key<br>• Matches the API contract |

## 6. M2-06 Search Service

Epic [#150](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/150) · Owner: **Tran Nhat Minh** · Design: D05 section 7, D06, CL-02, CL-04

Provider and room search for CP over Kafka, FTS bonus, shard-aware reads.

| US | Issue | User story | Requirement | Wave | Acceptance criteria |
|---|---|---|---|---|---|
| M2-06.1 | [#191](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/191) | **Search providers by keyword, city and type over Kafka**<br>As a Customer Portal (CP), I want to send a search request on Kafka and get the matching providers on a response topic, so that my guests can find rooms. | PP-SEARCH-S01, PP-SEARCH-U02, PP-ROOM-U02 | W1 | • Name contains keyword, city and provider type filters<br>• Response correlated with the request<br>• Works whether CP is a monolith or microservices |
| M2-06.2 | [#192](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/192) | **Return provider summary and details**<br>As a Customer Portal (CP), I want provider summary and details with rating and room types, so that I can show a provider page. | PP-SEARCH-S02 | W1 | • Only the fields in the API contract<br>• No private provider data exposed |
| M2-06.3 | [#193](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/193) | **Return available listings of a provider with images**<br>As a Customer Portal (CP), I want the available rooms of one provider with name, quantity, price per night and image, so that guests can choose a room. | PP-SEARCH-S03 | W1 | • Image as a public R2 URL or object key per contract<br>• Availability from the inventory snapshot |
| M2-06.4 | [#194](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/194) | **Full-text search with OR semantics (bonus)**<br>As a Customer Portal (CP), I want to search many fields with one text such as 'Single Bed Free WiFi Homestay', so that guests find rooms in one step. | PP-SEARCH-M01 | W3 🎁 | • Elasticsearch for ANY, PostgreSQL fallback<br>• Combined with room and service filters using OR<br>• Labelled as bonus in the report |
| M2-06.5 | [#195](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/195) | **Lazy load results with a cursor**<br>As a Customer Portal (CP), I want results in pages with a cursor, so that large result sets load fast. | PP-SEARCH-M02 | W2 | • Keyset cursor in request and response |
| M2-06.6 | [#196](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/196) | **Shard-aware search and cache**<br>As a developer, I want search to read only the shards for the requested country and use the cache, so that search stays fast. | PP-SEARCH-U01, BE-M08 | W3 | • Shards per country (vn, th)<br>• Cache by city version<br>• Fallback sequence as in D14 S4 |
| M2-06.7 | [#197](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/197) | **Build read models from Kafka snapshots**<br>As a developer, I want Search to keep provider, listing, inventory and rating read models from events, so that it never calls other services at query time. | BE-U02, BE-U03 | W1 | • Index rebuildable from PostgreSQL<br>• Consumers idempotent |

## 7. M2-07 Booking Service (Reservation + Payment/Escrow)

Epic [#151](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/151) · Owner: **Tran Nhat Minh** · Design: D10, D04 cluster C, D14 S1, S3

Bookings from CP and PMS, front-desk approval, inventory, escrow bonus, standby instance.

| US | Issue | User story | Requirement | Wave | Acceptance criteria |
|---|---|---|---|---|---|
| M2-07.1 | [#198](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/198) | **Create a booking from CP over Kafka**<br>As a Customer Portal (CP), I want to send quote, eligibility and create booking requests over Kafka, so that guests can book a room. | PP-BOOK-S01 | W1 | • Guests and members stored with the reservation<br>• Response on the reply topic with correlation ID |
| M2-07.2 | [#199](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/199) | **Hold rooms until the front desk decides**<br>As a provider, I want requested rooms held without expiry until approval, so that rooms are not double booked. | PP-BOOK-S02 | W1 | • Rooms requested <= adults + children<br>• Inventory snapshot sent to Search and Catalogue |
| M2-07.3 | [#200](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/200) | **Approve, reject, cancel and archive bookings**<br>As a front-desk staff, I want to see pending bookings first and approve, reject, cancel or archive them, so that I can run my front desk. | PP-ROOM-M02, PP-MONEY-S01 | W1 | • Workflow lists with newest pending first<br>• Only front desk can approve<br>• CP notified of each decision |
| M2-07.4 | [#201](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/201) | **Report outcome and refund status to CP**<br>As a Customer Portal (CP), I want the confirmation, cancellation and refund status of each booking, so that guests see the real state. | PP-MONEY-M03 | W2 | • Cancelled booking and refund status kept apart<br>• Failure reason sent when a payment step fails |
| M2-07.5 | [#202](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/202) | **Escrow payment with PayPal sandbox (bonus)**<br>As a Customer Portal (CP), I want guest money held in escrow and released or refunded by the agreed rules, so that both sides are protected. | PP-MONEY-U01 | W3 🎁 | • Five escrow operations as in D10 and the API contract<br>• Labelled as bonus in the report |
| M2-07.6 | [#203](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/203) | **Apply the Premium discount to a booking**<br>As a Customer Portal (CP), I want the selected room discount applied when the guest is Premium, so that the price matches the policy. | PP-DISCOUNT-S02 | W2 | • Membership from CP, discount snapshot stored with the booking<br>• Calculation and timing documented |
| M2-07.7 | [#204](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/204) | **Standby Booking instance and shards**<br>As a developer, I want a second Booking instance that takes over automatically, with bookings stored by shard, so that booking keeps working when one instance fails. | PP-BOOK-U01, BE-M07 | W3 | • Shared Kafka consumer group and stores<br>• Failover from web app and CP tested (D14 S3)<br>• Outbox for events |
| M2-07.8 | [#205](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/205) | **Booking status API for CP**<br>As a Customer Portal (CP), I want to read the status of a booking by REST, so that I can recover after missing a message. | PP-API-09 | W2 | • Through the Gateway with partner key<br>• Matches the API contract |

## 8. M2-08 Rating Service

Epic [#152](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/152) · Owner: **Tran Dinh Hai** · Design: D04 cluster C, D06

Rating statistics from CP shown to the provider, rating summary for Search.

| US | Issue | User story | Requirement | Wave | Acceptance criteria |
|---|---|---|---|---|---|
| M2-08.1 | [#206](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/206) | **Show overall rating and comments**<br>As a provider, I want to see my overall rating and guest comments from CP, so that I know how guests see me. | PP-RATING-S01 | W1 | • Overall 1-5 and comments for the selected provider |
| M2-08.2 | [#207](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/207) | **Show sub-category statistics**<br>As a provider, I want to see Service, Friendliness and Room ratings with counts and percentages per feedback choice, so that I know what to improve. | PP-RATING-M01 | W2 | • Charts or tables per sub-category |
| M2-08.3 | [#208](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/208) | **Request rating statistics on demand and resend on failure**<br>As a developer, I want rating statistics requested from CP over Kafka and resent when the request fails, so that the page always gets data. | PP-RATING-U01, PP-RATING-U02 | W3 | • Request / response with correlation ID<br>• Resend per the integration policy |
| M2-08.4 | [#209](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/209) | **Publish rating summary to Search**<br>As a developer, I want a rating summary event for each provider, so that search results show ratings. | BE-U02, PP-SEARCH-S02 | W1 | • Event in the Kafka message catalog |

## 9. M2-09 Event Notification Service

Epic [#153](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/153) · Owner: **Tran Dinh Hai** · Design: D04 cluster C, D06, D14 WT-06

Top providers for favourited events and event notifications to CP (bonus).

| US | Issue | User story | Requirement | Wave | Acceptance criteria |
|---|---|---|---|---|---|
| M2-09.1 | [#210](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/210) | **Use agreed event and city data from CP**<br>As a developer, I want event and city data taken from CP as agreed, so that PP does not manage events or favourites. | PP-EVENT-S01 | W1 | • Consumes CP event data only |
| M2-09.2 | [#211](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/211) | **Return the two top-rated providers of a city**<br>As a Customer Portal (CP), I want the two best-rated providers in the city of a favourited event with price, logo URL, type, name and rating, so that I can suggest places to stay. | PP-EVENT-S02 | W1 | • Data from Search and Account snapshots<br>• Fields as in the API contract |
| M2-09.3 | [#212](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/212) | **Publish event notifications to the CP topic (bonus)**<br>As a Customer Portal (CP), I want event, place and top-two providers published on my Kafka topic, so that guests get a suggestion. | PP-EVENT-U01 | W3 🎁 | • Topic created by CP<br>• Labelled as bonus in the report |
| M2-09.4 | [#213](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/213) | **Schedule notifications for favourites (bonus)**<br>As a Customer Portal (CP), I want notifications sent at once for ongoing events and earlier for favourites within two months, so that guests are told in time. | PP-EVENT-U02 | W3 🎁 | • Schedule stored and replayed after restart (D14 WT-06) |

## 10. M2-10 Discovery Service

Epic [#154](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/154) · Owner: **Tran Dinh Hai** · Design: D07 section 4, D08 L2

Service registry with credentials so the Gateway finds live instances.

| US | Issue | User story | Requirement | Wave | Acceptance criteria |
|---|---|---|---|---|---|
| M2-10.1 | [#214](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/214) | **Run two Discovery instances with credentials**<br>As a developer, I want two Discovery instances where each service registers with its own credential, so that a fake service cannot join. | BE-U06 | W1 | • One credential per service, stored as a secret |
| M2-10.2 | [#215](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/215) | **Register, heartbeat and resolve instances**<br>As a developer, I want all seven services to register and send heartbeats, and the Gateway to resolve live instances, so that dead instances are skipped. | BE-U05, BE-U07 | W1 | • Dead instance removed after missed heartbeats<br>• Gateway uses the live list |

## 11. M2-11 Web app foundation and headless components

Epic [#155](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/155) · Owner: **[CẦN ĐIỀN]** · Design: D09, D12, D13

Shared shell, routing, auth guard, API client and headless components used by every feature page.

| US | Issue | User story | Requirement | Wave | Acceptance criteria |
|---|---|---|---|---|---|
| M2-11.1 | [#216](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/216) | **App shell, routing and auth guard**<br>As a provider, I want a consistent layout with navigation and protected pages, so that I always know where I am. | FE-L01, FE-L05, FE-M03 | W1 | • Responsive for mobile and desktop<br>• Redirect to login when the token is missing |
| M2-11.2 | [#217](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/217) | **API client and state layer**<br>As a developer, I want one API service layer with token refresh and error handling, so that UI components never call the backend directly. | FE-L02, FE-L03, FE-L04 | W1 | • UI / hook / service / state layers as in D09 |
| M2-11.3 | [#218](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/218) | **Headless components and reusable UI**<br>As a developer, I want headless components for the shared UI elements and the two business components, so that behaviour is reused and only rendering changes. | FE-U01, FE-U02, FE-M01, FE-M02 | W2 | • Headless parts as in D12, D13<br>• Used by booking approval pages |
| M2-11.4 | [#219](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/219) | **Usability pass with Nielsen heuristics**<br>As a provider, I want clear feedback, error prevention and help across pages, so that the portal is easy to use. | M2 rubric UX/UI | W2 | • At least 8 heuristics checked and documented with screenshots |

## 12. M2-12 Deployment (PLAN-M2-01 stages GD0 to GD7)

Epic [#156](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/156) · Owner: **[CẦN ĐIỀN]** · Design: D15, PLAN-M2-01

Dockerised system on GCP following the PLAN-M2-01 roadmap; stages stay the source of truth.

| US | Issue | User story | Requirement | Wave | Acceptance criteria |
|---|---|---|---|---|---|
| M2-12.1 | [#220](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/220) | **Follow PLAN-M2-01 stages GD0 to GD7**<br>As a developer, I want the system deployed stage by stage on GCP as in PLAN-M2-01, so that the deployment rubric is met. | DEP-U01 - DEP-U06 | W1 | • Each stage closed with evidence in the PLAN-M2-01 roadmap<br>• Sub-tasks per stage created from the roadmap, not duplicated here |

## 13. M2-13 Seed data and partner integration tests

Epic [#157](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/157) · Owner: **[CẦN ĐIỀN]** · Design: API contract, D16

Initial data for testing core features and end-to-end checks with CP and the Shared PMS.

| US | Issue | User story | Requirement | Wave | Acceptance criteria |
|---|---|---|---|---|---|
| M2-13.1 | [#221](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/221) | **Seed data for every core feature**<br>As a lecturer, I want initial data in every service, so that I can test core features at once. | M2 submission: initial data | W1 | • Providers, branches, rooms, images, bookings, discounts for VN and TH<br>• Loaded by one script or migration |
| M2-13.2 | [#222](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/222) | **End-to-end checks with CP and the Shared PMS**<br>As a developer, I want the main flows tested with the real CP and Shared PMS, so that integration works at the interview. | INT-U01 - INT-U03, BE-U09 | W2 | • Search, booking, rating and PMS flows run end to end<br>• Results recorded |

## 14. M2-14 M2 report, GitHub statistics and contribution

Epic [#158](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/158) · Owner: **[CẦN ĐIỀN]** · Design: M2 overview

M2 deliverables: report, GitHub statistics per member, Contribution Declaration, presentation.

| US | Issue | User story | Requirement | Wave | Acceptance criteria |
|---|---|---|---|---|---|
| M2-14.1 | [#223](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/223) | **M2 report with GitHub statistics**<br>As a lecturer, I want a report with architecture, trade-offs and GitHub statistics of every member, so that I can grade the team. | M2 submission | W2 | • Two GitHub statistics, one per team<br>• Diagrams match the code |
| M2-14.2 | [#224](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/224) | **Contribution Declaration for Milestone 2**<br>As a lecturer, I want the M2 Contribution Declaration with evidence, so that contribution is clear. | TW-S09, TW-E01 | W2 | • Filled from minutes and GitHub only<br>• Service owners as in PLAN-M2-02 |
| M2-14.3 | [#225](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/225) | **Presentation and interview preparation**<br>As a lecturer, I want every member able to explain their service, architecture and deployment, so that the team passes the interview. | M2 rubric Presentation | W3 | • Squad presentation within 20 minutes<br>• Mock interview held |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/01-overview|PLAN-M2-02 Overview]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix|Traceability matrix D01]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS]]
