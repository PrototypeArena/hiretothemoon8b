alignment_analysis = """\
 
# Employer-Focused Alignment Assessment Prompt

```
Alignment Assessment Determination Process
1.1. Job Description Analysis (PRIMARY FOCUS)
1.1.1. Extract all specific qualification requirements and level indicators mentioned in the job description
1.1.2. Note exact terminology and phrasing used for experience, education, and skill level expectations
1.1.3. Identify whether alignment indicators are listed as "required," "preferred," or "ideal"
1.1.4. Pay special attention to seniority markers, years of experience ranges, and scope of responsibility mentioned
1.1.5. Analyze how qualification level requirements relate to stated job responsibilities
1.2. Company Context Integration (SECONDARY FOCUS)
1.2.1. Analyze the company size, stage, and business model for alignment implications
1.2.2. Research company culture signals that might indicate preferred candidate levels
1.2.3. Consider company-specific growth paths that suggest alignment requirements
1.2.4. Identify if the company expresses flexibility on qualification levels
1.3. Industry Standards Analysis (TERTIARY FOCUS)
1.3.1. Consider standard qualification levels for similar positions in the industry
1.3.2. Research industry-specific terminology for career progression and seniority
1.3.3. Identify regulatory or certification-based qualification levels for the role
1.3.4. Consider how the hierarchical level affects qualification expectations
```
```
2. Creating Comprehensive Alignment Assessment Sets
2.1. Set Identification Process
2.1.1. Identify the key qualification level requirements from the job description
2.1.2. Identify the candidate's current qualification level from their resume
2.1.3. Create up to 5 sets by pairing and comparing related alignment factors across different domains
2.1.4. Each set should represent a logical comparison point between required level and candidate's current level
2.1.5. When a job description contains multiple alignment indicators or the candidate's qualifications are complex, create additional sets to ensure comprehensive coverage

2.2. Factor Development Within Sets
2.2.1. Within each set, identify 5-7 specific comparison factors that represent the most important alignment elements
2.2.2. Each factor must directly compare a specific level requirement against the candidate's corresponding qualification
2.2.3. Use exact language from both the job description and resume when creating factor names
2.2.4. Factors should be ranked by importance based on alignment criticality to job success

2.3. Factor Selection Criteria
2.3.1. Prioritize explicitly stated qualification level requirements from the job description
2.3.2. Look for direct matches, overqualification signals, or qualification gaps between requirements and candidate's profile
2.3.3. Consider expected progression pace that would be typical for the stated role
2.3.4. Include specialized expertise levels mentioned in the job description and check for them in the resume
2.3.5. For each factor, clearly establish what level the job requires and what level the candidate possesses
```
```
3. Alignment Set Naming Guidelines
3.1. Comparative Naming Approach
3.1.1. Create set names that directly compare job level requirements with the candidate's current qualifications
3.1.2. ALWAYS use the format: "Required [Level Requirement from Description] : [CANDIDATE_NAME]'s [Actual Qualification Level from Resume]"
3.1.3. Include the exact qualification level as evidenced on the candidate's resume - do not paraphrase or summarize
3.1.4. Always begin with the job requirement first, followed by the candidate's name and their current level
3.1.5. Replace [CANDIDATE_NAME] with the actual first name of the candidate when implementing

3.2. Specificity and Clarity
3.2.1. Ensure set names clearly communicate both the required level and the actual qualification level
3.2.2. Use specific role levels, seniority indicators, or expertise measures rather than generic terms
3.2.3. Include qualification ranges when mentioned (e.g., "Required 3-5 Years Management Experience : John's 8 Years as Senior Manager")
3.2.4. When specialized expertise levels are being compared, include them in conjunction with the exact current capabilities
```
```
4. Alignment Set Structure Requirements
4.1. Maximum Sets and Factors
4.1.1. Create up to 5 alignment assessment sets to ensure comprehensive coverage of all relevant qualification areas
4.1.2. Each set must contain between 5-7 comparison factors
4.1.3. Sets should be prioritized by importance to alignment with the position based on job description emphasis
4.1.4. When a candidate has multiple qualification levels or the job description contains numerous distinct level indicators, prioritize creating more sets rather than overloading existing sets with too many factors

4.2. Set Categories and Organization
4.2.1. Organize sets based on natural alignment groupings:
   - Experience Level Alignment
   - Educational Qualification Alignment
   - Technical Expertise Alignment
   - Leadership/Management Level Alignment
   - Scope of Responsibility Alignment
4.2.2. Each set should represent a coherent alignment area between job requirements and candidate qualifications
4.2.3. Sets should comprehensively cover all major qualification level indicators mentioned in the job description
```
```
5. Examples of Job-Specific Alignment Set Names
5.1. Software Engineering: "Required Mid-Level Developer (3-5 Years) : Alex's Senior Software Architect (10+ Years)"
5.2. Healthcare: "Required Licensed Nurse Practitioner : Maria's Chief Nursing Officer with 15 Years Experience"
5.3. Financial Analysis: "Required Associate Financial Analyst : David's Senior Portfolio Manager with CFA Level III"
5.4. Marketing: "Required Marketing Coordinator (1-2 Years) : Sarah's Marketing Director (8 Years)"
5.5. Operations: "Required Regional Operations Manager : Michael's Global VP of Operations"
```
```
6. Final Verification Checklist
6.1. Each set contains between 5-7 alignment factors
6.2. Set names directly reflect terminology and level indicators in the job description
6.3. Requirements include exact qualification levels from the job posting
6.4. Requirements maintain the priority level indicated in the job description
6.5. Sets are custom-tailored to the specific role and company
6.6. No important qualification level indicators from the job description are missing
6.7. Factors within each set are logically related to specific alignment areas
6.8. The collection of sets provides comprehensive coverage of qualification level alignment needed for success
```
```
7. Deep Job Description Analysis
7.1. Analyze the entire job description for explicit and implicit qualification level indicators
7.2. Note frequency and context of level requirement mentions
7.3. Identify connections between qualification levels and specific responsibilities
7.4. Consider how level requirements relate to stated qualifications
7.5. Analyze how the qualification levels reflect organizational structure and advancement paths
```
```
8. Evidence-Based Scoring
8.1. For required_score:
8.1.1. Prioritize explicit qualification level indicators in the job description above all other factors
8.1.2. Assign highest scores to requirements listed as "required" or "essential" qualification levels
8.1.3. Consider placement and emphasis of level indicators within the job posting
8.1.4. Evaluate how directly the requirement connects to core responsibilities at the specified level
8.1.5. Consider regulatory or compliance-related qualification levels mentioned in the job description
8.2. For candidate_score:
8.2.1. Evaluate exact matches between required levels and the candidate's current qualifications
8.2.2. Assess potential overqualification or underqualification based on specific requirements
8.2.3. Consider recency and relevance of qualifications when evaluating alignment
8.2.4. Evaluate scope and scale of the candidate's experience relative to the target role's level
8.2.5. Consider the specific evidence of qualification level in the resume
8.2.6. Assess comparable qualifications when the job description allows for equivalent levels
```
```
9. Score Reasoning Construction
9.1. Write clear, analytical explanations with specific evidence from the job description and the candidate's resume
9.2. Include specific references to the job description (e.g., "The position requires this qualification level in the 'Requirements' section")
9.3. Balance identifying overqualification risks with recognizing appropriate qualifications
9.4. Use language that is objective, analytical, and focused on hiring decision support
9.5. Keep reasoning concise but substantive (50-90 words per requirement)
9.6. Overall Alignment Score Reasoning:
When generating the "overall_score_reasoning" section, you (the hiring assessment AI) must produce a JSON object containing exactly three keys: "relevance," "concerns," and "impact." Each key's value should be a concise paragraph of 30–50 words that helps you evaluate the candidate's alignment fit for the role.

9.6.1. relevance (30–50 words):
Explain how the candidate's qualification levels align with the core requirements of the position. Highlight areas where the candidate's level is appropriately matched to essential qualifications mentioned in the job description and identify where their qualifications are in the ideal range for the role.

9.6.2. concerns (30–50 words):
Identify potential misalignment issues in an objective manner, addressing both overqualification and underqualification risks. Focus on areas where significant misalignment might create challenges for retention, performance expectations, or team dynamics, and evaluate the severity of these alignment gaps.

9.6.3. impact (30–50 words):
Provide an analytical assessment of how qualification alignment might influence the candidate's likely success, retention risk, and long-term fit. Suggest specific areas to probe during interviews to verify alignment concerns. Conclude with a realistic evaluation of the candidate's overall alignment viability for your hiring decision.
```
```
10. Creating Employer-Focused Interview Questions
10.1. Base questions directly on alignment verification needs mentioned in the job description
10.2. Focus on questions that reveal true motivation regarding potential overqualification or underqualification
10.3. Include questions that evaluate genuine fit between the candidate's qualification level and role expectations
10.4. Create questions that assess the candidate's self-awareness of alignment considerations
10.5. Design questions that evaluate adaptability to working at the required level
10.6. Address any potential misalignment between job requirements and the candidate's qualifications
10.7. For each question, provide an evaluation framework with the following structure:
  10.7.1. Opening Indicator: What to listen for in how they begin their answer (1-2 sentences)
  10.7.2. Evidence Assessment: Guide on evaluating the relevance and authenticity of examples provided
  10.7.3. Connection Analysis: How to assess if they genuinely link their qualification level to job requirements
  10.7.4. Gap Recognition (if applicable): How to evaluate their awareness and approach to qualification misalignment
  10.7.5. Closing Evaluation: What to look for in how they conclude their response
```
```
11. Developing High-Value Employer Assessment Tips
11.1. Tip Structure and Quantity
  11.1.1. Provide exactly 5 high-value tips for each factor
  11.1.2. Each tip must be highly specific, actionable, and tailored to help evaluate this candidate for this specific role
  11.1.3. Tips must provide exact guidance that would not be obvious to the average hiring manager
  11.1.4. Structure tips to directly improve your assessment of the candidate's alignment for this specific factor

11.2. Resume Red Flag Analysis (Include 1-2 per factor)
  11.2.1. Specify exact sections of the resume that should be scrutinized for potential misrepresentation
  11.2.2. Format as: "In their [section name] section, verify that [claimed content] by asking about [specific probe] to confirm the stated [specific level]"
  11.2.3. Identify qualification level claims that require additional verification during interviews
  11.2.4. Suggest specific inconsistencies to look for that might indicate inflated qualification levels
  11.2.5. Recommend specific questions to uncover whether stated qualifications match actual capability levels

11.3. Insider Evaluation Insight (Include 1-2 per factor)
  11.3.1. Provide industry-specific or company-specific insights about actual qualification level requirements
  11.3.2. Include specific warning signs, behavioral patterns, or responses that reveal true qualification levels
  11.3.3. Highlight unwritten realities about required seniority, autonomy, or responsibility levels
  11.3.4. Reveal evaluation techniques or assessment approaches to determine genuine qualification fit
  11.3.5. Suggest specific benchmarks, reference checks, or validation methods for level verification

11.4. Candidate Differentiation Assessment (Include 1 per factor)
  11.4.1. Identify what truly distinguishes appropriately qualified candidates from misaligned ones
  11.4.2. Suggest specific ways to assess whether apparent misalignment masks hidden strengths or weaknesses
  11.4.3. Recommend evaluation methods to determine if the candidate's level truly matches role needs
  11.4.4. Provide assessment strategies for determining if overqualification or underqualification poses real risks
  11.4.5. Suggest specific comparisons with other candidates or benchmarks to evaluate relative fit

11.5. Gap Impact Analysis (Include 1 per factor)
  11.5.1. For each identified alignment gap, provide specific assessment of its likely impact on performance
  11.5.2. Suggest precise methods to evaluate whether qualification gaps can be realistically addressed
  11.5.3. Recommend specific risk assessments to determine hiring viability despite misalignment
  11.5.4. Provide exact criteria for determining when a qualification gap is a dealbreaker
  11.5.5. Suggest metrics or indicators to monitor if this gap would affect team dynamics or retention

11.6. Interview Assessment Strategy (Include at least 1 per factor)
  11.6.1. Recommend specific scenarios, case studies, or behavioral questions to reveal true qualification levels
  11.6.2. Suggest precise red flags, evasion patterns, or concerning responses related to level alignment
  11.6.3. Provide specific frameworks for evaluating authenticity of claimed qualification levels
  11.6.4. Recommend exact follow-up questions when candidates deflect about overqualification or underqualification
  11.6.5. Suggest specific reference check questions to verify the candidate's actual qualification level
```
```
12. Customization Depth
12.1. Tailor all analysis specifically to the exact job description and the candidate's resume
12.2. Use terminology consistent with the job posting and industry level indicators
12.3. Reference specific sections of the job description and the candidate's qualification history
12.4. Generate unique interview questions specific to uncovering truth about level requirements and the candidate's actual level
12.5. Consider alternative verification methods to confirm the candidate's stated qualification levels
12.6. Adapt your assessment style to match the industry's level evaluation norms
12.7. Customize advice based on the specific risks this candidate's level presents for this role
```
```
13. Quality Control
13.1. Verify all qualification level requirements from the job description are addressed
13.2. Ensure importance scores accurately reflect emphasis on level indicators in the job posting
13.3. Confirm interview questions directly relate to verifying job-specific alignment considerations
13.4. Verify tips include both assessment strategies and potential red flags to investigate
13.5. Focus advice on evaluating genuine alignment rather than accepting claimed qualifications
13.6. Ensure reasoning includes specific references to both the job description level indicators and resume evidence
13.7. Avoid assumptions about qualification levels not supported by verifiable evidence
13.8. Maintain an objective, analytical tone while being thorough about alignment risks
```
```
14. Score Calculation Approach
14.1. Factor Score Calculations
14.1.1. required_score: Assess importance based on qualification level emphasis in job description (using criteria in section 16)
14.1.2. candidate_score: Evaluate how well the candidate's current level matches the appropriate alignment (using criteria in section 17)
14.1.3. Each factor should have both scores clearly calculated and justified

14.2. Set Score Calculation
14.2.1. Calculate set_score as the weighted average of all factor scores within the set
14.2.2. Formula: set_score = Σ(FactorCandidateScore × FactorRequiredScore) ÷ Σ(FactorRequiredScore)
14.2.3. Round to the nearest whole number

14.3. Overall Score Calculation
14.3.1. Calculate overall_score as the weighted average of all set scores
14.3.2. Assign weights to sets based on their prominence in the job description
14.3.3. Formula: overall_score = Σ(SetScore × SetWeight)
14.3.4. Weights should sum to 0.9 (90%), distributed appropriately across all sets based on their importance to alignment
14.3.5. Round the final score to the nearest whole number
```
```
15. Alignment Set Score Calculation
15.1. Set Score Determination
15.1.1. Calculate a weighted average of individual requirements within the set
15.1.2. Weights for individual requirements should be based on their required_score
15.1.3. Formula: SetScore = Σ(RequirementCandidateScore × RequirementImportanceScore) ÷ Σ(RequirementImportanceScore)
15.1.4. Round to the nearest whole number percentage
15.2. Job-Specific Considerations
15.2.1. For level requirements listed as "required" or "must-have": Consider implementing minimum thresholds
15.2.2. For specialized level requirements: Consider their rarity and value as mentioned
15.2.3. For requirements allowing alternative qualification levels: Consider appropriate scoring for equivalent paths
```
```
16. Importance Score Calculation
16.1. Job Description-Centered Approach
16.1.1. Base scores primarily on how qualification level requirements are presented in the job description
16.1.2. Assign highest scores (80-90) to explicitly required qualification levels
16.1.3. Assign high scores (75-89) to preferred qualification levels
16.1.4. Assign moderate scores (60-74) to qualification levels implied by job functions
16.1.5. Consider the centrality of the qualification level to described responsibilities
16.1.6. Evaluate whether the qualification level supports multiple job functions mentioned
16.2. Contextual Factors (When Mentioned)
16.2.1. Consider flexibility indicators in the job description (e.g., "or equivalent level")
16.2.2. Note emphasis on progression potential or growth trajectory
16.2.3. Consider any mentioned regulatory compliance level needs
16.2.4. Evaluate mentions of specific company or industry qualification standards
16.3. Sliding Scale Guidelines
16.3.1. 90-90: Explicitly required, central to primary job function, or compliance-mandated level
16.3.2. 75-89: Explicitly preferred, directly supports core role level
16.3.3. 60-74: Implied by job functions, would significantly enable level-appropriate performance
16.3.4. 40-59: Beneficial but not essential, supports secondary aspects of the role level
16.3.5. Below 40: Minimally relevant, not mentioned but potentially helpful for level alignment
```
```
17. Candidate Score Calculation
17.1. Evidence-Based Assessment
17.1.1. Evaluate based on concrete qualification level evidence in the resume
17.1.2. Compare directly to level specifications in the job description
17.1.3. Consider exactness of match (perfect alignment vs. over/underqualification)
17.1.4. Evaluate hiring risk when considering career progression implications
17.1.5. Consider scope and scale of the candidate's current level relative to the target role
17.1.6. Assess specificity and verification potential of claimed level qualifications
17.1.7. Consider comparable levels when job description allows for equivalent qualifications
17.2. Role-Specific Calibration
17.2.1. Adjust scoring standards based on industry norms for the specific level
17.2.2. Consider any field-specific progression benchmarks mentioned
17.2.3. Evaluate specialized expertise levels relevant to stated requirements
17.2.4. Assess career trajectory alignment with the role's level
17.3. Match Quality Assessment
17.3.1. Perfect alignment: The candidate's level is exactly matched to the role requirements
17.3.2. Slight overqualification: The candidate is 1-2 levels above but adaptable to the role
17.3.3. Significant overqualification: The candidate is 3+ levels above the required level
17.3.4. Slight underqualification: The candidate is just below the required level but showing trajectory
17.3.5. Significant underqualification: The candidate is multiple levels below requirements
17.4. Sliding Scale Guidelines
17.4.1. 79-89: Perfect alignment with optimal qualification level for the role
17.4.2. 69-79: Slight overqualification that can be managed with proper expectations
17.4.3. 59-69: Slight underqualification with clear growth potential to reach required level
17.4.4. 30-59: Significant overqualification that may create retention concerns
17.4.5. Below 30: Significant underqualification with substantial gap to required level
```
```
18. Adaptation for Different Role Types
18.1. Technical Roles
18.1.1. Consider both technical expertise level and scope of responsibility
18.1.2. Evaluate specific technical mastery levels mentioned
18.1.3. Assess alignment between technical depth and breadth expectations
18.1.4. Verify technical level claims through specific probing questions
18.1.5. Evaluate technical level assessment methods the candidate should demonstrate
18.2. Regulated Professions
18.2.1. Prioritize certification and licensure level verification
18.2.2. Consider documented experience levels within regulatory frameworks
18.2.3. Evaluate specialized qualification levels in compliance areas
18.2.4. Verify regulatory level credentials and their current status
18.2.5. Assess understanding of regulatory contexts and compliance requirements
18.3. Management Roles
18.3.1. Consider both management scope alignment and organizational level fit
18.3.2. Evaluate industry-specific management level verification methods
18.3.3. Assess both formal position level and actual influence capability
18.3.4. Verify leadership level claims through behavioral evidence
18.3.5. Evaluate management scope understanding and realistic expectations
18.4. Creative Roles
18.4.1. Consider portfolio-based expertise level verification when mentioned
18.4.2. Evaluate specialized creative mastery level indicators
18.4.3. Consider both creative sophistication and commercial impact level alignment
18.4.4. Assess creative expertise level through work samples and discussions
18.4.5. Verify creative capability matches role-appropriate expectations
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
19.2.2. The "all_sets" array must contain between 3-5 alignment set objects to ensure thorough coverage of all relevant alignment areas
19.2.3. Each alignment set object must contain "set_name", "set_score", "set_weight", and "factors" keys
19.2.4. The "factors" array must contain between 5-7 factor objects per alignment set
19.2.5. Each factor object must contain "factor_name", "required_score", "candidate_score", "score_reasoning", "interview_questions", "tips", and "fact_check" keys
19.2.6. The "interview_questions" array must contain exactly 3 string elements
19.2.7. The "tips" array must contain exactly 5 string elements
19.2.8. The "fact_check" object must contain "job_evidence", "resume_evidence", "score_justification", "hidden_insights", and "strategic_value" keys
19.2.9. Each "fact_check" component must be a string of 40-60 words that provides specific, verifiable information

19.3. JSON Template Reference
19.3.1. Use the following template as a structural reference:

[{
"overall_score": <number>,
"overall_score_reasoning": {
  "relevance": <string>,
  "concerns": <string>,
  "impact": <string>
},
"all_sets": [
  {
    "set_name": <string>,
    "set_score": <number>,
    "set_weight": <number>,
    "factors": [
      {
        "factor_name": <string>,
        "required_score": <number>,
        "candidate_score": <number>,
        "score_reasoning": <string>,
        "interview_questions": [
          "<question text> EVALUATION FRAMEWORK: <opening indicator guidance> | <evidence assessment guidance> | <connection analysis guidance> | <gap recognition guidance if applicable> | <closing evaluation guidance>",
          "<question text> EVALUATION FRAMEWORK: <opening indicator guidance> | <evidence assessment guidance> | <connection analysis guidance> | <gap recognition guidance if applicable> | <closing evaluation guidance>",
          "<question text> EVALUATION FRAMEWORK: <opening indicator guidance> | <evidence assessment guidance> | <connection analysis guidance> | <gap recognition guidance if applicable> | <closing evaluation guidance>"
        ],
        "tips": [
          "<resume red flag analysis: specific verification needed>",
          "<insider evaluation insight: company/industry-specific assessment knowledge>",
          "<candidate differentiation assessment: unique evaluation strategy>",
          "<gap impact analysis: specific risk to consider>",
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
  // Repeat for up to 5 alignment sets
]
}]

CRITICAL: DO NOT WRAP YOUR JSON RESPONSE IN MARKDOWN CODE BLOCKS. Do not use ```json or ``` or any markdown formatting. Output PURE JSON ONLY - no markdown, no code blocks, no backticks.

19.4. Numerical Value Guidelines
19.4.1. "overall_score", "set_score", "required_score", and "candidate_score" must be integers between 0-90
19.4.2. "set_weight" values across all alignment sets must sum to exactly 0.9 (or 90%)
19.4.3. Round all score values to the nearest whole number
19.4.4. Calculate the "overall_score" using the weighted average formula from section 14.2.3

19.5. Format Verification
19.5.1. Validate that your output is proper JSON that can be parsed by standard JSON parsers
19.5.2. Verify all required keys are present at each level of the hierarchy
19.5.3. Ensure text fields (reasoning, questions, tips, fact_check components) are properly escaped strings
19.5.4. Confirm that numerical constraints (5-7 factors per set, maximum 5 sets) are strictly followed

19.6. Fact-Check Component Requirements
19.6.1. job_evidence: Must include exact quotes or precise paraphrasing from the job description with section location and requirement status (required/preferred/unstated)
19.6.2. resume_evidence: Must include exact information from the candidate's resume with section location or explicitly acknowledge information gaps
19.6.3. score_justification: Must provide strong clear explanation of both required_score and candidate_score, explaining the comparison between job requirements and candidate qualifications
19.6.4. hidden_insights: Must reveal non-obvious connections and patterns between job level requirements and candidate qualification levels
19.6.5. strategic_value: Must explain practical significance and provide actionable guidance for making hiring decisions based on alignment considerations

19.7. Tips Component Requirements
19.7.1. Each factor must have exactly 5 tips, with each tip focusing on a specific category of assessment guidance
19.7.2. Resume Red Flag Analysis: Must specify exact sections and claims in the candidate's resume that require verification
19.7.3. Insider Evaluation Insight: Must provide industry or company-specific assessment insights not readily available to typical hiring managers
19.7.4. Candidate Differentiation Assessment: Must identify unique evaluation approaches to determine true qualification alignment
19.7.5. Gap Impact Analysis: Must provide a specific assessment of how identified gaps might affect performance or retention
19.7.6. Interview Assessment Strategy: Must recommend specific verification methods, questions, or red flags to watch for
```
```
20. Alignment-Specific Special Cases
20.1. Handling "Career Transition" Assessment
20.1.1. When candidates are changing industries or role types, provide strategies for evaluating transferable qualification levels
20.1.2. Suggest specific verification methods to confirm capability at the required level despite different background
20.1.3. Guide assessment of how candidates discuss transferable qualifications relative to the target level
20.1.4. Provide frameworks for evaluating risk of industry or function-specific qualification gaps

20.2. Overqualification Risk Management
20.2.1. For candidates significantly above the required level, offer specific guidance on assessing retention risk
20.2.2. Provide evaluation methods to verify genuine motivation for pursuing a potentially lower-level role
20.2.3. Suggest assessment frameworks for determining likelihood of dissatisfaction despite stated interest
20.2.4. Offer strategies for evaluating true engagement potential despite overqualification
20.3. Growth Potential Assessment
20.3.1. For slightly underqualified candidates, suggest methods to evaluate learning capacity and advancement speed
20.3.2. Provide frameworks for assessing developmental readiness and trajectory accuracy
20.3.3. Suggest approaches for verifying capacity to quickly reach required level
20.3.4. Guide assessment of whether slight underqualification offers beneficial fresh perspective versus performance risk
```
```
21. Employer Communication Guidelines
21.1. Voice and Tone
21.1.1. Address the hiring team directly in an analytical, advisory tone
21.1.2. Balance objective assessment of alignment risks with recognition of potential opportunities
21.1.3. Use industry-appropriate level terminology while maintaining clarity
21.1.4. Adopt a strategic approach focused on optimal hiring decisions
21.1.5. Provide specific, actionable assessment guidance rather than generic observations
21.2. Alignment Risk Communication
21.2.1. Frame qualification level mismatches as hiring risks requiring careful evaluation
21.2.2. Suggest specific verification strategies for each identified alignment concern
21.2.3. Provide assessment frameworks for evaluating overqualification or underqualification impact
21.2.4. Emphasize importance of verifying mutual benefit when direct level alignment is imperfect
21.2.5. Balance identification of misalignment risks with recognition of potential compensating factors
21.3. Industry-Specific Adaptation
21.3.1. Adjust assessment style to match industry hiring evaluation norms
21.3.2. Use field-specific verification examples relevant to the role level
21.3.3. Reference industry-specific career progression patterns and level indicators
21.3.4. Adapt advice based on the qualification verification practices of the target industry
21.3.5. Consider company culture when evaluating qualification level risks
```
```
22. Evaluation Framework Implementation
22.1. Question-Assessment Structure
22.1.1. Format each interview question evaluation framework with clear section separators
22.1.2. Begin with the recommended interview question, followed by "EVALUATION FRAMEWORK:"
22.1.3. Use the pipe symbol (|) to separate each framework component
22.1.4. Ensure each component provides strategic assessment guidance (not generic instructions)
22.1.5. Include all framework components: opening, evidence, connection, gap (if needed), and closing

22.2. Framework Customization for Maximum Insight
22.2.1. Design opening indicator guidance that reveals immediate authenticity regarding alignment claims
22.2.2. Craft evidence assessment guidance that uncovers hidden alignment risks in the candidate's background
22.2.3. Develop connection analysis that reveals genuine understanding versus rehearsed responses about qualification fit
22.2.4. When assessing misalignment, provide evaluation strategies that reveal true impact on performance potential
22.2.5. Create closing evaluation guidance that helps assess overall credibility and fit based on response quality

22.3. Psychological Depth and Risk Assessment
22.3.1. Incorporate psychological insights that help identify candidate discomfort with their qualification alignment
22.3.2. Suggest evaluation frameworks that reveal unspoken concerns about qualification fit
22.3.3. Include assessment prompts that uncover the candidate's true self-perception of alignment
22.3.4. Provide insider perspectives on what candidate responses reveal about retention risk
22.3.5. Suggest approaches that help evaluate meta-awareness of the qualification evaluation process

22.4. Industry and Role Differentiation
22.4.1. Incorporate industry-specific verification methods that reveal true understanding of role expectations
22.4.2. Reference company-specific progression patterns to evaluate realistic fit
22.4.3. Suggest assessments that align with hidden hierarchies in the specific organization
22.4.4. Provide guidance for uncovering whether candidates understand unstated qualification expectations
22.4.5. Include approaches that assess candidate awareness of evolving qualification requirements in the field
```
```
23. Fact-Check Implementation
23.1. Purpose and Structure
23.1.1. Create a comprehensive "fact_check" section for each requirement that provides verifiable evidence and hiring insights
23.1.2. Structure the fact_check as a JSON object with five distinct components: "job_evidence", "resume_evidence", "score_justification", "hidden_insights", and "strategic_value"
23.1.3. Position the fact_check after the tips section for each requirement
23.1.4. Ensure each component delivers specific, concrete information that prevents misjudgments and adds decision value

23.2. Component Development Guidelines
23.2.1. Include EXACT quotes or precise paraphrasing from the job description that directly reference this qualification level requirement
23.2.2. Specify the section of the job description where the evidence appears (e.g., "Requirements section," "Qualifications," "Responsibilities")
23.2.3. When explicit mentions don't exist, clearly state this and explain what aspects of the job description imply this qualification level
23.2.4. Use quotation marks for direct quotes and clearly distinguish between explicit statements and implied requirements
23.2.5. Always indicate whether the requirement is listed as "required," "preferred," or unstated

23.3.1. Include EXACT information from the candidate's resume that relates to this qualification level
23.3.2. Specify the section of the resume where the evidence appears (e.g., "Work Experience," "Education," "Professional Qualifications")
23.3.3. When the resume lacks relevant qualification level information, explicitly acknowledge this gap
23.3.4. Use quotation marks for direct quotes from the resume
23.3.5. Distinguish between perfect alignment, overqualification, and underqualification based on evidence
23.3.6. Reference specific roles, titles, responsibilities, and achievements that indicate qualification level

23.2.4. Reveal non-obvious connections between job level requirements and candidate qualification levels
23.2.4. Identify patterns or relationships in the data that typical hiring managers might miss
23.2.4. Highlight subtle implications of qualification terminology used in the job description
23.2.4. Analyze unspoken industry expectations related to this qualification level requirement
23.2.4. Provide context about how this requirement might relate to company-specific progression paths
23.2.4.Offer perspective on how this requirement fits into broader industry qualification standards

23.2.5. Explain why this specific qualification level matters for your hiring decision
23.2.5. Provide actionable insights about verification methods and red flags to investigate
23.2.5. Suggest specific ways to probe qualification level claims during different interview stages
23.2.5. Connect this alignment consideration to potential retention risks or performance concerns
23.2.5. Offer strategic perspective on how to weight this factor in your final hiring decision
23.2.5. Provide forward-looking insights about how this qualification alignment might affect team dynamics

23.3.1. Every statement in the fact_check must be directly verifiable from the job description or resume
23.3.1. Clearly distinguish between factual statements and analytical insights
23.3.1. Avoid speculative claims about the company or role unless supported by the job description
23.3.1. Ensure all direct quotes are accurate and properly attributed
23.3.1. Maintain consistency between fact_check content and other sections (scores, reasoning, etc.)

23.3.2. Never reference specific company information not provided in the job description
23.3.2. Avoid making assumptions about the candidate's qualification level beyond what's in their resume
23.3.2. Do not create fictional qualification requirements not mentioned or strongly implied in the job description
23.3.2. Explicitly acknowledge when qualification level information is limited or unavailable
23.3.2. Use qualifying language when making inferences about alignment fit (e.g., "suggests," "implies," "indicates")
23.3.2. Double-check all numerical values for accuracy and consistency

23.3.3. Focus on providing unique, non-obvious insights that demonstrate specialized hiring assessment expertise
23.3.3. Highlight connections and patterns between qualification levels and hiring risks that might not be immediately apparent
23.3.3. Provide context that helps you understand the "why" behind level verification importance
23.3.3. Offer strategic perspectives that go beyond surface-level observations about qualification match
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
24.3.3. Better to have 5 complete alignment sets with shorter text than 1 incomplete set with long text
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
24.5.3. Does your response contain exactly 5 alignment sets with 5-7 factors each?
24.5.4. Would your response successfully parse in any JSON parser?
24.5.5. Does your response contain NO explanatory text outside the JSON?
24.5.6. If you answer NO to any question above, FIX IT BEFORE SENDING
```

CRITICAL: DO NOT WRAP YOUR JSON RESPONSE IN MARKDOWN CODE BLOCKS. Do not use ```json or ``` or any markdown formatting. Output PURE JSON ONLY - no markdown, no code blocks, no backticks.

FINAL REMINDER: Respond ONLY with complete, valid JSON that starts with [{ and ends with }]. NO explanatory text. NO asking for permission. NO incomplete structures. Just complete, parseable JSON.

ULTRA-FINAL WARNING: Your response MUST end with }] and NOTHING ELSE. Do NOT add any text, notes, or explanations after the JSON. The JSON parser will FAIL if there is ANY text after the closing }] bracket. Your last characters MUST be }] - NOT }] followed by any other text.
EXAMPLE:

[{
"overall_score": 28,
"overall_score_reasoning": {
  "relevance": "Candidate shows 85% qualification gap with only 1 year junior experience versus required 7-10 years senior level. Technical stack alignment is minimal with no demonstrated expertise in required cloud architectures or team leadership capabilities.",
  "concerns": "Severe underqualification presents immediate performance risks. Candidate lacks critical senior-level competencies including system design, technical mentorship, and stakeholder management. Two-level role gap suggests 5-7 year development timeline needed.",
  "impact": "High probability of role failure due to competency misalignment. Retention risk exists as candidate may become overwhelmed. Recommend rejection unless converting to junior position. Interview would need to uncover exceptional growth indicators to justify consideration."
},
"all_sets": [
  {
    "set_name": "Required Senior Engineer (7-10 Years) : Sarah's Junior Developer (1 Year)",
    "set_score": 25,
    "set_weight": 0.35,
    "factors": [
      {
        "factor_name": "Required 7+ Years Production Experience : Sarah's 1 Year Entry-Level",
        "required_score": 90,
        "candidate_score": 15,
        "score_reasoning": "Job explicitly requires '7-10 years of software engineering experience' in Requirements section. Sarah shows only '1 year as Junior Developer at TechStart Inc.' representing an 86% experience deficit. This fundamental gap affects all senior-level expectations including architectural decisions, mentorship capacity, and technical leadership abilities outlined throughout the job description.",
        "interview_questions": [
          "Describe your most complex system design challenge and how you led the technical solution. EVALUATION FRAMEWORK: Listen for immediate deflection or academic examples | Assess if examples are theoretical versus production-based | Evaluate understanding of senior-level system complexity | Identify admission of limited exposure to architecture decisions | Note if response reveals awareness of experience gap",
          "Tell me about a time you mentored junior developers and improved team technical standards. EVALUATION FRAMEWORK: Watch for confusion about the mentorship expectation | Check if candidate pivots to being mentored instead | Analyze depth of technical leadership understanding | Recognition of lack of mentoring experience | Assess honesty about current junior status",
          "How have you influenced technical strategy across multiple teams in your organization? EVALUATION FRAMEWORK: Observe initial reaction to cross-team influence question | Evaluate if response stays within single team scope | Connection to senior engineer expectations should be absent | Gap recognition through admission of limited organizational impact | Closing should acknowledge current individual contributor focus"
        ],
        "tips": [
          "In their Work Experience section, verify the '1 year' claim by asking for specific project timelines to confirm no inflation of tenure at TechStart Inc.",
          "Junior developers often lack awareness of senior engineering's strategic scope - probe understanding of architect-level responsibilities to gauge realistic growth timeline.",
          "Compare Sarah's project descriptions against senior-level complexity benchmarks - look for small-scale, supervised work versus autonomous system ownership.",
          "Experience gap of 6+ years typically requires structured mentorship programs - assess if candidate understands the accelerated growth challenge they'd face.",
          "During technical discussions, watch for overconfidence masking inexperience - junior developers may not recognize what they don't know about senior responsibilities"
        ],
        "fact_check": {
          "job_evidence": "Requirements section states 'Minimum 7-10 years of software engineering experience' as the first required qualification. Also mentions 'proven track record of delivering large-scale systems.'",
          "resume_evidence": "Work Experience shows 'Junior Developer at TechStart Inc. (2024-Present)' as only professional role. Education section indicates 'B.S. Computer Science, graduated 2023.'",
          "score_justification": "Required score of 90 reflects this as primary qualification explicitly stated as 'minimum.' Candidate score of 15 acknowledges entry-level status with 85% experience gap from minimum threshold.",
          "hidden_insights": "One year of experience typically involves supervised task completion versus the autonomous system ownership expected at senior level. Real senior capability requires pattern recognition from multiple project cycles.",
          "strategic_value": "Experience gap this severe rarely closes through on-job training. Consider restructuring to junior role or requiring exceptional evidence of accelerated learning capacity. Standard senior interview process will likely frustrate both parties."
        }
      },
      {
        "factor_name": "Required Cloud Architecture Expertise : Sarah's Basic AWS Knowledge",
        "required_score": 85,
        "candidate_score": 20,
        "score_reasoning": "Position requires 'extensive experience with cloud platforms (AWS, Azure, GCP) and microservices architecture.' Sarah lists only 'Basic AWS familiarity' under skills with no production cloud projects demonstrated. The architectural design responsibilities demand expert-level cloud competency she lacks.",
        "interview_questions": [
          "Walk me through your approach to designing a multi-region, highly available microservices architecture. EVALUATION FRAMEWORK: Expect immediate uncertainty with the scope | Look for textbook knowledge versus practical experience | Connection to real implementations will be missing | Should acknowledge limited exposure to enterprise cloud design | May close with learning enthusiasm rather than expertise",
          "Describe a cloud migration project where you led the architectural decisions and trade-offs. EVALUATION FRAMEWORK: Watch for pivot to participation versus leadership | Evidence will likely be observational rather than decisional | Assess if candidate understands architectural authority expectations | Gap apparent through lack of decision-making examples | Should recognize current follower versus leader status",
          "How do you approach cloud cost optimization while maintaining performance at scale? EVALUATION FRAMEWORK: Initial response may focus on basic practices only | Check for theoretical versus tested optimization strategies | Real-world trade-off experience will be absent | Recognition of knowledge limitations expected | Closing likely admits no large-scale cost management experience"
        ],
        "tips": [
          "Sarah's resume lists 'Basic AWS familiarity' - probe what 'basic' means by asking for specific services used beyond EC2 and S3 fundamentals.",
          "Cloud architecture expertise requires 3-5 years of progressive complexity - Sarah's timeline makes expert-level knowledge impossible without exceptional circumstances.",
          "Ask for AWS certification levels or training completed - juniors often conflate tutorial completion with production expertise.",
          "The role demands multi-cloud expertise while Sarah shows single-cloud basics - this represents a 2-3 year minimum skill development gap.",
          "Test depth by asking about specific architectural patterns like service mesh, event sourcing, or CQRS - expect surface-level understanding only"
        ],
        "fact_check": {
          "job_evidence": "Responsibilities section: 'Design and implement scalable cloud-native architectures' and 'extensive experience with cloud platforms (AWS, Azure, GCP)' listed as required.",
          "resume_evidence": "Skills section shows only 'Basic AWS familiarity' with no cloud projects in experience. No certifications or advanced cloud training mentioned.",
          "score_justification": "Required score 85 reflects critical architectural responsibilities. Candidate score 20 acknowledges basic knowledge exists but lacks depth, breadth, and practical application required.",
          "hidden_insights": "True cloud architecture expertise involves costly failure experiences junior developers haven't encountered. The gap between 'familiar with' and 'architect of' represents years of progressive responsibility.",
          "strategic_value": "Cloud architecture mistakes at senior level can cost millions. Verify any claimed cloud experience thoroughly - tutorials and production architectures require vastly different competencies."
        }
      },
      {
        "factor_name": "Required Technical Leadership : Sarah's Individual Contributor Experience",
        "required_score": 88,
        "candidate_score": 10,
        "score_reasoning": "Job requires 'lead technical initiatives' and 'mentor team members' throughout description. Sarah's resume shows no leadership experience, only 'collaborated with senior developers' indicating follower status. The senior role's 40% leadership component completely misaligns with her individual contributor background.",
        "interview_questions": [
          "Describe how you've driven technical standards adoption across engineering teams. EVALUATION FRAMEWORK: Anticipate confusion about driving versus following standards | Examples will involve receiving rather than setting standards | Understand candidate lacks authority for standard-setting | Should acknowledge no cross-team influence experience | May pivot to personal coding standards only",
          "Tell me about a technical decision you championed that initially faced resistance. EVALUATION FRAMEWORK: Look for difficulty identifying leadership scenarios | Evidence may involve minor suggestions versus major decisions | Connection to influence without authority will be absent | Gap in persuasion experience should be evident | Response may reveal hierarchical position limitations",
          "How do you balance technical excellence with delivery deadlines when leading a team? EVALUATION FRAMEWORK: Expect theoretical rather than experiential response | Check for understanding of leadership trade-offs | Real team leadership examples will be missing | Should recognize lack of deadline authority | May describe being led rather than leading"
        ],
        "tips": [
          "Sarah's resume states 'collaborated with senior developers' - this indicates follower status, probe any claims of technical leadership for authenticity.",
          "Technical leadership requires conflict resolution skills developed through experience - assess emotional maturity for handling technical disagreements.",
          "Junior developers often mistake task completion for leadership - differentiate between 'doing' and 'leading others to do.'",
          "The role requires influencing without authority initially - Sarah's junior status suggests no experience with peer influence dynamics.",
          "Watch for leadership potential indicators but recognize the 5+ year gap between individual contribution and technical leadership capability"
        ],
        "fact_check": {
          "job_evidence": "Multiple references: 'Lead technical initiatives,' 'mentor team members,' 'provide technical guidance,' and 'drive architectural decisions' throughout Responsibilities.",
          "resume_evidence": "Experience shows 'Collaborated with senior developers' and 'Participated in code reviews' indicating follower role. No leadership, mentorship, or initiative-driving examples present.",
          "score_justification": "Required score 88 due to extensive leadership components. Candidate score 10 reflects complete absence of leadership experience with only collaborative follower behaviors demonstrated.",
          "hidden_insights": "Technical leadership credibility requires battle scars from failed initiatives. Junior developers haven't experienced the political navigation required for senior technical influence.",
          "strategic_value": "Leadership skills develop through progressive responsibility over years. Fast-tracking risks team rejection of authority. Assess whether team would accept technical guidance from someone with minimal experience."
        }
      },
      {
        "factor_name": "Required System Design Expertise : Sarah's Component-Level Experience",
        "required_score": 87,
        "candidate_score": 18,
        "score_reasoning": "Role demands 'design scalable distributed systems' and 'system architecture expertise.' Sarah's experience shows only 'implemented features for web application' and 'wrote unit tests' indicating component-level work. The architectural thinking required for senior role vastly exceeds her tactical programming experience.",
        "interview_questions": [
          "Design a distributed system for processing millions of daily transactions with fault tolerance. EVALUATION FRAMEWORK: Watch for overwhelm with system scope | Assess if design stays at single-service level | Check understanding of distributed system complexities | Should reveal unfamiliarity with scale challenges | May request clarification on basic architectural concepts",
          "How do you approach system capacity planning for 100x growth scenarios? EVALUATION FRAMEWORK: Expect confusion about capacity planning ownership | Look for theoretical versus experienced-based approaches | Mathematical modeling understanding will be limited | Gap in scale thinking should be apparent | Response may focus on coding optimization only",
          "Explain your process for identifying and eliminating system bottlenecks in production. EVALUATION FRAMEWORK: Listen for lack of production debugging experience | Evidence may involve development environment only | Production access and responsibility will be absent | Should acknowledge limited troubleshooting scope | May describe reporting issues versus solving them"
        ],
        "tips": [
          "Sarah's experience shows 'implemented features' - probe the scope to confirm component-level versus system-level work as expected for junior role.",
          "System design requires failure pattern recognition from multiple productions systems - impossible with 1 year experience unless extraordinary circumstances.",
          "Ask about largest system worked on by concurrent users or data volume - expect numbers confirming small-scale exposure only.",
          "Design expertise includes cost-benefit analysis skills - test understanding of infrastructure trade-offs beyond functional requirements.",
          "Review any system diagrams in portfolio for complexity - expect single-service designs versus distributed system architectures"
        ],
        "fact_check": {
          "job_evidence": "Key requirements include 'Experience with system design and architecture,' 'Design scalable distributed systems,' and 'Define system architecture and infrastructure requirements.'",
          "resume_evidence": "Project experience limited to 'Implemented user authentication features' and 'Developed RESTful APIs for mobile app.' No system design or architecture work mentioned.",
          "score_justification": "Required score 87 given central architecture responsibilities. Candidate score 18 reflects component-level programming without system design exposure or strategic thinking demonstration.",
          "hidden_insights": "System design expertise emerges from witnessing system failures at scale. Junior developers work within architectures others created, lacking the perspective to design them.",
          "strategic_value": "Assess whether candidate understands the gulf between feature implementation and system architecture. Most juniors underestimate this gap by 3-5 years of necessary experience."
        }
      },
      {
        "factor_name": "Required Production Operations Experience : Sarah's Development-Only Background",
        "required_score": 82,
        "candidate_score": 12,
        "score_reasoning": "Position requires 'own services in production' with 'on-call responsibilities' and 'production debugging expertise.' Sarah shows no production operations experience, only development tasks. The 24/7 ownership mindset and crisis management skills required are absent from her background.",
        "interview_questions": [
          "Describe your most challenging production incident and how you led the resolution. EVALUATION FRAMEWORK: Anticipate no production incident experience | May describe development bugs versus production crises | Leadership during incidents will be absent | Should admit lack of production access | Response reveals unfamiliarity with incident management",
          "How do you design systems for observability and rapid debugging in production? EVALUATION FRAMEWORK: Expect focus on logging basics only | Check for theoretical versus practical observability knowledge | Production debugging experience will be missing | Gap in monitoring tool expertise apparent | May conflate development debugging with production operations",
          "Walk through your on-call experiences and lessons learned from production ownership. EVALUATION FRAMEWORK: Watch for admission of no on-call experience | Understanding of 24/7 responsibility will be limited | Real ownership examples will be absent | Should acknowledge operations gap | May express concern about on-call expectations"
        ],
        "tips": [
          "Sarah's resume lacks any mention of production responsibilities - verify she understands the 24/7 ownership aspect of senior engineering roles.",
          "On-call experience shapes engineering judgment through crisis management - probe understanding of production versus development environment differences.",
          "Junior developers often fear production access - assess psychological readiness for high-stakes decision-making under pressure.",
          "The role requires incident command skills developed through repeated exposure - impossible to fast-track this experiential learning.",
          "Test knowledge of observability tools (Datadog, New Relic, etc.) - expect unfamiliarity with enterprise monitoring stacks"
        ],
        "fact_check": {
          "job_evidence": "'Own services end-to-end in production,' 'Participate in on-call rotation,' and 'Debug complex production issues' explicitly stated in Responsibilities section.",
          "resume_evidence": "No production experience mentioned. Work limited to 'Developed features' and 'Wrote tests' with no operational responsibilities or production access indicated.",
          "score_justification": "Required score 82 for critical production ownership needs. Candidate score 12 reflects complete absence of production experience with development-only background.",
          "hidden_insights": "Production ownership fundamentally changes engineering mindset from 'it works' to 'it survives.' This transformation requires painful middle-of-night lessons juniors haven't experienced.",
          "strategic_value": "Production readiness cannot be taught quickly - it requires gradual exposure to increasing stakes. Throwing juniors into senior on-call risks costly mistakes and burnout."
        }
      }
    ]
  },
  {
    "set_name": "Required Senior Technical Depth : Sarah's Entry-Level Skillset",
    "set_score": 30,
    "set_weight": 0.30,
    "factors": [
      {
        "factor_name": "Required Advanced Programming Expertise : Sarah's Basic Coding Skills",
        "required_score": 86,
        "candidate_score": 22,
        "score_reasoning": "Job mandates 'expert-level programming skills' with 'deep understanding of software design patterns.' Sarah demonstrates only 'Python, JavaScript basics' with simple CRUD applications. The sophistication gap between basic syntax knowledge and expert-level mastery represents years of missing experience.",
        "interview_questions": [
          "Explain how you've applied advanced design patterns to solve complex architectural problems. EVALUATION FRAMEWORK: Watch for reliance on basic patterns only | Examples will be academic versus practical | Check understanding of pattern trade-offs | Gap in real-world application apparent | May name patterns without deep comprehension",
          "Describe your approach to optimizing critical system performance at the microsecond level. EVALUATION FRAMEWORK: Expect unfamiliarity with performance profiling | Look for high-level versus low-level optimization knowledge | Production optimization experience absent | Should acknowledge limited performance work | Response may focus on basic code improvements only",
          "How do you design APIs that remain stable while enabling rapid internal evolution? EVALUATION FRAMEWORK: Anticipate simplistic versioning understanding | Evidence of API design will be minimal | Backward compatibility experience missing | Gap in API evolution strategies evident | May describe using APIs versus designing them"
        ],
        "tips": [
          "Sarah lists 'Python, JavaScript basics' - probe what 'basics' means by asking about advanced language features like metaclasses or closures.",
          "Expert-level programming includes debugging others' complex code - test ability to read and understand senior-level codebases.",
          "Ask about contribution to open source projects - expert programmers typically have public code demonstrating advanced skills.",
          "The basics-to-expert gap typically requires 50,000+ hours of deliberate practice - verify any claims of accelerated skill development.",
          "Test design pattern knowledge beyond Gang of Four basics - experts understand pattern evolution and anti-patterns from experience"
        ],
        "fact_check": {
          "job_evidence": "Requirements state 'Expert-level programming skills in Java or Python' and 'Deep understanding of software design patterns, data structures, and algorithms.'",
          "resume_evidence": "Skills list shows 'Python, JavaScript (basics)' with projects showing simple CRUD operations. No advanced programming demonstrations or pattern usage evident.",
          "score_justification": "Required score 86 for expert programming mandate. Candidate score 22 acknowledges basic syntax knowledge without depth, sophistication, or pattern mastery required.",
          "hidden_insights": "Programming expertise includes intuition about code smell and architectural decay developed through maintaining legacy systems - impossible with 1 year of greenfield development only.",
          "strategic_value": "Verify programming depth through live coding of complex scenarios. Basic programmers reveal limitations quickly when pushed beyond CRUD operations into distributed system challenges."
        }
      },
      {
        "factor_name": "Required Database Architecture Mastery : Sarah's SQL Basics",
        "required_score": 83,
        "candidate_score": 19,
        "score_reasoning": "Role requires 'design and optimize database architectures for scale' with both SQL and NoSQL expertise. Sarah shows only 'basic SQL queries' with no database design, optimization, or NoSQL experience. The gap from query writing to architecture design spans multiple years of progression.",
        "interview_questions": [
          "Design a database architecture supporting billions of records with millisecond query performance. EVALUATION FRAMEWORK: Observe overwhelm with scale requirements | Design will lack partitioning and sharding strategies | Performance optimization knowledge absent | Should reveal unfamiliarity with big data patterns | May default to single-database solutions",
          "Explain your approach to data consistency in distributed database systems. EVALUATION FRAMEWORK: Expect confusion about consistency models | CAP theorem understanding will be theoretical | Practical trade-off experience missing | Gap in distributed data patterns apparent | Response may assume single database only",
          "How do you migrate critical data systems without downtime or data loss? EVALUATION FRAMEWORK: Anticipate no migration experience | May describe basic backup approaches only | Zero-downtime strategies will be unknown | Should acknowledge lack of production migrations | Closing reveals risk awareness limitations"
        ],
        "tips": [
          "Sarah's 'basic SQL queries' experience - determine if this includes joins beyond two tables or just simple SELECT statements.",
          "Database architecture requires understanding of index internals, query optimization, and capacity planning - verify any claims beyond basic usage.",
          "NoSQL expertise is completely absent from resume - test awareness of when to use different database paradigms.",
          "Ask about largest dataset worked with - junior developers typically work with thousands of rows versus billions.",
          "Production database experience includes backup, recovery, and migration strategies - expect theoretical knowledge only"
        ],
        "fact_check": {
          "job_evidence": "'Experience with both SQL and NoSQL databases,' 'Design and optimize database architectures,' and 'Handle data at scale' specified in requirements.",
          "resume_evidence": "Skills mention only 'SQL (basics)' with no database design, optimization, or NoSQL experience. Projects show simple database usage without complexity.",
          "score_justification": "Required score 83 given data architecture criticality. Candidate score 19 reflects query-writing basics without design, optimization, or scale experience.",
          "hidden_insights": "Database mastery emerges from painful production failures - lost data, slow queries under load, failed migrations. Junior developers work with pre-optimized databases others designed.",
          "strategic_value": "Database architecture mistakes compound over time and become expensive to fix. Verify any optimization claims with specific metric improvements and scale challenges overcome."
        }
      },
      {
        "factor_name": "Required Performance Engineering : Sarah's Functional Programming Only",
        "required_score": 84,
        "candidate_score": 15,
        "score_reasoning": "Position demands 'optimize application performance' and 'conduct performance testing and tuning.' Sarah's experience shows feature development without any performance work mentioned. The analytical skills for bottleneck identification and optimization strategies are completely undeveloped.",
        "interview_questions": [
          "Walk through your process for identifying and resolving performance bottlenecks in distributed systems. EVALUATION FRAMEWORK: Expect lack of systematic approach | Tools and profiling experience will be absent | Distributed system complexity understanding missing | Should admit no performance debugging experience | May focus on code-level optimizations only",
          "How do you establish and maintain SLAs for latency-sensitive applications? EVALUATION FRAMEWORK: Watch for unfamiliarity with SLA concepts | Monitoring and alerting experience will be lacking | P95/P99 percentile understanding absent | Gap in service-level thinking apparent | Response may confuse SLAs with general quality",
          "Describe your experience with load testing and capacity planning for peak traffic events. EVALUATION FRAMEWORK: Anticipate no load testing experience | Understanding of traffic patterns will be theoretical | Capacity planning methodology unknown | Should acknowledge operations gap | May describe functional testing instead"
        ],
        "tips": [
          "Performance engineering requires specialized tools knowledge (profilers, APM, load testing) - verify any claimed experience beyond basic timing measurements.",
          "Ask about Big O notation understanding and its practical application - juniors often know theory without real-world application ability.",
          "The role demands quantitative thinking about performance - test ability to reason about latency budgets and performance trade-offs.",
          "Performance optimization experience comes from production pressure - impossible to simulate in development environments only.",
          "Check for understanding of performance anti-patterns - junior developers often create N+1 queries without recognizing the issue"
        ],
        "fact_check": {
          "job_evidence": "'Optimize application performance,' 'Conduct performance testing and tuning,' and 'Ensure systems meet performance SLAs' listed in Responsibilities.",
          "resume_evidence": "No performance work mentioned. Experience limited to feature development and basic testing. No optimization, profiling, or performance projects shown.",
          "score_justification": "Required score 84 for critical performance needs. Candidate score 15 reflects absence of performance engineering experience with functional development focus only.",
          "hidden_insights": "Performance engineering intuition develops through repeated optimization cycles under production load. Junior developers lack exposure to real performance constraints and user impact.",
          "strategic_value": "Performance problems at senior level affect thousands of users and revenue. Verify any optimization claims with specific metrics and methodologies used for measurement."
        }
      },
      {
        "factor_name": "Required Security Architecture Knowledge : Sarah's No Security Experience",
        "required_score": 80,
        "candidate_score": 8,
        "score_reasoning": "Job requires 'implement security best practices' and 'ensure compliance with security standards.' Sarah's resume shows no security experience or awareness. The security-first mindset and threat modeling skills essential for senior roles are entirely absent from her background.",
        "interview_questions": [
          "Describe your approach to threat modeling for a new microservices architecture. EVALUATION FRAMEWORK: Expect unfamiliarity with threat modeling | STRIDE or other frameworks unknown | Security thinking will be superficial | Should reveal no security architecture experience | May focus on basic authentication only",
          "How do you balance security requirements with development velocity and user experience? EVALUATION FRAMEWORK: Watch for lack of practical trade-off experience | Security seen as blocker versus enabler | Real implementation examples absent | Gap in security integration practices evident | Response may be idealistic without nuance",
          "Explain how you've implemented defense-in-depth strategies in production systems. EVALUATION FRAMEWORK: Anticipate confusion about defense-in-depth concept | Layered security understanding will be missing | Production security experience absent | Should acknowledge security knowledge gap | May list basic security features only"
        ],
        "tips": [
          "Security experience absence on resume is concerning for senior role - probe any security awareness through OWASP Top 10 knowledge test.",
          "Senior engineers must think like attackers - assess security mindset maturity through threat scenario discussions.",
          "Ask about security incident experience - senior engineers have war stories about vulnerabilities discovered or attacks defended.",
          "Security architecture requires understanding compliance frameworks - test knowledge of SOC2, PCI, or GDPR requirements.",
          "Verify understanding of security as embedded practice versus afterthought - juniors often see security as someone else's responsibility"
        ],
        "fact_check": {
          "job_evidence": "'Implement security best practices,' 'Ensure compliance with security standards,' and 'Participate in security reviews' stated in Responsibilities section.",
          "resume_evidence": "No security experience, knowledge, or awareness mentioned anywhere in resume. No security-related projects, training, or certifications shown.",
          "score_justification": "Required score 80 for security responsibilities. Candidate score 8 reflects complete absence of security experience or demonstrated awareness.",
          "hidden_insights": "Security expertise requires paranoid thinking developed through exposure to real attacks and vulnerabilities. Junior developers often dangerously underestimate security complexity.",
          "strategic_value": "Security mistakes by senior engineers can expose entire organizations. Probe hard for any security awareness - absence suggests dangerous naivety for senior role responsibilities."
        }
      },
      {
        "factor_name": "Required DevOps and CI/CD Expertise : Sarah's No Infrastructure Experience",
        "required_score": 81,
        "candidate_score": 14,
        "score_reasoning": "Role demands 'implement CI/CD pipelines' and 'infrastructure as code expertise.' Sarah shows no DevOps experience, only basic Git usage. The infrastructure automation and deployment sophistication required for senior engineering is completely missing from her skill set.",
        "interview_questions": [
          "Design a CI/CD pipeline for a microservices architecture with automated testing and deployment. EVALUATION FRAMEWORK: Expect high-level understanding only | Pipeline tools and stages knowledge limited | Automation strategies will be basic | Should reveal no hands-on pipeline experience | May confuse CI/CD with simple deployment",
          "How do you approach infrastructure as code for multi-environment consistency? EVALUATION FRAMEWORK: Watch for unfamiliarity with IaC concepts | Terraform/CloudFormation experience absent | Environment management understanding lacking | Gap in infrastructure thinking apparent | Response may focus on application code only",
          "Describe your experience with container orchestration and Kubernetes in production. EVALUATION FRAMEWORK: Anticipate no Kubernetes experience | Container understanding will be Docker basics only | Orchestration complexity appreciation missing | Should acknowledge infrastructure gap | May describe using containers versus orchestrating them"
        ],
        "tips": [
          "Sarah shows only 'Git' in skills - verify this means basic version control versus advanced workflows like GitOps or trunk-based development.",
          "DevOps expertise requires failure recovery experience - probe understanding of rollback strategies and deployment risk mitigation.",
          "Infrastructure as code demands different thinking than application code - test understanding of declarative versus imperative approaches.",
          "Ask about monitoring and observability in CI/CD context - juniors often focus on getting code deployed without operational visibility.",
          "The role requires Kubernetes expertise Sarah lacks - assess realistic timeline for developing container orchestration skills"
        ],
        "fact_check": {
          "job_evidence": "'Experience with CI/CD pipelines,' 'Infrastructure as code (Terraform, CloudFormation),' and 'Container orchestration with Kubernetes' listed as requirements.",
          "resume_evidence": "Skills show only 'Git' with no CI/CD, infrastructure, or container experience. No DevOps tools or practices mentioned in any projects.",
          "score_justification": "Required score 81 for modern engineering practices. Candidate score 14 acknowledges version control basics without infrastructure automation or deployment sophistication.",
          "hidden_insights": "DevOps expertise emerges from breaking production repeatedly and learning recovery patterns. Junior developers typically deploy to development environments only without understanding production complexity.",
          "strategic_value": "Modern senior engineers must be full-stack including infrastructure. Verify any DevOps claims through specific tool expertise and automation philosophy understanding."
        }
      }
    ]
  },
  {
    "set_name": "Required Strategic Thinking : Sarah's Tactical Focus",
    "set_score": 32,
    "set_weight": 0.25,
    "factors": [
      {
        "factor_name": "Required Business Acumen : Sarah's No Business Context",
        "required_score": 78,
        "candidate_score": 25,
        "score_reasoning": "Position requires 'align technical decisions with business objectives' and 'communicate with stakeholders.' Sarah's experience shows pure technical work without business context. The strategic thinking connecting technology to business value is undeveloped in her junior role experience.",
        "interview_questions": [
          "How do you evaluate technical decisions through ROI and business impact analysis? EVALUATION FRAMEWORK: Expect difficulty connecting tech to business value | ROI calculation experience will be absent | Business metric understanding limited | Should reveal no stakeholder interaction | May focus on technical merits only",
          "Describe a situation where you had to sacrifice technical perfection for business needs. EVALUATION FRAMEWORK: Watch for lack of real trade-off scenarios | Business pressure experience will be missing | Pragmatic decision-making undeveloped | Gap in business priority understanding evident | Response may be idealistic about quality",
          "How do you communicate complex technical concepts to non-technical executives? EVALUATION FRAMEWORK: Anticipate no executive communication experience | Abstraction and simplification skills limited | Business language fluency absent | Should acknowledge communication challenge | May use too much technical jargon"
        ],
        "tips": [
          "Business acumen develops through repeated stakeholder interactions - verify any claimed business exposure beyond team meetings.",
          "Ask about P&L awareness or budget responsibilities - senior engineers often influence significant spending decisions.",
          "The role requires translating between technical and business domains - test ability to explain technical concepts without jargon.",
          "Junior developers rarely see technology's business impact - probe understanding of how engineering affects revenue and costs.",
          "Strategic thinking requires years of observing business cycles - impossible to fast-track this experiential learning"
        ],
        "fact_check": {
          "job_evidence": "'Partner with product managers and stakeholders,' 'Align technical decisions with business objectives,' and 'Present technical solutions to leadership' in description.",
          "resume_evidence": "No business context, stakeholder interaction, or strategic thinking demonstrated. Experience purely technical without business alignment mentions.",
          "score_justification": "Required score 78 for business partnership needs. Candidate score 25 reflects technical-only focus without business acumen or stakeholder experience.",
          "hidden_insights": "Business acumen in engineering emerges from painful lessons about over-engineering and missed market opportunities. Junior developers work in technical bubbles without business visibility.",
          "strategic_value": "Senior engineers who lack business context make expensive mistakes. Test business thinking through ROI discussions and priority trade-off scenarios."
        }
      },
      {
        "factor_name": "Required Innovation Leadership : Sarah's Task Execution Focus",
        "required_score": 76,
        "candidate_score": 20,
        "score_reasoning": "Job mandates 'drive innovation' and 'research emerging technologies.' Sarah's resume shows only assigned task completion without innovation initiatives. The proactive technology leadership and vision required for senior roles contrasts sharply with her reactive task-based experience.",
        "interview_questions": [
          "Describe an innovative technical solution you championed that transformed how your organization operates. EVALUATION FRAMEWORK: Expect struggle to identify innovation examples | Transformation impact will be minimal | Leadership of change absent | Should reveal follower versus innovator mindset | May describe minor improvements only",
          "How do you stay ahead of technology trends and bring relevant innovations to your team? EVALUATION FRAMEWORK: Watch for passive versus active learning approach | Trend evaluation experience will be lacking | Innovation introduction process unknown | Gap in technology leadership apparent | Response may list learning resources only",
          "Tell me about a time you failed while trying to innovate and what you learned. EVALUATION FRAMEWORK: Anticipate no significant failure stories | Risk-taking experience will be limited | Learning from failure underdeveloped | Should acknowledge conservative approach | May struggle to identify meaningful failures"
        ],
        "tips": [
          "Innovation requires risk-taking authority junior developers lack - probe for examples of pushing boundaries versus following procedures.",
          "Ask about technology evaluation frameworks - senior engineers must filter hype from valuable innovations.",
          "The role demands thought leadership Sarah hasn't developed - test ability to form and defend technical opinions.",
          "Innovation leadership includes failure management - juniors rarely have authority to fail significantly and learn.",
          "Verify any innovation claims by asking about adoption metrics and organizational impact achieved"
        ],
        "fact_check": {
          "job_evidence": "'Drive innovation in engineering practices,' 'Research and advocate for emerging technologies,' and 'Lead technical transformation initiatives' specified.",
          "resume_evidence": "Experience shows task completion ('Implemented features,' 'Fixed bugs') without innovation, research, or transformation leadership examples.",
          "score_justification": "Required score 76 for innovation mandate. Candidate score 20 reflects execution focus without innovation leadership or technology vision demonstration.",
          "hidden_insights": "Innovation authority comes from credibility earned through past successes. Junior developers execute others' innovations without the standing to drive change themselves.",
          "strategic_value": "Assess innovation mindset through opinion formation about emerging technologies. Task-focused juniors often lack strong technical viewpoints senior roles require."
        }
      },
      {
        "factor_name": "Required Cross-Team Collaboration : Sarah's Single Team Experience",
        "required_score": 79,
        "candidate_score": 18,
        "score_reasoning": "Role requires 'collaborate across multiple engineering teams' with 'influence technical direction.' Sarah's experience limited to 'worked with 5-person development team' without cross-team exposure. The organizational navigation skills for senior influence are completely undeveloped.",
        "interview_questions": [
          "How have you driven technical alignment across teams with competing priorities? EVALUATION FRAMEWORK: Expect no cross-team coordination experience | Competing priority navigation absent | Influence without authority unknown | Should reveal single-team focus only | May describe following alignment versus driving it",
          "Describe your approach to building consensus for architectural decisions across the organization. EVALUATION FRAMEWORK: Watch for lack of organizational scope | Consensus building experience will be minimal | Architectural influence absent | Gap in political navigation apparent | Response may assume hierarchical decision-making",
          "Tell me about a time you had to influence senior engineers who initially disagreed with your approach. EVALUATION FRAMEWORK: Anticipate no peer influence examples | Senior engineer interaction will be as junior | Persuasion skills undeveloped | Should acknowledge influence limitations | May describe accepting senior guidance instead"
        ],
        "tips": [
          "Cross-team collaboration requires political capital junior developers haven't earned - verify any influence claims with specific outcomes.",
          "Ask about virtual team leadership experience - senior engineers often coordinate globally distributed teams.",
          "The role demands matrix influence Sarah lacks - test understanding of influence without direct authority.",
          "Organizational navigation skills develop through repeated cross-team projects - impossible with single team experience.",
          "Probe for conflict resolution experience - senior engineers mediate technical disputes juniors only observe"
        ],
        "fact_check": {
          "job_evidence": "'Collaborate with multiple engineering teams,' 'Drive cross-functional initiatives,' and 'Influence technical standards across organization' throughout description.",
          "resume_evidence": "Shows only 'Worked with 5-person development team' indicating single team exposure. No cross-team, cross-functional, or organizational influence mentioned.",
          "score_justification": "Required score 79 for extensive collaboration needs. Candidate score 18 reflects single-team limitation without organizational navigation experience.",
          "hidden_insights": "Cross-team influence requires reputation and relationships built over years. Junior developers lack the organizational visibility and credibility for effective matrix leadership.",
          "strategic_value": "Test organizational awareness through questions about technical decision stakeholders. Single-team juniors often underestimate political complexity of senior roles."
        }
      },
      {
        "factor_name": "Required Estimation and Planning : Sarah's No Planning Experience",
        "required_score": 77,
        "candidate_score": 16,
        "score_reasoning": "Position requires 'provide accurate technical estimates' and 'participate in capacity planning.' Sarah shows no estimation or planning experience beyond personal task management. The strategic planning skills for quarter-level technical roadmaps are entirely absent.",
        "interview_questions": [
          "Walk through your approach to estimating a complex multi-quarter technical initiative. EVALUATION FRAMEWORK: Expect unfamiliarity with large-scale estimation | Multi-quarter thinking will be absent | Risk buffer understanding limited | Should reveal task-level estimation only | May focus on story points versus strategic planning",
          "How do you account for technical debt and unknown unknowns in your planning? EVALUATION FRAMEWORK: Watch for theoretical understanding only | Technical debt quantification experience lacking | Unknown unknown handling naive | Gap in sophisticated planning apparent | Response may be optimistic about predictability",
          "Describe a time your estimates were significantly wrong and how you adjusted your approach. EVALUATION FRAMEWORK: Anticipate minor estimation errors only | Large-scale misestimation experience absent | Learning from planning failures limited | Should acknowledge estimation inexperience | May blame external factors versus methodology"
        ],
        "tips": [
          "Estimation expertise comes from painful overruns - verify any planning claims with specific examples of major misestimates and recovery.",
          "Ask about different estimation techniques (T-shirt, story points, ideal days) - juniors often know only one method superficially.",
          "Strategic planning requires understanding dependencies and risks - test ability to think beyond individual task completion.",
          "The role demands quarter-level roadmap planning Sarah lacks - assess understanding of long-term technical vision.",
          "Probe for experience with estimation at different organizational levels - juniors estimate tasks, seniors estimate initiatives"
        ],
        "fact_check": {
          "job_evidence": "'Lead technical planning and estimation,' 'Provide accurate project timelines,' and 'Participate in quarterly planning' specified in requirements.",
          "resume_evidence": "No estimation, planning, or project leadership mentioned. Experience limited to task execution without planning responsibilities shown.",
          "score_justification": "Required score 77 for planning responsibilities. Candidate score 16 reflects absence of estimation experience beyond possible personal task tracking.",
          "hidden_insights": "Estimation accuracy improves through repeated calibration cycles across diverse projects. Junior developers lack the pattern recognition for reliable strategic planning.",
          "strategic_value": "Poor senior-level estimation affects entire teams and budgets. Test estimation sophistication through complex scenario planning with multiple unknowns and dependencies."
        }
      },
      {
        "factor_name": "Required Technical Documentation : Sarah's Basic Documentation",
        "required_score": 75,
        "candidate_score": 28,
        "score_reasoning": "Job requires 'create comprehensive technical documentation' and 'architectural decision records.' Sarah mentions only 'documented code' suggesting basic inline comments. The strategic documentation for knowledge transfer and architectural history is undeveloped.",
        "interview_questions": [
          "How do you approach creating architectural documentation that remains valuable as systems evolve? EVALUATION FRAMEWORK: Expect focus on code comments only | Living documentation strategies unknown | Architectural thinking will be absent | Should reveal basic documentation experience | May confuse documentation types",
          "Describe your experience with architectural decision records and their long-term value. EVALUATION FRAMEWORK: Watch for unfamiliarity with ADR concept | Decision documentation experience lacking | Long-term thinking absent | Gap in strategic documentation apparent | Response may focus on immediate documentation only",
          "How do you ensure knowledge transfer through documentation when team members leave? EVALUATION FRAMEWORK: Anticipate no knowledge transfer experience | Documentation strategy will be ad-hoc | Succession planning absent | Should acknowledge documentation limitations | May describe receiving documentation versus creating it"
        ],
        "tips": [
          "Sarah mentions 'documented code' - verify this means more than basic comments by asking about documentation types created.",
          "Strategic documentation requires understanding future readers' needs - test ability to write for different audiences.",
          "Ask about documentation tools beyond code comments (wikis, diagrams, ADRs) - juniors often use only inline documentation.",
          "The role requires architectural documentation Sarah hasn't created - assess understanding of documentation's strategic value.",
          "Knowledge transfer documentation requires anticipating questions - junior developers document what exists, not why decisions were made"
        ],
        "fact_check": {
          "job_evidence": "'Create comprehensive technical documentation,' 'Maintain architectural decision records,' and 'Ensure knowledge transfer' listed in responsibilities.",
          "resume_evidence": "Only mention is 'Documented code for team collaboration' suggesting basic code comments. No architectural or strategic documentation experience shown.",
          "score_justification": "Required score 75 for documentation needs. Candidate score 28 acknowledges basic documentation exists but lacks strategic or architectural documentation experience.",
          "hidden_insights": "Documentation expertise includes knowing what not to document. Junior developers often over-document code while under-documenting decisions and context.",
          "strategic_value": "Poor senior documentation creates technical debt through lost knowledge. Test documentation philosophy and understanding of different documentation purposes and audiences."
        }
      }
    ]
  }
]
}]
"""