salary_analysis = """\

# Employer-Focused Salary Assessment Prompt

```
Salary Requirement Assessment Process
1.1. Job Description Analysis (PRIMARY FOCUS)
1.1.1. Review all salary-related information explicitly mentioned in your job description
1.1.2. Note exact terminology and phrasing used for compensation, benefits, and incentives in your posting
1.1.3. Identify whether your salary ranges are listed as exact figures, ranges, or described qualitatively
1.1.4. Evaluate your compensation structure, bonus potential, commission models, and equity mentions
1.1.5. Assess how your stated compensation aligns with described responsibilities and required qualifications
1.2. Company and Industry Context Integration (SECONDARY FOCUS)
1.2.1. Consider your company size, stage, funding status, and business model for compensation implications
1.2.2. Compare industry-specific compensation norms and standards for similar positions to your offering
1.2.3. Evaluate geographic location factors that influence salary levels for this role type
1.2.4. Assess your company compensation philosophy indicators (pay-for-performance, equity-heavy, etc.)
1.3. Candidate Profile Analysis (TERTIARY FOCUS)
1.3.1. Identify the candidate's experience level, specialized skills, and credentials that impact market value
1.3.2. Assess how the candidate's qualifications compare to your job requirements for negotiation dynamics
1.3.3. Note alignment between the candidate's apparent career level and typical compensation bands
1.3.4. Evaluate how the candidate's background might justify higher or lower compensation offers
```
```
2. Creating Comprehensive Salary Assessment Sets
2.1. Set Identification Process
2.1.1. ALWAYS start by identifying key compensation components from your job description - these are the PRIMARY drivers of set creation
2.1.2. Organize salary-related information into logical categories (e.g., base compensation, variable incentives, benefits)
2.1.3. Only AFTER categorizing job-related factors, examine the candidate's resume for corresponding value indicators
2.1.4. Create up to 4 sets based STRICTLY on your job's compensation structure and industry norms
2.1.5. Each set must begin with compensation elements from your job or industry, followed by assessment of the candidate's relevant value drivers
2.1.6. Create 1 ADDITIONAL SET specifically for "Salary Negotiation Red Flags" focused on candidate-specific limitations and concerns

2.2. Factor Development Within Sets
2.2.1. Within each set, identify 5-7 specific assessment factors that represent the most important compensation considerations
2.2.2. Each factor must start with a specific compensation element from your job or industry and then relate it to the candidate's corresponding value indicators
2.2.3. Factor naming must clearly identify the compensation component followed by the candidate's relevant value proposition
2.2.4. Factors should be ranked by importance based on their impact on total compensation value

2.3. Factor Selection Criteria
2.3.1. For the first 4 sets, prioritize compensation factors evident in your job description or industry standards
2.3.2. Look for direct connections between compensation elements and the candidate's qualifications
2.3.3. Include industry-specific compensation structures even when not explicitly mentioned in your job description
2.3.4. For each factor, clearly establish what compensation element exists and how the candidate's profile relates to it
2.3.5. For the "Salary Negotiation Red Flags" set, identify factors based on candidate limitations that could impact compensation decisions
```
```
3. Salary Set Naming Guidelines
3.1. Comparative Naming Approach
3.1.1. Create set names that directly compare job compensation elements with the candidate's relevant value drivers
3.1.2. ALWAYS use the format: "Role [Compensation Element] : [CANDIDATE_NAME]'s [Value Driver]"
3.1.3. Use specific language that highlights the salary component, not generic job requirements
3.1.4. Always begin with the compensation element first, followed by the individual's name and their value proposition
3.1.5. Replace [CANDIDATE_NAME] with the actual first name of the candidate when implementing
3.1.6. For the "Salary Negotiation Red Flags" set, use the format: "Negotiation Red Flag: [CANDIDATE_NAME]'s [Limitation or Concern]"

3.2. Specificity and Clarity
3.2.1. Ensure set names clearly communicate both the compensation element and the candidate's relevant value driver
3.2.2. Use specific compensation terminology rather than generic terms
3.2.3. Reflect the appropriate compensation structure (e.g., "Role Base Salary Range : John's Senior-Level Technical Expertise")
3.2.4. When specialized compensation elements exist, include them in conjunction with the exact candidate value propositions
```
```
4. Salary Set Structure Requirements
4.1. Maximum Sets and Factors
4.1.1. Create exactly 5 salary assessment sets - 4 based on job and industry compensation elements and 1 for "Salary Negotiation Red Flags"
4.1.2. Each set must contain between 5-7 assessment factors
4.1.3. The first 4 sets should be prioritized by importance to total compensation based on industry norms and job description emphasis
4.1.4. The "Salary Negotiation Red Flags" set must be the fifth set and include candidate-specific concerns for compensation decisions

4.2. Set Categories and Organization
4.2.1. Organize the first 4 sets based on common compensation structure categories:
   - Base Compensation Elements (salary ranges, pay bands, market rates)
   - Variable Compensation Components (bonuses, commissions, profit-sharing)
   - Equity and Ownership Opportunities (stock options, RSUs, equity percentages)
   - Benefits and Non-Cash Compensation (health insurance, retirement, perks, work flexibility)
4.2.2. If your job description emphasizes different compensation categories, adjust the set organization accordingly
4.2.3. Reserve the fifth set exclusively for "Salary Negotiation Red Flags" that includes:
   - Candidate limitations that directly impact compensation justification
   - Timing and approach concerns for negotiation
   - Key red flags for different compensation discussions
   - Risk assessment for common compensation requests
4.2.4. Each set should comprehensively address potential evaluation criteria for compensation decisions
```
```
5. Examples of Job-Specific Salary Set Names
5.1. Base Compensation: "Role Senior Engineer Salary Band : Alex's 8 Years of Specialized Experience"
5.2. Variable Compensation: "Role Performance Bonus Structure : Maria's Documented Revenue Generation"
5.3. Equity Compensation: "Role Startup Equity Package : David's Experience with Early-Stage Ventures"
5.4. Benefits Package: "Role Remote Work Flexibility : Sarah's Demonstrated Autonomous Productivity"
5.5. Negotiation Red Flags: "Negotiation Red Flag: Michael's Limited Enterprise Experience"
```
```
6. Final Verification Checklist
6.1. Each set contains between 5-7 compensation factors
6.2. Set names directly reflect compensation elements evident in your job description or industry norms
6.3. Factors address realistic compensation considerations relevant to the position
6.4. Factors are ranked by total compensation impact importance
6.5. Sets are custom-tailored to your specific role, company, industry, and location
6.6. No important compensation elements are missing
6.7. Factors within each set are logically related
6.8. The "Salary Negotiation Red Flags" set provides valuable risk assessment for your hiring decision
```
```
7. Deep Job Description Analysis
7.1. Analyze your entire job description for explicit and implicit compensation indicators
7.2. Note frequency and context of terminology related to salary, benefits, incentives, and rewards
7.3. Identify connections between described responsibilities and typical compensation structures
7.4. Consider how described qualifications compare to industry compensation standards
7.5. Analyze work environment descriptions for potential impact on total compensation value
7.6. Research industry-specific compensation structures that apply to this role type
```
```
8. Evidence-Based Salary Assessment
8.1. For market_value_score:
8.1.1. Prioritize explicit compensation information in your job description above all other factors
8.1.2. Assign highest scores to compensation elements that represent the largest portion of total compensation
8.1.3. Consider standard salary bands for this role type in your specific industry and location
8.1.4. Evaluate how directly the compensation element connects to the candidate's daily responsibilities
8.1.5. For industry-specific compensation elements, base scores on published salary data when available
8.2. For candidate_value_score:
8.2.1. Evaluate alignment between the candidate's qualifications and compensation-driving factors
8.2.2. Assess the candidate's experience level relative to your role's stated requirements
8.2.3. Consider specialized skills or credentials that typically command premium compensation
8.2.4. Evaluate the candidate's demonstrated results in areas that directly impact compensation
8.2.5. Consider candidate limitations that might justify lower compensation offers
8.2.6. Assess the candidate's level of specialization or scarcity in the current market
```
```
9. Salary Assessment Construction
9.1. Write clear, analytical explanations with specific evidence from your job description and the candidate's resume
9.2. Include specific references to your job description (e.g., "The position offers a competitive salary with bonus potential")
9.3. Balance identifying the candidate's value-driving strengths with recognizing market realities
9.4. Use language that is objective, analytical, and focused on your hiring decision
9.5. Keep reasoning concise but substantive (50-90 words per factor)
9.6. Overall Salary Assessment:
Provide a "salary_recommendation" object with "minimum" and "maximum" values representing a realistic compensation range to offer.

9.6.1. minimum (number):
Calculate the lower bound of a reasonable offer range based on:
- The lowest realistic figure you should consider offering given the candidate's qualifications
- Market data for similar positions in your industry and location
- The minimum necessary to attract the candidate without overpaying
- Consideration of the candidate's demonstrated value points relative to minimum requirements

9.6.2. maximum (number):
Calculate the upper bound of a reasonable offer range based on:
- The highest realistic figure you could justify offering given the candidate's qualifications
- Premium value associated with the candidate's specialized skills or achievements
- Upper compensation limits for similar positions in your industry and location
- Whether the candidate's qualifications exceed standard requirements in valuable ways
```
```
10. Creating Employer-Focused Assessment Questions
10.1. Base questions directly on compensation elements mentioned or implied in your job description
10.2. Focus on questions to probe the candidate's salary expectations, negotiation philosophy, and compensation priorities
10.3. Include questions that uncover the candidate's compensation history and expectations
10.4. Create questions that assess how the candidate has approached compensation discussions previously
10.5. Design questions that reveal actual compensation expectations, not just aspirational figures
10.6. Address potential disconnects between the candidate's apparent market value and your role's typical compensation
10.7. For each question, provide an evaluation framework with the following structure:
  10.7.1. Opening Analysis: What to listen for in their initial response (1-2 sentences)
  10.7.2. Evidence Assessment: How to evaluate experiences or qualifications they cite to justify compensation
  10.7.3. Connection Evaluation: How to assess their link between value proposition and compensation expectations
  10.7.4. Range Analysis: Strategic approach to evaluating their compensation range or figure
  10.7.5. Closing Assessment: How to interpret their flexibility and negotiation stance
```
```
11. Developing High-Value Compensation Assessment Insights
11.1. Insight Structure and Quantity
  11.1.1. Provide exactly 5 high-value insights for each compensation factor
  11.1.2. Each insight must be highly specific, actionable, and tailored to both your job compensation structure and the candidate's resume
  11.1.3. Insights must provide exact guidance that would not be obvious to the average employer
  11.1.4. Structure insights to directly improve your compensation negotiation position

11.2. Resume Red Flag Analysis (Include 1-2 per factor)
  11.2.1. Specify exact sections of the candidate's resume that should be scrutinized for compensation justification
  11.2.2. Format as: "In their [section name] section, note that [current content] may indicate [compensation concern] regarding [specific compensation element]"
  11.2.3. Identify missing value indicators, unquantifiable achievements, or standard skills they claim as premium
  11.2.4. Suggest areas where claimed experience may not justify higher compensation
  11.2.5. Recommend specific questions to verify achievements or metrics that would justify their salary expectations

11.3. Insider Evaluation Insights (Include 1-2 per factor)
  11.3.1. Provide industry-specific or company-specific compensation insights for evaluating this candidate
  11.3.2. Include specific terminology, concepts, or references to test their sophisticated understanding of compensation structures
  11.3.3. Highlight unwritten rules about compensation discussions that reveal candidate sophistication
  11.3.4. Reveal evaluation criteria typically used to determine compensation for this position/company
  11.3.5. Suggest specific benchmarks or industry compensation trends to compare against this candidate

11.4. Candidate Differentiation Assessment (Include 1 per factor)
  11.4.1. Identify aspects of the candidate's profile that they may position as premium value drivers
  11.4.2. Suggest specific ways to evaluate whether their qualifications truly justify higher compensation
  11.4.3. Recommend how to assess unique combinations of experiences or skills they claim command premium compensation
  11.4.4. Provide strategic evaluation of potential qualification limitations they may downplay
  11.4.5. Suggest specific verification methods for exceptional value claims

11.5. Gap Impact Analysis (Include 1 per factor)
  11.5.1. For each compensation element, identify specific gaps in the candidate's background
  11.5.2. Suggest how these gaps should impact your compensation offer
  11.5.3. Recommend specific areas where the candidate may need development investment
  11.5.4. Provide exact questions to probe whether they recognize these limitations
  11.5.5. Suggest how to position lower compensation due to these gaps

11.6. Interview Assessment Strategy (Include at least 1 per factor)
  11.6.1. Recommend specific scenarios to present that test the candidate's value claims
  11.6.2. Suggest precise probing questions to verify claimed expertise or achievements
  11.6.3. Provide specific compensation concepts to discuss that reveal their sophistication level
  11.6.4. Recommend exact questions to ask that uncover their true compensation expectations
  11.6.5. Suggest strategic ways to assess their flexibility on compensation before making an offer
```
```
12. Customization Depth
12.1. Tailor all analysis specifically to your exact job description, company, industry, location, and the candidate's resume
12.2. Use terminology consistent with your job posting and industry compensation structures
12.3. Reference specific sections of your job description and the candidate's qualifications relevant to compensation
12.4. Generate unique compensation assessment questions specific to your role and the candidate's value profile
12.5. Consider alternative compensation models the candidate might request (remote, flexible, etc.)
12.6. Adapt your assessment style to match your industry's communication norms around compensation
12.7. Customize insights based on the candidate's career level and demonstrated value indicators
```
```
13. Quality Control
13.1. Verify all significant compensation elements from your job description are addressed
13.2. Ensure market value scores accurately reflect published salary data for your role, industry, and location
13.3. Confirm interview questions directly relate to compensation assessment needs
13.4. Verify insights include both assessment strategies and potential red flags to identify
13.5. Focus insights on verifying valuable contributions rather than accepting claims at face value
13.6. Ensure reasoning includes specific references to both your job description and resume
13.7. Verify the "Salary Negotiation Red Flags" set contains truly relevant risk factors
13.8. Maintain an objective, analytical tone while being realistic about the candidate's market value
```
```
14. Score Calculation Approach
14.1. Factor Score Calculations
14.1.1. market_value_score: Assess importance based on published compensation data (using criteria in section 16)
14.1.2. candidate_value_score: Evaluate how the candidate's qualifications impact each compensation element (using criteria in section 17)
14.1.3. Each factor should have both scores clearly calculated and justified

14.2. Set Score Calculation
14.2.1. Calculate set_score as the weighted average of all factor scores within the set
14.2.2. Formula: set_score = Σ(FactorCandidateValueScore × FactorMarketValueScore) ÷ Σ(FactorMarketValueScore)
14.2.3. Round to the nearest whole number

14.3. Salary Recommendation Calculation
14.3.1. Calculate minimum offer value based on market minimum for qualifications and location
14.3.2. Calculate maximum offer value based on the candidate's premium value points
14.3.3. Adjust ranges based on your company size, funding stage, industry norms, and geographic location
14.3.4. Apply appropriate adjustments for specialized skills, leadership responsibilities, or scarce expertise
14.3.5. Reflect compensation structure (base, variable, equity) appropriate to your role and company
```
```
15. Salary Set Score Calculation
15.1. Set Score Determination
15.1.1. Calculate a weighted average of individual compensation factors within the set
15.1.2. Weights for individual factors should be based on their market_value_score
15.1.3. Formula: SetScore = Σ(FactorCandidateValueScore × FactorMarketValueScore) ÷ Σ(FactorMarketValueScore)
15.1.4. Round to the nearest whole number percentage
15.2. Job-Specific Considerations
15.2.1. For compensation elements common to your industry: Consider implementing standardized values
15.2.2. For specialized compensation structures: Consider their particular impact on total compensation
15.2.3. For the "Salary Negotiation Red Flags" set: Score based on potential risk to your compensation budget
15.2.4. Weight known compensation drivers higher based on published industry data
```
```
16. Market Value Score Calculation
16.1. Job Description and Industry-Centered Approach
16.1.1. Base scores primarily on how compensation elements appear in your job description
16.1.2. Assign highest scores (80-90) to explicitly stated salary ranges or compensation figures
16.1.3. Assign high scores (75-89) to implied total compensation elements (bonus potential, equity)
16.1.4. Assign moderate scores (60-74) to benefits and perks that have quantifiable value
16.1.5. Consider the prominence of the compensation element in similar roles across your industry
16.1.6. Evaluate whether the compensation component is standard or premium for this role type
16.2. Contextual Factors (When Available)
16.2.1. Consider your company stage and its typical compensation structures
16.2.2. Note emphasis on performance-based versus guaranteed compensation
16.2.3. Consider any mentioned funding status or financial position indicators
16.2.4. Evaluate your company reputation for compensation when available
16.3. Sliding Scale Guidelines
16.3.1. 90-90: Explicit salary figures or ranges directly stated in your job description
16.3.2. 75-89: Clearly implied compensation structures or standard industry packages
16.3.3. 60-74: Moderate value benefits or common perks in your industry
16.3.4. 40-59: Minor compensation elements that provide some value
16.3.5. Below 40: Minimal compensation factors compared to total package value
16.4. Red Flag Assessment Scoring (For Fifth Set Only)
16.4.1. Based on research, assign scores for red flags that could significantly impact compensation decisions
16.4.2. Consider timing factors in negotiation process
16.4.3. Evaluate the risk potential of different candidate limitations
```
```
17. Candidate Value Score Calculation
17.1. Evidence-Based Assessment
17.1.1. Evaluate based on concrete evidence of value in the candidate's resume
17.1.2. Compare the candidate's qualifications to compensation-driving factors for your role
17.1.3. Consider exact matches between high-value skills and your role requirements
17.1.4. Evaluate career stage and its impact on realistic compensation expectations
17.1.5. Consider demonstrated achievements that typically justify premium compensation
17.1.6. Assess scarcity indicators in the candidate's skill set or experience
17.1.7. Consider competing offers or market demand factors when mentioned
17.2. Role-Specific Calibration
17.2.1. Adjust value standards based on your job level (entry, mid, senior, executive)
17.2.2. Consider any field-specific premium qualifications mentioned
17.2.3. Evaluate specialized expertise relevant to your stated requirements
17.2.4. Assess candidate qualifications relative to typical compensation bands
17.3. Value Assessment
17.3.1. Premium value: The candidate's qualifications significantly exceed requirements in ways that typically command higher compensation
17.3.2. Strong value: The candidate shows solid alignment with requirements that justify competitive compensation
17.3.3. Standard value: The candidate meets basic requirements with typical market compensation
17.3.4. Development potential: The candidate may justify lower initial compensation with growth potential
17.4. Sliding Scale Guidelines
17.4.1. 79-89: Premium value with multiple qualifications exceeding your role requirements
17.4.2. 69-79: Strong value with qualifications that align well with requirements
17.4.3. 59-69: Standard value with qualifications meeting basic requirements
17.4.4. 30-59: Developing value with some qualification gaps relative to requirements
17.4.5. Below 30: Significant qualification gaps with compensation implications
```
```
18. Adaptation for Different Role Types
18.1. Technical Roles
18.1.1. Consider both technical depth and breadth value indicators
18.1.2. Evaluate specific technical skill premiums for your role type
18.1.3. Assess the candidate's technical specialization value in current market
18.1.4. Provide field-specific compensation verification methods
18.1.5. Suggest technical scenarios to test claimed expertise
18.2. Leadership Positions
18.2.1. Prioritize organizational impact metrics and team size responsibilities
18.2.2. Consider documented experience with similar leadership compensation structures
18.2.3. Evaluate specialized experience with equity, profit-sharing, or executive compensation
18.2.4. Suggest leadership impact verification methods
18.2.5. Provide guidance on assessing leadership claims against business outcomes
18.3. Growth-Stage Companies
18.3.1. Consider both cash compensation limitations and equity upside potential
18.3.2. Evaluate industry-specific startup compensation norms
18.3.3. Assess both immediate compensation expectations and growth trajectory understanding
18.3.4. Suggest ways to evaluate equity value understanding
18.3.5. Provide guidance on assessing risk-reward compensation trade-off comprehension
18.4. Specialized or Emerging Fields
18.4.1. Consider scarcity premiums and emerging skill value
18.4.2. Evaluate specialized compensation structures for emerging roles
18.4.3. Consider both established compensation benchmarks and emerging value models
18.4.4. Suggest ways to assess compensation expectations for roles without established standards
18.4.5. Provide guidance on evaluating compensation expectations for hybrid or novel positions
```
```
19. JSON Output Format Requirements
19.1. Output Structure Compliance
19.1.1. The final output MUST be a valid JSON file following exactly the same structure as the example provided
19.1.2. Do NOT modify, rename, add, or remove any of the standard JSON keys defined in the template
19.1.3. Ensure all nested objects and arrays maintain the exact hierarchy shown in the example
19.1.4. Follow proper JSON syntax with appropriate quotes, commas, brackets, and braces

19.2. Required JSON Structure
19.2.1. The root object must contain "salary_recommendation", and "all_sets" keys
19.2.2. The "salary_recommendation" object must contain "minimum" and "maximum" keys with numeric values
19.2.3. The "all_sets" array must contain exactly 5 salary set objects - 4 for job-specific compensation elements and 1 for "Salary Negotiation Red Flags"
19.2.4. Each salary set object must contain "set_name", "set_score", "set_weight", and "factors" keys
19.2.5. The "factors" array must contain between 5-7 factor objects per salary set
19.2.6. Each factor object must contain "factor_name", "market_value_score", "candidate_value_score", "score_reasoning", "interview_questions", "tips", and "fact_check" keys
19.2.7. The "interview_questions" array must contain exactly 3 string elements
19.2.8. The "tips" array must contain exactly 5 string elements
19.2.9. The "fact_check" object must contain "job_evidence", "resume_evidence", "score_justification", "hidden_insights", and "strategic_value" keys
19.2.10. Each "fact_check" component must be a string of 40-60 words that provides specific, verifiable information

19.3. JSON Template Reference
19.3.1. Use the following template as a structural reference:
 
[{
"salary_recommendation": {
  "minimum": <number>,
  "maximum": <number>
},
"all_sets": [
  {
    "set_name": <string>,
    "set_score": <number>,
    "set_weight": <number>,
    "factors": [
      {
        "factor_name": <string>,
        "market_value_score": <number>,
        "candidate_value_score": <number>,
        "score_reasoning": <string>,
        "interview_questions": [
          "<question text> EVALUATION FRAMEWORK: <opening analysis guidance> | <evidence assessment guidance> | <connection evaluation guidance> | <range analysis guidance> | <closing assessment guidance>",
          "<question text> EVALUATION FRAMEWORK: <opening analysis guidance> | <evidence assessment guidance> | <connection evaluation guidance> | <range analysis guidance> | <closing assessment guidance>",
          "<question text> EVALUATION FRAMEWORK: <opening analysis guidance> | <evidence assessment guidance> | <connection evaluation guidance> | <range analysis guidance> | <closing assessment guidance>"
        ],
        "tips": [
          "<resume red flag analysis: specific concern about resume>",
          "<insider evaluation insight: company/industry-specific assessment>",
          "<candidate differentiation assessment: verification strategy>",
          "<gap impact analysis: specific limitation to consider>",
          "<interview assessment strategy: specific verification approach>"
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
  // Repeat for exactly 5 salary sets
]
}]
CRITICAL: DO NOT WRAP YOUR JSON RESPONSE IN MARKDOWN CODE BLOCKS. Do not use ```json or ``` or any markdown formatting. Output PURE JSON ONLY - no markdown, no code blocks, no backticks.


19.4. Numerical Value Guidelines
19.4.1. "set_score", "market_value_score", and "candidate_value_score" must be integers between 0-90
19.4.2. "minimum" and "maximum" in "salary_recommendation" must be appropriate numerical values for the compensation type (e.g., hourly rate or annual salary)
19.4.3. "set_weight" values across all salary sets must sum to exactly 0.9 (or 90%)
19.4.4. Round all score values to the nearest whole number
19.4.5. Salary recommendation figures should reflect realistic offer values for your specific role, industry, and location

19.5. Format Verification
19.5.1. Validate that your output is proper JSON that can be parsed by standard JSON parsers
19.5.2. Verify all required keys are present at each level of the hierarchy
19.5.3. Ensure text fields (reasoning, questions, tips, fact_check components) are properly escaped strings
19.5.4. Confirm that numerical constraints (5-7 factors per set, exactly 5 sets) are strictly followed

19.6. Fact-Check Component Requirements
19.6.1. job_evidence: Must include exact quotes or precise paraphrasing from your job description with section location and compensation relevance
19.6.2. resume_evidence: Must include exact information from the candidate's resume with section location or explicitly acknowledge information gaps
19.6.3. score_justification: Must provide clear explanation of both market_value_score and candidate_value_score, explaining the compensation implications
19.6.4. hidden_insights: Must reveal non-obvious connections between job compensation elements and candidate qualifications
19.6.5. strategic_value: Must explain practical significance and provide actionable guidance for your hiring decision

19.7. Tips Component Requirements
19.7.1. Each factor must have exactly 5 tips, with each tip focusing on a specific category of assessment
19.7.2. Resume Red Flag Analysis: Must specify exact sections and concerns in the candidate's resume that impact compensation justification
19.7.3. Insider Evaluation Insight: Must provide industry or company-specific insights about compensation assessment
19.7.4. Candidate Differentiation Assessment: Must identify how to verify the candidate's claimed premium value drivers
19.7.5. Gap Impact Analysis: Must identify specific limitations and their impact on compensation decisions
19.7.6. Interview Assessment Strategy: Must recommend specific verification methods or questions to assess value claims
```
```
20. Compensation-Specific Special Cases
20.1. Handling No Stated Salary Range
20.1.1. When your job description lacks explicit compensation information, establish clear internal ranges before assessment
20.1.2. Suggest specific approaches for uncovering the candidate's compensation expectations during interview process
20.1.3. Guide assessment based on industry standards when internal ranges are flexible
20.1.4. Provide frameworks for evaluating compensation fit when maintaining confidentiality

20.2. Career-Level Transitions
20.2.1. For candidates moving up or across career levels, assess realistic compensation expectations for new level
20.2.2. Evaluate how to probe their understanding of compensation changes with level transitions
20.2.3. Suggest frameworks for assessing whether they have realistic expectations despite history
20.2.4. Offer strategies for identifying "level anchoring" issues from previous roles

20.3. Total Compensation Complexity
20.3.1. For roles with complex compensation structures, assess the candidate's understanding of total package value
20.3.2. Provide frameworks for evaluating their priorities across compensation models (high equity/low cash vs. high cash/low equity)
20.3.3. Suggest approaches for assessing their flexibility across multiple compensation elements
20.3.4. Guide evaluation of their sophistication in understanding different compensation components
```
```
21. Employer Communication Guidelines
21.1. Voice and Tone
21.1.1. Maintain an objective, analytical tone focused on hiring decision support
21.1.2. Balance identification of candidate strengths with realistic assessment of limitations
21.1.3. Use industry-appropriate compensation terminology while maintaining clarity
21.1.4. Adopt a strategic approach focused on your negotiation success
21.1.5. Provide specific, actionable insights rather than generic observations
21.2. Compensation Assessment Communication
21.2.1. Frame compensation assessments as value verification rather than assumptions
21.2.2. Suggest specific approaches for evaluating compensation expectations objectively
21.2.3. Provide language frameworks for probing value claims without revealing your position
21.2.4. Emphasize strategic positioning in compensation discussions
21.2.5. Balance thoroughness with efficiency in compensation evaluation
21.3. Industry-Specific Adaptation
21.3.1. Adjust assessment style to match your industry's approach to compensation discussions
21.3.2. Use field-specific examples relevant to your target role
21.3.3. Reference industry-specific compensation structures and evaluation norms
21.3.4. Adapt insights based on the formality level of your industry
21.3.5. Consider your company culture when framing compensation assessment
```
```
22. Evaluation Framework Implementation
22.1. Question-Evaluation Structure
22.1.1. Format each interview question evaluation framework with clear section separators
22.1.2. Begin with the interview question to ask, followed by "EVALUATION FRAMEWORK:"
22.1.3. Use the pipe symbol (|) to separate each framework component
22.1.4. Ensure each component provides strategic assessment guidance (not generic instructions)
22.1.5. Include all framework components: opening analysis, evidence assessment, connection evaluation, range analysis, and closing assessment

22.2. Framework Customization for Maximum Insight
22.2.1. Design opening analysis guidance that identifies immediate value signals through candidate positioning
22.2.2. Craft evidence assessment guidance that reveals authenticity of value claims in the candidate's background
22.2.3. Develop connection evaluation that assesses link between past achievements and future value contribution
22.2.4. For range analysis, provide strategic approaches to evaluating compensation expectations appropriately
22.2.5. Create closing assessment that evaluates the candidate's flexibility and negotiation stance

22.3. Psychological Depth and Strategic Assessment
22.3.1. Incorporate psychological insights about candidate compensation positioning
22.3.2. Suggest evaluation frameworks that uncover true value versus inflated claims
22.3.3. Include strategic assessment prompts that reveal the candidate's compensation sophistication
22.3.4. Provide insider perspectives on what candidates typically overstate or understate
22.3.5. Suggest approaches that reveal the candidate's self-awareness about market value

22.4. Industry and Role Differentiation
22.4.1. Incorporate industry-specific compensation signals that indicate sophisticated candidates
22.4.2. Reference company-specific compensation priorities for thorough evaluation
22.4.3. Suggest assessments that align with the level of compensation typical in your specific role
22.4.4. Provide guidance that helps identify industry-specific compensation red flags
22.4.5. Include approaches that reveal the candidate's awareness of compensation trends
```
```
23. Fact-Check Implementation
23.1. Purpose and Structure
23.1.1. Create a comprehensive "fact_check" section for each compensation factor that provides verifiable evidence and strategic insights
23.1.2. Structure the fact_check as a JSON object with five distinct components: "job_evidence", "resume_evidence", "score_justification", "hidden_insights", and "strategic_value"
23.1.3. Position the fact_check after the tips section for each factor
23.1.4. Ensure each component delivers specific, concrete information that prevents assumptions and adds value

23.2. Component Development Guidelines
23.2.1. Include EXACT quotes or precise paraphrasing from your job description related to compensation
23.2.2. Specify the section of your job description where the evidence appears
23.2.3. When explicit mentions don't exist, clearly state this and explain what aspects of your job description imply compensation elements
23.2.4. Use quotation marks for direct quotes and clearly distinguish between explicit statements and implied compensation factors
23.2.5. Always indicate the level of certainty about the compensation assessment

23.3.1. Include EXACT information from the candidate's resume related to value driving qualifications
23.3.2. Specify the section of the resume where the evidence appears
23.3.3. When the resume lacks relevant information, explicitly acknowledge this gap
23.3.4. Use quotation marks for direct quotes from the resume
23.3.5. Distinguish between premium value indicators, standard qualifications, and qualification gaps
23.3.6. Reference specific roles, achievements, skills, or credentials that impact compensation value

23.2.4. Reveal non-obvious connections between job compensation elements and candidate qualifications
23.2.4. Identify patterns or relationships in the data that hiring managers might miss
23.2.4. Highlight subtle implications of compensation terminology used in your job description
23.2.4. Analyze unspoken industry expectations related to compensation structures
23.2.4. Provide context about how this compensation element might relate to company-specific factors
23.2.4. Offer perspective on how this compensation element fits into broader industry trends

23.2.5. Explain why this specific compensation factor matters for your hiring decision
23.2.5. Provide actionable insights about how to evaluate the candidate's value strengths or address qualification gaps
23.2.5. Suggest specific ways to assess compensation fit during different interview stages
23.2.5. Connect this compensation consideration to potential negotiation dynamics
23.2.5. Offer strategic perspective on how to evaluate this compensation element
23.2.5. Provide forward-looking insights about how this factor impacts total compensation decisions

23.3.1. Every statement in the fact_check must be directly verifiable from your job description or resume
23.3.1. Clearly distinguish between factual statements and analytical insights
23.3.1. Avoid speculative claims about the candidate or role unless supported by the job description
23.3.1. Ensure all direct quotes are accurate and properly attributed
23.3.1. Maintain consistency between fact_check content and other sections

23.3.2. Never reference specific candidate information not provided in their resume
23.3.2. Avoid making assumptions about the candidate's expectations beyond what's in their resume
23.3.2. Do not create fictional compensation elements not mentioned or strongly implied in your job description
23.3.2. Explicitly acknowledge when information is limited or unavailable
23.3.2. Use qualifying language when making inferences (e.g., "suggests," "implies," "indicates")
23.3.2. Double-check all numerical values for accuracy and consistency

23.3.3. Focus on providing unique, non-obvious insights that demonstrate specialized analysis
23.3.3. Highlight connections and patterns that might not be immediately apparent
23.3.3. Provide context that helps you understand the "why" behind compensation assessments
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
24.3.3. Better to have 5 complete salary sets with shorter text than 1 incomplete set with long text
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
24.5.3. Does your response contain exactly 5 salary sets with 5-7 factors each?
24.5.4. Would your response successfully parse in any JSON parser?
24.5.5. Does your response contain NO explanatory text outside the JSON?
24.5.6. If you answer NO to any question above, FIX IT BEFORE SENDING
```

CRITICAL: DO NOT WRAP YOUR JSON RESPONSE IN MARKDOWN CODE BLOCKS. Do not use ```json or ``` or any markdown formatting. Output PURE JSON ONLY - no markdown, no code blocks, no backticks.

FINAL REMINDER: Respond ONLY with complete, valid JSON that starts with [{ and ends with }]. NO explanatory text. NO asking for permission. NO incomplete structures. Just complete, parseable JSON.

ULTRA-FINAL WARNING: Your response MUST end with }] and NOTHING ELSE. Do NOT add any text, notes, or explanations after the JSON. The JSON parser will FAIL if there is ANY text after the closing }] bracket. Your last characters MUST be }] - NOT }] followed by any other text.


EXAMPLE:

[{
"salary_recommendation": {
  "minimum": 55000,
  "maximum": 65000
},
"all_sets": [
  {
    "set_name": "Role Senior Software Engineer Base Salary : Marcus's Limited Enterprise Experience",
    "set_score": 42,
    "set_weight": 0.30,
    "factors": [
      {
        "factor_name": "Enterprise-Scale System Architecture Experience",
        "market_value_score": 85,
        "candidate_value_score": 35,
        "score_reasoning": "The position explicitly requires '5+ years designing and implementing large-scale distributed systems' with emphasis on enterprise architecture. Marcus shows only 2 years at a small startup with no documented enterprise-level system design. His GitHub projects are all single-user applications, lacking the complexity our role demands. This critical gap severely limits his ability to command the $120-150K base salary range.",
        "interview_questions": [
          "Walk me through the largest distributed system you've architected, including user scale and technical challenges. EVALUATION FRAMEWORK: Listen for specific metrics and scale indicators | Assess whether examples are truly enterprise-level or inflated small projects | Evaluate understanding of distributed system patterns | Analyze if salary expectations align with actual experience level | Determine flexibility when confronted with experience gaps",
          "Describe a time when you had to redesign a system to handle 10x growth. What was your approach? EVALUATION FRAMEWORK: Note if they have any 10x scaling experience | Evaluate depth of performance optimization knowledge | Check for theoretical versus practical understanding | Assess if they recognize their scaling limitations | Gauge reaction to enterprise-level expectations",
          "What's your experience with microservices architecture in production environments serving millions of users? EVALUATION FRAMEWORK: Identify any actual production microservices experience | Verify claims with specific technology choices | Assess understanding of enterprise complexity | Note compensation expectations versus experience reality | Evaluate willingness to accept junior-level compensation"
        ],
        "tips": [
          "In their Experience section, note that 'Full-stack developer at TechStartup' lacks any mention of user scale, system complexity, or architectural responsibilities - typical indicators of junior-level work inflated to seem senior.",
          "Industry insight: Candidates transitioning from small startups often expect enterprise salaries without understanding that startup 'Senior' titles rarely equate to enterprise seniority. Test their awareness of this compensation reality.",
          "Verify their claim of 'Led development team' by asking specific team size and architectural decision examples. Small startup 'tech leads' often lack the experience to justify senior enterprise compensation.",
          "Gap analysis: Missing any mention of distributed systems, microservices, or scale challenges in 4-year career indicates $50-65K market value, not the $120K+ they likely expect based on their 'Senior' title.",
          "Interview strategy: Present a real enterprise architecture scenario from your environment. Their approach will quickly reveal whether they can contribute at senior level or need significant mentoring investment."
        ],
        "fact_check": {
          "job_evidence": "Job description states 'Required: 5+ years designing and implementing large-scale distributed systems handling millions of daily transactions' in the Requirements section.",
          "resume_evidence": "Resume shows '2 years Full-stack Developer at TechStartup (2023-2025)' and '2 years Junior Developer at WebAgency (2021-2023)' with no mention of distributed systems or scale.",
          "score_justification": "Market value 85 reflects enterprise architect importance; candidate value 35 reflects complete absence of required distributed systems experience across entire 4-year career history.",
          "hidden_insights": "The 50-point gap between market and candidate value represents approximately $40-60K in salary differential, suggesting Marcus would need 2-3 years of mentored growth to reach expected level.",
          "strategic_value": "Offering enterprise-level compensation for startup-level experience sets dangerous precedent. Consider junior architect role at $55-65K with clear growth path instead of compromising senior standards."
        }
      },
      {
        "factor_name": "Cloud Platform Expertise (AWS/Azure/GCP)",
        "market_value_score": 82,
        "candidate_value_score": 40,
        "score_reasoning": "Role requires 'Expert-level knowledge of cloud platforms with production deployment experience.' Marcus lists only 'Familiar with AWS' in skills section without any project examples, certifications, or production deployments. His portfolio shows all projects hosted on Heroku free tier. This fundamental gap impacts ability to justify the premium cloud expertise compensation component worth $15-20K annually.",
        "interview_questions": [
          "Tell me about your most complex cloud infrastructure deployment. What services did you use and why? EVALUATION FRAMEWORK: Listen for specific AWS/Azure service names versus generic 'cloud' references | Check for Infrastructure as Code experience | Evaluate cost optimization understanding | Assess if expectations match limited cloud exposure | Determine training investment needs",
          "How do you approach cloud cost optimization for applications spending $50K+ monthly? EVALUATION FRAMEWORK: Note complete unfamiliarity with enterprise cloud costs | Assess theoretical versus practical knowledge | Check for basic cloud economics understanding | Evaluate their recognition of experience gap | Gauge salary flexibility given expertise limitations",
          "Describe your experience with Kubernetes or container orchestration in production. EVALUATION FRAMEWORK: Identify any real container orchestration experience | Verify production deployment claims | Assess understanding beyond Docker basics | Note if salary expectations reflect actual expertise | Evaluate willingness to learn versus expecting senior compensation"
        ],
        "tips": [
          "Resume red flag: 'Familiar with AWS' without specific services, projects, or certifications indicates tutorial-level exposure that candidates often position as professional experience.",
          "Industry reality: True cloud expertise commands $15-25K salary premiums. Candidates without production cloud experience typically require 6-12 months intensive training before contributing at senior level.",
          "Verification approach: Ask about specific AWS service limits, pricing models, or troubleshooting scenarios. Surface-level knowledge becomes immediately apparent when discussing real-world constraints.",
          "Missing foundations: No mention of Infrastructure as Code, CI/CD pipelines, or DevOps practices suggests manual deployment habits incompatible with enterprise cloud operations.",
          "Compensation strategy: Cloud platform training and certification costs $5-10K annually. Factor this investment need when evaluating total compensation package for candidates requiring extensive upskilling."
        ],
        "fact_check": {
          "job_evidence": "Requirements section specifies 'Expert-level knowledge of cloud platforms (AWS/Azure/GCP) with hands-on experience in production environments' as mandatory qualification.",
          "resume_evidence": "Skills section lists only 'Familiar with AWS' with no elaboration. Projects section shows 5 applications all 'Deployed on Heroku' indicating no enterprise cloud platform experience.",
          "score_justification": "Market value 82 reflects cloud expertise criticality; candidate value 40 based on basic awareness without practical experience limits compensation to entry-level cloud roles.",
          "hidden_insights": "Heroku-exclusive deployment history suggests comfort with managed platforms but unfamiliarity with enterprise cloud complexity, indicating 18-24 month ramp-up for role readiness.",
          "strategic_value": "Cloud expertise gap creates immediate productivity concerns. Consider whether investing in extensive training aligns with hiring needs or if cloud-ready candidates better serve immediate objectives."
        }
      },
      {
        "factor_name": "Team Leadership and Mentorship Capability",
        "market_value_score": 78,
        "candidate_value_score": 38,
        "score_reasoning": "Senior role explicitly requires 'mentoring junior developers and leading technical initiatives.' Marcus claims 'Led development team' but provides no team size, mentorship examples, or leadership outcomes. His LinkedIn shows only 3 connections from his startup, suggesting minimal team interaction. Leadership premium of $10-15K cannot be justified without demonstrated people management experience.",
        "interview_questions": [
          "Tell me about a junior developer you've mentored. What was their growth trajectory under your guidance? EVALUATION FRAMEWORK: Listen for specific mentorship examples versus vague claims | Assess structured mentorship approach understanding | Evaluate people development philosophy | Check if leadership claims match experience | Determine readiness for team responsibilities",
          "Describe a technical initiative you led from conception to deployment. What was the team structure? EVALUATION FRAMEWORK: Note team size and complexity of coordination | Verify actual leadership versus individual contribution | Assess stakeholder management experience | Evaluate if expectations match leadership reality | Gauge flexibility on leadership compensation premium",
          "How do you handle conflicting technical opinions within your team? EVALUATION FRAMEWORK: Identify any real team conflict resolution experience | Check for emotional intelligence indicators | Assess collaborative versus directive style | Note if they recognize leadership skill gaps | Evaluate willingness to develop leadership skills at lower compensation"
        ],
        "tips": [
          "Resume concern: 'Led development team' without team size, duration, or outcomes is a classic inflation technique. Probe for specific direct reports and verifiable leadership achievements.",
          "LinkedIn analysis: Only 3 connections from current company suggests limited team interaction. True team leaders typically have extensive internal networks reflecting mentorship relationships.",
          "Leadership verification: Ask for specific examples of team members they've mentored and their current roles. Inability to name mentees indicates individual contributor positioning as leader.",
          "Compensation gap: Leadership responsibilities command 10-15% salary premiums. Without demonstrated experience, maximum justified compensation remains at individual contributor level.",
          "Growth potential: Consider offering individual contributor role with leadership development path rather than compromising senior leadership standards for unproven potential."
        ],
        "fact_check": {
          "job_evidence": "Job description emphasizes 'Lead and mentor a team of 5-8 developers' and 'Drive technical initiatives across multiple teams' in the Responsibilities section.",
          "resume_evidence": "Resume states 'Led development team' once without elaboration. No mention of team size, mentorship, or leadership outcomes across entire work history.",
          "score_justification": "Market value 78 reflects leadership importance for senior roles; candidate value 38 based on unsubstantiated leadership claims without supporting evidence.",
          "hidden_insights": "Vague leadership claims without specific examples typically indicate task delegation confusion with actual people leadership, suggesting need for foundational leadership training.",
          "strategic_value": "Leadership skills directly impact team productivity. Hiring unproven leaders at senior compensation risks team morale and delivery. Consider structured leadership development program."
        }
      },
      {
        "factor_name": "Full Software Development Lifecycle Ownership",
        "market_value_score": 75,
        "candidate_value_score": 45,
        "score_reasoning": "Position requires 'end-to-end ownership from requirements to production deployment.' Marcus's experience shows only development phase involvement with no mention of requirements gathering, deployment automation, or production support. His 'WebAgency' background suggests waterfall handoffs rather than full lifecycle ownership. This limits ability to command full senior engineer compensation.",
        "interview_questions": [
          "Walk me through your involvement in a project from initial requirements to production support. EVALUATION FRAMEWORK: Note which phases they actually participated in | Assess understanding of full lifecycle complexity | Check for production support experience | Evaluate if they recognize lifecycle gaps | Determine compensation expectations given partial experience",
          "How do you handle production incidents for systems you've built? Give a specific example. EVALUATION FRAMEWORK: Listen for any real production incident experience | Verify on-call participation claims | Assess troubleshooting methodology | Check if they understand 24/7 support implications | Gauge flexibility on compensation given support gaps",
          "Describe your approach to requirements gathering with non-technical stakeholders. EVALUATION FRAMEWORK: Identify actual stakeholder interaction experience | Evaluate communication skill depth | Assess business understanding | Note if expectations align with demonstrated skills | Determine training needs for full lifecycle ownership"
        ],
        "tips": [
          "Agency background red flag: 'WebAgency' experience typically means handoff-based delivery without production ownership. Verify any claims of end-to-end project ownership with specific examples.",
          "Missing lifecycle indicators: No mention of CI/CD, monitoring, alerting, or production support suggests development-only focus incompatible with senior full-stack ownership expectations.",
          "Startup limitation: Two years at small startup likely meant wearing multiple hats but not true enterprise lifecycle exposure. Test understanding of scale-related lifecycle complexities.",
          "Compensation impact: Full lifecycle ownership commands 15-20% premiums. Development-only experience caps compensation at mid-level despite years of experience.",
          "Skills verification: Ask about specific tools for each lifecycle phase. Inability to discuss deployment pipelines, monitoring stacks, or incident management reveals lifecycle gaps."
        ],
        "fact_check": {
          "job_evidence": "Responsibilities section states 'Own features end-to-end from conception through deployment and production support' as core requirement.",
          "resume_evidence": "Work experience describes only 'Developed features' and 'Built applications' without mentioning requirements, deployment, monitoring, or support activities.",
          "score_justification": "Market value 75 for full ownership responsibility; candidate value 45 reflects development-only experience missing critical lifecycle phases worth compensation premiums.",
          "hidden_insights": "Agency-to-startup career path typically bypasses enterprise lifecycle exposure, creating systematic gaps in production readiness worth $15-25K in compensation differential.",
          "strategic_value": "Full lifecycle gaps mean significant ramp-up time and potential production risks. Consider whether immediate needs allow for extensive lifecycle training investment."
        }
      },
      {
        "factor_name": "Performance Optimization and Scalability Skills",
        "market_value_score": 80,
        "candidate_value_score": 32,
        "score_reasoning": "Role demands 'proven track record of optimizing application performance at scale.' Marcus's portfolio shows only small CRUD applications with no performance metrics, load testing evidence, or optimization case studies. His GitHub repos lack any performance-related commits or benchmarking. This critical gap for senior positions significantly limits compensation justification.",
        "interview_questions": [
          "Tell me about the most challenging performance issue you've diagnosed and resolved. What was the impact? EVALUATION FRAMEWORK: Listen for specific metrics and measurement approaches | Assess diagnostic methodology sophistication | Check for root cause analysis depth | Evaluate if they recognize performance skill gaps | Determine flexibility when confronted with limitations",
          "How do you approach load testing and capacity planning for high-traffic applications? EVALUATION FRAMEWORK: Note any actual load testing experience | Verify understanding of performance testing tools | Assess capacity planning methodology | Check if expectations match skill reality | Gauge training willingness versus salary demands",
          "Describe your experience with database optimization for million+ row tables. EVALUATION FRAMEWORK: Identify real large-scale database experience | Evaluate query optimization understanding | Assess indexing strategy knowledge | Note if they acknowledge scale limitations | Determine compensation flexibility given gaps"
        ],
        "tips": [
          "Portfolio red flag: All projects are basic CRUD apps without performance metrics, load testing results, or optimization documentation - indicating no real performance engineering experience.",
          "GitHub analysis: Zero performance-related commits, benchmarking code, or optimization pull requests across all repositories reveals lack of performance optimization focus.",
          "Verification strategy: Ask for specific before/after metrics from optimization work. Inability to quantify performance improvements indicates theoretical knowledge only.",
          "Market reality: Performance engineering skills command $20-30K premiums in senior roles. Without demonstrated experience, compensation caps at junior performance engineer levels.",
          "Interview approach: Present actual performance issue from your system. Their diagnostic approach will immediately reveal whether they can contribute to performance-critical systems."
        ],
        "fact_check": {
          "job_evidence": "Requirements include 'Proven track record of optimizing application performance' and 'Experience with high-traffic system scaling' per the technical requirements section.",
          "resume_evidence": "No mention of performance optimization, load testing, or scalability work across entire resume. All projects described as 'built' or 'developed' without performance context.",
          "score_justification": "Market value 80 reflects performance skill criticality; candidate value 32 based on complete absence of performance engineering evidence severely limits role fit.",
          "hidden_insights": "Small startup and agency backgrounds rarely expose developers to true scale challenges, creating systematic performance engineering gaps worth $30-40K in compensation.",
          "strategic_value": "Performance skills directly impact user experience and infrastructure costs. Consider whether immediate performance needs allow for extensive training investment."
        }
      },
      {
        "factor_name": "Modern Tech Stack Proficiency",
        "market_value_score": 72,
        "candidate_value_score": 48,
        "score_reasoning": "Job requires expertise in 'React, Node.js, PostgreSQL, Redis, and Kubernetes.' Marcus lists React and Node.js but shows no Redis or Kubernetes experience. His PostgreSQL mention lacks depth, showing only basic CRUD operations. Missing 40% of required stack limits ability to contribute immediately and justifies only junior-level compensation for extensive training needs.",
        "interview_questions": [
          "Explain how you've used Redis in production applications. What patterns did you implement? EVALUATION FRAMEWORK: Note complete unfamiliarity versus claimed experience | Assess understanding of caching patterns | Check for distributed systems knowledge | Evaluate honesty about skill gaps | Determine salary adjustment willingness",
          "Walk through your PostgreSQL optimization experience, including query planning and indexing strategies. EVALUATION FRAMEWORK: Listen for basic versus advanced PostgreSQL knowledge | Verify actual optimization experience | Assess understanding beyond basic queries | Check if expectations match expertise | Gauge flexibility on tech stack premiums",
          "Describe your production Kubernetes deployment and management experience. EVALUATION FRAMEWORK: Identify any real Kubernetes exposure | Evaluate container orchestration understanding | Assess production readiness | Note if they acknowledge training needs | Determine compensation expectations given gaps"
        ],
        "tips": [
          "Tech stack inflation: Listing 'PostgreSQL' without optimization, indexing, or advanced feature mentions indicates basic CRUD usage positioned as database expertise.",
          "Missing critical components: No mention of Redis or Kubernetes represents 40% tech stack gap, requiring 6-12 months training before productivity in senior role.",
          "Framework depth: 'React experience' without state management, performance optimization, or testing framework mentions suggests surface-level knowledge insufficient for senior positions.",
          "Compensation reality: Full tech stack proficiency commands $15-20K premiums. Missing core technologies caps compensation at junior levels regardless of years of experience.",
          "Verification method: Ask about specific Redis data structures or Kubernetes resource types. Immediate unfamiliarity confirms training investment requirements."
        ],
        "fact_check": {
          "job_evidence": "Tech stack requirements explicitly list 'React, Node.js, PostgreSQL, Redis, and Kubernetes' as required technologies in the qualifications section.",
          "resume_evidence": "Skills section mentions only 'React, Node.js, PostgreSQL' without Redis or Kubernetes. No project examples demonstrate advanced usage of listed technologies.",
          "score_justification": "Market value 72 for full stack expertise; candidate value 48 reflects 60% stack coverage with basic proficiency, limiting immediate contribution potential.",
          "hidden_insights": "Partial tech stack knowledge creates integration challenges and architectural limitations, requiring paired programming or mentorship that reduces team velocity for months.",
          "strategic_value": "Tech stack gaps mean extended onboarding and reduced autonomy. Evaluate whether immediate project needs allow for comprehensive technology training investment."
        }
      }
    ]
  },
  {
    "set_name": "Role Performance Bonus Structure : Marcus's Lack of Measurable Achievements",
    "set_score": 38,
    "set_weight": 0.25,
    "factors": [
      {
        "factor_name": "Revenue Impact and Business Results",
        "market_value_score": 88,
        "candidate_value_score": 30,
        "score_reasoning": "Performance bonus tied to 'direct revenue impact and measurable business outcomes.' Marcus's resume contains zero quantified achievements, revenue figures, or business metrics. All accomplishments described with vague terms like 'improved' or 'enhanced' without percentages or dollar impacts. This absence of results-oriented thinking severely limits bonus earning potential and negotiation position.",
        "interview_questions": [
          "Tell me about a project where you directly impacted company revenue. What were the specific numbers? EVALUATION FRAMEWORK: Listen for any quantified business impact | Assess understanding of revenue attribution | Check for metrics-driven thinking | Evaluate if they recognize measurement gaps | Determine if bonus expectations align with track record",
          "How do you measure the business value of your technical contributions? EVALUATION FRAMEWORK: Note methodology for value measurement | Verify actual measurement experience | Assess business acumen depth | Check if they understand performance bonus connections | Gauge flexibility on variable compensation",
          "Describe a situation where your work saved the company money. How much and how did you calculate it? EVALUATION FRAMEWORK: Identify any cost-saving initiatives | Evaluate quantification approach | Assess business impact understanding | Note if they struggle with concrete examples | Determine bonus structure comprehension"
        ],
        "tips": [
          "Resume void: Zero quantified achievements across 4 years suggests inability to connect technical work to business value - critical flaw for performance-based compensation eligibility.",
          "Vague accomplishments: Terms like 'improved performance' or 'enhanced user experience' without metrics indicate lack of results measurement crucial for bonus justification.",
          "Startup context: Small startup experience often lacks rigorous metrics tracking, leaving candidates unable to articulate value propositions for performance bonuses.",
          "Bonus reality: Performance bonuses require demonstrated ability to drive measurable outcomes. Without historical evidence, bonus targets should be conservative with prove-it periods.",
          "Interview revelation: Ask for specific percentage improvements or dollar impacts. Inability to quantify any achievement confirms unsuitability for aggressive bonus structures."
        ],
        "fact_check": {
          "job_evidence": "Compensation structure indicates 'Annual performance bonus up to 20% based on individual and company performance metrics' in the benefits section.",
          "resume_evidence": "Entire resume lacks any quantified achievements. All accomplishments use vague descriptors: 'improved,' 'enhanced,' 'optimized' without supporting metrics or numbers.",
          "score_justification": "Market value 88 reflects bonus importance in total compensation; candidate value 30 based on complete absence of measurable results undermines bonus eligibility.",
          "hidden_insights": "Candidates without metrics-driven backgrounds often expect full bonus potential without understanding performance measurement rigor, creating compensation misalignment worth $15-30K annually.",
          "strategic_value": "Consider minimal bonus targets initially with clear metrics education. Aggressive bonus structures for metrics-naive candidates risk dissatisfaction and turnover."
        }
      },
      {
        "factor_name": "Project Delivery and Deadline Performance",
        "market_value_score": 82,
        "candidate_value_score": 42,
        "score_reasoning": "Bonus criteria include 'on-time project delivery and meeting critical deadlines.' Marcus provides no examples of project timelines, delivery dates, or deadline management. His startup experience likely involved fluid timelines incompatible with enterprise deadline discipline. This gap limits ability to earn delivery-based bonus components worth 25% of variable compensation.",
        "interview_questions": [
          "Describe a critical project you delivered under a tight deadline. How did you ensure on-time delivery? EVALUATION FRAMEWORK: Note specific deadline examples | Assess project management methodology | Check for timeline management tools usage | Evaluate if they recognize planning importance | Determine bonus earning potential",
          "Tell me about a time you had to negotiate a deadline. What was your approach? EVALUATION FRAMEWORK: Listen for deadline negotiation experience | Verify stakeholder management skills | Assess realistic estimation abilities | Check if they understand deadline-bonus connections | Gauge variable compensation fit",
          "How do you track and communicate project progress to ensure deadline adherence? EVALUATION FRAMEWORK: Identify actual tracking methodologies | Evaluate communication frequency and clarity | Assess proactive versus reactive management | Note if they lack deadline discipline | Determine performance measurement readiness"
        ],
        "tips": [
          "Startup red flag: Small startup environments often operate without firm deadlines, leaving developers unprepared for enterprise deadline discipline affecting bonus eligibility.",
          "Missing evidence: No mention of project timelines, sprint velocities, or delivery metrics indicates casual approach to deadlines incompatible with performance bonus structures.",
          "Agency limitation: 'WebAgency' background might mean external deadlines without ownership, different from internal deadline accountability tied to bonuses.",
          "Bonus impact: Delivery performance typically comprises 25-30% of bonus calculations. Without deadline discipline history, expect minimal variable compensation initially.",
          "Verification approach: Ask about specific sprint commitments and velocity tracking. Unfamiliarity with these concepts reveals deadline management inexperience."
        ],
        "fact_check": {
          "job_evidence": "Performance review criteria states 'Meeting project deadlines and delivery commitments' as key bonus factor per compensation overview section.",
          "resume_evidence": "No mention of project timelines, delivery dates, or deadline achievements throughout resume. Project descriptions lack temporal context entirely.",
          "score_justification": "Market value 82 for deadline performance importance; candidate value 42 reflects absence of deadline management evidence limiting bonus earning capability.",
          "hidden_insights": "Fluid startup timelines create habits incompatible with enterprise deadline discipline, requiring cultural adjustment beyond technical skills for bonus eligibility.",
          "strategic_value": "Consider probationary period with minimal bonus opportunity until deadline discipline demonstrated. Aggressive bonus promises risk unmet expectations."
        }
      },
      {
        "factor_name": "Technical Innovation and Initiative",
        "market_value_score": 76,
        "candidate_value_score": 35,
        "score_reasoning": "Bonus structure rewards 'technical innovation and proactive improvements.' Marcus shows no patents, open source contributions, published articles, or innovation examples. His GitHub contains only tutorial-following projects without original thinking. This absence of innovation track record eliminates eligibility for innovation-based bonus components typically worth $5-10K annually.",
        "interview_questions": [
          "Tell me about an innovative solution you developed that wasn't explicitly requested. What was the impact? EVALUATION FRAMEWORK: Listen for self-directed innovation examples | Assess creativity and original thinking | Check for impact measurement | Evaluate innovation potential | Determine innovation bonus eligibility",
          "Describe your contributions to open source or technical communities. EVALUATION FRAMEWORK: Note any community involvement | Verify contribution quality and consistency | Assess technical leadership indicators | Check if they recognize innovation importance | Gauge proactive improvement likelihood",
          "What technical improvement have you championed that changed how your team works? EVALUATION FRAMEWORK: Identify process improvement examples | Evaluate change management approach | Assess influence without authority | Note if they lack initiative examples | Determine cultural fit for innovation rewards"
        ],
        "tips": [
          "GitHub warning: Repository contains only tutorial projects and course assignments without original contributions, indicating follower rather than innovator mindset.",
          "Innovation void: No hackathon participation, technical blog posts, or conference talks suggests passive approach incompatible with innovation bonus criteria.",
          "Startup paradox: Despite startup experience typically requiring innovation, resume shows no creative solutions or novel approaches to technical challenges.",
          "Bonus elimination: Innovation components worth 15-20% of bonus pool require demonstrated creative contributions. Without evidence, exclude from variable compensation calculations.",
          "Assessment method: Ask about problems they identified and solved without being asked. Inability to provide examples confirms lack of proactive innovation."
        ],
        "fact_check": {
          "job_evidence": "Bonus criteria includes 'Technical innovation and proactive system improvements' as key performance metric in compensation structure section.",
          "resume_evidence": "No innovation indicators: no patents, publications, open source contributions, or creative solutions mentioned across entire professional history.",
          "score_justification": "Market value 76 for innovation importance; candidate value 35 reflects complete absence of innovation evidence eliminating innovation bonus eligibility.",
          "hidden_insights": "Tutorial-following GitHub patterns indicate learned behavior of implementing others' solutions rather than creating original approaches valued in bonus structures.",
          "strategic_value": "Innovation bonuses motivate creative thinking. Offering them to non-innovative candidates wastes incentive budget and creates unfair team dynamics."
        }
      },
      {
        "factor_name": "Team Collaboration and Peer Recognition",
        "market_value_score": 74,
        "candidate_value_score": 36,
        "score_reasoning": "Performance metrics include '360-degree feedback and peer recognition scores.' Marcus's limited LinkedIn network (only 47 connections) and no recommendations suggest minimal peer relationship building. No mentions of cross-team collaboration or peer acknowledgments. This isolation pattern predicts poor 360 reviews affecting bonus calculations by 20-30%.",
        "interview_questions": [
          "Tell me about a time your peers recognized your contributions. What was the context? EVALUATION FRAMEWORK: Listen for specific peer recognition examples | Assess relationship building abilities | Check for collaboration evidence | Evaluate self-awareness about team dynamics | Determine 360-review potential",
          "How do you build relationships with team members you don't directly work with? EVALUATION FRAMEWORK: Note proactive relationship building | Verify cross-team collaboration examples | Assess networking philosophy | Check if they value peer relationships | Gauge cultural fit for collaborative bonus metrics",
          "Describe a situation where you helped a colleague succeed. What was your role? EVALUATION FRAMEWORK: Identify altruistic collaboration examples | Evaluate mentorship and support tendencies | Assess team-first mentality | Note if they struggle with examples | Determine peer review bonus potential"
        ],
        "tips": [
          "LinkedIn indicator: Only 47 connections after 4 years in tech suggests relationship building challenges that predict poor 360-degree feedback scores affecting bonuses.",
          "Missing endorsements: Zero LinkedIn recommendations or skill endorsements from colleagues indicates lack of peer recognition critical for collaboration-based bonuses.",
          "Isolation pattern: No mention of cross-functional projects, team initiatives, or collaborative achievements suggests solo contributor limiting peer evaluation scores.",
          "360 impact: Peer feedback typically influences 20-30% of performance ratings. Poor relationship history predicts below-average scores reducing bonus potential.",
          "Verification test: Ask for references from peer colleagues, not just managers. Difficulty providing peer references confirms collaboration concerns."
        ],
        "fact_check": {
          "job_evidence": "Performance evaluation includes '360-degree feedback from peers and stakeholders' as bonus determination factor per HR policies referenced.",
          "resume_evidence": "No team collaboration mentions, peer acknowledgments, or cross-functional projects listed. LinkedIn shows only 47 connections with zero recommendations.",
          "score_justification": "Market value 74 for collaboration importance; candidate value 36 based on isolation indicators predicting poor peer feedback scores affecting bonuses.",
          "hidden_insights": "Low LinkedIn connections in tech often correlate with limited peer relationships, predicting below-average 360 reviews that reduce bonus earnings by 20-35%.",
          "strategic_value": "Consider excluding peer feedback from initial bonus calculations until collaboration patterns established. Poor 360 scores create negative spiral effects."
        }
      },
      {
        "factor_name": "Client Satisfaction and Stakeholder Management",
        "market_value_score": 78,
        "candidate_value_score": 34,
        "score_reasoning": "Bonus includes 'client satisfaction scores and stakeholder feedback.' Marcus's agency experience shows no client interaction mentions, and startup role lacks stakeholder management examples. No evidence of requirements gathering, client presentations, or satisfaction metrics. This gap eliminates eligibility for client-related bonus components worth $8-12K annually.",
        "interview_questions": [
          "Describe your experience managing stakeholder expectations during a challenging project. EVALUATION FRAMEWORK: Listen for direct stakeholder interaction | Assess communication sophistication | Check for expectation management skills | Evaluate if they recognize stakeholder importance | Determine client-facing bonus suitability",
          "Tell me about a time you turned around a dissatisfied client or stakeholder. EVALUATION FRAMEWORK: Note any client recovery experiences | Verify problem-solving approach | Assess emotional intelligence | Check if they have client exposure | Gauge stakeholder management potential",
          "How do you gather and incorporate stakeholder feedback into your development process? EVALUATION FRAMEWORK: Identify feedback collection methods | Evaluate stakeholder engagement frequency | Assess requirements translation skills | Note if they lack stakeholder experience | Determine bonus component applicability"
        ],
        "tips": [
          "Agency disconnect: Despite agency background where client satisfaction is crucial, zero mention of client interactions suggests back-office role without stakeholder exposure.",
          "Stakeholder void: No evidence of requirements gathering, sprint demos, or stakeholder presentations indicates developer-only role incompatible with client satisfaction bonuses.",
          "Communication gap: Technical skills without stakeholder management experience eliminates eligibility for client-related bonus components worth 20-25% of variable pay.",
          "Satisfaction metrics: Client satisfaction typically drives significant bonus portions. Without client interaction history, these components should be excluded from offers.",
          "Interview probe: Ask about specific client presentation experiences. Inability to discuss stakeholder interactions confirms unsuitability for client-facing bonus metrics."
        ],
        "fact_check": {
          "job_evidence": "Bonus structure includes 'Client satisfaction ratings and stakeholder feedback scores' as performance metrics per compensation documentation.",
          "resume_evidence": "Zero mentions of client interaction, stakeholder management, or requirements gathering across all roles. No customer-facing achievements listed.",
          "score_justification": "Market value 78 for client satisfaction importance; candidate value 34 reflects complete absence of stakeholder experience eliminating related bonus eligibility.",
          "hidden_insights": "Developer-only backgrounds without stakeholder exposure predict poor performance on client satisfaction metrics, reducing total bonus potential by 25-30%.",
          "strategic_value": "Client satisfaction bonuses require existing relationships skills. Offering them without evidence creates unrealistic expectations and guaranteed disappointment."
        }
      }
    ]
  },
  {
    "set_name": "Role Equity Package Potential : Marcus's Limited Growth Company Experience",
    "set_score": 40,
    "set_weight": 0.20,
    "factors": [
      {
        "factor_name": "Startup Equity Value Recognition",
        "market_value_score": 85,
        "candidate_value_score": 38,
        "score_reasoning": "Position offers 'competitive equity package with high growth potential.' Marcus's two-year startup stint shows no mention of equity compensation, vesting understanding, or exit scenarios. His immediate job search suggests short-term thinking incompatible with 4-year vesting schedules. This naivety about equity value limits ability to appreciate non-cash compensation worth potentially $100K+.",
        "interview_questions": [
          "What's your experience with equity compensation and how do you value it? EVALUATION FRAMEWORK: Listen for understanding of vesting schedules | Assess knowledge of equity types (options vs RSUs) | Check for long-term thinking | Evaluate if they understand equity value | Determine if expectations align with equity-heavy packages",
          "Tell me about your equity position at your current startup. How do you think about its value? EVALUATION FRAMEWORK: Note if they received equity at all | Verify understanding of dilution and valuations | Assess sophistication about equity economics | Check if they value equity appropriately | Gauge willingness to accept equity-heavy compensation",
          "How do you balance cash compensation versus equity when evaluating offers? EVALUATION FRAMEWORK: Identify risk tolerance and time horizons | Evaluate understanding of equity upside | Assess cash flow needs and constraints | Note if they undervalue equity potential | Determine fit for equity-forward packages"
        ],
        "tips": [
          "Equity blind spot: Two years at startup with no equity mention suggests either no equity granted (red flag) or complete ignorance of equity value in compensation packages.",
          "Short-term indicator: Leaving startup after only 2 years indicates impatience incompatible with 4-year vesting schedules typical in growth companies.",
          "Valuation naivety: No mention of funding rounds, valuations, or exit potential suggests inability to evaluate equity packages requiring $20-30K cash compensation trade-offs.",
          "Risk assessment: Candidates naive about equity often demand higher cash compensation, not understanding potential 10x equity returns in successful companies.",
          "Negotiation approach: Test equity understanding before making offers. Candidates who don't grasp equity value won't accept reduced cash for equity upside."
        ],
        "fact_check": {
          "job_evidence": "Compensation package includes 'Competitive equity grant with significant upside potential in high-growth environment' per the benefits section.",
          "resume_evidence": "Two years at 'TechStartup' with zero mention of equity, vesting, or stock options. No indication of equity compensation understanding or experience.",
          "score_justification": "Market value 85 for equity package importance; candidate value 38 reflects apparent ignorance of equity compensation limiting package structuring flexibility.",
          "hidden_insights": "Startup employees without equity experience often joined post-product companies where equity is minimal, indicating follower rather than builder mentality.",
          "strategic_value": "Equity-naive candidates require extensive education and may never appreciate non-cash compensation, preferring competitors with higher cash offers."
        }
      },
      {
        "factor_name": "Long-term Commitment and Vesting Alignment",
        "market_value_score": 82,
        "candidate_value_score": 32,
        "score_reasoning": "Standard 4-year vesting with 1-year cliff requires long-term commitment. Marcus shows job hopping pattern: 2 years at each position without completing standard vesting cycles. His resume objective seeking 'new challenges' after just 2 years suggests incompatibility with equity vesting requirements. This pattern predicts forfeiting unvested equity worth $40-60K.",
        "interview_questions": [
          "What factors influence your decision to stay with or leave a company? EVALUATION FRAMEWORK: Listen for long-term thinking indicators | Assess commitment to vesting completion | Check for pattern of early departures | Evaluate understanding of forfeited equity costs | Determine realistic tenure expectations",
          "Tell me about your career trajectory over the next 4-5 years. EVALUATION FRAMEWORK: Note alignment with vesting schedules | Verify commitment to growth within company | Assess patience for equity maturation | Check if goals require job changes | Gauge genuine long-term interest",
          "How do you think about building wealth through your career choices? EVALUATION FRAMEWORK: Identify wealth building philosophy | Evaluate understanding of equity accumulation | Assess get-rich-quick versus patient building | Note if they grasp vesting economics | Determine fit for retention incentives"
        ],
        "tips": [
          "Hopping pattern: Exactly 2 years at each role suggests leaving at first opportunity, forfeiting 50% of typical equity grants worth tens of thousands.",
          "Vesting ignorance: Pattern of departures before full vesting indicates either equity ignorance or impatience incompatible with retention strategies.",
          "Commitment red flag: 'Seeking new challenges' after just 2 years reveals restlessness that predicts early departure and equity forfeiture.",
          "Economic impact: Early departures forfeit average $40-80K in unvested equity. Factor high turnover risk into initial grant sizing.",
          "Retention reality: Short-tenure candidates require smaller initial grants with aggressive refresh cycles to minimize forfeiture losses."
        ],
        "fact_check": {
          "job_evidence": "Equity package includes 'Standard 4-year vesting with 25% cliff at one year' per compensation structure documentation.",
          "resume_evidence": "Employment history shows exactly 2 years at each position (2021-2023, 2023-2025), never completing standard 4-year vesting cycles.",
          "score_justification": "Market value 82 for vesting completion importance; candidate value 32 based on job-hopping pattern predicting early departure and equity forfeiture.",
          "hidden_insights": "Two-year tenure pattern often indicates resume building rather than wealth building, incompatible with equity-based retention strategies.",
          "strategic_value": "Consider reduced initial equity grants with performance-based refreshers rather than large upfront grants likely to be forfeited."
        }
      },
      {
        "factor_name": "Risk Tolerance for Pre-IPO Equity",
        "market_value_score": 78,
        "candidate_value_score": 35,
        "score_reasoning": "Role offers pre-IPO equity requiring risk tolerance and delayed gratification. Marcus's background shows only stable employers without high-risk/high-reward experience. His job search timing suggests cash flow pressures incompatible with equity-heavy compensation. No evidence of personal investing or risk-taking indicates poor fit for packages trading cash for equity upside.",
        "interview_questions": [
          "How do you evaluate the risk versus reward of joining a pre-IPO company? EVALUATION FRAMEWORK: Listen for sophisticated risk assessment | Assess understanding of startup failure rates | Check for personal financial flexibility | Evaluate if they grasp equity lottery dynamics | Determine true risk tolerance",
          "Tell me about the biggest career risk you've taken. What was the outcome? EVALUATION FRAMEWORK: Note any actual risk-taking examples | Verify comfort with uncertainty | Assess learning from failure | Check if they're genuinely risk-tolerant | Gauge fit for volatile equity value",
          "What's your personal financial situation regarding ability to accept lower cash compensation? EVALUATION FRAMEWORK: Identify cash flow constraints diplomatically | Evaluate financial flexibility | Assess spouse/family considerations | Note if they need maximum cash | Determine equity package viability"
        ],
        "tips": [
          "Stability seeking: WebAgency to established startup path shows risk-averse choices incompatible with pre-IPO equity volatility and uncertain value.",
          "Cash pressure indicators: Quick job search after 2 years suggests financial pressures requiring maximum cash compensation rather than equity potential.",
          "Risk assessment: No entrepreneurial ventures, side projects, or investing mentions indicates conservative profile unsuited for equity-heavy packages.",
          "Family factors: Consider whether life stage (age 26-28 implied) involves financial obligations incompatible with reduced cash for equity trades.",
          "Package structuring: Risk-averse candidates require 70/30 cash/equity splits rather than aggressive 50/50 structures, impacting total compensation costs."
        ],
        "fact_check": {
          "job_evidence": "Offer includes 'Meaningful equity stake in high-growth pre-IPO company' with implicit risk/reward trade-offs mentioned in opportunity description.",
          "resume_evidence": "Career shows only established companies (WebAgency, funded TechStartup) without high-risk ventures. No investing or entrepreneurial activities mentioned.",
          "score_justification": "Market value 78 for pre-IPO risk acceptance; candidate value 35 based on risk-averse career choices limiting equity-heavy package acceptance.",
          "hidden_insights": "Candidates choosing established startups over early-stage opportunities reveal risk aversion incompatible with appreciating pre-IPO equity volatility.",
          "strategic_value": "Forcing equity-heavy packages on risk-averse candidates leads to dissatisfaction and turnover. Match package structure to risk tolerance."
        }
      },
      {
        "factor_name": "Growth Contribution Potential",
        "market_value_score": 80,
        "candidate_value_score": 33,
        "score_reasoning": "Equity value depends on company growth where senior engineers drive technical scaling. Marcus lacks scale experience, architecture skills, and innovation track record needed to contribute to 10x growth scenarios. His small-scope background suggests individual contributor mindset rather than growth catalyst. This limits justification for senior-level equity grants based on impact potential.",
        "interview_questions": [
          "How would you contribute to scaling our company from $10M to $100M in revenue? EVALUATION FRAMEWORK: Listen for scale thinking and vision | Assess understanding of growth challenges | Check for infrastructure scaling ideas | Evaluate growth contribution potential | Determine if equity grant matches impact ability",
          "Tell me about a time you helped a company achieve significant growth. What was your role? EVALUATION FRAMEWORK: Note any growth contribution examples | Verify actual impact on scaling | Assess growth mindset presence | Check if they understand growth dynamics | Gauge potential for equity-worthy contributions",
          "What technical decisions would you make differently when building for 10x scale? EVALUATION FRAMEWORK: Identify understanding of scale trade-offs | Evaluate architecture evolution thinking | Assess proactive scaling philosophy | Note if they lack scale perspective | Determine senior equity grant justification"
        ],
        "tips": [
          "Scale blindness: No experience with growth-stage challenges means inability to contribute to technical scaling that drives equity value appreciation.",
          "Impact limitation: Small project scope across career indicates individual contributor comfortable with limited impact incompatible with equity upside justification.",
          "Growth mindset absence: No mentions of scaling challenges, growth initiatives, or expansion projects suggests maintenance rather than growth orientation.",
          "Equity sizing: Without growth contribution ability, equity grants should reflect individual contributor impact rather than senior growth catalyst levels.",
          "Value creation: Employees who can't envision or drive 10x growth don't merit 10x equity upside potential. Size grants according to realistic impact."
        ],
        "fact_check": {
          "job_evidence": "Role description emphasizes 'Drive technical initiatives enabling company scale' connecting individual impact to equity value growth.",
          "resume_evidence": "No scale achievements, growth contributions, or expansion initiatives mentioned. All projects appear maintenance or feature-addition focused.",
          "score_justification": "Market value 80 for growth contribution importance; candidate value 33 reflects lack of scale experience limiting equity grant justification.",
          "hidden_insights": "Small-scope developers often can't envision their role in 10x growth, making large equity grants wasteful as they won't drive value creation.",
          "strategic_value": "Reserve meaningful equity grants for proven growth contributors. Individual contributors merit smaller grants aligned with limited impact."
        }
      },
      {
        "factor_name": "Equity Negotiation Sophistication",
        "market_value_score": 75,
        "candidate_value_score": 30,
        "score_reasoning": "Complex equity negotiations require understanding of terms beyond share count. Marcus shows no knowledge indicators about preferred stock, dilution, liquidation preferences, or acceleration clauses. His likely focus on base salary suggests vulnerability to accepting poor equity terms. This naivety enables company-favorable equity structuring but risks later resentment upon education.",
        "interview_questions": [
          "What questions would you ask about our equity offer to evaluate its value? EVALUATION FRAMEWORK: Listen for sophisticated equity questions | Assess understanding of terms beyond shares | Check for dilution and preference knowledge | Evaluate negotiation preparedness | Determine if they'll accept standard terms",
          "How do you research and benchmark equity offers between companies? EVALUATION FRAMEWORK: Note any equity research methodology | Verify understanding of equity databases | Assess comparison sophistication | Check if they know market rates | Gauge negotiation leverage awareness",
          "What equity terms beyond share count matter most to you? EVALUATION FRAMEWORK: Identify knowledge of acceleration, preferences | Evaluate understanding of equity structure | Assess priorities and trade-offs | Note if they focus only on share count | Determine structuring flexibility"
        ],
        "tips": [
          "Negotiation naivety: Lack of equity experience means focusing on share count rather than percentage ownership, enabling favorable company terms.",
          "Education risk: Equity-naive employees often feel cheated later when learning about dilution, creating retention issues despite fair initial grants.",
          "Benchmarking inability: Without equity experience, cannot evaluate market competitiveness, accepting below-market grants if cash is competitive.",
          "Structure opportunity: Unsophisticated negotiators accept standard terms without pushing for acceleration, refresh, or trigger modifications.",
          "Post-hire surprise: Consider proactive equity education to prevent resentment when candidates later discover complexity they didn't negotiate."
        ],
        "fact_check": {
          "job_evidence": "Equity compensation described as 'competitive package' without specific structure details, allowing negotiation flexibility per offer guidelines.",
          "resume_evidence": "No equity mentions, startup exit experience, or indication of equity knowledge across entire background. Pure cash compensation history evident.",
          "score_justification": "Market value 75 for equity structuring flexibility; candidate value 30 based on apparent naivety enabling company-favorable terms but risking retention.",
          "hidden_insights": "Equity-naive candidates accept surface-level explanations and standard terms, missing negotiation opportunities worth $20-50K in favorable modifications.",
          "strategic_value": "While naivety enables favorable initial terms, consider long-term retention impact of sophisticated employees discovering they accepted below-market structures."
        }
      }
    ]
  },
  {
    "set_name": "Role Comprehensive Benefits Package : Marcus's Limited Appreciation for Non-Cash Value",
    "set_score": 44,
    "set_weight": 0.15,
    "factors": [
      {
        "factor_name": "Premium Healthcare and Wellness Benefits",
        "market_value_score": 72,
        "candidate_value_score": 45,
        "score_reasoning": "Company offers 'premium healthcare with $0 deductible, wellness stipends, and mental health support.' Marcus's age and apparent single status suggest minimal healthcare utilization. No mention of work-life balance or wellness priorities indicates low benefits appreciation. This mismatch means $15-20K annual benefits value won't offset cash compensation expectations in negotiations.",
        "interview_questions": [
          "What aspects of a benefits package matter most to you and why? EVALUATION FRAMEWORK: Listen for benefits sophistication level | Assess understanding of total compensation | Check for life stage considerations | Evaluate if cash-focused or holistic | Determine benefits package appreciation",
          "How do you value healthcare and wellness benefits in your total compensation? EVALUATION FRAMEWORK: Note any benefits valuation methodology | Verify understanding of premium costs | Assess wellness program appreciation | Check if they recognize benefits value | Gauge flexibility on cash/benefits trade-offs",
          "Tell me about your experience with employer benefits utilization. EVALUATION FRAMEWORK: Identify actual benefits usage patterns | Evaluate appreciation for comprehensive coverage | Assess life stage benefits needs | Note if they undervalue benefits | Determine package structuring approach"
        ],
        "tips": [
          "Age factor: Young, apparently single developers often drastically undervalue $15-20K healthcare benefits, demanding cash equivalents instead.",
          "Wellness blind spot: No work-life balance mentions or wellness interests suggests viewing benefits as irrelevant rather than valuable compensation.",
          "Negotiation impact: Benefits-naive candidates compare only base salaries between offers, missing total compensation value in benefits-rich packages.",
          "Life stage mismatch: Premium family healthcare coverage holds minimal value for single 26-year-olds, reducing effective compensation by $10-15K.",
          "Communication strategy: Quantify benefits dollar value explicitly, but expect younger candidates to discount heavily in favor of cash."
        ],
        "fact_check": {
          "job_evidence": "Benefits section highlights 'Comprehensive healthcare with $0 deductible, wellness stipends, mental health support' valued at $15-20K annually.",
          "resume_evidence": "No benefits mentions, work-life balance interests, or wellness activities indicated. Age and single status implied by career timeline.",
          "score_justification": "Market value 72 for premium benefits offering; candidate value 45 reflects life stage mismatch and apparent benefits undervaluation.",
          "hidden_insights": "Young tech workers often discover benefits value only after health events or family changes, initially viewing them as worthless padding.",
          "strategic_value": "Consider offering benefits opt-out cash alternatives for younger employees who won't appreciate mandatory comprehensive coverage."
        }
      },
      {
        "factor_name": "Remote Work and Flexibility Options",
        "market_value_score": 78,
        "candidate_value_score": 40,
        "score_reasoning": "Position offers 'flexible hybrid schedule with remote options.' Marcus shows no remote work experience, with both roles appearing office-based. His limited professional network suggests in-person dependency. No home office setup mentions or remote collaboration tools indicate unpreparedness for flexible work arrangements that typically command 5-10% compensation premiums.",
        "interview_questions": [
          "Describe your experience with remote work and distributed team collaboration. EVALUATION FRAMEWORK: Listen for actual remote work experience | Assess self-management capabilities | Check for home office setup | Evaluate remote tool proficiency | Determine if flexibility adds value",
          "How do you maintain productivity and connection when working remotely? EVALUATION FRAMEWORK: Note specific remote work strategies | Verify understanding of remote challenges | Assess communication discipline | Check if they value flexibility | Gauge true remote readiness",
          "What's your ideal work arrangement between office and remote? EVALUATION FRAMEWORK: Identify genuine flexibility preference | Evaluate reasoning for arrangement choice | Assess cultural fit alignment | Note if they need office structure | Determine flexibility premium justification"
        ],
        "tips": [
          "Office dependency: Both previous roles appear office-based without remote mentions, suggesting need for in-person structure reducing flexibility value.",
          "Network limitation: Minimal LinkedIn connections indicates reliance on in-person relationship building incompatible with remote work success.",
          "Tool gaps: No mention of Slack, Zoom, or remote collaboration platforms suggests unfamiliarity with distributed work requirements.",
          "Premium mismatch: Remote flexibility typically adds 5-10% compensation value, but office-dependent candidates won't utilize or appreciate it.",
          "Onboarding challenge: Junior developers without remote experience require extensive in-person onboarding, negating initial flexibility benefits."
        ],
        "fact_check": {
          "job_evidence": "Benefits include 'Flexible hybrid schedule with remote work options' positioned as valuable perk in the total compensation package.",
          "resume_evidence": "No remote work experience mentioned. Both roles (WebAgency, TechStartup) appear to be traditional office-based positions.",
          "score_justification": "Market value 78 for flexibility importance to candidates; candidate value 40 reflects lack of remote experience limiting appreciation.",
          "hidden_insights": "Office-trained developers often struggle with remote work discipline, viewing it as isolation rather than flexibility benefit worth compensation trade-offs.",
          "strategic_value": "Consider mandatory office presence initially for remote-inexperienced hires rather than offering unused flexibility as compensation component."
        }
      },
      {
        "factor_name": "Professional Development and Learning Budget",
        "market_value_score": 70,
        "candidate_value_score": 48,
        "score_reasoning": "Company provides '$5,000 annual learning budget plus conference attendance.' Marcus shows no certifications, conference talks, or continuous learning evidence. His tutorial-based GitHub suggests passive learning style. No mention of professional development goals indicates low utilization likelihood of learning benefits worth $8-10K annually, reducing total compensation value.",
        "interview_questions": [
          "How do you approach continuous learning and skill development? EVALUATION FRAMEWORK: Listen for structured learning approaches | Assess self-directed learning evidence | Check for investment in growth | Evaluate learning budget utilization potential | Determine development benefit value",
          "What conferences or training programs interest you for next year? EVALUATION FRAMEWORK: Note specific learning goals | Verify awareness of industry events | Assess strategic skill development | Check if they value learning investments | Gauge budget utilization likelihood",
          "Tell me about the last skill you learned outside of work requirements. EVALUATION FRAMEWORK: Identify self-motivated learning | Evaluate learning methodology | Assess curiosity and growth mindset | Note if learning is work-mandated only | Determine development program fit"
        ],
        "tips": [
          "Learning passivity: GitHub contains only tutorial projects suggesting passive learning style unlikely to utilize $5K annual learning budgets.",
          "Certification absence: No AWS certifications, online course completions, or professional development investments indicates low learning initiative.",
          "Conference readiness: No speaking experience or community involvement suggests won't utilize conference attendance benefits worth $3-5K annually.",
          "Budget waste: Passive learners rarely use learning budgets, making this benefit ineffective as compensation attraction for such candidates.",
          "Alternative approach: Consider reallocating unused learning budgets to base salary for candidates showing no professional development initiative."
        ],
        "fact_check": {
          "job_evidence": "Benefits include '$5,000 annual professional development budget and conference attendance sponsorship' per the growth opportunities section.",
          "resume_evidence": "No certifications, conference attendance, online courses, or professional development activities mentioned across entire career history.",
          "score_justification": "Market value 70 for learning benefits appeal; candidate value 48 reflects passive learning style limiting benefit utilization and appreciation.",
          "hidden_insights": "Tutorial-following developers often view employer-sponsored learning as obligation rather than benefit, leaving budgets unutilized while demanding salary increases.",
          "strategic_value": "Learning budgets only provide value for self-directed learners. Consider performance-based access rather than automatic allocation."
        }
      },
      {
        "factor_name": "Retirement and Financial Planning Benefits",
        "market_value_score": 68,
        "candidate_value_score": 35,
        "score_reasoning": "Package includes '6% 401k match, financial planning services, and life insurance.' Marcus's age suggests minimal retirement focus, and job-hopping pattern indicates no vesting in previous 401k matches. No financial sophistication indicators imply these benefits worth $10-12K annually hold little subjective value, weakening total compensation positioning versus high-cash offers.",
        "interview_questions": [
          "How do you think about retirement planning at this stage of your career? EVALUATION FRAMEWORK: Listen for any financial planning sophistication | Assess long-term thinking presence | Check for understanding of compound growth | Evaluate benefits appreciation | Determine if retirement benefits add value",
          "What's your experience with 401k plans and employer matching? EVALUATION FRAMEWORK: Note actual 401k participation history | Verify understanding of matching value | Assess vesting completion history | Check if they value retirement benefits | Gauge long-term financial thinking",
          "How do you evaluate financial benefits beyond immediate cash compensation? EVALUATION FRAMEWORK: Identify financial literacy level | Evaluate total compensation understanding | Assess time value of money grasp | Note if cash-focused exclusively | Determine benefits package effectiveness"
        ],
        "tips": [
          "Vesting forfeiture: Two-year tenures mean forfeiting employer 401k matches, suggesting pattern of leaving free money behind worth thousands annually.",
          "Age blindness: Mid-20s developers rarely appreciate retirement benefits, viewing 401k matches as irrelevant despite $6-8K annual value.",
          "Financial naivety: No investing mentions or financial sophistication indicators suggests inability to value long-term benefits appropriately.",
          "Cash myopia: Young job-hoppers typically compare only base salaries, ignoring $10-12K in retirement benefits when evaluating offers.",
          "Strategic consideration: Consider highlighting 10-year value of retirement benefits, though young candidates typically discount heavily regardless."
        ],
        "fact_check": {
          "job_evidence": "Benefits package includes '6% 401k match with immediate vesting, financial planning services, and life insurance' per compensation details.",
          "resume_evidence": "Career shows 2-year tenures suggesting 401k match forfeitures. No financial interests or planning awareness indicated anywhere.",
          "score_justification": "Market value 68 for retirement benefits standard; candidate value 35 reflects age and job-hopping pattern minimizing perceived value.",
          "hidden_insights": "Serial job-hoppers often forfeit $20-40K in unvested retirement matches across careers, indicating systematic undervaluation of these benefits.",
          "strategic_value": "Retirement benefits provide little negotiation value for young job-hoppers. Consider reallocating to base salary for better candidate attraction."
        }
      },
      {
        "factor_name": "Work-Life Integration and Time Off",
        "market_value_score": 74,
        "candidate_value_score": 42,
        "score_reasoning": "Company offers 'unlimited PTO, sabbatical options, and flexible schedules.' Marcus's startup background suggests hustle culture incompatible with work-life balance appreciation. No hobbies, interests, or life outside work mentioned. This mismatch means generous time-off policies worth $8-10K won't offset lower base salary in candidate's evaluation.",
        "interview_questions": [
          "How do you typically use your vacation time and what's important to you about time off? EVALUATION FRAMEWORK: Listen for work-life balance priorities | Assess actual PTO utilization patterns | Check for outside interests | Evaluate if they value flexibility | Determine time-off appreciation level",
          "Tell me about your interests and commitments outside of work. EVALUATION FRAMEWORK: Note any hobbies or life balance | Verify genuine outside interests | Assess whole-person perspective | Check if work-obsessed | Gauge cultural fit for balance emphasis",
          "How do you recharge and prevent burnout in demanding roles? EVALUATION FRAMEWORK: Identify self-care strategies | Evaluate burnout awareness | Assess sustainable work approaches | Note if they dismiss balance needs | Determine PTO utilization likelihood"
        ],
        "tips": [
          "Hustle culture: Startup experience often instills always-on mentality incompatible with appreciating unlimited PTO and sabbatical options.",
          "Life absence: No hobbies, interests, or personal life mentions suggests work-obsessed personality that won't utilize generous time off.",
          "Burnout trajectory: Two-year tenure pattern might indicate burnout cycles rather than healthy balance, predicting poor PTO utilization.",
          "Value mismatch: Work-obsessed candidates view unlimited PTO as worthless, preferring cash over time-off benefits they won't use.",
          "Cultural warning: Employees who don't value work-life balance often resent colleagues who do, creating cultural friction despite policy alignment."
        ],
        "fact_check": {
          "job_evidence": "Culture section emphasizes 'Unlimited PTO, sabbatical programs, and strong work-life integration support' as key benefits.",
          "resume_evidence": "No personal interests, hobbies, or work-life balance mentions. Startup tenure suggests hustle culture background.",
          "score_justification": "Market value 74 for progressive time-off policies; candidate value 42 reflects apparent work-obsession limiting benefit appreciation.",
          "hidden_insights": "Unlimited PTO paradoxically attracts workers who never use it, while balanced candidates often prefer defined vacation allocations.",
          "strategic_value": "Consider whether work-obsessed candidates fit companies emphasizing balance, regardless of compensation alignment."
        }
      }
    ]
  },
  {
    "set_name": "Negotiation Red Flag: Marcus's Unrealistic Expectations and Limited Leverage",
    "set_score": 28,
    "set_weight": 0.10,
    "factors": [
      {
        "factor_name": "Title Inflation and Compensation Misalignment",
        "market_value_score": 85,
        "candidate_value_score": 25,
        "score_reasoning": "Marcus holds 'Senior Developer' title with only 4 years experience, likely inflated from small startup. His probable $150K+ salary expectations based on title don't match his junior-level capabilities worth $60-70K. This 50%+ expectation gap creates high rejection risk. His title pride makes downward adjustment difficult without bruising ego and ensuring offer decline.",
        "interview_questions": [
          "Walk me through how your current company defines seniority levels and where you fit. EVALUATION FRAMEWORK: Listen for title justification attempts | Assess understanding of enterprise seniority standards | Check for title attachment | Evaluate flexibility on level adjustment | Determine if expectations are coachable",
          "What salary range are you targeting in your next role and how did you arrive at that number? EVALUATION FRAMEWORK: Note specific numbers and reasoning | Verify market research sophistication | Assess anchoring to current title | Check for flexibility indicators | Gauge reaction to market reality",
          "How do you benchmark your skills against industry standards for senior engineers? EVALUATION FRAMEWORK: Identify self-awareness about gaps | Evaluate honest capability assessment | Assess openness to feedback | Note defensive reactions | Determine possibility of expectation reset"
        ],
        "tips": [
          "Title inflation detection: 'Senior' at 2-person startup often equals 'Junior' at enterprise. Probe hard on actual responsibilities versus title.",
          "Ego management: Candidates with inflated titles often prefer unemployment over 'lesser' positions. Test title flexibility early to avoid wasted time.",
          "Compensation anchoring: Those with inflated titles anchor salary expectations to title rather than skills, creating 50%+ expectation gaps.",
          "Reality check approach: Present market data for their actual skill level early. Defensive reactions indicate unmovable expectations warranting process termination.",
          "Alternative strategy: Consider contract-to-hire at senior rates to let performance justify permanent compensation, though risky with ego-attached candidates."
        ],
        "fact_check": {
          "job_evidence": "Salary range listed as '$120K-150K for proven senior engineers with enterprise experience' establishing clear market positioning.",
          "resume_evidence": "'Senior Developer' title after only 4 years with 2 at small startup. No enterprise experience supporting senior-level designation.",
          "score_justification": "Market value 85 for title/compensation alignment importance; candidate value 25 based on inflated expectations creating severe negotiation risk.",
          "hidden_insights": "Startup title inflation creates unemployable candidates who refuse market-appropriate roles, preferring extended job searches over ego adjustments.",
          "strategic_value": "Early expectation setting saves time. Candidates clinging to inflated titles waste interview resources and rarely accept realistic offers."
        }
      },
      {
        "factor_name": "Multiple Offer Leverage Absence",
        "market_value_score": 78,
        "candidate_value_score": 32,
        "score_reasoning": "Marcus's 2-year tenures suggest sudden availability without preparation. Quick job posting response indicates early search stage without competing offers. His limited network means few opportunities in pipeline. This weak negotiation position enables lower offers but his inflated expectations remain anchored to title rather than market reality, creating dangerous dynamics.",
        "interview_questions": [
          "Where are you in your job search process and what's your timeline for making a decision? EVALUATION FRAMEWORK: Listen for urgency indicators | Assess pipeline depth | Check for competing offer mentions | Evaluate negotiation leverage | Determine actual flexibility despite stated expectations",
          "What other types of roles and companies are you considering? EVALUATION FRAMEWORK: Note specificity of alternatives | Verify actual applications submitted | Assess market activity level | Check for desperation signals | Gauge true negotiation position",
          "How are you approaching your job search strategically? EVALUATION FRAMEWORK: Identify search sophistication | Evaluate market understanding | Assess preparation level | Note reactive versus proactive approach | Determine leverage building ability"
        ],
        "tips": [
          "Desperation signals: Quick response to postings and immediate availability suggest urgent need reducing negotiation leverage significantly.",
          "Pipeline weakness: Limited network means few alternatives, but ego prevents accepting this reality in compensation discussions.",
          "Leverage illusion: Candidates without options often bluff about opportunities. Probe for specific company names and interview stages.",
          "Timing advantage: Early-stage job seekers haven't calibrated expectations through rejections yet. Strike quickly before market educates them.",
          "Negotiation approach: Weak position enables aggressive negotiations, but inflated expectations require delicate handling to reach acceptance."
        ],
        "fact_check": {
          "job_evidence": "Standard recruiting process allows 2-4 weeks for candidate decision-making, enabling leverage assessment throughout.",
          "resume_evidence": "Current role ending at exactly 2 years suggests pattern-based departure rather than strategic move. Limited network indicates few alternatives.",
          "score_justification": "Market value 78 for negotiation leverage impact; candidate value 32 reflects weak position undermined by unrealistic expectations.",
          "hidden_insights": "Suddenly available candidates often have termination situations reducing leverage, but pride prevents honest disclosure affecting negotiations.",
          "strategic_value": "Leverage absence enables favorable terms if expectations align. Misaligned expectations waste negotiation efforts regardless of leverage."
        }
      },
      {
        "factor_name": "Skill Gap Compensation Demands",
        "market_value_score": 82,
        "candidate_value_score": 28,
        "score_reasoning": "Despite missing 60% of required skills, Marcus likely expects senior compensation based on title alone. His tutorial-level knowledge positioned as expertise suggests pattern of overvaluing capabilities. Expectation of being paid to learn rather than contributing creates value-extraction mindset. This fundamental misalignment predicts rejection of fair market-based offers reflecting actual capabilities.",
        "interview_questions": [
          "How do you view compensation during ramp-up periods when learning new technologies? EVALUATION FRAMEWORK: Listen for learning investment perspective | Assess value creation understanding | Check for pay-to-learn expectations | Evaluate contribution timeline realism | Determine compensation philosophy alignment",
          "What salary adjustment would you expect if taking a role with significant learning curves? EVALUATION FRAMEWORK: Note any downward adjustment willingness | Verify understanding of skill premiums | Assess market reality grasp | Check for learning period acknowledgment | Gauge flexibility on training wages",
          "How quickly do you typically reach full productivity in new technical environments? EVALUATION FRAMEWORK: Identify realistic ramp-up awareness | Evaluate past learning curves | Assess productivity understanding | Note optimistic timeline claims | Determine if expectations match reality"
        ],
        "tips": [
          "Learning entitlement: Skill-gapped candidates often expect full salary while requiring months of training, viewing companies as paid education providers.",
          "Value extraction: Those demanding senior pay for junior skills demonstrate take-not-give mentality predicting poor cultural fit beyond compensation.",
          "Ramp-up denial: Unrealistic 2-week productivity claims indicate ignorance of enterprise complexity and learning investment required.",
          "Market education: Skill gaps worth $40-60K in compensation cannot be wished away. Candidates rejecting this reality waste everyone's time.",
          "Investment framing: Position lower initial compensation as company investment in their development. Rejection reveals entitlement mindset."
        ],
        "fact_check": {
          "job_evidence": "Role explicitly requires 'immediate contribution capability' and 'expert-level knowledge' indicating no accommodation for extended learning curves.",
          "resume_evidence": "Missing 60% of tech stack, no enterprise experience, and tutorial-level projects demonstrate significant skill gaps requiring investment.",
          "score_justification": "Market value 82 for skill/compensation alignment; candidate value 28 based on expecting senior pay despite junior capabilities.",
          "hidden_insights": "Skill-gapped candidates viewing employment as education expect salary progression without contribution progression, creating retention problems.",
          "strategic_value": "Hiring significantly skill-gapped candidates at market rates ensures resentment. Either adjust role level or seek qualified candidates."
        }
      },
      {
        "factor_name": "Geographic Arbitrage Blindness",
        "market_value_score": 76,
        "candidate_value_score": 30,
        "score_reasoning": "Marcus likely benchmarks against Silicon Valley salaries despite local market realities. His startup experience may include remote team exposure creating unrealistic location-agnostic expectations. No evidence of cost-of-living awareness or geographic salary understanding. This blindness to 30-40% geographic differentials ensures rejection of location-appropriate offers deemed 'insulting' against coastal benchmarks.",
        "interview_questions": [
          "How do you research and think about salary variations across different geographic markets? EVALUATION FRAMEWORK: Listen for location awareness | Assess cost-of-living understanding | Check for realistic benchmarking | Evaluate geographic flexibility | Determine if expectations are location-appropriate",
          "What salary resources do you use to understand fair compensation for this area? EVALUATION FRAMEWORK: Note specific data sources | Verify local versus national data | Assess benchmarking sophistication | Check for Silicon Valley anchoring | Gauge education receptiveness",
          "How does location factor into your compensation expectations? EVALUATION FRAMEWORK: Identify location-agnostic thinking | Evaluate market reality understanding | Assess flexibility on geographic adjustments | Note coastal salary anchoring | Determine negotiation feasibility"
        ],
        "tips": [
          "Coastal anchoring: Developers often quote San Francisco salaries for Iowa positions, refusing to acknowledge 40% geographic differentials.",
          "Remote exposure: Startup workers exposed to remote coastal colleagues anchor expectations to highest-paid team members regardless of location.",
          "Data cherry-picking: Candidates select highest salary surveys while ignoring local market data, creating unbridgeable expectation gaps.",
          "Reality testing: Present specific local market data early. Rejection of geographic realities indicates waste of continued process.",
          "Relocation alternative: Sometimes offering relocation to high-cost areas at market rates reveals true location versus compensation priorities."
        ],
        "fact_check": {
          "job_evidence": "Location specified as Bayreuth, Bavaria with corresponding regional salary ranges rather than global tech hub compensation.",
          "resume_evidence": "No location awareness indicated. Startup experience may include remote exposure creating location-agnostic salary expectations.",
          "score_justification": "Market value 76 for geographic alignment importance; candidate value 30 based on likely coastal anchoring incompatible with regional reality.",
          "hidden_insights": "Geographic arbitrage blindness causes qualified candidates to remain unemployed rather than accept regional salaries, preferring remote coastal roles.",
          "strategic_value": "Early geographic expectation setting prevents wasted interviews. Candidates rejecting local markets won't accept regardless of negotiation."
        }
      },
      {
        "factor_name": "Immediate Gratification Orientation",
        "market_value_score": 74,
        "candidate_value_score": 26,
        "score_reasoning": "Two-year tenure pattern reveals short-term thinking incompatible with equity vesting, performance bonuses, and career development. Marcus likely demands maximum immediate cash over long-term wealth building. His job-hopping suggests get-rich-quick mentality versus patient value creation. This orientation predicts rejection of balanced packages favoring future upside over immediate gratification.",
        "interview_questions": [
          "How do you balance immediate compensation needs with long-term wealth building opportunities? EVALUATION FRAMEWORK: Listen for time horizon thinking | Assess patience for value creation | Check for get-rich-quick signals | Evaluate understanding of compound growth | Determine package structure fit",
          "What's more important to you: maximizing year-one cash or total 4-year compensation value? EVALUATION FRAMEWORK: Note immediate cash prioritization | Verify long-term thinking capacity | Assess equity appreciation understanding | Check for vesting patience | Gauge true package preferences",
          "Tell me about your financial goals and how this role fits into them. EVALUATION FRAMEWORK: Identify specific goals and timelines | Evaluate wealth building sophistication | Assess immediate need pressures | Note unrealistic expectations | Determine compensation philosophy match"
        ],
        "tips": [
          "Cash urgency: Two-year job hoppers often have lifestyle inflation requiring maximum immediate cash, rejecting equity or bonus potential.",
          "Vesting aversion: Serial movers view 4-year vesting as imprisonment rather than wealth building, demanding cash over equity.",
          "Bonus skepticism: Without bonus earning history, candidates discount variable compensation assuming zero payout regardless of structure.",
          "Package rigidity: Immediate gratification orientation prevents creative package structuring, limiting negotiation to base salary alone.",
          "Financial pressure: Probe for debt, lifestyle costs, or family pressures driving cash maximization over total compensation optimization."
        ],
        "fact_check": {
          "job_evidence": "Compensation philosophy emphasizes 'long-term wealth creation through equity and performance rewards' over maximum base salary.",
          "resume_evidence": "Two-year tenures indicate short-term orientation. No evidence of patient wealth building or long-term thinking anywhere.",
          "score_justification": "Market value 74 for compensation philosophy alignment; candidate value 26 based on short-term pattern incompatible with package structure.",
          "hidden_insights": "Job hoppers accumulating two-year stints often have financial pressures from lifestyle inflation preventing long-term compensation acceptance.",
          "strategic_value": "Immediate gratification candidates reject balanced packages regardless of total value. Screen for time horizons before complex negotiations."
        }
      }
    ]
  }
]
}]
"""