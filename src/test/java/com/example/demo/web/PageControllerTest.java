package com.example.demo.web;

import org.junit.jupiter.api.Test;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.setup.MockMvcBuilders;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.forwardedUrl;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

class PageControllerTest {

    private final MockMvc mockMvc = MockMvcBuilders.standaloneSetup(new PageController()).build();

    @Test
    void brandRouteForwardsToPublishedPage() throws Exception {
        mockMvc.perform(get("/brand"))
                .andExpect(status().isOk())
                .andExpect(forwardedUrl("/brand/index.html"));
    }

    @Test
    void brandRouteWithTrailingSlashForwardsToPublishedPage() throws Exception {
        mockMvc.perform(get("/brand/"))
                .andExpect(status().isOk())
                .andExpect(forwardedUrl("/brand/index.html"));
    }
}
