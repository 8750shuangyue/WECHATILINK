package com.example.demo.briefing;

import com.example.demo.care.service.CareReminderService;
import com.example.demo.chat.LlmService;
import com.example.demo.push.WebPushService;
import com.example.demo.weather.service.WeatherService;
import org.junit.jupiter.api.Test;
import org.springframework.test.util.ReflectionTestUtils;

import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verifyNoInteractions;

class BriefingServiceTest {

    @Test
    void disabledScheduleDoesNotCallWeatherModelOrPush() {
        WeatherService weatherService = mock(WeatherService.class);
        CareReminderService careReminderService = mock(CareReminderService.class);
        LlmService llmService = mock(LlmService.class);
        WebPushService webPushService = mock(WebPushService.class);
        BriefingService briefingService = new BriefingService(
                weatherService, careReminderService, llmService, webPushService);
        ReflectionTestUtils.setField(briefingService, "scheduledEnabled", false);

        briefingService.scheduledBriefing();

        verifyNoInteractions(weatherService, careReminderService, llmService, webPushService);
    }
}
