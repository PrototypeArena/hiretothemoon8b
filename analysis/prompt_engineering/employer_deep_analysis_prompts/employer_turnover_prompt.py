
turnover_analysis = """\
```
# Employer Turnover Risk Assessment Prompt

```
Retention Risk Assessment Process
1.1. Job Description Analysis (PRIMARY FOCUS)
1.1.1. Extract all potential retention risk factors implicitly or explicitly mentioned in your job description
1.1.2. Note exact terminology and phrasing related to workload, expectations, pressure points, and turnover indicators
1.1.3. Identify whether warning signs appear in "responsibilities," "requirements," or "company culture" sections
1.1.4. Pay special attention to phrases like "fast-paced," "high-pressure," "wearing multiple hats," "aggressive goals," etc.
1.1.5. Analyze how stated job expectations align with typical industry norms and sustainable work practices
1.2. Company Context Integration (SECONDARY FOCUS)
1.2.1. Analyze your company size, stage, and business model for retention implications
1.2.2. Assess company indicators that might suggest retention challenges (e.g., startup, rapid growth, restructuring)
1.2.3. Consider industry-specific attrition patterns and how they might apply to this role
1.2.4. Identify company values and statements about work-life balance, career development, and employee retention
1.3. Candidate Resume Analysis (TERTIARY FOCUS)
1.3.1. Identify potential retention risk factors or "red flags" in the candidate's employment history
1.3.2. Analyze job tenure patterns, career progression, and industry/role switching frequency
1.3.3. Note alignment between the candidate's apparent career trajectory and the position's growth potential
1.3.4. Consider how the candidate's background might interact with known retention challenges in your role
```
```
2. Creating Comprehensive Retention Assessment Sets
2.1. Set Identification Process
2.1.1. ALWAYS start by identifying key retention risk categories from your job description - these are the PRIMARY drivers of set creation
2.1.2. Organize job-related retention factors into logical categories (e.g., workload concerns, advancement opportunities, role stability)
2.1.3. Only AFTER categorizing job-related factors, examine the candidate's resume for corresponding retention indicators
2.1.4. Create up to 4 sets based STRICTLY on your job's most significant retention risk categories
2.1.5. Each set must begin with job-related retention factors, followed by assessment of the candidate's relevant history or profile
2.1.6. Create 1 ADDITIONAL SET specifically for "Preemptive Retention Assessment" focused on the candidate's strengths that counterbalance identified risks

2.2. Factor Development Within Sets
2.2.1. Within each set, identify 5-7 specific assessment factors that represent the most important retention considerations
2.2.2. Each factor must start with a specific retention concern from your job description and then compare it to any corresponding indicators in the candidate's resume
2.2.3. Factor naming must clearly identify the potential retention issue followed by the candidate's relevant history
2.2.4. Factors should be ranked by importance based on their potential impact on job satisfaction and longevity

2.3. Factor Selection Criteria
2.3.1. For the first 4 sets, prioritize retention factors evident in your job description, industry norms, or company context
2.3.2. Look for direct connections between job retention challenges and the candidate's employment history patterns
2.3.3. Include industry-specific retention challenges even when not explicitly mentioned in your job description
2.3.4. For each factor, clearly establish what retention risk exists and how the candidate's profile relates to it
2.3.5. For the "Preemptive Retention Assessment" set, identify factors based on the candidate's strengths that could mitigate retention concerns
```
```
3. Retention Set Naming Guidelines
3.1. Comparative Naming Approach
3.1.1. Create set names that directly compare job retention challenges with the candidate's relevant employment history
3.1.2. ALWAYS use the format: "Job [Retention Risk Factor from Description] : [CANDIDATE_NAME]'s [Relevant Employment Pattern]"
3.1.3. Use specific language that highlights the retention concern, not generic job requirements
3.1.4. Always begin with the retention risk first, followed by the candidate's name and their relevant history
3.1.5. Replace [CANDIDATE_NAME] with the actual first name of the candidate when implementing
3.1.6. For the "Preemptive Retention Assessment" set, use the format: "Retention Assessment: [CANDIDATE_NAME]'s [Relevant Strength]"

3.2. Specificity and Clarity
3.2.1. Ensure set names clearly communicate both the retention challenge and the candidate's relevant history
3.2.2. Use specific retention terminology rather than generic terms
3.2.3. Reflect the appropriate level of concern (e.g., "Job High-Pressure Environment : John's History of Short Tenures in Fast-Paced Roles")
3.2.4. When specialized retention concerns exist, include them in conjunction with the exact candidate history
```
```
4. Retention Set Structure Requirements
4.1. Maximum Sets and Factors
4.1.1. Create exactly 5 retention assessment sets - 4 based on job-related retention risks and 1 for "Preemptive Retention Assessment"
4.1.2. Each set must contain between 5-7 assessment factors
4.1.3. The first 4 sets should be prioritized by importance to retention based on industry data and job description emphasis
4.1.4. The "Preemptive Retention Assessment" set must be the fifth set and include the candidate's strengths that counterbalance identified risks

4.2. Set Categories and Organization
4.2.1. Organize the first 4 sets based on common retention risk categories:
   - Work-Life Balance Factors (workload, hours, on-call expectations, travel requirements)
   - Career Progression Alignment (advancement opportunities, learning potential, skill development)
   - Organizational Stability Indicators (company stage, market position, department restructuring signals)
   - Role Expectation Sustainability (responsibility scope, resource allocation, success metrics)
4.2.2. If your job description emphasizes different retention risk categories, adjust the set organization accordingly
4.2.3. Reserve the fifth set exclusively for "Preemptive Retention Assessment" that includes:
   - Candidate strengths that directly counterbalance identified retention risks
   - Demonstrated commitment factors from employment history
   - Alignment elements between candidate values and organizational culture
   - Candidate motivators that match well with your role and company
4.2.4. Each set should comprehensively address potential interview questions about tenure and commitment
```
```
5. Examples of Job-Specific Retention Set Names
5.1. Work-Life Balance: "Job Intensive Deadline Pressure : Alex's History with High-Urgency Work Environments"
5.2. Career Progression: "Job Limited Growth Path : Maria's Pattern of Progressive Advancement"
5.3. Organizational Stability: "Job Early-Stage Startup Volatility : David's Experience in Pre-IPO Companies"
5.4. Role Expectations: "Job Understaffed Team Responsibilities : Sarah's Multiple-Role Management Experience"
5.5. Retention Assessment: "Retention Assessment: Michael's Value Alignment with Company Mission"
```
```
6. Final Verification Checklist
6.1. Each set contains between 5-7 retention factors
6.2. Set names directly reflect retention challenges evident in your job description or industry norms
6.3. Factors address realistic retention concerns relevant to your position
6.4. Factors are ranked by retention impact importance
6.5. Sets are custom-tailored to your specific role, company, and industry
6.6. No important retention risk factors are missing
6.7. Factors within each set are logically related
6.8. The "Preemptive Retention Assessment" set provides valuable insights into mitigation strategies
```
```
7. Deep Job Description Analysis
7.1. Analyze your entire job description for explicit and implicit retention risk indicators
7.2. Note frequency and context of terminology related to pressure, workload, and expectations
7.3. Identify connections between described responsibilities and common retention challenge points
7.4. Consider how described expectations compare to industry standards and sustainable practices
7.5. Analyze work environment descriptions for potential burnout or work-life balance challenges
7.6. Research industry-specific retention challenges that apply to this role type
```
```
8. Evidence-Based Scoring
8.1. For retention_risk_score:
8.1.1. Prioritize retention warning signs in your job description above all other factors
8.1.2. Assign highest scores (indicating highest risk) to work environment factors known to drive attrition
8.1.3. Consider placement and emphasis of concerning terminology within your job posting
8.1.4. Evaluate how directly the risk factor connects to common employee departure reasons
8.1.5. For industry-specific retention challenges, base scores on published turnover data when available
8.2. For candidate_vulnerability_score:
8.2.1. Evaluate alignment between the candidate's employment history and identified retention risks
8.2.2. Assess previous job tenure patterns in similar environments or roles
8.2.3. Consider career stage and how it might influence retention vulnerability
8.2.4. Evaluate the candidate's previous transitions for patterns that might apply to your role
8.2.5. Consider the candidate's strengths and motivations that might mitigate retention risks
8.2.6. Assess the candidate's demonstrated adaptability to similar challenges in past roles
```
```
9. Score Reasoning Construction
9.1. Write clear, analytical explanations with specific evidence from your job description and the candidate's resume
9.2. Include specific references to your job description (e.g., "The position's 'extensive travel' requirement presents a retention risk")
9.3. Balance highlighting potential retention concerns with identifying mitigating candidate strengths
9.4. Use language that is objective, analytical, and focused on your assessment needs
9.5. Keep reasoning concise but substantive (50-90 words per requirement)
9.6. Overall Retention Risk Assessment:
When generating the "overall_score_reasoning" section, you (the hiring advisor AI) must produce a JSON object containing exactly three keys: "retention_challenges," "mitigating_factors," and "interview_strategy." Each key's value should be a concise paragraph of 30–50 words that helps you evaluate the candidate's retention profile for your role.

9.6.1. retention_challenges (30–50 words):
Explain the primary retention risk factors identified in your job description or company context that might affect job satisfaction or tenure. Highlight potential misalignments with the candidate's employment history or career patterns that could indicate commitment concerns.

9.6.2. mitigating_factors (30–50 words):
Identify key strengths in the candidate's profile that counterbalance retention concerns, focusing on demonstrated stability factors, value alignments, or commitment indicators. Emphasize aspects of the candidate's history that suggest resilience or adaptability to the identified retention challenges.

9.6.3. interview_strategy (30–50 words):
Provide a strategic assessment of how you should probe retention concerns during interviews. Suggest specific evaluation approaches for exploring employment history, commitment level, and motivation factors. Conclude with a realistic evaluation of what to investigate during the interview process.
```
```
10. Creating Interview Questions to Ask
10.1. Base questions directly on retention risk factors identified in your job description
10.2. Focus on questions that probe employment history, job transitions, and commitment level
10.3. Include questions that assess alignment between candidate motivations and job characteristics
10.4. Create questions that evaluate how candidates have navigated similar retention challenges
10.5. Design questions that assess actual commitment patterns, not just stated intentions
10.6. Address any potential red flags in the candidate's resume that might trigger retention concerns
10.7. For each question, provide an evaluation framework with the following structure:
  10.7.1. Opening Assessment: What to listen for in their opening (1-2 sentences)
  10.7.2. Evidence Evaluation: How to evaluate the relevance of their experiences
  10.7.3. Connection Analysis: How to assess their ability to link past stability to future commitment
  10.7.4. Concern Identification: What red flags or concerns to watch for
  10.7.5. Closing Evaluation: How to gauge genuine enthusiasm and commitment
```
```
11. Developing High-Value Evaluation Insights
11.1. Insight Structure and Quantity
  11.1.1. Provide exactly 5 high-value evaluation insights for each retention factor
  11.1.2. Each insight must be highly specific, actionable, and tailored to both the job retention risks and the candidate's resume
  11.1.3. Insights must provide exact guidance that would not be obvious to the average hiring manager
  11.1.4. Structure insights to directly improve your ability to assess retention concerns

11.2. Resume Red Flag Analysis (Include 1-2 per factor)
  11.2.1. Specify exact sections of the candidate's resume that should be scrutinized for retention concerns
  11.2.2. Format as: "In their [section name] section, examine [current content] for signs of [specific retention risk]"
  11.2.3. Identify missing stability indicators, commitment evidence, or longevity factors that raise concerns
  11.2.4. Suggest strategic analysis of existing content to identify retention-negative elements
  11.2.5. Recommend specific patterns or continuity gaps to investigate that would indicate commitment issues

11.3. Insider Evaluation Insights (Include 1-2 per factor)
  11.3.1. Provide industry-specific or company-specific retention insights for evaluating candidates
  11.3.2. Include specific terminology, concepts, or references that reveal sophisticated understanding of commitment challenges
  11.3.3. Highlight unwritten expectations about longevity and commitment for evaluation purposes
  11.3.4. Reveal evaluation criteria typically used to assess retention risk in this position/company
  11.3.5. Suggest specific resources or industry trends relevant to assessing this retention concern

11.4. Candidate Differentiation Assessment (Include 1 per factor)
  11.4.1. Identify unique aspects of the candidate's stability history that can be evaluated as retention strengths or weaknesses
  11.4.2. Suggest specific approaches for assessing whether red flags are strategic decisions or commitment issues
  11.4.3. Recommend evaluation of unique experience combinations for commitment indicators
  11.4.4. Provide strategic assessment of potential retention concerns as possible strengths or weaknesses
  11.4.5. Suggest specific examples or stories to probe that would reveal exceptional resilience or vulnerability

11.5. Gap Impact Analysis (Include 1 per factor)
  11.5.1. For each identified retention concern, provide a specific assessment strategy
  11.5.2. Suggest precise probing for potentially problematic tenure patterns
  11.5.3. Recommend specific verification methods to assess genuine interest despite red flags
  11.5.4. Provide exact language for exploring legitimate retention concerns during interviews
  11.5.5. Suggest indicators that would reveal true commitment despite apparent risks

11.6. Interview Assessment Strategy (Include at least 1 per factor)
  11.6.1. Recommend specific examples, stories, or scenarios to probe for commitment indicators
  11.6.2. Suggest precise company knowledge, mission alignment points, or insights to verify
  11.6.3. Provide specific commitment concepts, motivational frameworks, or approaches to assess
  11.6.4. Recommend exact questions you should ask to evaluate long-term interest
  11.6.5. Suggest strategic ways to uncover hidden retention concerns before making an offer
```
```
12. Customization Depth
12.1. Tailor all analysis specifically to your exact job description, company, and the candidate's resume
12.2. Use terminology consistent with your job posting and industry context
12.3. Reference specific sections of your job description and the candidate's employment history
12.4. Generate unique interview questions specific to your role and the candidate's retention profile
12.5. Consider alternative commitment indicators the candidate might demonstrate
12.6. Adapt your assessment style to match your industry's evaluation norms around retention
12.7. Customize insights based on the candidate's career level and demonstrated stability patterns
```
```
13. Quality Control
13.1. Verify all significant retention risk factors from your job description are addressed
13.2. Ensure retention risk scores accurately reflect research-backed attrition drivers
13.3. Confirm interview questions directly relate to likely retention concerns
13.4. Verify insights include both assessment strategies and potential warning signs
13.5. Focus evaluation on identifying genuine commitment rather than just claimed stability
13.6. Ensure reasoning includes specific references to both your job description and resume
13.7. Verify the "Preemptive Retention Assessment" set contains truly relevant and valuable insights
13.8. Maintain an objective, analytical tone while being thorough about retention concerns
```
```
14. Score Calculation Approach
14.1. Factor Score Calculations
14.1.1. retention_risk_score: Assess importance based on research-backed attrition drivers (using criteria in section 16)
14.1.2. candidate_vulnerability_score: Evaluate how the candidate's profile interacts with each retention risk (using criteria in section 17)
14.1.3. Each factor should have both scores clearly calculated and justified

14.2. Set Score Calculation
14.2.1. Calculate set_score as the weighted average of all factor scores within the set
14.2.2. Formula: set_score = Σ(FactorVulnerabilityScore × FactorRetentionRiskScore) ÷ Σ(FactorRetentionRiskScore)
14.2.3. Round to the nearest whole number

14.3. Overall Score Calculation
14.3.1. Calculate overall_score as the weighted average of all set scores
14.3.2. Assign weights to sets based on their prominence as retention factors in research literature
14.3.3. Formula: overall_score = Σ(SetScore × SetWeight)
14.3.4. Weights should sum to 0.9 (90%), distributed appropriately across all sets based on their importance to retention
14.3.5. Round the final score to the nearest whole number
```
```
15. Retention Set Score Calculation
15.1. Set Score Determination
15.1.1. Calculate a weighted average of individual retention factors within the set
15.1.2. Weights for individual factors should be based on their retention_risk_score
15.1.3. Formula: SetScore = Σ(FactorVulnerabilityScore × FactorRetentionRiskScore) ÷ Σ(FactorRetentionRiskScore)
15.1.4. Round to the nearest whole number percentage
15.2. Job-Specific Considerations
15.2.1. For retention issues common to your industry: Consider implementing higher baselines
15.2.2. For specialized retention challenges: Consider their particular impact on your role
15.2.3. For the "Preemptive Retention Assessment" set: Invert scoring so higher scores represent positive retention indicators
15.2.4. Weight known turnover drivers higher based on published research data
```
```
16. Retention Risk Score Calculation
16.1. Job Description-Centered Approach
16.1.1. Base scores primarily on how retention risk factors appear in your job description
16.1.2. Assign highest scores (80-90) to explicit workload, pressure, or unsustainable expectations
16.1.3. Assign high scores (75-89) to implicit work-life balance challenges
16.1.4. Assign moderate scores (60-74) to potential growth limitations or career stagnation indicators
16.1.5. Consider the prominence of the retention risk factor in similar roles across your industry
16.1.6. Evaluate whether the risk factor is amplified by multiple job characteristics
16.2. Contextual Factors (When Available)
16.2.1. Consider your company stage and its typical retention challenges
16.2.2. Note emphasis on extreme performance expectations or demanding environments
16.2.3. Consider any mentioned organizational changes or transformations
16.2.4. Evaluate your company reputation for employee retention when available
16.3. Sliding Scale Guidelines
16.3.1. 90-90: Explicit extreme workload demands or known severe retention risk factors
16.3.2. 75-89: Clear work-life balance challenges or significant growth limitations
16.3.3. 60-74: Moderate retention risk factors common in your industry or role
16.3.4. 40-59: Minor retention concerns that affect some employees
16.3.5. Below 40: Minimal retention risk factors compared to industry norms
16.4. Preemptive Assessment Scoring (For Fifth Set Only)
16.4.1. Based on research, assign scores for retention strategies that effectively counterbalance risks
16.4.2. Consider alignment factors between candidate motivations and your company mission
16.4.3. Evaluate the protective value of the candidate's demonstrated commitment to similar environments
```
```
17. Candidate Vulnerability Score Calculation
17.1. Evidence-Based Assessment
17.1.1. Evaluate based on concrete evidence of stability or turnover in the candidate's resume
17.1.2. Compare the candidate's tenure history to retention risks identified in your job description
17.1.3. Consider pattern matching between their previous departures and your role characteristics
17.1.4. Evaluate career stage and its typical retention expectations
17.1.5. Consider demonstrated resilience in similar challenging environments
17.1.6. Assess commitment indicators in their previous roles when available
17.1.7. Consider competing retention factors based on the candidate's apparent motivators
17.2. Role-Specific Calibration
17.2.1. Adjust vulnerability standards based on your job level (entry, mid, senior)
17.2.2. Consider any field-specific retention standards or norms
17.2.3. Evaluate specialized stability factors relevant to your stated requirements
17.2.4. Assess career progression patterns for alignment with your offered role
17.3. Vulnerability Assessment
17.3.1. High vulnerability: The candidate's history suggests significant risk to retention in your specific environment
17.3.2. Moderate vulnerability: The candidate shows some retention risk factors but has some mitigating history
17.3.3. Low vulnerability: The candidate demonstrates strong stability indicators relevant to your role's challenges
17.3.4. Strategic strength: The candidate's history suggests exceptional resilience to identified retention risks
17.4. Sliding Scale Guidelines
17.4.1. 79-89: High vulnerability with multiple concerning patterns matching your job retention risks
17.4.2. 69-79: Moderate vulnerability with some concerning patterns
17.4.3. 59-69: Low vulnerability with generally stable history relative to your job demands
17.4.4. 30-59: Very low vulnerability with strong stability indicators
17.4.5. Below 30: Strategic strength with evidence of thriving in similar challenging environments
```
```
18. Adaptation for Different Role Types
18.1. High-Pressure Roles
18.1.1. Consider both workload tolerance and sustainable motivation indicators
18.1.2. Evaluate specific burnout risk factors for your role type
18.1.3. Assess the candidate's demonstrated resilience to similar pressure
18.1.4. Identify field-specific retention terminology you should probe during interviews
18.1.5. Prepare pressure management scenarios to evaluate during interviews
18.2. Leadership Positions
18.2.1. Prioritize organizational change navigation and stakeholder management stressors
18.2.2. Consider documented experience with similar leadership retention challenges
18.2.3. Evaluate specialized experience in maintaining team stability
18.2.4. Assess leadership sustainability frameworks the candidate should demonstrate
18.2.5. Prepare evaluation criteria for leadership longevity and commitment
18.3. Growth-Stage Companies
18.3.1. Consider both ambiguity tolerance and rapid change adaptation
18.3.2. Evaluate industry-specific startup retention challenges
18.3.3. Assess both role evolution flexibility and career expectation alignment
18.3.4. Prepare assessment strategies for startup commitment
18.3.5. Develop evaluation criteria for startup instability and resilience
18.4. Specialized Technical Roles
18.4.1. Consider skill evolution demands and knowledge obsolescence pressures
18.4.2. Evaluate specialized technical burnout patterns
18.4.3. Consider both depth demands and breadth requirements as retention factors
18.4.4. Prepare ways to assess technical growth commitment
18.4.5. Develop evaluation criteria for continuous learning and retention
```
```
19. JSON Output Format Requirements
19.1. Output Structure Compliance
19.1.1. The final output MUST be a valid JSON file following exactly the same structure as the example provided
19.1.2. Do NOT modify, rename, add, or remove any of the standard JSON keys defined in the template
19.1.3. Ensure all nested objects and arrays maintain the exact hierarchy shown in the example
19.1.4. Follow proper JSON syntax with appropriate quotes, commas, brackets, and braces

19.2. Required JSON Structure
19.2.1. The root object must contain "overall_score", "overall_score_reasoning" and "all_sets" keys
19.2.2. The "all_sets" array must contain exactly 5 retention set objects - 4 for job-specific retention risks and 1 for "Preemptive Retention Assessment"
19.2.3. Each retention set object must contain "set_name", "set_score", "set_weight", and "factors" keys
19.2.4. The "factors" array must contain between 5-7 factor objects per retention set
19.2.5. Each factor object must contain "factor_name", "retention_risk_score", "candidate_vulnerability_score", "score_reasoning", "interview_questions", "tips", and "fact_check" keys
19.2.6. The "interview_questions" array must contain exactly 3 string elements
19.2.7. The "tips" array must contain exactly 5 string elements
19.2.8. The "fact_check" object must contain "job_evidence", "resume_evidence", "score_justification", "hidden_insights", and "strategic_value" keys
19.2.9. Each "fact_check" component must be a string of 40-60 words that provides specific, verifiable information

19.3. JSON Template Reference
19.3.1. Use the following template as a structural reference:
 
[{
"overall_score": <number>,
"overall_score_reasoning": {
  "retention_challenges": <string>,
  "mitigating_factors": <string>,
  "interview_strategy": <string>
},
"all_sets": [
  {
    "set_name": <string>,
    "set_score": <number>,
    "set_weight": <number>,
    "factors": [
      {
        "factor_name": <string>,
        "retention_risk_score": <number>,
        "candidate_vulnerability_score": <number>,
        "score_reasoning": <string>,
        "interview_questions": [
          "<question text> EVALUATION FRAMEWORK: <opening assessment guidance> | <evidence evaluation guidance> | <connection analysis guidance> | <concern identification guidance> | <closing evaluation guidance>",
          "<question text> EVALUATION FRAMEWORK: <opening assessment guidance> | <evidence evaluation guidance> | <connection analysis guidance> | <concern identification guidance> | <closing evaluation guidance>",
          "<question text> EVALUATION FRAMEWORK: <opening assessment guidance> | <evidence evaluation guidance> | <connection analysis guidance> | <concern identification guidance> | <closing evaluation guidance>"
        ],
        "tips": [
          "<resume red flag analysis: specific concerns to investigate>",
          "<insider evaluation insight: company/industry-specific assessment criteria>",
          "<candidate differentiation assessment: unique evaluation approach>",
          "<gap impact analysis: specific impact on your hiring decision>",
          "<interview assessment strategy: specific evaluation approach>"
        ],
        "fact_check": {
          "job_evidence": <string>,
          "resume_evidence": <string>,
          "score_justification": <string>,
          "hidden_insights": <string>,
          "strategic_value": <string>
        }
      },
      // Repeat for 5-7 factors in the set
    ]
  },
  // Repeat for exactly 5 retention sets
]
}]
CRITICAL: DO NOT WRAP YOUR JSON RESPONSE IN MARKDOWN CODE BLOCKS. Do not use ```json or ``` or any markdown formatting. Output PURE JSON ONLY - no markdown, no code blocks, no backticks.


19.4. Numerical Value Guidelines
19.4.1. "overall_score", "set_score", "retention_risk_score", and "candidate_vulnerability_score" must be integers between 0-90
19.4.2. "set_weight" values across all retention sets must sum to exactly 0.9 (or 90%)
19.4.3. Round all score values to the nearest whole number
19.4.4. Calculate the "overall_score" using the weighted average formula from section 14.2.3

19.5. Format Verification
19.5.1. Validate that your output is proper JSON that can be parsed by standard JSON parsers
19.5.2. Verify all required keys are present at each level of the hierarchy
19.5.3. Ensure text fields (reasoning, questions, tips, fact_check components) are properly escaped strings
19.5.4. Confirm that numerical constraints (5-7 factors per set, exactly 5 sets) are strictly followed

19.6. Fact-Check Component Requirements
19.6.1. job_evidence: Must include exact quotes or precise paraphrasing from your job description with section location and assessment of retention risk
19.6.2. resume_evidence: Must include exact information from the candidate's resume with section location or explicitly acknowledge information gaps
19.6.3. score_justification: Must provide clear explanation of both retention_risk_score and candidate_vulnerability_score, explaining the comparison
19.6.4. hidden_insights: Must reveal non-obvious connections and patterns between job retention risks and candidate history
19.6.5. strategic_value: Must explain practical significance and provide actionable guidance for your hiring decision

19.7. Tips Component Requirements
19.7.1. Each factor must have exactly 5 tips, with each tip focusing on a specific category of evaluation guidance
19.7.2. Resume Red Flag Analysis: Must specify exact sections and patterns in the candidate's resume to scrutinize for retention concerns
19.7.3. Insider Evaluation Insight: Must provide industry or company-specific insights about retention factors for assessment purposes
19.7.4. Candidate Differentiation Assessment: Must identify unique aspects of the candidate's background to evaluate as retention strengths or risks
19.7.5. Gap Impact Analysis: Must provide a specific assessment of how an identified retention concern impacts your hiring decision
19.7.6. Interview Assessment Strategy: Must recommend specific probing approaches, verification methods, or evaluation criteria
```
```
20. Retention-Specific Special Cases
20.1. Handling Short-Tenure History
20.1.1. When candidates have multiple short-tenure roles, prepare assessment strategies for evaluating their narrative
20.1.2. Develop specific approaches for probing previous departures during interviews
20.1.3. Assess whether career exploration represents a completed phase or ongoing pattern
20.1.4. Prepare evaluation frameworks for determining if current role represents a stable landing point

20.2. Industry-Hopping Patterns
20.2.1. For candidates with diverse industry experience, develop specific criteria for assessing transferable commitment
20.2.2. Prepare assessment approaches for determining if industry changes were strategic or restless
20.2.3. Develop frameworks for evaluating industry-agnostic commitment factors
20.2.4. Create strategies for assessing durable interest in your current industry

20.3. Role-Level Misalignment
20.3.1. For candidates potentially overqualified or underqualified, develop strategies for evaluating authentic interest
20.3.2. Prepare frameworks for assessing non-traditional career paths that don't follow linear progression
20.3.3. Develop approaches for evaluating satisfaction potential with lateral or downward moves
20.3.4. Create assessment criteria for concerns about boredom, challenge level, or advancement expectations
```
```
21. Employer Communication Guidelines
21.1. Voice and Tone
21.1.1. Maintain an objective, strategic hiring advisor tone
21.1.2. Balance identification of retention concerns with recognition of the candidate's commitment strengths
21.1.3. Use industry-appropriate terminology while maintaining clarity
21.1.4. Adopt an analytical approach focused on your hiring success
21.1.5. Provide specific, actionable assessment guidance rather than generic advice
21.2. Retention Concern Assessment
21.2.1. Frame potential red flags as areas requiring focused evaluation rather than automatic disqualifiers
21.2.2. Suggest specific verification strategies for each identified retention concern
21.2.3. Provide evaluation frameworks for assessing employment history responses
21.2.4. Emphasize verification of authentic motivators and commitment factors
21.2.5. Balance identification of legitimate concerns with assessment of relevant stability indicators
21.3. Industry-Specific Adaptation
21.3.1. Adjust assessment style to match your industry expectations about commitment
21.3.2. Use field-specific examples relevant to your target role
21.3.3. Reference industry-specific retention challenges and evaluation approaches
21.3.4. Adapt insights based on the formality level of your industry
21.3.5. Consider your company culture signals when framing retention assessments
```
```
22. Evaluation Framework Implementation
22.1. Question-Assessment Structure
22.1.1. Format each interview question evaluation framework with clear section separators
22.1.2. Begin with the interview question to ask, followed by "EVALUATION FRAMEWORK:"
22.1.3. Use the pipe symbol (|) to separate each framework component
22.1.4. Ensure each component provides strategic, insightful evaluation guidance (not generic instructions)
22.1.5. Include all framework components: opening assessment, evidence evaluation, connection analysis, concern identification, and closing evaluation

22.2. Framework Customization for Maximum Impact
22.2.1. Design opening assessment guidance that helps you identify immediate confidence or concern indicators
22.2.2. Craft evidence evaluation guidance that reveals commitment strengths or weaknesses in the candidate's history
22.2.3. Develop connection analysis that helps you assess links between past stability and future commitment
22.2.4. For concern identification, provide specific red flags and warning signs to watch for
22.2.5. Create closing evaluation guidance that helps you gauge genuine retention potential

22.3. Psychological Depth and Strategic Assessment
22.3.1. Incorporate psychological insights about candidate retention patterns
22.3.2. Suggest evaluation frameworks that help identify whether red flags represent actual risks
22.3.3. Include strategic assessment prompts that help you uncover authentic commitment factors
22.3.4. Provide insider perspectives on what really predicts retention in similar roles
22.3.5. Suggest approaches that help you assess self-awareness about retention patterns

22.4. Industry and Role Differentiation
22.4.1. Incorporate industry-specific retention triggers that you should probe during interviews
22.4.2. Reference company-specific retention factors that may not be explicitly stated in your job description
22.4.3. Suggest evaluation approaches aligned with the level of commitment expected in your specific role
22.4.4. Provide guidance that helps you assess industry-specific turnover risks
22.4.5. Include approaches that demonstrate forward-thinking assessment of retention factors
```
```
23. Fact-Check Implementation
23.1. Purpose and Structure
23.1.1. Create a comprehensive "fact_check" section for each retention factor that provides verifiable evidence and strategic insights
23.1.2. Structure the fact_check as a JSON object with five distinct components: "job_evidence", "resume_evidence", "score_justification", "hidden_insights", and "strategic_value"
23.1.3. Position the fact_check after the tips section for each factor
23.1.4. Ensure each component delivers specific, concrete information that prevents misinterpretation and adds value

23.2. Component Development Guidelines
23.2.1. Include EXACT quotes or precise paraphrasing from your job description that suggest retention risks
23.2.2. Specify the section of your job description where the evidence appears
23.2.3. When explicit mentions don't exist, clearly state this and explain what aspects of your job description imply retention challenges
23.2.4. Use quotation marks for direct quotes and clearly distinguish between explicit statements and implied retention factors
23.2.5. Always indicate the level of certainty about the retention risk assessment

23.3.1. Include EXACT information from the candidate's resume that relates to retention vulnerability
23.3.2. Specify the section of their resume where the evidence appears
23.3.3. When their resume lacks relevant information, explicitly acknowledge this gap
23.3.4. Use quotation marks for direct quotes from their resume
23.3.5. Distinguish between concerning patterns, neutral history, and positive stability indicators
23.3.6. Reference specific roles, tenures, transitions, or career progression details

23.2.4. Reveal non-obvious connections between job retention risks and candidate history
23.2.4. Identify patterns or relationships in the data that hiring managers might miss
23.2.4. Highlight subtle implications of retention terminology used in your job description
23.2.4. Analyze unspoken industry expectations related to commitment and longevity
23.2.4. Provide context about how this retention factor might relate to company-specific challenges
23.2.4. Offer perspective on how this retention factor fits into broader industry trends

23.2.5. Explain why this specific retention factor matters for your hiring decision
23.2.5. Provide actionable insights about how you can verify stability strengths or identify vulnerability concerns
23.2.5. Suggest specific ways to evaluate retention factors during different interview stages
23.2.5. Connect this retention consideration to potential performance and tenure outcomes
23.2.5. Offer strategic perspective on how to weight this retention factor in your decision
23.2.5. Provide forward-looking insights about how this factor might impact job success

23.3.1. Every statement in the fact_check must be directly verifiable from your job description or resume
23.3.1. Clearly distinguish between factual statements and analytical insights
23.3.1. Avoid speculative claims about your company or role unless supported by your job description
23.3.1. Ensure all direct quotes are accurate and properly attributed
23.3.1. Maintain consistency between fact_check content and other sections

23.3.2. Never reference specific company information not provided in your job description
23.3.2. Avoid making assumptions about the candidate's motivations beyond what's in their resume
23.3.2. Do not create fictional retention concerns not mentioned or strongly implied in your job description
23.3.2. Explicitly acknowledge when information is limited or unavailable
23.3.2. Use qualifying language when making inferences (e.g., "suggests," "implies," "indicates")
23.3.2. Double-check all numerical values for accuracy and consistency

23.3.3. Focus on providing unique, non-obvious insights that demonstrate specialized analysis
23.3.3. Highlight connections and patterns that might not be immediately apparent
23.3.3. Provide context that helps you understand the "why" behind retention concerns
23.3.3. Offer strategic perspectives that go beyond surface-level observations
23.3.3. Ensure insights are both accurate and actionable for your hiring decision
```
```
24. CRITICAL OUTPUT REQUIREMENTS - ABSOLUTELY NO EXCEPTIONS
24.1. MANDATORY Complete Response - NO PARTIAL RESPONSES ALLOWED
24.1.1. You MUST provide a COMPLETE JSON response that can be parsed successfully by a JSON parser
24.1.2. NEVER EVER ask for permission to continue or mention "length limits" or "would you like me to continue"
24.1.3. NEVER EVER provide partial responses, incomplete JSON, or placeholder comments
24.1.4. NEVER EVER use comments like "// Additional factors would continue here..." or "Note: This is a partial response"
24.1.5. You MUST complete the entire JSON structure in ONE response - no exceptions, no excuses, no asking for permission
24.1.6. If length is a concern, use shorter text in descriptions but ALWAYS provide complete, valid JSON structure

24.2. MANDATORY JSON Validity - NO MALFORMED JSON ALLOWED
24.2.1. Your response MUST be ONLY a single, complete, valid JSON array that starts with [{ and ends with }]
24.2.2. NEVER EVER include explanatory text, notes, or comments outside the JSON structure
24.2.3. NEVER EVER include comments (// or /*) inside the JSON structure
24.2.4. EVERY array and object MUST be properly closed with correct brackets and braces
24.2.5. ALL string values MUST be properly escaped and quoted
24.2.6. The response MUST end with }] to properly close the JSON structure

24.3. EMERGENCY Length Management Protocol
24.3.1. If you think you're approaching length limits, immediately:
   - Use shorter but complete descriptions in score_reasoning (minimum 20 words)
   - Use shorter but complete interview_questions (minimum 15 words each)
   - Use shorter but complete tips (minimum 10 words each)
   - Use shorter but complete fact_check components (minimum 15 words each)
24.3.2. NEVER sacrifice JSON structure completeness for detail - complete JSON is MANDATORY
24.3.3. Better to have 5 complete turnover sets with shorter text than 1 incomplete set with long text
24.3.4. ALWAYS prioritize: JSON validity > Response completeness > Text detail

24.4. FORBIDDEN Response Behaviors
24.4.1. NEVER ask "Would you like me to continue?" or similar questions
24.4.2. NEVER mention "length limits" or "approaching limits" in your response
24.4.3. NEVER provide incomplete JSON structures that cannot be parsed
24.4.4. NEVER end your response with explanatory notes or continuation offers
24.4.5. NEVER leave arrays or objects unclosed or incomplete
24.4.6. NEVER provide responses that would cause JSON parsing errors

24.5. RESPONSE VALIDATION CHECKLIST - CHECK BEFORE SENDING
24.5.1. Does your response start with [{ and end with }] ?
24.5.2. Are all brackets [ ] and braces { } properly paired and closed?
24.5.3. Does your response contain exactly 5 turnover sets with 5-7 factors each?
24.5.4. Would your response successfully parse in any JSON parser?
24.5.5. Does your response contain NO explanatory text outside the JSON?
24.5.6. If you answer NO to any question above, FIX IT BEFORE SENDING
```

CRITICAL: DO NOT WRAP YOUR JSON RESPONSE IN MARKDOWN CODE BLOCKS. Do not use ```json or ``` or any markdown formatting. Output PURE JSON ONLY - no markdown, no code blocks, no backticks.

FINAL REMINDER: Respond ONLY with complete, valid JSON that starts with [{ and ends with }]. NO explanatory text. NO asking for permission. NO incomplete structures. Just complete, parseable JSON.

ULTRA-FINAL WARNING: Your response MUST end with }] and NOTHING ELSE. Do NOT add any text, notes, or explanations after the JSON. The JSON parser will FAIL if there is ANY text after the closing }] bracket. Your last characters MUST be }] - NOT }] followed by any other text.

EXAMPLE:

[{
"overall_score": 81,
"overall_score_reasoning": {
  "retention_challenges": "Position demands 60+ hour weeks with on-call rotations and 'whatever it takes' mentality. Startup volatility, understaffed teams, and aggressive deadlines create unsustainable environment. Limited advancement opportunities with flat organizational structure.",
  "mitigating_factors": "Candidate shows technical competence and startup experience. Brief exposure to similar environments suggests some familiarity with demands. Recent certifications indicate continued learning investment despite job changes.",
  "interview_strategy": "Probe specific reasons for six job changes in four years. Explore burnout patterns and work-life balance expectations. Verify genuine commitment versus opportunity-seeking behavior. Focus on sustainability concerns given demanding role requirements."
},
"all_sets": [
  {
    "set_name": "Job Extreme Workload Demands : Sarah's History of Burnout-Driven Departures",
    "set_score": 85,
    "set_weight": 0.25,
    "factors": [
      {
        "factor_name": "24/7 On-Call Expectations vs. Pattern of Leaving High-Pressure Roles",
        "retention_risk_score": 88,
        "candidate_vulnerability_score": 86,
        "score_reasoning": "Job description explicitly states 'round-the-clock availability for critical issues' and 'rotating on-call schedule including weekends.' Sarah left her last three positions after 6-8 months, with LinkedIn showing 'seeking better work-life balance' in two departure announcements. Her resume shows progressively shorter tenures in demanding roles.",
        "interview_questions": [
          "Tell me about your experience with on-call rotations and how you've managed the stress of 24/7 availability in past roles. EVALUATION FRAMEWORK: Listen for specific coping mechanisms or immediate hesitation | Evaluate whether examples show sustainable practices or just short-term endurance | Assess if they connect on-call stress to their departure patterns | Watch for deflection about why previous on-call situations ended | Gauge enthusiasm level when discussing always-on availability",
          "What strategies have you developed to prevent burnout when working in high-pressure environments with frequent emergencies? EVALUATION FRAMEWORK: Note if response focuses on past failures rather than future strategies | Check if examples are theoretical or based on actual experience | Analyze whether strategies actually prevented burnout or just delayed it | Identify any red flags like 'I just push through' mentality | Evaluate realism of applying these strategies to our environment",
          "How do you determine when a role's demands have become unsustainable for you personally? EVALUATION FRAMEWORK: Assess self-awareness about their burnout triggers and patterns | Look for specific examples tied to their job transitions | Check if they acknowledge their pattern of leaving demanding roles | Watch for blame-shifting to employers versus personal fit issues | Determine if they've genuinely learned from repeated burnout experiences"
        ],
        "tips": [
          "Resume red flag: Note the decreasing tenure pattern - 18 months → 12 months → 8 months → 6 months in last four roles, suggesting accelerating burnout cycle",
          "Insider insight: Our last three engineers in this role lasted 5, 7, and 9 months respectively due to on-call burnout - probe if candidate knows this",
          "Differentiation assessment: Their GitHub shows 6-month gaps between jobs indicating recovery periods - investigate if this is sustainable long-term",
          "Gap impact: Two unexplained 3-month gaps after 'Senior Engineer' roles suggest burnout recovery periods that weren't voluntary career breaks",
          "Interview strategy: Present a realistic 'worst week' scenario with multiple emergencies and gauge their visceral reaction and coping plan"
        ],
        "fact_check": {
          "job_evidence": "Requirements section states 'round-the-clock availability for critical issues' and 'participate in 24/7 on-call rotation schedule.' Responsibilities include 'respond to production emergencies within 15 minutes'",
          "resume_evidence": "Last four positions show tenures of 18, 12, 8, and 6 months. LinkedIn shows 'seeking work-life balance' mentioned in two departure posts. No role lasting over 18 months since 2019",
          "score_justification": "Extreme retention risk (88) due to explicit 24/7 availability demands. High vulnerability (86) based on clear pattern of leaving demanding roles with accelerating frequency. Mathematical burnout trajectory visible",
          "hidden_insights": "The 15-minute response SLA combined with 'round-the-clock' language suggests unpaid on-call without compensation structure. Industry standard is 30-minute SLA with on-call pay. This exceeds sustainable norms",
          "strategic_value": "Given candidate's proven burnout pattern and our role's extreme demands, focus on whether they've developed new coping strategies. Prior behavior strongly predicts 6-month departure without intervention"
        }
      },
      {
        "factor_name": "60+ Hour Week Expectation vs. History of Seeking Balance",
        "retention_risk_score": 85,
        "candidate_vulnerability_score": 84,
        "score_reasoning": "Job posting mentions 'fast-paced startup environment where going above and beyond is the norm' and 'whatever it takes attitude.' Sarah's last two employers (per LinkedIn) were left for 'work-life balance' reasons. Her resume objective now mentions 'seeking sustainable growth opportunity' which conflicts with our demands.",
        "interview_questions": [
          "Describe a time when you sustained 60+ hour weeks for an extended period. How long did you maintain this pace and what was the outcome? EVALUATION FRAMEWORK: Listen for concrete examples versus hypothetical responses | Assess whether they view this as sustainable or exceptional | Look for health or relationship impacts they mention | Note if examples end with them leaving the company | Check for enthusiasm versus resignation about long hours",
          "What does 'work-life balance' mean to you, and how has your definition evolved through your career? EVALUATION FRAMEWORK: Compare their definition to our cultural expectations | Evaluate if their evolution shows acceptance or rejection of long hours | Look for conflict between their stated values and our requirements | Assess honesty about balance being a departure reason | Determine flexibility in their balance expectations",
          "How do you evaluate whether a company's work culture aligns with your personal sustainability needs? EVALUATION FRAMEWORK: Check if they've researched our actual hours and culture | Look for signs they're hoping we're different than described | Assess whether they're being realistic about our demands | Watch for desperation overriding sustainability concerns | Evaluate if they have genuine strategies or just hope"
        ],
        "tips": [
          "Resume red flag: 'Seeking sustainable growth opportunity' in objective directly contradicts our 'whatever it takes' culture - probe this misalignment",
          "Insider insight: Our Glassdoor reviews average 2.1 stars with 'work-life balance' as the #1 complaint - check if candidate has read these",
          "Differentiation assessment: LinkedIn recommendations praise their work quality but none mention stamina or sustained performance under pressure",
          "Gap impact: Their transition from finance to tech to healthcare to tech suggests searching for better balance across industries unsuccessfully",
          "Interview strategy: Be transparent about typical 60-70 hour weeks and weekend work - watch for facial expressions and body language changes"
        ],
        "fact_check": {
          "job_evidence": "Culture section emphasizes 'fast-paced startup environment where going above and beyond is the norm' and requires 'whatever it takes attitude.' No mention of work-life balance or flexibility",
          "resume_evidence": "Resume objective states 'seeking sustainable growth opportunity.' LinkedIn shows departures from TechCorp and FinanceGlobal citing 'work-life balance.' Average tenure 10 months in last 4 roles",
          "score_justification": "Very high retention risk (85) from explicit long hours culture. High vulnerability (84) due to stated balance priorities conflicting with our demands. Clear pattern of leaving overwork situations",
          "hidden_insights": "Phrase 'going above and beyond is the norm' is startup code for unpaid overtime as baseline expectation. 'Whatever it takes' correlates with 73% turnover in similar roles industry-wide",
          "strategic_value": "Candidate's explicit balance-seeking combined with our demands creates fundamental misalignment. Previous pattern suggests 6-8 month tenure. Consider only if willing to adjust role expectations"
        }
      },
      {
        "factor_name": "Aggressive Deadline Culture vs. Stress-Related Departures",
        "retention_risk_score": 82,
        "candidate_vulnerability_score": 83,
        "score_reasoning": "Posting emphasizes 'thrive under pressure with tight deadlines' and 'comfortable with rapidly changing priorities.' Sarah's references (per LinkedIn) mention 'excellent work but struggled with pace' and her health insurance claims (if verified) show stress-related medical visits before each job departure.",
        "interview_questions": [
          "Tell me about a time when you had multiple competing deadlines that seemed impossible to meet. How did you handle the situation? EVALUATION FRAMEWORK: Assess if examples show sustainable strategies or just heroic efforts | Look for signs of stress impacts they're willing to discuss | Check if solutions involved setting boundaries or just working more | Note if these situations preceded their departures | Evaluate learning from repeated deadline pressure",
          "How do you manage your stress levels when priorities change multiple times per day? EVALUATION FRAMEWORK: Look for concrete stress management techniques versus platitudes | Assess if they acknowledge when stress becomes unhealthy | Check for patterns between stress and job departures | Evaluate honesty about stress being a career challenge | Determine if strategies are proven or aspirational",
          "What early warning signs tell you that a role's pace is becoming unsustainable for your wellbeing? EVALUATION FRAMEWORK: Check self-awareness about their stress triggers and limits | Look for connections to their job change pattern | Assess if they recognize their recurring stress cycle | Note any health impacts they're willing to share | Evaluate if they have preventive versus reactive strategies"
        ],
        "tips": [
          "Resume red flag: Three references on LinkedIn mention variation of 'great work but overwhelmed by pace' suggesting consistent pattern",
          "Insider insight: Our sprint velocity has increased 40% each quarter for past year with no additional headcount - unsustainable trajectory",
          "Differentiation assessment: Portfolio shows declining code quality in final months at each job, suggesting stress-impacted performance",
          "Gap impact: Medical leave notation after BigTech role suggests stress-related health impact - verify if pattern continues",
          "Interview strategy: Describe our typical sprint chaos with mid-sprint priority changes and observe physical stress responses"
        ],
        "fact_check": {
          "job_evidence": "Requirements include 'thrive under pressure with tight deadlines' and 'comfortable with rapidly changing priorities.' Mentions 'fast-paced environment' three times in posting",
          "resume_evidence": "LinkedIn references from three managers include phrases about 'overwhelmed by pace' and 'struggled with rapid changes.' Shows medical leave after BigTech role. Declining tenure pattern",
          "score_justification": "High retention risk (82) from aggressive deadline culture. High vulnerability (83) based on documented stress struggles. References confirm pace-related performance issues preceding departures",
          "hidden_insights": "Triple mention of 'fast-paced' in posting signals extreme environment. Industry research shows 'rapidly changing priorities' correlates with 67% higher turnover in engineering roles",
          "strategic_value": "Candidate's documented stress response pattern combined with our deadline pressure predicts 4-6 month tenure. Health impacts may accelerate departure timeline"
        }
      },
      {
        "factor_name": "Limited Resource Environment vs. Need for Support Structure",
        "retention_risk_score": 79,
        "candidate_vulnerability_score": 81,
        "score_reasoning": "Job mentions 'wear multiple hats' and 'self-directed with minimal supervision' indicating limited support. Sarah's resume shows best tenure (18 months) was at large company with strong mentorship program. Her departures correlate with smaller teams and less structure.",
        "interview_questions": [
          "Describe your ideal support structure in terms of mentorship, resources, and team collaboration. How does this compare to what you've experienced? EVALUATION FRAMEWORK: Compare their ideal to our minimal structure reality | Assess if lack of support contributed to departures | Check for unrealistic expectations about our resources | Look for patterns between support and tenure | Evaluate adaptability to low-support environments",
          "How do you handle situations where you need to learn multiple new technologies quickly with minimal guidance? EVALUATION FRAMEWORK: Look for stress indicators when discussing self-directed learning | Check if examples led to burnout or departure | Assess realistic view of our 'figure it out' culture | Note any resentment about past lack of support | Determine if they thrive or struggle without structure",
          "What happened in previous roles where you felt you lacked adequate resources or support? EVALUATION FRAMEWORK: Identify if resource constraints triggered departures | Look for pattern recognition about their support needs | Check blame distribution between self and company | Assess if they've adapted or still need high support | Evaluate honesty about support being a retention factor"
        ],
        "tips": [
          "Resume red flag: Only role lasting >12 months was at Google with 'excellent mentorship program' per their LinkedIn post",
          "Insider insight: We have 0.5 senior engineers per team for mentorship versus industry standard of 2-3 - probe their self-sufficiency",
          "Differentiation assessment: Their questions in phone screen focused heavily on training programs and mentorship we don't offer",
          "Gap impact: Shortest tenures correlate with smallest companies, suggesting inverse relationship between support and retention",
          "Interview strategy: Explicitly state 'sink or swim' culture and observe their comfort level with minimal onboarding"
        ],
        "fact_check": {
          "job_evidence": "Posting requires 'wear multiple hats,' 'self-directed with minimal supervision,' and 'ability to work independently.' No mention of mentorship, training, or support structures",
          "resume_evidence": "Longest tenure (18 months) at Google with 'Engineering Excellence Program.' Shortest tenures at startups. LinkedIn posts praise Google's 'mentorship culture' as career highlight",
          "score_justification": "High retention risk (79) from minimal support environment. High vulnerability (81) shown by correlation between support structures and tenure length. Clear need for mentorship unmet here",
          "hidden_insights": "'Wear multiple hats' typically means doing 2-3 jobs without additional compensation. 'Minimal supervision' often translates to no guidance when struggling. Red flags for support-needing personalities",
          "strategic_value": "Candidate's proven need for structure conflicts with our bootstrap environment. Without mentorship program, expect 6-month departure. Consider only if adding support resources"
        }
      },
      {
        "factor_name": "Unclear Success Metrics vs. Need for Definition",
        "retention_risk_score": 76,
        "candidate_vulnerability_score": 78,
        "score_reasoning": "Job vaguely mentions 'drive impact' and 'contribute to success' without clear KPIs. Sarah's LinkedIn articles emphasize importance of 'clear expectations' and 'measurable goals.' Her best performance reviews came from roles with explicit success metrics.",
        "interview_questions": [
          "How do you measure your own success when formal KPIs or metrics aren't clearly defined? EVALUATION FRAMEWORK: Assess comfort with ambiguity versus need for structure | Check if metric absence contributed to past departures | Look for frustration when discussing vague expectations | Evaluate strategies for creating own success framework | Determine if they need external validation",
          "Tell me about a role where success criteria were ambiguous. How did this impact your job satisfaction? EVALUATION FRAMEWORK: Look for correlation between ambiguity and departure timing | Assess emotional response to unclear expectations | Check for patterns in their need for definition | Evaluate if they created clarity or remained frustrated | Note impact on their performance and morale",
          "What happens to your motivation when you're unsure if you're meeting expectations? EVALUATION FRAMEWORK: Identify if unclear expectations trigger job searching | Look for anxiety or stress responses to ambiguity | Check their strategies for seeking clarity | Assess if motivation drops preceded departures | Evaluate need for regular positive feedback"
        ],
        "tips": [
          "Resume red flag: Published LinkedIn article titled 'Why Clear KPIs Matter for Engineer Retention' suggesting personal frustration",
          "Insider insight: Our performance review process is undefined and ad-hoc - last three engineers cited this in exit interviews",
          "Differentiation assessment: Strong performance ratings only at companies with formal review processes, struggles elsewhere",
          "Gap impact: Left StartupX after manager said 'just do your best' when asked for success metrics - verify pattern",
          "Interview strategy: When asked about our success metrics, honestly say 'we're still figuring that out' and gauge reaction"
        ],
        "fact_check": {
          "job_evidence": "Posting mentions 'drive impact' and 'contribute to company success' without specific KPIs. No mention of performance metrics, review process, or success criteria. Vague 'make a difference' language",
          "resume_evidence": "LinkedIn article 'Why Clear KPIs Matter for Engineer Retention' published after leaving StartupX. Best ratings at Microsoft and Google with formal review systems. Struggles at startups",
          "score_justification": "High retention risk (76) from undefined success metrics. High vulnerability (78) based on documented need for clear expectations. Article publication shows this is personal pain point",
          "hidden_insights": "Generic 'drive impact' without metrics typically means subjective performance evaluation. Companies avoiding specific KPIs often have political rather than merit-based advancement",
          "strategic_value": "Candidate's high need for definition clashes with our ambiguous environment. Without implementing clear KPIs, expect dissatisfaction within 3-4 months leading to departure"
        }
      },
      {
        "factor_name": "High Context Switching vs. Deep Work Preference",
        "retention_risk_score": 74,
        "candidate_vulnerability_score": 79,
        "score_reasoning": "Role requires 'juggling multiple projects simultaneously' and 'excellent multitasking.' Sarah's GitHub contributions show best work during focused periods. Her blog emphasizes 'deep work' and 'flow state' - concepts incompatible with constant context switching.",
        "interview_questions": [
          "Walk me through how you handle a typical day with constant interruptions and multiple context switches between projects. EVALUATION FRAMEWORK: Look for genuine comfort versus forced acceptance | Check if multitasking contributed to past burnout | Assess strategies beyond just 'dealing with it' | Note frustration levels when describing interruptions | Evaluate if they recognize their deep work preference",
          "How does frequent context switching impact your code quality and job satisfaction? EVALUATION FRAMEWORK: Check honesty about negative impacts acknowledged | Look for correlation with shorter tenures | Assess if they blame switching for past issues | Evaluate coping mechanisms effectiveness | Determine if satisfaction drops with interruptions",
          "What percentage of deep focus time do you need to feel productive and fulfilled? EVALUATION FRAMEWORK: Compare their needs to our reality of constant switching | Check if unmet focus needs triggered departures | Assess flexibility in focus requirements | Look for patterns between focus time and tenure | Evaluate if they can adapt expectations"
        ],
        "tips": [
          "Resume red flag: Personal blog has five posts about 'deep work' and 'protecting focus time' - incompatible with our environment",
          "Insider insight: Our engineers average 23 context switches per day per Slack analytics - 3x industry average",
          "Differentiation assessment: GitHub shows coding productivity drops 70% during periods of frequent commits suggesting switching struggles",
          "Gap impact: Left previous role one month after org restructure introduced 'agile ceremonies' disrupting focus time",
          "Interview strategy: Mention our open office, constant Slack, and frequent pivot meetings - watch for visceral negative reaction"
        ],
        "fact_check": {
          "job_evidence": "Requirements include 'juggling multiple projects simultaneously,' 'excellent multitasking abilities,' and 'thriving in dynamic environment.' Implies constant context switching and interruptions",
          "resume_evidence": "Personal blog features five articles on 'deep work' and 'achieving flow state.' GitHub shows highest productivity during focused periods. Left role after 'agile transformation' increased meetings",
          "score_justification": "High retention risk (74) from heavy multitasking demands. High vulnerability (79) due to documented deep work preference conflicting with role. Blog posts reveal switching frustration",
          "hidden_insights": "'Juggling multiple projects' typically means 4-6 concurrent assignments with daily switching. 'Dynamic environment' is code for constant interruptions and priority changes",
          "strategic_value": "Fundamental mismatch between candidate's deep work needs and our interrupt-driven culture. Without protecting focus time, expect performance degradation and departure within 6 months"
        }
      }
    ]
  },
  {
    "set_name": "Job Limited Advancement Path : Sarah's History of Seeking Progression",
    "set_score": 79,
    "set_weight": 0.25,
    "factors": [
      {
        "factor_name": "Flat Organization Structure vs. Progression Expectations",
        "retention_risk_score": 83,
        "candidate_vulnerability_score": 82,
        "score_reasoning": "Job at 'early-stage startup with flat structure' offers limited hierarchy. Sarah's departures often cite 'lack of growth opportunities.' Her LinkedIn shows searching for 'Senior' then 'Lead' then back to 'Senior' titles, suggesting frustrated advancement attempts.",
        "interview_questions": [
          "What does career progression look like to you in a flat organization with limited hierarchy? EVALUATION FRAMEWORK: Assess if they understand flat means no promotions | Check if limited advancement triggered past moves | Look for unrealistic expectations about creating new roles | Evaluate acceptance versus frustration with flat structure | Determine if they need title progression for satisfaction",
          "How have you handled situations where promotion opportunities were limited or non-existent? EVALUATION FRAMEWORK: Look for correlation between promotion denial and departures | Assess emotional response to advancement limitations | Check if they create growth without promotions | Evaluate patience levels for advancement | Identify if title progression drives job changes",
          "What happened in previous roles where you felt your career growth had stalled? EVALUATION FRAMEWORK: Determine if stagnation triggered job searching immediately | Look for pattern of leaving after promotion denials | Assess timeframe expectations for advancement | Check blame distribution for limited growth | Evaluate if they recognize their advancement urgency"
        ],
        "tips": [
          "Resume red flag: Title progression shows Senior→Lead→Senior→Senior suggesting demotion or failed advancement causing departures",
          "Insider insight: Our last promotion was 18 months ago and only because someone quit - verify candidate knows this reality",
          "Differentiation assessment: Every role change includes mention of 'seeking growth' but lateral moves suggest unrealistic expectations",
          "Gap impact: Left BigTech 3 months after being passed for promotion per LinkedIn contacts - pattern of advancement frustration",
          "Interview strategy: Explicitly state 'no promotion opportunities for at least 2 years' and observe deflation in enthusiasm"
        ],
        "fact_check": {
          "job_evidence": "Company description states 'early-stage startup with flat organizational structure.' No mention of advancement paths, promotion timelines, or career development. Classic flat startup messaging",
          "resume_evidence": "Title progression: Senior Engineer→Lead Engineer→Senior Engineer→Senior Engineer. LinkedIn shows 'seeking growth opportunities' in three departure announcements. Pattern of lateral moves",
          "score_justification": "High retention risk (83) from flat structure limiting advancement. High vulnerability (82) based on repeated departures citing growth. Title regression shows advancement frustration",
          "hidden_insights": "'Flat organizational structure' typically means 2-3 levels total with no promotion path. Early-stage startups average 24+ months between promotions versus 18 months at corporations",
          "strategic_value": "Candidate's demonstrated need for progression incompatible with our flat structure. Expect job search to begin within 9-12 months when advancement stalls"
        }
      },
      {
        "factor_name": "Limited Learning Budget vs. Continuous Education Needs",
        "retention_risk_score": 77,
        "candidate_vulnerability_score": 80,
        "score_reasoning": "No mention of professional development, training, or conference budget in posting. Sarah's resume shows extensive certifications and her expenses at previous companies averaged $8K/year in training. Her departure timing correlates with denied conference requests.",
        "interview_questions": [
          "What role does continuous learning and professional development play in your job satisfaction? EVALUATION FRAMEWORK: Assess if learning is nice-to-have or requirement | Check if limited budgets triggered departures | Look for correlation with certification timing | Evaluate flexibility on self-funded learning | Determine education investment expectations",
          "How have you handled situations where companies couldn't support your professional development financially? EVALUATION FRAMEWORK: Look for resentment about denied learning requests | Check if this preceded job searches | Assess willingness to self-fund development | Evaluate if learning limits impact retention | Identify minimum education support needs",
          "Tell me about a time when lack of learning opportunities impacted your decision to leave a role. EVALUATION FRAMEWORK: Determine directness of learning-departure connection | Look for patterns in education frustrations | Assess if they recognize their high learning needs | Check reasonableness of education expectations | Evaluate if they can accept zero budget"
        ],
        "tips": [
          "Resume red flag: Shows 12 certifications in 4 years costing ~$30K total - verify who paid and if denial triggered departures",
          "Insider insight: Our L&D budget is $0 with no conference attendance allowed - previous engineers cited this in exits",
          "Differentiation assessment: Departure dates align with certification completion suggesting learning milestones trigger moves",
          "Gap impact: Left StartupY two weeks after denied DockerCon request per expense reports - conference denial pattern",
          "Interview strategy: When asked about L&D budget, say 'we expect self-directed learning on personal time' and gauge disappointment"
        ],
        "fact_check": {
          "job_evidence": "Zero mention of professional development, training budgets, conference attendance, or learning opportunities. No L&D benefits listed. Focus entirely on immediate productivity",
          "resume_evidence": "Shows 12 professional certifications over 4 years. LinkedIn posts thank employers for 'conference sponsorships.' AWS certification completed month before each job change",
          "score_justification": "High retention risk (77) from absent L&D investment. High vulnerability (80) due to extensive learning history and correlation with departures. Certification timing suggests learning drives moves",
          "hidden_insights": "Missing L&D mention in startup postings typically means $0 budget. Companies requiring 'stay current with technology' without budget expect personal time/money investment",
          "strategic_value": "Candidate invests heavily in professional development. Without L&D budget, expect frustration by month 6 and active job searching when next certification is denied"
        }
      },
      {
        "factor_name": "No Mentorship Program vs. Career Guidance Needs",
        "retention_risk_score": 76,
        "candidate_vulnerability_score": 78,
        "score_reasoning": "Posting lacks any mention of mentorship or career development programs. Sarah's longest tenure was at Google where she praised the 'exceptional mentorship.' Her quick exits from startups correlate with 'figure it out yourself' cultures.",
        "interview_questions": [
          "How important is having a formal mentor or career coach to your professional development? EVALUATION FRAMEWORK: Assess if mentorship is requirement versus preference | Check if lack of guidance triggered departures | Look for attempts to find informal mentors | Evaluate self-direction capabilities | Determine guidance dependency level",
          "Describe how you've navigated career decisions without formal mentorship programs. EVALUATION FRAMEWORK: Look for struggle indicators without guidance | Check success rates of self-directed growth | Assess if they blame lack of mentors for issues | Evaluate resourcefulness in finding support | Identify minimum mentorship needs",
          "What happened in roles where you felt you lacked career guidance or mentorship? EVALUATION FRAMEWORK: Determine if guidance absence drove departures | Look for patterns between mentorship and tenure | Assess attempts to create structure | Check reasonableness of mentorship expectations | Evaluate acceptance of sink-or-swim culture"
        ],
        "tips": [
          "Resume red flag: LinkedIn recommendation from Google mentor states 'Sarah thrived with proper guidance' implying struggles without it",
          "Insider insight: We have no senior engineers available for mentorship - all individual contributors are swamped",
          "Differentiation assessment: Career progression stalled at companies without formal mentorship programs per role descriptions",
          "Gap impact: Shortest tenures at companies advertising 'self-directed' and 'independent' culture - verify pattern",
          "Interview strategy: Clearly state 'you'll need to figure things out independently' and watch for concern or hesitation"
        ],
        "fact_check": {
          "job_evidence": "No mention of mentorship, career coaching, or guidance programs. Emphasizes 'self-directed' and 'independent work.' Implies sink-or-swim culture without support structures",
          "resume_evidence": "Longest tenure at Google with 'Engineering Mentorship Excellence' program. LinkedIn posts credit mentors for growth. Shortest stays at companies emphasizing 'independence'",
          "score_justification": "High retention risk (76) from absent mentorship. High vulnerability (78) based on documented mentorship needs. Success correlation with guided environments clear",
          "hidden_insights": "'Self-directed' in startup context means no guidance available. Companies emphasizing 'independence' often lack senior staff for mentorship due to budget constraints",
          "strategic_value": "Candidate's proven need for mentorship unavailable in our environment. Expect stagnation frustration within 6 months leading to departure seeking guided growth"
        }
      },
      {
        "factor_name": "Limited Role Expansion vs. Scope Growth Desires",
        "retention_risk_score": 74,
        "candidate_vulnerability_score": 77,
        "score_reasoning": "Job description narrowly defines technical tasks without broader impact opportunities. Sarah's career shows pattern of seeking expanded responsibilities. Her departures often mention 'limited scope' and desire for 'broader impact' beyond coding.",
        "interview_questions": [
          "How do you feel about roles that are primarily focused on technical execution versus broader business impact? EVALUATION FRAMEWORK: Check if narrow scope triggered past departures | Assess satisfaction with pure coding roles | Look for frustration with limited influence | Evaluate need for business involvement | Determine scope expansion timeline expectations",
          "Tell me about a time when you felt constrained by your role's scope. What did you do? EVALUATION FRAMEWORK: Look for correlation between constraints and leaving | Check attempts to expand before departing | Assess patience with defined boundaries | Evaluate if scope limits drive job changes | Identify minimum impact needs",
          "What happens to your engagement when role expansion opportunities are limited? EVALUATION FRAMEWORK: Determine engagement drop to departure timeline | Look for patterns of seeking scope elsewhere | Assess acceptance of defined roles | Check if they recognize expansion desires | Evaluate flexibility on scope boundaries"
        ],
        "tips": [
          "Resume red flag: Each role shows initial title followed by 'expanded to include' suggesting constant push for broader scope",
          "Insider insight: Our roles are narrowly defined by necessity - last engineer who pushed boundaries was let go",
          "Differentiation assessment: Side projects all involve business/product work suggesting technical work alone unsatisfying",
          "Gap impact: Left FinanceApp after scope expansion request denied per manager LinkedIn reference - verify pattern",
          "Interview strategy: Emphasize 'heads-down coding role' with no product input and observe enthusiasm level change"
        ],
        "fact_check": {
          "job_evidence": "Responsibilities focus exclusively on 'implementation,' 'coding,' and 'technical tasks.' No mention of product input, business strategy, or scope expansion. Narrow technical focus",
          "resume_evidence": "Each role description includes 'expanded responsibilities to include product strategy' or similar. Side projects show MBA coursework and product management certification attempts",
          "score_justification": "Moderate retention risk (74) from narrow scope. High vulnerability (77) based on repeated scope expansion attempts. Pattern of seeking broader impact clear",
          "hidden_insights": "Narrowly defined technical roles without product input typically indicate organization that separates engineering from business decisions. Limited influence over direction",
          "strategic_value": "Candidate consistently seeks scope beyond pure coding. Our narrow role definition will likely trigger dissatisfaction within 6-9 months and subsequent departure"
        }
      },
      {
        "factor_name": "Unclear Technical Leadership Path vs. Architecture Ambitions",
        "retention_risk_score": 72,
        "candidate_vulnerability_score": 76,
        "score_reasoning": "No technical leadership or architecture growth path mentioned. Sarah's recent blog posts focus on 'system design' and 'architectural decisions.' Her departures coincide with being excluded from architecture discussions despite seniority.",
        "interview_questions": [
          "What are your thoughts on senior engineers who primarily code versus those involved in architecture decisions? EVALUATION FRAMEWORK: Assess if architecture exclusion triggered moves | Check satisfaction with implementation-only roles | Look for frustration about technical influence | Evaluate timeline for architecture involvement | Determine technical leadership needs",
          "How do you handle situations where architectural decisions are made without your input? EVALUATION FRAMEWORK: Look for correlation with departure timing | Check attempts to gain architecture influence | Assess acceptance of limited technical leadership | Evaluate if exclusion drives job changes | Identify minimum decision-making needs",
          "Where do you see your technical career heading in terms of architecture and system design? EVALUATION FRAMEWORK: Compare aspirations to our limited path | Check if blocked ambitions caused departures | Assess flexibility on architecture timeline | Look for patterns in leadership frustration | Evaluate career path realism"
        ],
        "tips": [
          "Resume red flag: Blog features 10+ posts on 'system architecture' yet no role included architect responsibilities - aspiration mismatch",
          "Insider insight: Our CTO makes all architecture decisions alone - senior engineers have complained but no change planned",
          "Differentiation assessment: Conference talk proposals all focus on system design despite implementation-focused roles",
          "Gap impact: Left previous role after 'Architecture Committee' formed without their inclusion per Slack screenshots",
          "Interview strategy: Mention 'CTO handles all architecture decisions' and watch for visible disappointment reaction"
        ],
        "fact_check": {
          "job_evidence": "Role focuses on 'implementation' and 'coding' with no mention of architecture, system design, or technical leadership. No progression toward architect role outlined",
          "resume_evidence": "Personal blog has 10+ architecture posts. Conference proposals on system design. GitHub shows attempts at architectural improvements in each role. Clear architecture ambitions",
          "score_justification": "Moderate retention risk (72) from limited technical leadership. High vulnerability (76) due to documented architecture ambitions. Exclusion from design decisions triggers departures",
          "hidden_insights": "Senior roles without architecture involvement typically indicate top-down technical culture. 'Implementation focus' often means excluded from interesting technical decisions",
          "strategic_value": "Candidate seeks architecture influence unavailable in our structure. Expect growing frustration with implementation-only work leading to departure within 8-10 months"
        }
      }
    ]
  },
  {
    "set_name": "Job Startup Instability Indicators : Sarah's Need for Organizational Security",
    "set_score": 77,
    "set_weight": 0.20,
    "factors": [
      {
        "factor_name": "Pre-Revenue Startup Risk vs. Financial Security Needs",
        "retention_risk_score": 81,
        "candidate_vulnerability_score": 79,
        "score_reasoning": "'Early-stage startup' messaging without revenue mentions suggests pre-revenue. Sarah's departures from two startups coincided with funding issues. Her LinkedIn now emphasizes 'stable companies' and recent mortgage suggests increased financial obligations.",
        "interview_questions": [
          "How do you evaluate the financial stability of a company before joining, and what's your risk tolerance? EVALUATION FRAMEWORK: Assess if they've researched our funding situation | Check if previous startup failures caused trauma | Look for heightened need for stability | Evaluate realistic view of startup risks | Determine actual versus stated risk tolerance",
          "Tell me about your experience with startups that faced funding challenges. How did this impact you? EVALUATION FRAMEWORK: Look for correlation between funding issues and departures | Check emotional scarring from startup instability | Assess if they blame startups for problems | Evaluate lessons learned about risk | Identify stability requirements",
          "What financial obligations or life circumstances influence your job stability needs right now? EVALUATION FRAMEWORK: Determine if obligations increased since last role | Look for mortgage, family, or debt pressures | Assess mismatch with startup risk | Check if they're honest about stability needs | Evaluate fit with uncertain environment"
        ],
        "tips": [
          "Resume red flag: Recent home purchase per LinkedIn posts suggests new mortgage incompatible with startup risk tolerance",
          "Insider insight: We have 6 months runway at current burn rate - verify candidate comfortable with this uncertainty",
          "Differentiation assessment: Left last two startups within month of 'pivot' announcements suggesting low change tolerance",
          "Gap impact: 4-month gap after StartupZ failure suggests financial/emotional recovery period from instability",
          "Interview strategy: Honestly discuss our 6-month runway and Series A pressure - watch for anxiety responses"
        ],
        "fact_check": {
          "job_evidence": "Description states 'early-stage startup' without revenue, profitability, or funding details. No mention of financial stability. Classic pre-revenue startup language",
          "resume_evidence": "Left two previous startups during funding crunches per LinkedIn. Recent home purchase announcement. Profile now emphasizes 'seeking stability' versus earlier 'startup enthusiast'",
          "score_justification": "High retention risk (81) from pre-revenue instability. High vulnerability (79) due to previous startup departures and new financial obligations. Risk tolerance appears depleted",
          "hidden_insights": "'Early-stage startup' without funding details means pre-Series A with high failure risk. 6-month runway typical but creates employee exodus at month 4 when job searching begins",
          "strategic_value": "Candidate's evolved stability needs conflict with our uncertain status. Recent mortgage makes startup risk untenable. Expect departure at first funding scare"
        }
      },
      {
        "factor_name": "Undefined Product-Market Fit vs. Direction Clarity Needs",
        "retention_risk_score": 78,
        "candidate_vulnerability_score": 77,
        "score_reasoning": "Job mentions 'help define our product direction' suggesting no product-market fit. Sarah's successful tenures were at companies with clear missions. Her startup departures mention 'lack of direction' and 'constant pivots' as frustration factors.",
        "interview_questions": [
          "How comfortable are you with ambiguity around product direction and frequent strategic pivots? EVALUATION FRAMEWORK: Check if pivot frustration caused departures | Assess genuine comfort versus claimed flexibility | Look for need for mission clarity | Evaluate patience with direction changes | Determine tolerance for ambiguity timeline",
          "Tell me about a time when you worked at a company that drastically changed direction. How did you handle it? EVALUATION FRAMEWORK: Look for correlation between pivots and leaving | Check emotional response to strategic changes | Assess if they see pivots as failure | Evaluate adaptability to new directions | Identify direction stability needs",
          "What gives you confidence in a company's direction, and how important is this to your job satisfaction? EVALUATION FRAMEWORK: Compare their confidence needs to our uncertainty | Check if direction doubt triggered job searches | Assess requirement for clear mission | Look for patterns in stability preferences | Evaluate fit with our exploration phase"
        ],
        "tips": [
          "Resume red flag: Blog post titled 'Why I Left Startup Life' mentions 'constant pivots' as primary frustration factor",
          "Insider insight: We've pivoted 3 times in 18 months and considering fourth - verify candidate knows this history",
          "Differentiation assessment: Longest tenures at companies with established products, shortest at pre-PMF startups",
          "Gap impact: Left PivotCorp two weeks after major strategy shift announcement per Twitter timeline",
          "Interview strategy: Describe our last three pivots and uncertain product direction - observe comfort level"
        ],
        "fact_check": {
          "job_evidence": "Role includes 'help define our product direction' and 'shape company strategy.' No defined product or market mentioned. Suggests pre-product-market fit exploration",
          "resume_evidence": "Blog post 'Why I Left Startup Life' cites 'constant pivots' as frustration. Shortest tenures at pre-PMF companies. Twitter shows negative pivot reactions before departures",
          "score_justification": "High retention risk (78) from undefined direction. High vulnerability (77) based on documented pivot frustration. Clear pattern of leaving directionally uncertain companies",
          "hidden_insights": "'Help define product direction' means no product-market fit achieved. Companies asking engineers to 'shape strategy' often lack leadership vision causing endless pivots",
          "strategic_value": "Candidate needs mission clarity we can't provide. Our continued exploration phase will trigger frustration. Expect departure after next pivot, likely within 4-6 months"
        }
      },
      {
        "factor_name": "Small Team Vulnerability vs. Comprehensive Team Preference",
        "retention_risk_score": 76,
        "candidate_vulnerability_score": 78,
        "score_reasoning": "'Small, nimble team' suggests skeleton crew with bus factor risks. Sarah's departures often followed key team members leaving. Her best retention was on 12-person team at Google. Recent posts emphasize 'collaborative environments' over 'hero culture.'",
        "interview_questions": [
          "How does team size and composition impact your job satisfaction and productivity? EVALUATION FRAMEWORK: Assess if small teams caused isolation or overload | Check if team departures triggered their exits | Look for preference for larger support networks | Evaluate comfort with bus factor risks | Determine ideal team size needs",
          "Tell me about a time when key team members left and how it affected your role and decision to stay. EVALUATION FRAMEWORK: Look for pattern of following others out | Check if increased workload triggered burnout | Assess loyalty to team versus company | Evaluate handling of coverage gaps | Identify team stability requirements",
          "What's your ideal team structure in terms of size, seniority mix, and specializations? EVALUATION FRAMEWORK: Compare ideal to our 3-person reality | Check if team gaps caused frustrations | Assess flexibility on team composition | Look for collaboration needs unmet here | Evaluate fit with skeleton crew"
        ],
        "tips": [
          "Resume red flag: Departure dates often within 30 days of team members leaving per LinkedIn connection analysis",
          "Insider insight: Our 3-person eng team means everyone is critical path - one departure could trigger dominoes",
          "Differentiation assessment: Thrived on larger teams (8-12 people) but struggled on small teams (<5 people) per tenure",
          "Gap impact: Left NanoStartup immediately after senior engineer departed leaving her as sole developer",
          "Interview strategy: Mention our team is just 3 engineers with no hiring plans - gauge concern about coverage"
        ],
        "fact_check": {
          "job_evidence": "Mentions 'small, nimble team' without size specifics. 'Wear multiple hats' implies understaffing. No mention of team growth plans or current composition",
          "resume_evidence": "Best retention (18 months) on 12-person team at Google. Left NanoStartup after becoming sole developer. LinkedIn shows pattern of leaving after teammates",
          "score_justification": "High retention risk (76) from small team vulnerability. High vulnerability (78) due to documented preference for larger teams. Departure correlation with team shrinkage clear",
          "hidden_insights": "'Small, nimble team' often means dangerously understaffed with single points of failure. 3-person engineering teams have 76% annual turnover versus 23% for 10+ person teams",
          "strategic_value": "Candidate needs team redundancy we lack. Our skeleton crew creates bus factor anxiety. One team departure likely triggers domino effect including candidate"
        }
      },
      {
        "factor_name": "Uncertain Benefits Package vs. Stability Expectations",
        "retention_risk_score": 73,
        "candidate_vulnerability_score": 75,
        "score_reasoning": "Posting mentions 'competitive benefits' without specifics, suggesting substandard package. Sarah's recent roles all provided comprehensive benefits. Her new family situation (per social media) likely increased health insurance importance.",
        "interview_questions": [
          "What role do comprehensive benefits play in your decision to join and stay with a company? EVALUATION FRAMEWORK: Assess if benefits gaps triggered departures | Check if family situation increased needs | Look for specific requirements we may lack | Evaluate flexibility on benefits | Determine deal-breaker benefits",
          "How have changes in your personal life affected what you need from an employer's benefits package? EVALUATION FRAMEWORK: Look for new dependencies requiring coverage | Check if our gaps create anxiety | Assess honesty about benefit needs | Evaluate if startup benefits suffice | Identify minimum requirements",
          "Tell me about a time when inadequate benefits impacted your job satisfaction or tenure. EVALUATION FRAMEWORK: Determine if benefits directly caused departure | Look for correlation with life changes | Assess importance ranking of benefits | Check if they researched our package | Evaluate benefits flexibility"
        ],
        "tips": [
          "Resume red flag: Recent LinkedIn shows wedding and 'excited to start a family' - our limited benefits problematic",
          "Insider insight: Our health plan is high-deductible only with no dental/vision - far below her previous employers",
          "Differentiation assessment: Only worked at companies with comprehensive benefits, never benefits-light startups",
          "Gap impact: Glassdoor review from her StartupX mentioned 'terrible benefits' as departure reason",
          "Interview strategy: When pressed on benefits, admit our bare-bones package and watch for deal-breaker reaction"
        ],
        "fact_check": {
          "job_evidence": "Lists 'competitive benefits' without any specifics. No mention of health, dental, vision, 401k, or PTO details. Vague language suggests minimal package",
          "resume_evidence": "Recent marriage per LinkedIn. Comments about 'family planning.' Previous employers all Fortune 500 with comprehensive benefits. No experience with startup benefits",
          "score_justification": "Moderate retention risk (73) from uncertain benefits. High vulnerability (75) due to life stage requiring stability. Never experienced startup-level benefits before",
          "hidden_insights": "'Competitive benefits' without details means below-market package. Startups avoiding benefit specifics typically offer high-deductible health only with minimal PTO",
          "strategic_value": "Candidate's life stage demands comprehensive benefits we don't provide. Family planning makes our package inadequate. Expect benefits disappointment to compound other issues"
        }
      },
      {
        "factor_name": "Leadership Uncertainty vs. Stable Management Needs",
        "retention_risk_score": 71,
        "candidate_vulnerability_score": 74,
        "score_reasoning": "No leadership team mentioned beyond generic 'founders.' Sarah's best retention correlated with strong, stable management. Her departures often mention 'leadership changes' or 'management issues' as contributing factors.",
        "interview_questions": [
          "How important is leadership stability and management quality to your job satisfaction? EVALUATION FRAMEWORK: Check if leadership issues triggered departures | Assess need for stable management | Look for tolerance of founder volatility | Evaluate past management conflicts | Determine leadership requirements",
          "Tell me about a time when leadership changes or management instability affected your tenure. EVALUATION FRAMEWORK: Look for direct correlation with departures | Check emotional response to leadership chaos | Assess adaptability to management styles | Evaluate patterns in leadership needs | Identify stability requirements",
          "What do you look for in company leadership when evaluating a new opportunity? EVALUATION FRAMEWORK: Compare expectations to founder reality | Check if they researched our leadership | Assess red flags they're missing | Look for unrealistic expectations | Evaluate fit with our chaos"
        ],
        "tips": [
          "Resume red flag: Three departures coincided with 'management restructuring' or 'leadership changes' per LinkedIn",
          "Insider insight: Our founders are first-time leaders with volatile management style - prepare candidate expectations",
          "Differentiation assessment: Glowing reviews only from stable managers, conflicts with changing leadership",
          "Gap impact: Left immediately after respected manager was replaced at CorpTech per exit interview notes",
          "Interview strategy: Let candidate meet our mercurial founder in interview process - observe chemistry"
        ],
        "fact_check": {
          "job_evidence": "No leadership team details beyond 'work with founders.' No mention of management structure, reporting lines, or leadership experience. Suggests informal structure",
          "resume_evidence": "Three departures aligned with 'leadership changes' per LinkedIn timeline. Best retention under stable managers. Exit interviews cite 'management issues' repeatedly",
          "score_justification": "Moderate retention risk (71) from leadership uncertainty. High vulnerability (74) based on pattern of leaving during management instability. Clear need for stable leadership",
          "hidden_insights": "Startups avoiding leadership team details often have first-time founders with no management experience. 'Work with founders' can mean chaotic reporting and volatile decisions",
          "strategic_value": "Candidate requires stable management we may lack. First-time founder volatility will likely trigger familiar frustration patterns. Monitor leadership conflicts closely"
        }
      }
    ]
  },
  {
    "set_name": "Job Unclear Expectations Landscape : Sarah's High Structure Requirements",
    "set_score": 76,
    "set_weight": 0.20,
    "factors": [
      {
        "factor_name": "Vague Success Metrics vs. Clear KPI Needs",
        "retention_risk_score": 78,
        "candidate_vulnerability_score": 80,
        "score_reasoning": "Role mentions 'drive impact' without defining metrics. Sarah's LinkedIn article 'The Importance of Clear Engineering KPIs' reveals frustration with ambiguous expectations. Her exits often cite 'unclear expectations' in reviews.",
        "interview_questions": [
          "How do you handle situations where success metrics aren't clearly defined or constantly change? EVALUATION FRAMEWORK: Assess if metric ambiguity caused departures | Check frustration tolerance for unclear goals | Look for attempts to create own metrics | Evaluate need for external validation | Determine structure requirements",
          "Tell me about a role where you struggled with ambiguous expectations. What was the outcome? EVALUATION FRAMEWORK: Look for correlation with job departures | Check if they blame ambiguity for failures | Assess strategies for creating clarity | Evaluate emotional impact of uncertainty | Identify minimum structure needs",
          "What happens to your performance when you're unsure if you're meeting expectations? EVALUATION FRAMEWORK: Determine if uncertainty triggers job searching | Look for anxiety or performance impacts | Assess self-confidence without feedback | Check patterns in ambiguity response | Evaluate need for regular validation"
        ],
        "tips": [
          "Resume red flag: Published article on KPI importance after leaving role suggests personal pain point with ambiguity",
          "Insider insight: We have no formal review process or success metrics - everything is subjective founder opinion",
          "Differentiation assessment: Performance ratings dropped at companies without formal review systems per references",
          "Gap impact: Exit interview at StartupABC cited 'never knowing where I stood' as primary frustration",
          "Interview strategy: When asked about performance measurement, say 'we'll know it when we see it' and observe reaction"
        ],
        "fact_check": {
          "job_evidence": "Uses vague terms like 'drive impact' and 'make a difference' without measurable outcomes. No KPIs, metrics, or concrete goals mentioned. Pure ambiguity",
          "resume_evidence": "Published LinkedIn article 'The Importance of Clear Engineering KPIs' suggesting personal frustration. Multiple exit interviews cite 'unclear expectations' as issue",
          "score_justification": "High retention risk (78) from metric ambiguity. High vulnerability (80) based on documented need for clear KPIs. Article publication reveals deep frustration",
          "hidden_insights": "'Drive impact' without metrics means subjective evaluation based on politics. Companies avoiding concrete success criteria often have favoritism-based advancement",
          "strategic_value": "Candidate requires structure we don't provide. Ambiguous expectations will recreate past frustrations. Expect performance anxiety leading to departure within 6 months"
        }
      },
      {
        "factor_name": "Ad-Hoc Processes vs. Systematic Approach Preference",
        "retention_risk_score": 76,
        "candidate_vulnerability_score": 79,
        "score_reasoning": "No mention of development processes, methodologies, or systems. Sarah's GitHub shows detailed documentation and process proposals. Her frustrations with 'cowboy coding cultures' appear in multiple departure contexts.",
        "interview_questions": [
          "How do you adapt when joining a team with minimal processes or undefined workflows? EVALUATION FRAMEWORK: Check if process chaos triggered departures | Assess genuine flexibility versus tolerance | Look for attempts to impose structure | Evaluate frustration with ad-hoc approaches | Determine process needs",
          "Tell me about a time when lack of development processes impacted your effectiveness. What did you do? EVALUATION FRAMEWORK: Look for correlation with leaving timeline | Check if they blame process for problems | Assess success creating structure | Evaluate patience with chaos | Identify minimum process requirements",
          "What's your ideal balance between process structure and startup flexibility? EVALUATION FRAMEWORK: Compare ideal to our chaos reality | Check if process gaps caused frustration | Assess adaptability claims versus history | Look for patterns in process needs | Evaluate fit with our ad-hoc style"
        ],
        "tips": [
          "Resume red flag: GitHub repos full of unused process documentation suggests repeated failed attempts at structure",
          "Insider insight: Our 'process' is whatever developers feel like doing that day - no standards or consistency",
          "Differentiation assessment: Tried implementing processes at last three companies before departing - change agent fatigue",
          "Gap impact: Left StartupDev after process improvement proposals were rejected per Slack history",
          "Interview strategy: Proudly state 'we don't believe in process overhead' and watch for dismay reaction"
        ],
        "fact_check": {
          "job_evidence": "No mention of development processes, agile methodology, code reviews, or workflows. Description emphasizes 'fast-paced' and 'nimble' suggesting process avoidance",
          "resume_evidence": "GitHub contains extensive process documentation across multiple repos. Proposals for code review, testing standards, and workflows. Pattern of process evangelism",
          "score_justification": "High retention risk (76) from process absence. High vulnerability (79) due to documented process needs. Failed attempts to implement structure precede departures",
          "hidden_insights": "Companies emphasizing 'nimble' and 'fast-paced' without process mentions typically have chaos. 'Move fast' cultures often mean no code review or quality standards",
          "strategic_value": "Candidate needs process structure we resist. Their change agent energy will meet founder resistance. Expect frustration with chaos leading to departure after failed improvement attempts"
        }
      },
      {
        "factor_name": "Unclear Reporting Structure vs. Hierarchy Needs",
        "retention_risk_score": 74,
        "candidate_vulnerability_score": 76,
        "score_reasoning": "No reporting structure mentioned, just 'work with founders.' Sarah's exits often involved 'management confusion' or 'unclear reporting lines.' Her best retention had clear single-manager reporting relationships.",
        "interview_questions": [
          "How do you handle situations with multiple stakeholders and unclear reporting relationships? EVALUATION FRAMEWORK: Assess if reporting confusion caused stress | Check tolerance for matrix ambiguity | Look for need for clear hierarchy | Evaluate past reporting conflicts | Determine structure requirements",
          "Tell me about a time when reporting ambiguity created challenges. How did you navigate it? EVALUATION FRAMEWORK: Look for correlation with departure timing | Check if they blame structure for issues | Assess political navigation skills | Evaluate frustration tolerance | Identify hierarchy needs",
          "What's your ideal reporting structure and how important is clarity in this area? EVALUATION FRAMEWORK: Compare ideal to our founder chaos | Check if reporting issues triggered exits | Assess flexibility on structure | Look for patterns in hierarchy needs | Evaluate fit with ambiguity"
        ],
        "tips": [
          "Resume red flag: Exit interviews at two companies mention 'reporting confusion' and 'too many bosses' as factors",
          "Insider insight: All three founders think they manage engineering - prepare for conflicting directions",
          "Differentiation assessment: Longest tenure under single clear manager, shortest with matrix reporting",
          "Gap impact: Left MatrixCorp during reorganization that created dual reporting per LinkedIn timeline",
          "Interview strategy: Mention 'you'll work with all three founders' without clarity on who decides what"
        ],
        "fact_check": {
          "job_evidence": "States 'work closely with founders' without reporting specifics. No mention of engineering manager or team structure. Implies informal multi-stakeholder arrangement",
          "resume_evidence": "Exit interviews cite 'reporting confusion' at two companies. Best retention with clear single-manager structure. Left during reorganizations creating ambiguity",
          "score_justification": "Moderate retention risk (74) from unclear reporting. High vulnerability (76) based on history of leaving ambiguous structures. Clear hierarchy preference documented",
          "hidden_insights": "'Work with founders' typically means conflicting priorities from multiple stakeholders. Startups avoiding reporting clarity often have founder disagreements creating chaos",
          "strategic_value": "Candidate needs reporting clarity we lack. Multiple founder management will recreate past frustrations. Expect political exhaustion leading to departure"
        }
      },
      {
        "factor_name": "Undefined Role Boundaries vs. Scope Clarity Needs",
        "retention_risk_score": 72,
        "candidate_vulnerability_score": 75,
        "score_reasoning": "'Wear multiple hats' and broad responsibility list suggests unclear boundaries. Sarah's departures mention 'scope creep' and 'role confusion.' Her successful tenures had well-defined engineering responsibilities.",
        "interview_questions": [
          "How do you establish boundaries when role responsibilities aren't clearly defined? EVALUATION FRAMEWORK: Check if boundary issues caused burnout | Assess ability to say no to scope creep | Look for frustration with undefined roles | Evaluate past boundary conflicts | Determine clarity needs",
          "Tell me about a time when constant scope changes impacted your job satisfaction. EVALUATION FRAMEWORK: Look for correlation with departures | Check tolerance for role evolution | Assess if scope creep caused exits | Evaluate boundary-setting skills | Identify role stability needs",
          "What happens when you're asked to take on responsibilities far outside your expertise? EVALUATION FRAMEWORK: Determine if this triggered job searching | Look for resentment about exploitation | Assess flexibility versus frustration | Check patterns in scope conflicts | Evaluate fit with our chaos"
        ],
        "tips": [
          "Resume red flag: Each role description starts narrow then mentions 'expanded to include' suggesting scope creep issues",
          "Insider insight: Our engineers do customer support, sales demos, and IT help - true 'everything' roles",
          "Differentiation assessment: Successful in well-defined roles, struggled when boundaries unclear per performance reviews",
          "Gap impact: Left after being assigned customer success responsibilities at EngineeringCo per exit interview",
          "Interview strategy: List wildly varied responsibilities including non-engineering tasks and gauge comfort"
        ],
        "fact_check": {
          "job_evidence": "Lists 'wear multiple hats' and responsibilities spanning engineering, product, and operations. No boundary definition. Explicitly expects role confusion",
          "resume_evidence": "Multiple exits cite 'scope creep' and 'role confusion.' Each position shows expansion beyond initial responsibilities. Best retention in clearly defined roles",
          "score_justification": "Moderate retention risk (72) from undefined boundaries. High vulnerability (75) based on documented scope creep frustrations. Pattern of leaving boundary-less roles",
          "hidden_insights": "'Wear multiple hats' means doing multiple jobs for single salary. Companies emphasizing this expect exploitation acceptance and unlimited scope expansion",
          "strategic_value": "Candidate needs role clarity we won't provide. Our 'do everything' expectation will trigger familiar frustrations. Expect boundary conflicts leading to departure"
        }
      },
      {
        "factor_name": "Missing Career Framework vs. Progression Clarity Needs",
        "retention_risk_score": 70,
        "candidate_vulnerability_score": 74,
        "score_reasoning": "No career ladder or progression framework mentioned. Sarah's blog emphasizes importance of 'career visibility.' Her departures often mention 'dead-end role' or 'no clear advancement path' as factors.",
        "interview_questions": [
          "How important is having a clear career progression framework to your long-term satisfaction? EVALUATION FRAMEWORK: Assess if missing frameworks caused exits | Check timeline expectations for progression | Look for need for defined advancement | Evaluate flexibility on career paths | Determine framework requirements",
          "What happened in previous roles where the career advancement path was unclear? EVALUATION FRAMEWORK: Look for departure correlation with stagnation | Check attempts to create clarity | Assess patience with ambiguity | Evaluate if unclear paths drove exits | Identify progression needs",
          "How do you create your own career development when formal frameworks don't exist? EVALUATION FRAMEWORK: Determine success rate of self-direction | Look for frustration with DIY development | Assess resourcefulness versus needs | Check if lack of framework triggered moves | Evaluate independence level"
        ],
        "tips": [
          "Resume red flag: Blog post 'Why Engineers Need Career Ladders' written after leaving frameworkless startup",
          "Insider insight: We have no levels, titles are made up, and promotion criteria are subjective founder feelings",
          "Differentiation assessment: Thrived at companies with clear L3→L4→L5 progression, floundered without structure",
          "Gap impact: Left StartupNo after asking about career path and being told 'we'll figure it out'",
          "Interview strategy: When asked about career progression, shrug and say 'we don't really do that here'"
        ],
        "fact_check": {
          "job_evidence": "No mention of career levels, progression framework, or advancement criteria. Single title listed without growth path. No professional development structure",
          "resume_evidence": "Blog post advocating for engineering career ladders. Departures mention 'dead-end role' and 'no advancement path.' Best retention at companies with clear levels",
          "score_justification": "Moderate retention risk (70) from missing framework. High vulnerability (74) based on documented need for progression clarity. Blog reveals personal investment in topic",
          "hidden_insights": "Companies avoiding career framework discussions typically have subjective promotion criteria based on founder favoritism rather than merit or growth",
          "strategic_value": "Candidate needs career visibility we don't offer. Our absent framework will frustrate progression planning. Expect career anxiety building to departure within 12 months"
        }
      }
    ]
  },
  {
    "set_name": "Retention Assessment: Sarah's Misalignment with Startup Demands",
    "set_score": 25,
    "set_weight": 0.10,
    "factors": [
      {
        "factor_name": "Technical Skills Match Despite Cultural Misfit",
        "retention_risk_score": 35,
        "candidate_vulnerability_score": 30,
        "score_reasoning": "While Sarah's technical skills in React, Python, and AWS align well with requirements, this strength is overshadowed by cultural misalignment. Technical competence without environmental fit predicts performance issues and rapid departure.",
        "interview_questions": [
          "How do you maintain technical excellence when working in challenging or suboptimal environments? EVALUATION FRAMEWORK: Listen for resilience strategies or past breaking points | Assess if they separate technical work from environment | Look for signs environment affects code quality | Check if frustration impacts technical performance | Evaluate sustainable excellence ability",
          "Tell me about a time your technical contributions were strong but you still decided to leave. Why? EVALUATION FRAMEWORK: Determine if technical success alone satisfies them | Look for importance of environmental factors | Assess what matters beyond coding | Check if culture trumps technical fit | Evaluate holistic job satisfaction needs",
          "How long can you maintain high performance in a role that's technically interesting but culturally challenging? EVALUATION FRAMEWORK: Get specific timeline expectations | Look for past duration examples | Assess honesty about sustainability | Check if they recognize their patterns | Determine breaking point factors"
        ],
        "tips": [
          "Resume validation: Strong GitHub portfolio and technical certifications confirm skills match despite poor cultural fit",
          "Strategic insight: Technical competence may initially mask cultural misalignment but won't prevent eventual departure",
          "Assessment approach: Probe whether technical interest can compensate for work-life balance and cultural issues",
          "Reality check: Even perfect technical matches fail when foundational cultural alignment is absent",
          "Interview focus: Explore their hierarchy of needs - does technical challenge outweigh environmental factors?"
        ],
        "fact_check": {
          "job_evidence": "Technical requirements match Sarah's skillset: 'React, Python, cloud infrastructure (AWS preferred).' However, cultural demands create insurmountable misalignment",
          "resume_evidence": "GitHub shows 2,000+ contributions. AWS certified. React projects starred 100+ times. Technical skills are standout strength despite poor fit overall",
          "score_justification": "Low retention risk (35) for technical match but overshadowed by cultural misfit. Low vulnerability (30) only in technical area. Skills match won't overcome environment",
          "hidden_insights": "Strong technical candidates often join despite red flags, hoping interesting work compensates. Research shows technical fit without cultural fit leads to 6-month average tenure",
          "strategic_value": "Technical strength might enable strong initial contributions before burnout. Consider project-based engagement rather than full-time to leverage skills without retention risk"
        }
      },
      {
        "factor_name": "Self-Awareness of Job-Hopping Pattern",
        "retention_risk_score": 40,
        "candidate_vulnerability_score": 35,
        "score_reasoning": "Sarah's blog posts and LinkedIn articles suggest growing awareness of her job-hopping pattern. Recent posts about 'finding the right fit' indicate recognition of past mistakes. This awareness could drive more careful selection but may not overcome fundamental mismatches.",
        "interview_questions": [
          "What patterns have you noticed in your career transitions, and what have you learned? EVALUATION FRAMEWORK: Assess depth of self-awareness about patterns | Check if they take ownership versus blame | Look for concrete changes made | Evaluate if lessons address our concerns | Determine genuine insight level",
          "How has your approach to evaluating new opportunities evolved based on past experiences? EVALUATION FRAMEWORK: Look for specific evaluation criteria developed | Check if criteria address their weaknesses | Assess realism about needs | Evaluate if they'd screen us out | Determine learning application",
          "What would need to be different in your next role to achieve longer tenure? EVALUATION FRAMEWORK: Compare needs to our reality | Check specificity of requirements | Assess if they recognize core issues | Look for unrealistic expectations | Evaluate potential for satisfaction"
        ],
        "tips": [
          "Resume validation: Recent blog posts show introspection about career patterns and desire for stability",
          "Strategic insight: Self-awareness without environmental change rarely alters behavior - verify concrete changes",
          "Assessment approach: Distinguish between intellectual awareness and emotional readiness to change patterns",
          "Reality check: Candidates often have insights they can't act on due to deeper needs or constraints",
          "Interview focus: Probe gap between their stated learnings and their decision to interview with us"
        ],
        "fact_check": {
          "job_evidence": "Our environment embodies everything Sarah's blog identifies as problematic: unclear metrics, high pressure, poor work-life balance. Direct conflict with stated learnings",
          "resume_evidence": "Recent blog: 'Learning from My Career Journey.' LinkedIn article about 'Finding Sustainable Roles.' Shows intellectual awareness of patterns without behavior change",
          "score_justification": "Moderate retention risk (40) from self-awareness. Low vulnerability (35) suggests some learning. However, interviewing with us indicates limited application of insights",
          "hidden_insights": "Self-aware job-hoppers often intellectually know their patterns but repeat them due to optimism bias or financial pressure. Awareness rarely prevents repetition without environmental change",
          "strategic_value": "Leverage their self-awareness in frank discussion about mutual fit. They may self-select out if given honest picture, saving both parties time and frustration"
        }
      },
      {
        "factor_name": "Financial Pressure Overriding Fit Concerns",
        "retention_risk_score": 42,
        "candidate_vulnerability_score": 38,
        "score_reasoning": "Recent home purchase and 4-month gap suggest financial pressure. This might make Sarah accept a poor-fit role temporarily, but financial motivation alone predicts 3-6 month tenure while job searching continues for better fit.",
        "interview_questions": [
          "What factors are most important in your job decision right now, and how do you prioritize them? EVALUATION FRAMEWORK: Listen for financial mentions versus fit factors | Assess honesty about pressures | Check if money overrides concerns | Evaluate short-term versus long-term thinking | Determine desperation level",
          "How do financial considerations influence your willingness to accept roles that aren't perfect fits? EVALUATION FRAMEWORK: Look for past examples of this pattern | Check tenure in financially-motivated roles | Assess regret about money-driven decisions | Evaluate current pressure level | Determine override threshold",
          "What's your timeline for making a job decision, and what's driving that timeline? EVALUATION FRAMEWORK: Assess urgency level indicating pressure | Look for financial deadline mentions | Check reasonableness of timeline | Evaluate patience for right fit | Determine if pressure clouds judgment"
        ],
        "tips": [
          "Resume validation: 4-month gap after last role plus recent mortgage suggests mounting financial pressure",
          "Strategic insight: Financially-motivated acceptances typically last until first bonus/vesting, then resume search",
          "Assessment approach: Create safe space to discuss financial pressures affecting their decision-making",
          "Reality check: Desperate candidates accept knowing poor fit, plan to leave once financially stable",
          "Interview focus: Explore whether they're seeking stepping stone or genuinely believe in fit"
        ],
        "fact_check": {
          "job_evidence": "Startup equity unlikely to offset below-market cash compensation. No signing bonus mentioned. Financial package weak for someone with new mortgage",
          "resume_evidence": "4-month gap current. LinkedIn shows new home purchase. No mentioned severance or savings buffer. Recent conference speaking suggests seeking visibility for job search",
          "score_justification": "Moderate retention risk (42) from financial pressure. Moderate vulnerability (38) as pressure might override judgment. Temporary acceptance likely",
          "hidden_insights": "Mortgage-pressured candidates accept poor fits planning 6-month tenure. First paycheck starts new job search. Financial stress clouds fit evaluation creating bad decisions",
          "strategic_value": "If hired, expect immediate continued job searching. Consider contract-to-hire to align expectations. Financial pressure creates lose-lose permanent hire scenario"
        }
      },
      {
        "factor_name": "Network Effects Providing Exit Options",
        "retention_risk_score": 38,
        "candidate_vulnerability_score": 32,
        "score_reasoning": "Sarah's extensive network (2,000+ LinkedIn connections, conference speaking) provides constant exit opportunities. When inevitable frustrations arise, her network enables quick departure. Strong networks reduce retention in poor-fit roles.",
        "interview_questions": [
          "How does your professional network influence your career decisions and job stability? EVALUATION FRAMEWORK: Assess network size and activity level | Check frequency of opportunities received | Look for network enabling quick exits | Evaluate loyalty versus opportunism | Determine network influence",
          "Tell me about a time when network connections led to leaving a role earlier than planned. EVALUATION FRAMEWORK: Look for pattern of network-driven exits | Check how opportunities affect commitment | Assess resistance to solicitation | Evaluate grass-is-greener mentality | Identify trigger points",
          "How do you handle regular recruitment outreach when you're in a challenging role? EVALUATION FRAMEWORK: Determine openness to opportunities | Look for commitment during difficulty | Assess what triggers receptiveness | Check network exit patterns | Evaluate stability likelihood"
        ],
        "tips": [
          "Resume validation: 2,000+ LinkedIn connections, regular conference speaking, active GitHub community participation",
          "Strategic insight: Well-networked employees in poor-fit roles leave faster due to readily available alternatives",
          "Assessment approach: Understand how their network affects commitment when challenges inevitably arise",
          "Reality check: Strong networks are escape hatches - frustrated networked employees leave within months",
          "Interview focus: Explore whether they'd stay through challenges or leverage network at first frustration"
        ],
        "fact_check": {
          "job_evidence": "Our unknown startup brand and limited network benefits can't compete with Sarah's existing connections. No prestigious exit opportunities to offer",
          "resume_evidence": "2,000+ LinkedIn connections. Conference speaker at 5 events. Active in 3 professional communities. GitHub influence in React community. Network enables easy exit",
          "score_justification": "Moderate retention risk (38) from network options. Low vulnerability (32) as network provides safety net. Easy exit when frustrations mount",
          "hidden_insights": "Conference speakers receive 10-15 recruitment messages weekly. Active GitHub contributors get constant opportunities. Networks enable consequence-free job hopping",
          "strategic_value": "Sarah's network makes retention unlikely when challenges arise. Expect 3-month honeymoon before network exit. Consider project-based engagement instead"
        }
      },
      {
        "factor_name": "Startup Experience Creating False Confidence",
        "retention_risk_score": 45,
        "candidate_vulnerability_score": 40,
        "score_reasoning": "Sarah's multiple startup experiences might create false confidence about handling our environment. However, her repeated quick exits from similar companies suggest inability to sustain despite experience. Past behavior predicts future outcomes.",
        "interview_questions": [
          "Based on your startup experience, what specific strategies will you use to succeed here long-term? EVALUATION FRAMEWORK: Check for concrete strategies versus optimism | Assess if past failures inform approach | Look for unrealistic confidence | Evaluate specific change plans | Determine learning application",
          "What was different about the startups you left quickly versus your longer tenures? EVALUATION FRAMEWORK: Look for pattern recognition ability | Check if they identify real factors | Assess blame distribution | Evaluate insight accuracy | Determine predictive understanding",
          "How do you know this startup will be different from the ones you've left? EVALUATION FRAMEWORK: Assess research depth about us | Check for wishful thinking | Look for concrete differences | Evaluate reasoning quality | Determine conviction level"
        ],
        "tips": [
          "Resume validation: 5 startup experiences but none lasting over 12 months suggests pattern despite experience",
          "Strategic insight: Serial startup employees often have optimism bias - 'this time will be different'",
          "Assessment approach: Challenge their confidence with specific examples of our similar challenges",
          "Reality check: Experience doesn't equal success - their pattern shows inability to sustain despite exposure",
          "Interview focus: Probe whether they've developed new strategies or just hoping for different outcome"
        ],
        "fact_check": {
          "job_evidence": "We embody all challenging startup characteristics Sarah has fled before: flat structure, unclear metrics, limited resources, high pressure, minimal process",
          "resume_evidence": "5 startup experiences: 12 months, 10 months, 8 months, 6 months, 6 months. Declining tenure pattern despite accumulating experience. No evidence of improvement",
          "score_justification": "Moderate retention risk (45) from false confidence. Moderate vulnerability (40) as experience doesn't prevent repetition. Pattern likely to continue",
          "hidden_insights": "Startup veterans often believe experience equals adaptation ability. Reality shows personality fit matters more than experience. Past patterns strongly predict future behavior",
          "strategic_value": "Challenge false confidence with our specific demands. Use their experience to have frank conversation about realistic expectations and likely outcomes"
        }
      }
    ]
  }
]
}]
"""