package com.example.demo.chat.entity;

import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity
@Table(name = "question_history", indexes = {
    @Index(name = "idx_qh_user_id", columnList = "user_id"),
    @Index(name = "idx_qh_user_created", columnList = "user_id, created_at DESC")
})
public class QuestionHistory {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "user_id", nullable = false, length = 50)
    private String userId;

    @Column(name = "question", nullable = false, length = 1000)
    private String question;

    @Column(name = "conversation_id", length = 100)
    private String conversationId;

    @Column(name = "answered")
    private boolean answered = true;

    @Column(name = "source", length = 20)
    private String source = "user";

    @Column(name = "created_at")
    private LocalDateTime createdAt;

    public QuestionHistory() {
    }

    public QuestionHistory(String userId, String question, String conversationId) {
        this.userId = userId;
        this.question = question;
        this.conversationId = conversationId;
        this.createdAt = LocalDateTime.now();
    }

    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public String getUserId() {
        return userId;
    }

    public void setUserId(String userId) {
        this.userId = userId;
    }

    public String getQuestion() {
        return question;
    }

    public void setQuestion(String question) {
        this.question = question;
    }

    public String getConversationId() {
        return conversationId;
    }

    public void setConversationId(String conversationId) {
        this.conversationId = conversationId;
    }

    public boolean isAnswered() {
        return answered;
    }

    public void setAnswered(boolean answered) {
        this.answered = answered;
    }

    public String getSource() {
        return source;
    }

    public void setSource(String source) {
        this.source = source;
    }

    public LocalDateTime getCreatedAt() {
        return createdAt;
    }

    public void setCreatedAt(LocalDateTime createdAt) {
        this.createdAt = createdAt;
    }
}