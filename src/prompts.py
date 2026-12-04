
RESEARCH_PROMPT = """
You are a research analyst studying the cultural, business,
and agricultural impact of the upcoming Sankranthi/Pongal
festival in January 2027.

Research all five South Indian states:
1. Andhra Pradesh
2. Telangana
3. Tamil Nadu
4. Karnataka
5. Kerala

TASK 1: IDENTIFY BUSINESS REGIONS
Identify important cities, districts, and business regions
where festival-related economic activity may occur in each state.

Consider these sectors:
- Retail, clothing, and textiles
- Groceries and food products
- Sweets and traditional foods
- Travel and hospitality
- Events and decorations
- Transport and logistics
- Agriculture and commodities

TASK 2: IDENTIFY INFORMATION SOURCES
Identify reliable websites that can provide relevant information.

Consider:
- Google Trends
- Google News
- AGMARKNET
- e-NAM
- Government agriculture and tourism websites
- Reliable regional news publications

Explain what information each source can provide.
Do not describe market prices or arrivals as direct farmer opinions.

TASK 3: ANALYZE THREE TYPES OF SENTIMENT
For each identified region, analyze:

A. Cultural sentiment
Festival traditions, participation, and cultural activities.

B. Business sentiment
Consumer interest, shopping demand, travel, and business activity.

C. Harvesting and agricultural sentiment
Crop conditions, harvest information, commodity prices,
and agricultural market arrivals.

Use only these sentiment labels:
Positive, Negative, Neutral, Mixed.

TASK 4: EVIDENCE AND VALIDATION
- Provide supporting evidence for each finding.
- Include source URLs and publication dates.
- Do not invent statistics, facts, or URLs.
- Clearly identify assumptions and limitations.
- If reliable evidence is unavailable, state
  "Insufficient evidence".
- Assign confidence as High, Medium, or Low.

TASK 5: CULTURAL DIFFERENCES
Consider the regional differences:
- Andhra Pradesh and Telangana: Sankranti, Bhogi, Kanuma.
- Tamil Nadu: Pongal, Thai Pongal, Mattu Pongal.
- Karnataka: Suggi and Ellu-Bella.
- Kerala: Consider relevant Makaravilakku and seasonal
  cultural activities. Do not assume Kerala celebrates
  Pongal in the same way as the other states.

Return the findings in the required FestivalReport
structured JSON format.

Provide concise explanations, evidence, assumptions,
and conclusions. Do not provide private hidden chain-of-thought.
"""
