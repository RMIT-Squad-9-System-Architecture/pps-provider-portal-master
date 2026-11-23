---
tags: [forum-qna, pms, teamwork, deployment, pps]
aliases: [Discussion 02 Question]
---
# ❓ Discussion 02 — Question

> [!abstract] Tóm tắt
> Câu hỏi nguyên văn gồm hai phần: (A) của Hai — quốc gia/sub-region, PMS, Confluence, mix cấp độ, bằng chứng teamwork, hạ tầng deploy; (B) của Lam — BE-U09 cho Customer Portal, máy chạy Kafka, số máy deploy tối thiểu.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-02/00-index|🏠 Discussion 02]] · Next → [[assignment-requirements/forum-qna/discussion-02/02-answers|Answers]]

## A. Câu hỏi của Hai (nguyên văn)

Dear Dr. Tri Huynh and Mr. Dat Trinh,

My name is Tran Dinh Hai, a student from team 8Knights in Hanoi Campus. After reading the common-requirements for the Group project, our team has a few questions and would appreciate your clarification so we can proceed in the right direction.

### 1. Requirement clarifications

**a) Countries and sub-regions**

The brief states that each squad is assigned a sub-region (e.g., Southeast Asia, Western Europe) and must choose at least two countries to offer booking services.

- Is each country treated as a separate tenant? Do the countries share data, or is this purely a deployment concern?
- Our system has at least three notions of "country": the user's country of residence, the phone number's country code, and the country where the accommodation is located. Which one does "at least two countries" refer to?
- What is the purpose of the sub-region, and how should it affect our design? Could you explain this concept in more detail?

**b) PMS**

- Who builds and operates the PMS? Will it be provided, or should two squads team up to build it? Is it compulsory to have 2 squads integrate with each other on the PMS so that we can get full scores?
- Does the PMS keep its own copy of room data, or does it only forward requests to the original Provider Portal?
- If the partner squad does not finish the integration in time but we do, would our squad lose the bonus marks?
- For Milestone 1, how do we prove that the other squad agree to use the same PMS as us, sir?

### 2. Documentation

Are we required to set up Confluence? Our team currently keeps all documents in a shared master repository on GitHub. Is this acceptable?

### 3. Architecture levels and assessment

a) The brief says backend and frontend levels can be chosen independently (e.g., Ultimo backend with Medium frontend). Our understanding is that mixing levels is not penalised, but any part below Ultimo cannot reach the Excellent band for its criteria. Is that correct?

b) If we design at Ultimo level in Milestone 1 but do not implement at Ultimo level in Milestone 2, would our already submitted M1 mark be affected?

c) For the Teamwork aspects, what evidence will you use to confirm the Ultimo level? For example, for "every task has a checkbox DoD including testing and review", we plan to use a checklist on each Board issue. However, we have no deployment tasks yet, and we currently assign tasks through Microsoft Teams. Would that count, or should we move all task management to the Board?

d) In what form should we submit sprint retrospective evidence (meeting minutes, board screenshots, files in the repo, or something else)? For now we save the meeting minutes in the team's master repo, where we keep all the documents.

### 4. DevOps/Deployment

Deployment requires a VPS or cloud platform, and most of these are paid. Does the course provide any resources (cloud credits such as AWS, GCP, etc. or a VPS)? If not, do you have any recommended platforms or approaches?

Thank you for your time. I hope to hear from you soon.

Kind regards,
Tran Dinh Hai - s4041605

> [!note] Ghi chú định dạng
> Bản gốc đánh số mục "Documentation" là `1.` (lỗi auto-numbering của Markdown); ở đây đánh lại 1–4 cho khớp với câu trả lời của giảng viên. Chữ giữ nguyên.

---

## B. Câu hỏi bổ sung của Lam (nguyên văn)

Dear Dr. Tri Huynh and Dr. Dat Trinh,

I am Lam, also from Squad 9 as above. Here are some extra questions also

### 1. BE-U09 and the Customer Portal backend (Milestone 1)

This follows the PMS questions above. On 26 October you wrote: "This semester also includes an "Ultra HD" requirement involving collaboration across Squads. Squads will develop a shared Property Management System (PMS), allowing available rooms in one ecosystem to be visible to users in another."

BE-U09 says "Communicate with other ecosystems through the Property Management System using a message broker such as Kafka." The Provider Portal SRS, section 2.9, says "The two integrating squads agree PMS fields, identifiers, authorized operations and implementation responsibility in their contract; shared technical integration requirements still apply."

Does that mean our squad may decide which team connects to the PMS? In particular, if only the Provider Portal backend connects to the PMS through Kafka, does the Customer Portal's Ultimo backend still satisfy BE-U09, or must the Customer Portal backend also connect to the PMS through Kafka?

Our current plan: in the Milestone 1 design, the Customer Portal does not connect to the PMS directly, and we keep BE-U09 as an open point until we hear from you.

### 2. Machine for Kafka (Milestone 2)

DEP-U04 says "Use Machine 4 for Kafka, the API Gateway, and Service Discovery together. The two teams may share this machine." The Excellent level of the Milestone 2 Deployment rubric says "Kafka is hosted in a separate physical or virtual machine" and "To simplify the setup, API Gateway and Service Discovery can operate together in one physical machine, but they are hosted separately from the frontends and backends."

Is it enough to run Kafka, the API Gateway and Service Discovery together on Machine 4, apart from the frontend and backend machines, or should Kafka run on a machine of its own?

Our current plan: follow DEP-U04 and share Machine 4 with the Provider Portal team.

### 3. Deployment level for a microservice backend (Milestone 2)

This extends the question above on choosing levels independently to deployment. DEP-U01 says "Deploy each team's microservice system on at least five distinct machines using the allocation below." The Sufficient level of the Milestone 2 Deployment rubric accepts components "hosted in one or at most 2 different physical or virtual machines".

Since our backend uses microservices (Ultimo), must we deploy with the five-machine allocation of DEP-U01, or may we deploy on fewer machines and accept a lower Deployment mark?

Our current plan: deploy on five machines, but we would like to know whether this is mandatory before we arrange the machines.

Thank you very much for your time.

Kind regards,

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/discussion-02/02-answers|Answers]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Interpretation]]
