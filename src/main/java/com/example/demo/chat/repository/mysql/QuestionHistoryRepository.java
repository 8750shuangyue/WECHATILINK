package com.example.demo.chat.repository.mysql;

import com.example.demo.chat.entity.QuestionHistory;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

import java.util.List;

public interface QuestionHistoryRepository extends JpaRepository<QuestionHistory, Long> {

    List<QuestionHistory> findTop20ByUserIdOrderByCreatedAtDesc(String userId);

    @Query("SELECT DISTINCT q.question FROM QuestionHistory q WHERE q.userId = :userId ORDER BY q.createdAt DESC")
    List<String> findRecentQuestionsByUserId(@Param("userId") String userId);

    @Query("SELECT q FROM QuestionHistory q WHERE q.userId = :userId AND q.source = 'user' ORDER BY q.createdAt DESC")
    List<QuestionHistory> findUserQuestionsByUserId(@Param("userId") String userId);

    long countByUserId(String userId);
}