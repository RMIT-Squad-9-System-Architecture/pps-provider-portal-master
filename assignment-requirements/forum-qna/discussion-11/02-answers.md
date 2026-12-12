---
tags: [forum-qna, pms, ultra-hd, assessment, rating, payment, pps]
aliases: [Discussion 11 Answers]
---
# 💬 Discussion 11 - Answers

> [!abstract] Tóm tắt
> Câu trả lời nguyên văn của Dr. Tri Huynh: PMS "Ultra HD" vẫn thuộc Ultimo; PMS **phải làm với squad khác**, mock chỉ là yêu cầu tích hợp Simplex chứ không áp cho PMS; CP phải hiển thị provider và phòng từ PMS partner; team nào cũng có thể không tham gia PMS mà không ảnh hưởng team khác; 200 USD là phí provider tham gia PMS; rating/review phải hiển thị cho khách nền tảng kia để đạt điểm tối đa; thanh toán liên nền tảng là Ultra HD, nhóm tự đề xuất.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-11/00-index|🏠 Discussion 11]] · ← Prev [[assignment-requirements/forum-qna/discussion-11/01-questions|Questions]] · Next → [[assignment-requirements/forum-qna/discussion-11/03-interpretation|Interpretation]]

## Nội dung nguyên văn

Dear Nghi,

I believe many students share the same concerns, thank you for raising the questions :)

**1. Achievement Levels & Assessment**

_**Could you please clarify whether Ultra HD is an additional achievement beyond Ultimo or a separate assessment level?**_

The PMS "Ultra HD" is still a part of the Ultimo requirement

_Additionally, since our two teams have selected different combinations of frontend and backend levels, **could you please explain how these combinations are considered during assessment?** We would like to better understand how the selected levels relate to the marking criteria and overall achievement._

Every team will be graded based on their architecture, feature, and integration implementation. If you have one team goes with the modular monolith and the other chooses microservice, they can still communicate with each other via Kafka or REST API.

**2. PMS Requirements – Ultimo vs. Ultra HD**

According to BE-U09 and DEP-U05 (Common Requirements) and PP-PMS-S02 (Provider Portal SRS), PMS-related functionality is already included in the Ultimo requirements.

**(a) Ultimo vs. Ultra HD**

Our current understanding is:

- **Ultimo:** Implementing and demonstrating a working PMS using a mock system/data may be sufficient.
- **Ultra HD:** Requires actual cross-squad collaboration to build and integrate a shared PMS across different RoomScanner ecosystems.

**Could you please confirm whether this distinction is correct, particularly whether working with another squad is required for full Ultimo achievement or only for Ultra HD?**

No, the PMS **must be done with another Squad**. A PMS is a demonstration of cross-squad collaboration requiring each team to negotiate, collaborate, and design a shared property management system. Using a Mock System does not demonstrate the exceptional collaboration skills of your team. Mock system is a **Simplex integration requirement** applied to other Simplex to Ultimo features, not the PMS.

**(b) Customer Portal's responsibilities**

_We also have one question regarding the Customer Portal team. Since **CP** has selected **Ultimo Backend but only Medium Frontend**, **are they still required to implement and integrate the PMS functionality as part of their Ultimo requirements, or is this primarily the responsibility of the Provider Portal team?**_

**CP** is required to show the Providers and Rooms from the PMS partner. **Note that any team can decide to not work on the PMS,** and **that does not affect the other team or collaborated squad.**

For example, if CP of Squad 1 does not join the PMS. Then PP of Squad 1 can still provide the list of rooms and process the booking requests from Squad 2. Squad 2 CP will be required to display the providers and accommodations from the PP of Squad 1.  

If PP of Squad 1 does not join the PMS, then CP of Squad 1 is required to show display the providers and accommodations from the PP of Squad 2. 

**c) PMS subscription terminology – PP-PMS-S02**

Section 2.9 of the PP SRS distinguishes the provider's USD 200 PMS subscription from the customer's Premium membership. However, PP-PMS-S02 refers to “premium membership”. **Could you please confirm whether this requirement refers to the provider's PMS subscription?**

**The 200 USD is for a Provider to join the PMS**, as addressed in another question of our fellow student.

**(d) Cross-platform ratings and reviews**

Both SRS overviews mention ratings and reviews being available across partnered platforms, but we could not identify a corresponding numbered requirement. **Would it be acceptable to keep ratings and reviews within each squad's own platform for Milestone 2, or is cross-platform sharing also expected?**

Considering this description in the Introduction of both SRSs:  
  
_As an advanced requirement, the RoomScanner squad collaborates with another squad serving a_  
_different subregion. Through a shared PMS, **every room published for cross-platform sharing**_  
_**becomes visible and bookable on both platforms,** with associated **customer ratings and reviews**_  
_**available across the partnered platforms**. Accommodation providers enable this access through_  
_their annual PMS subscription._  

This mean, to get the full grade, the ratings and reviews must be displayed to the customers of another platform as well.

**(e) Payment handling for cross-platform bookings**

**Could you please advise us on a suitable approach to designing this payment flow, while keeping it consistent with the existing requirements and avoiding unnecessary complexity?**

This is an Ultra HD requirement, so you should analyze the problem, propose a direction, and then we can discuss your solution. I will not give the hints at this point ;)

**3. Milestone 2 Assessment Wording**

It is corrected, thank you for letting me know.

Warm Regards,

Tri Huynh

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/discussion-11/01-questions|Questions]]
- [[assignment-requirements/forum-qna/discussion-11/03-interpretation|Interpretation]]
