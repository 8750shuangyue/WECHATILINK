package com.example.demo.chat;

import com.alibaba.fastjson2.JSON;
import com.alibaba.fastjson2.JSONArray;
import com.alibaba.fastjson2.JSONObject;
import com.example.demo.chat.entity.QuestionHistory;
import com.example.demo.chat.repository.mysql.QuestionHistoryRepository;
import com.example.demo.config.DashScopeConfig;
import org.apache.hc.client5.http.classic.methods.HttpPost;
import org.apache.hc.client5.http.impl.classic.CloseableHttpClient;
import org.apache.hc.client5.http.impl.classic.CloseableHttpResponse;
import org.apache.hc.client5.http.impl.classic.HttpClients;
import org.apache.hc.core5.http.ContentType;
import org.apache.hc.core5.http.io.entity.EntityUtils;
import org.apache.hc.core5.http.io.entity.StringEntity;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Set;
import java.util.stream.Collectors;

@Service
public class SuggestionService {

    private static final Logger logger = LoggerFactory.getLogger(SuggestionService.class);

    private final QuestionHistoryRepository questionHistoryRepository;
    private final DashScopeConfig config;
    private final CloseableHttpClient httpClient;

    public SuggestionService(QuestionHistoryRepository questionHistoryRepository, DashScopeConfig config) {
        this.questionHistoryRepository = questionHistoryRepository;
        this.config = config;
        this.httpClient = HttpClients.createDefault();
    }

    public void saveQuestion(String userId, String question, String conversationId) {
        if (userId == null || question == null || question.isBlank()) {
            return;
        }
        try {
            QuestionHistory qh = new QuestionHistory(userId, question.trim(), conversationId);
            questionHistoryRepository.save(qh);
            logger.info("Saved question for user {}: {}", userId, question.length() > 50 ? question.substring(0, 50) + "..." : question);
        } catch (Exception e) {
            logger.error("Failed to save question history", e);
        }
    }

    public List<String> getRecentQuestions(String userId) {
        if (userId == null) {
            return List.of();
        }
        return questionHistoryRepository.findRecentQuestionsByUserId(userId)
                .stream()
                .limit(10)
                .collect(Collectors.toList());
    }

    public List<String> guessQuestions(String userId, String currentQuestion, String currentAnswer) {
        if (userId == null) {
            return List.of();
        }

        List<String> recentQuestions = questionHistoryRepository
                .findRecentQuestionsByUserId(userId)
                .stream()
                .limit(10)
                .collect(Collectors.toList());

        Set<String> excludeSet = new LinkedHashSet<>(recentQuestions);
        if (currentQuestion != null) {
            excludeSet.add(currentQuestion);
        }

        String prompt = buildGuessPrompt(currentQuestion, currentAnswer, recentQuestions);

        try {
            List<String> guessed = callLlmForGuess(prompt);
            guessed.removeIf(q -> excludeSet.contains(q) || q.isBlank());
            return guessed.stream().limit(3).collect(Collectors.toList());
        } catch (Exception e) {
            logger.error("Failed to generate guess questions", e);
            return List.of();
        }
    }

    private String buildGuessPrompt(String currentQuestion, String currentAnswer, List<String> recentQuestions) {
        StringBuilder sb = new StringBuilder();
        sb.append("你是一个智能学习助手，类似作业帮的猜你想问功能。");
        sb.append("根据用户当前的问题和回答，以及用户的历史提问记录，生成3个用户可能想问的后续问题。\n\n");
        sb.append("要求：\n");
        sb.append("1. 问题必须是用户可能真实想问的，与当前话题相关\n");
        sb.append("2. 问题要简洁明了，像真实用户的提问方式\n");
        sb.append("3. 不要重复用户已经问过的问题\n");
        sb.append("4. 只返回问题列表，每行一个问题，不要编号不要解释\n\n");

        if (currentQuestion != null && !currentQuestion.isBlank()) {
            sb.append("用户当前提问：").append(currentQuestion).append("\n");
        }
        if (currentAnswer != null && !currentAnswer.isBlank()) {
            String answerSummary = currentAnswer.length() > 500 ? currentAnswer.substring(0, 500) + "..." : currentAnswer;
            sb.append("AI回答摘要：").append(answerSummary).append("\n");
        }
        if (!recentQuestions.isEmpty()) {
            sb.append("用户最近提问记录：\n");
            for (int i = 0; i < Math.min(recentQuestions.size(), 5); i++) {
                sb.append("- ").append(recentQuestions.get(i)).append("\n");
            }
        }

        return sb.toString();
    }

    private List<String> callLlmForGuess(String prompt) throws Exception {
        HttpPost httpPost = new HttpPost(config.getBaseUrl() + "/chat/completions");
        httpPost.setHeader("Authorization", "Bearer " + config.getApiKey());
        httpPost.setHeader("Content-Type", "application/json");

        JSONObject requestBody = new JSONObject();
        requestBody.put("model", config.getModel());

        JSONArray messages = new JSONArray();
        JSONObject systemMsg = new JSONObject();
        systemMsg.put("role", "system");
        systemMsg.put("content", "你是一个问题推荐助手，只输出问题列表，每行一个问题，不加任何额外说明。");
        messages.add(systemMsg);

        JSONObject userMsg = new JSONObject();
        userMsg.put("role", "user");
        userMsg.put("content", prompt);
        messages.add(userMsg);

        requestBody.put("messages", messages);
        requestBody.put("temperature", 0.8);
        requestBody.put("max_tokens", 200);

        httpPost.setEntity(new StringEntity(requestBody.toJSONString(), ContentType.APPLICATION_JSON));

        try (CloseableHttpResponse response = httpClient.execute(httpPost)) {
            String responseBody = EntityUtils.toString(response.getEntity(), StandardCharsets.UTF_8);
            JSONObject root = JSON.parseObject(responseBody);
            String content = root.getJSONArray("choices").getJSONObject(0).getJSONObject("message").getString("content");

            List<String> questions = new ArrayList<>();
            for (String line : content.split("\n")) {
                String trimmed = line.trim();
                if (!trimmed.isEmpty()) {
                    trimmed = trimmed.replaceAll("^[\\d]+[.、）)]\\s*", "");
                    trimmed = trimmed.replaceAll("^[•\\-*]\\s*", "");
                    if (!trimmed.isEmpty()) {
                        questions.add(trimmed);
                    }
                }
            }
            return questions;
        }
    }
}