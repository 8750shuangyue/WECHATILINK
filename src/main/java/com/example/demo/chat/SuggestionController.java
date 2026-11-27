package com.example.demo.chat;

import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import jakarta.servlet.http.HttpServletRequest;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

@Slf4j
@RestController
@RequestMapping("/api/suggestion")
@RequiredArgsConstructor
public class SuggestionController {

    private final SuggestionService suggestionService;

    @PostMapping("/guess")
    public ResponseEntity<Map<String, Object>> guess(@RequestBody Map<String, String> request,
                                                      HttpServletRequest servletRequest) {
        String userId = (String) servletRequest.getAttribute("userName");
        String currentQuestion = request.get("currentQuestion");
        String currentAnswer = request.get("currentAnswer");

        log.info("Guess request: userId={}, currentQuestion={}", userId,
                currentQuestion != null && currentQuestion.length() > 30 ? currentQuestion.substring(0, 30) + "..." : currentQuestion);

        Map<String, Object> response = new HashMap<>();
        try {
            List<String> guesses = suggestionService.guessQuestions(userId, currentQuestion, currentAnswer);
            response.put("success", true);
            response.put("questions", guesses);
        } catch (Exception e) {
            log.error("Guess questions failed", e);
            response.put("success", false);
            response.put("error", e.getMessage());
            response.put("questions", List.of());
        }
        return ResponseEntity.ok(response);
    }

    @GetMapping("/history")
    public ResponseEntity<Map<String, Object>> history(HttpServletRequest servletRequest) {
        String userId = (String) servletRequest.getAttribute("userName");

        Map<String, Object> response = new HashMap<>();
        try {
            List<String> recentQuestions = suggestionService.getRecentQuestions(userId);
            response.put("success", true);
            response.put("questions", recentQuestions);
        } catch (Exception e) {
            log.error("Get question history failed", e);
            response.put("success", false);
            response.put("error", e.getMessage());
        }
        return ResponseEntity.ok(response);
    }
}