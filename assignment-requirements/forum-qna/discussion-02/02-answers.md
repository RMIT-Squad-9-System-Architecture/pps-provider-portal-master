---
tags: [forum-qna, pms, teamwork, deployment, pps]
aliases: [Discussion 02 Answers]
---
# 💬 Discussion 02 — Answers

> [!abstract] Tóm tắt
> Câu trả lời nguyên văn của giảng viên, sắp theo từng câu hỏi. Điểm chính: quốc gia = nơi có chỗ ở; mọi team của 2 squad phải kết nối PMS; được dùng mock app cho partner; biên bản stand-up/retro phải nằm trong cột GitHub Project; task phải quản lý trên GitHub Project; 5 máy là yêu cầu HD, 2 máy thì nhận điểm Deployment thấp hơn.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-02/00-index|🏠 Discussion 02]] · ← Prev [[assignment-requirements/forum-qna/discussion-02/01-question|Question]] · Next → [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Interpretation]]

> [!note] Ghi chú định dạng
> Chỉ sửa định dạng Markdown (dấu `**` bị lệch, thụt lề, tiêu đề câu hỏi); câu chữ giữ nguyên văn, kể cả lỗi chính tả. Câu hỏi được trích dạng blockquote ngay trên câu trả lời tương ứng. Câu hỏi B1 của Lam được giảng viên trả lời trong mục 1b (PMS).

Dear Hai and Lam,

Thank you for your questions, I believe many students share the same concerns with you. I would like to answer them as follows:

## 1. Requirement clarifications

### 1a. Countries and sub-regions

> **The brief states that each squad is assigned a sub-region (e.g., Southeast Asia, Western Europe) and must choose at least two countries to offer booking services.**
>
> **Is each country treated as a separate tenant? Do the countries share data, or is this purely a deployment concern?**

The requirements ask us to develop an app for booking rooms in different countries. You will take into account this fact to design your systems. As long as you can provide room bookings in two countries from your app, then the requirements are satisfied

> **Our system has at least three notions of "country": the user's country of residence, the phone number's country code, and the country where the accommodation is located. Which one does "at least two countries" refer to?**

The countries are where your team provides "room booking services", thus it is where the accommodation is located. Let's say you choose Vietnam and Malaysia, can your app offer room bookings in those two countries?

> **What is the purpose of the sub-region, and how should it affect our design? Could you explain this concept in more detail?**

The sub-region is to simplify your hosting and development. I limit the scope of each Squad to develop a regional room booking system, not an intercontinental one, which requires more consideration in designing UI, hosting, and architecture design.

### 1b. PMS

> **Who builds and operates the PMS? Will it be provided, or should two squads team up to build it? Is it compulsory to have 2 squads integrate with each other on the PMS so that we can get full scores?**

Two squad will team up to build it. It is compulsory to have all 4 teams in the 2 squads contribute to the development of the PMS. However, if you develop a PMS supporting the requested features on the data of the other squad, e.g., your user can see the rooms of other squads and successfully book it. The team that develops the feature will earn the grade.

> **This follows the PMS questions above. On 26 October you wrote: "This semester also includes an "Ultra HD" requirement involving collaboration across Squads. Squads will develop a shared Property Management System (PMS), allowing available rooms in one ecosystem to be visible to users in another."**
>
> **BE-U09 says "Communicate with other ecosystems through the Property Management System using a message broker such as Kafka." The Provider Portal SRS, section 2.9, says "The two integrating squads agree PMS fields, identifiers, authorized operations and implementation responsibility in their contract; shared technical integration requirements still apply."**
>
> **Does that mean our squad may decide which team connects to the PMS? In particular, if only the Provider Portal backend connects to the PMS through Kafka, does the Customer Portal's Ultimo backend still satisfy BE-U09, or must the Customer Portal backend also connect to the PMS through Kafka?**
>
> **Our current plan: in the Milestone 1 design, the Customer Portal does not connect to the PMS directly, and we keep BE-U09 as an open point until we hear from you.**

The PMS would **require every team in the participating Squads to contribute and connect to this PMS.** For example, the Customer Portal needs to get the rooms provided by the other Squad from your PMS; the Provider Portal team must publish a room created in its platform to the PMS, so the customers in both squads can access that room. If the feature is missing in any Portal System, the team owns that feature will not get the grade.

Given your plan, how does the Customer Portal retrieve the list of rooms from a different country provided by the other squad, if they do not connect to the PMS directly?

> **Does the PMS keep its own copy of room data, or does it only forward requests to the original Provider Portal?**

Since this is an Ultra HD feature, you need to develop review the PMS requirements and draft a plan first, then we can discuss your solution, but I will not give the answer. Just a reminder of the requirement: "**The two integrating squads agree PMS fields, identifiers, authorized operations and implementation responsibility in their contract; shared technical integration requirements still apply".**

> **If the partner squad does not finish the integration in time but we do, would our squad lose the bonus marks?**

Every squad has the option to build a mock application for simulating your partner squad system. In case the partner team cannot finish the integration on time, you should build that mock application to prove your system can send/receive data to/from your squad application, but the integration is not finished. In this case, your team will earn the point. However, if you have no mock application to demo the integration, you will get partial points on that feature.

> **For Milestone 1, how do we prove that the other squad agree to use the same PMS as us, sir?**

This will be another API contract that you develop with the other squad. Each of you keep a copy of your PMS contract in your repository.

## 2. Documentation

> **Are we required to set up Confluence? Our team currently keeps all documents in a shared master repository on GitHub. Is this acceptable?**

You are not required to setup Confluence. You can keep documents and note in your chosen platforms, **but the meeting minutes and retrospective meetings must be included in the corresponding column of your GitHub Project, NOT inside your GitHub repository (the code base) or any other platform**.

## 3. Architecture levels and assessment

> **a) The brief says backend and frontend levels can be chosen independently (e.g., Ultimo backend with Medium frontend). Our understanding is that mixing levels is not penalised, but any part below Ultimo cannot reach the Excellent band for its criteria. Is that correct?**

If you developed an extraordinary architecture on one side (e.g., backend), but a high-medium architecture on the other side, then the chance for Excellent band still exists.

> **b) If we design at Ultimo level in Milestone 1 but do not implement at Ultimo level in Milestone 2, would our already submitted M1 mark be affected?**

No, it won't be affected

> **c) For the Teamwork aspects, what evidence will you use to confirm the Ultimo level? For example, for "every task has a checkbox DoD including testing and review", we plan to use a checklist on each Board issue. However, we have no deployment tasks yet, and we currently assign tasks through Microsoft Teams. Would that count, or should we move all task management to the Board?**

You are required to communicate your Tasks through the GitHub Project, so me and the other team can see your progress easily. If every team store their task in a different platform, it would be harder to navigate. But if you have it all in one place, it is more convenient, e.g., link your GitHub Project task to the issue in GitHub repo.

> **d) In what form should we submit sprint retrospective evidence (meeting minutes, board screenshots, files in the repo, or something else)? For now we save the meeting minutes in the team's master repo, where we keep all the documents.**

You are required to store the Standup Meetings in the Documentation column. The Retrospective Meeting should be placed in another column next to the Documentation, you can name it "Retrospective Meeting". We will make the first example in your squad meeting this week.

## 4. DevOps/Deployment

> **Deployment requires a VPS or cloud platform, and most of these are paid. Does the course provide any resources (cloud credits such as AWS, GCP, etc. or a VPS)? If not, do you have any recommended platforms or approaches?**

You can host your microservices across different laptops, and use a tunneling tool like ngrok to make your PC accessible globally. It may not work within RMIT due to our proxy configuration.

You can also build the docker image of each microservice, api-gateway, or service discovery, and then your teammates can pull it to a machine and host it from there to test their microservices.

Unfortunately, I do not have funding to buy you the hosting machines this year yet. I will have some funding at the beginning of next year, but I don't know how long does it take to apply that funding for each Squad in the class. Therefore, if you would like to host on the cloud, maybe you can ask someone in the team to register a free-tier account for the moment.

> **DEP-U04 says "Use Machine 4 for Kafka, the API Gateway, and Service Discovery together. The two teams may share this machine." The Excellent level of the Milestone 2 Deployment rubric says "Kafka is hosted in a separate physical or virtual machine" and "To simplify the setup, API Gateway and Service Discovery can operate together in one physical machine, but they are hosted separately from the frontends and backends."**
>
> **Is it enough to run Kafka, the API Gateway and Service Discovery together on Machine 4, apart from the frontend and backend machines, or should Kafka run on a machine of its own?**
>
> **Our current plan: follow DEP-U04 and share Machine 4 with the Provider Portal team.**

If you host on a PC, that is surely enough. The Kafka, API Gateway and Service Discovery have very low computing operations, but you may need to give decent storage space for Kafka.

> **Deployment level for a microservice backend (Milestone 2)**
>
> **This extends the question above on choosing levels independently to deployment. DEP-U01 says "Deploy each team's microservice system on at least five distinct machines using the allocation below." The Sufficient level of the Milestone 2 Deployment rubric accepts components "hosted in one or at most 2 different physical or virtual machines".**
>
> **Since our backend uses microservices (Ultimo), must we deploy with the five-machine allocation of DEP-U01, or may we deploy on fewer machines and accept a lower Deployment mark?**
>
> **Our current plan: deploy on five machines, but we would like to know whether this is mandatory before we arrange the machines.**

You can deploy in two machines and accept and lower Deployment mark. The 5 machines setting is for HD Deployment requirements.

If you need further clarifications, feel free to reply to this conversation, but ideally not close to the deadline.

Warm Regards,

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/discussion-02/01-question|Question]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Interpretation]]
