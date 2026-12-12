---
tags: [forum-qna, kafka, rest, communication, pps]
aliases: [Discussion 12b Answers]
---
# 💬 Discussion 12b - Answers

> [!abstract] Tóm tắt
> Câu trả lời nguyên văn của Dr. Tri Huynh: chọn giải pháp phải tính cả vấn đề tương lai. Với Kafka, nhiều service (ví dụ Room và Analytics) cùng nghe một topic để xử lý search theo vai trò riêng, không phải tự cấu hình từng lời gọi như REST, nên giảm coupling. Khi chạy nhiều instance và chia partition, consumer chỉ cần vào consumer group, không phải đăng ký với discovery server.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-12b/00-index|🏠 Discussion 12b]] · ← Prev [[assignment-requirements/forum-qna/discussion-12b/01-questions|Questions]] · Next → [[assignment-requirements/forum-qna/discussion-12b/03-interpretation|Interpretation]]

## Nội dung nguyên văn

Hi Viet,

When designing a system, we choose solution not only to address the current problems, but future issues as well.

For the search, currently, you have one search request from CP to find matching rooms in your PP. Since you have only one microservice, it seems that you only have one instance to process that bookings. If in the future, you want to capture the search statements from CP to analyze the market's demands. you will need to send the search request to both the Room service and Analytics service. With REST API, you have to manually define the calls to each microservice, but with Kafka, you can tell the Analytics and Room microservices to listen on the same topic, and they can process the search based on their business roles. You save the effort for configuring your connections and remove coupling between different microservices.

You will see more values in the case of redundancy and partitioning microservices, here, you do not need to register a service to a discovery server, they can listen to a topic as a group member, and maybe a partition ID, to receive a message coming to their assigned partition. This is more convenient than the REST API approach of registering your service.

Warm Regards,  
Tri Huynh

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/discussion-12b/01-questions|Questions]]
- [[assignment-requirements/forum-qna/discussion-12b/03-interpretation|Interpretation]]
