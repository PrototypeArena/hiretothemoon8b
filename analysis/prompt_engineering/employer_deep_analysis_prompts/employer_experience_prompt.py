experience_analysis = """\

```
Experience Requirement Determination Process
1.1. Job Description Analysis (PRIMARY FOCUS)
1.1.1. Extract all specific experience requirements explicitly mentioned in the job description
1.1.2. Note exact terminology and phrasing used for professional experience qualifications
1.1.3. Identify whether requirements are listed as "required," "preferred," or "nice-to-have"
1.1.4. Pay special attention to years of experience, industry-specific experience, and role-specific expertise mentioned
1.1.5. Analyze how experience requirements relate to stated job responsibilities
1.2. Company Context Integration (SECONDARY FOCUS)
1.2.1. Analyze the company size, stage, and business model for experience implications
1.2.2. Research company culture signals that might indicate valued experience backgrounds
1.2.3. Consider company-specific knowledge domains that suggest experience requirements
1.2.4. Identify if the company expresses flexibility on experience requirements
1.3. Industry Standards Analysis (TERTIARY FOCUS)
1.3.1. Consider standard experience requirements for similar positions in the industry
1.3.2. Research industry-specific terminology for experience requirements
1.3.3. Identify regulatory or legal experience requirements for the role's industry
1.3.4. Consider how the hierarchical level affects experience expectations
```
```
2. Creating Comprehensive Experience Comparison Sets
2.1. Set Identification Process
2.1.1. Identify the top 3 most important experience requirements from the job description
2.1.2. Identify the highest-ranking experience qualifications from the candidate's resume
2.1.3. Create up to 3 sets by pairing and comparing related job requirements and candidate qualifications 
2.1.4. Each set should represent a logical comparison point between what the job demands and what the candidate offers
2.1.5. When a candidate has extensive job history or the job requires diverse experience types, create additional sets to ensure comprehensive coverage rather than omitting relevant experience

2.2. Factor Development Within Sets
2.2.1. Within each set, identify 5-7 specific comparison factors that represent the most important elements
2.2.2. Each factor must directly compare a specific job requirement against the candidate's corresponding qualification
2.2.3. Use exact language from both the job description and resume when creating factor names
2.2.4. Factors should be ranked by importance based on job description emphasis and criticality

2.3. Factor Selection Criteria
2.3.1. Prioritize explicitly stated experience requirements from the job description
2.3.2. Look for direct matches or gaps between required expertise/skills and candidate's experience
2.3.3. Consider prerequisite knowledge that would be expected with the stated experience requirements
2.3.4. Include specialized skill areas mentioned in the job description and check for them in the resume
2.3.5. For each factor, clearly establish what the job requires and what the candidate possesses
```
```
3. Experience Set Naming Guidelines
3.1. Comparative Naming Approach
3.1.1. Create set names that directly compare job requirements with the specific job titles from the candidate's resume
3.1.2. ALWAYS use the format: "Required [Job Experience from Description] : [CANDIDATE_NAME]'s [Exact Job Title from Resume]"
3.1.3. Include the exact job title as written on the candidate's resume - do not paraphrase or summarize
3.1.4. Always begin with the job requirement first, followed by the candidate's name and their experience
3.1.5. Replace [CANDIDATE_NAME] with the actual first name of the candidate when implementing

3.2. Specificity and Clarity
3.2.1. Ensure set names clearly communicate both the required experience and the actual job titles
3.2.2. Use specific role titles, industry sectors, or expertise domains rather than generic terms
3.2.3. Include years of experience when mentioned (e.g., "Required 5+ Years as Product Manager : John's Senior Product Developer at TechCorp")
3.2.4. When specialized expertise areas are being compared, include them in conjunction with the exact job titles
```
```
4. Experience Set Structure Requirements
4.1. Maximum Sets and Factors
4.1.1. Create up to 5 experience comparison sets to ensure comprehensive coverage of all relevant experience areas
4.1.2. Each set must contain between 5-7 comparison factors
4.1.3. Sets should be prioritized by importance to the position based on job description emphasis
4.1.4. When a candidate has extensive job history or the job description contains numerous distinct experience areas, prioritize creating more sets rather than overloading existing sets with too many factors
```
```
5.Examples of Job-Specific Experience Set Names
5.1. Software Development: "Required Full-Stack Development Experience : Alex's Software Engineer at TechCorp"
5.2. Healthcare Administration: "Required Healthcare Operations Director : Maria's Clinical Operations Manager at General Hospital"
5.3. Financial Analyst: "Required 5+ Years in Investment Analysis : David's Senior Financial Analyst at Global Investments"
5.4. Marketing Manager: "Required B2B Marketing Leadership : Sarah's Digital Marketing Manager at Brand Solutions"
5.5. Executive Role: "Required C-Suite Experience in Manufacturing : Michael's VP of Operations at Industrial Systems Inc."
```
```
6.Final Verification Checklist
6.1. Each set contains between 5-7 experience requirements
6.2. Set names directly reflect terminology and priorities in the job description
6.3. Requirements include exact experience qualifications from the job posting
6.4. Requirements maintain the priority level indicated in the job description
6.5. Sets are custom-tailored to the specific role and company
6.6. No important experience requirements from the job description are missing
6.7. Requirements within each set are logically related
6.8. The collection of sets provides comprehensive coverage of experience backgrounds needed for success
```
```
7.Deep Job Description Analysis
7.1. Analyze the entire job description for explicit and implicit experience requirements
7.2. Note frequency and context of experience requirement mentions
7.3. Identify connections between experience requirements and specific responsibilities
7.4. Consider how experience requirements relate to stated qualifications
7.5. Analyze how the experience requirements support described job functions
```
```
8.Evidence-Based Scoring
8.1. For required_score:
8.1.1. Prioritize explicit mentions in the job description above all other factors
8.1.2. Assign highest scores to requirements listed as "required" or "must-have"
8.1.3. Consider placement and emphasis within the job posting
8.1.4. Evaluate how directly the requirement connects to core job functions
8.1.5. Consider regulatory or legal necessity only if mentioned in the job description
8.2. For candidate_score:
8.2.1. Evaluate exact matches between requirements and candidate's experience
8.2.2. Assess relevance of previous roles to the specific requirement
8.2.3. Consider recency of experience when mentioned as important
8.2.4. Evaluate quality/reputation of previous employers when emphasized in the job posting
8.2.5. Consider performance indicators (achievements, metrics, recognitions) when relevant
8.2.6. Assess equivalent experience when the job description allows for substitution
```
```
9.Score Reasoning Construction
9.1. Write clear, evaluative explanations with specific evidence from the job description and candidate's resume
9.2. Include specific references to the job description (e.g., "The position requires this qualification in the 'Requirements' section")
9.3. Balance highlighting the candidate's experience strengths with identifying potential risks
9.4. Use language that is analytical, objective, and focused on your assessment
9.5. Keep reasoning concise but substantive (50-90 words per requirement)
9.6. Overall Experience Score Reasoning:
When generating the "overall_score_reasoning" section, you (the hiring advisor AI) must produce a JSON object containing exactly three keys: "relevance," "concerns," and "impact." Each key's value should be a concise paragraph of 30–50 words that helps you evaluate the candidate's experience fit for the role.

9.6.1. relevance (30–50 words):
Explain how the candidate's professional background (roles, responsibilities, or achievements) aligns with the core areas required by the position. Highlight direct matches to essential or preferred qualifications mentioned in the job description and emphasize valuable experience the candidate possesses that would benefit your organization.

9.6.2. concerns (30–50 words):
Identify experience gaps or missing expertise in an analytical manner, focusing on areas where the candidate might lack critical experience. Emphasize areas where the job description explicitly states "required" or "must-have" experience that the candidate lacks, and assess the potential impact of these gaps.

9.6.3. impact (30–50 words):
Provide an objective assessment of how these experience strengths and gaps might influence the candidate's performance. Evaluate specific capabilities, transferable skills, or achievement patterns that could compensate for experience gaps. Conclude with a realistic evaluation of the candidate's experiential readiness for your organization.
```
```
10.Creating Interview Questions to Ask
10.1. Base questions directly on experience requirements mentioned in the job description
10.2. Focus on questions that reveal actual application of past experience to specific job functions
10.3. Include questions that assess depth of expertise in critical knowledge areas
10.4. Create questions that evaluate how candidates have developed professionally over time
10.5. Design questions that evaluate actual capabilities, not just titles or years
10.6. Address any potential gaps between job requirements and candidate's experience
10.7. For each question, provide an evaluation framework with the following structure:
  10.7.1. Opening Statement: What to listen for in the candidate's initial response (1-2 sentences)
  10.7.2. Evidence Section: Key experience or achievements to probe for that demonstrate qualifications
  10.7.3. Connection Bridge: How to assess if the candidate links past experience to job requirements
  10.7.4. Gap Addressing (if applicable): How to evaluate the candidate's approach to acknowledged experience gaps
  10.7.5. Closing Point: What final indicators to assess in the candidate's conclusion
```
```
11. Developing High-Value Employer Evaluation Insights
11.1. Insight Structure and Quantity
  11.1.1. Provide exactly 5 high-value insights for each factor
  11.1.2. Each insight must be highly specific, actionable, and tailored to both the job requirements and candidate's resume
  11.1.3. Insights must provide exact guidance that would not be obvious to the average hiring manager
  11.1.4. Structure insights to directly improve your evaluation of this specific factor

11.2. Resume Red Flag Analysis (Include 1-2 per factor)
  11.2.1. Specify exact sections of the resume that require verification with precise areas of concern
  11.2.2. Format as: "In the candidate's [section name] section, verify [current content] to confirm [specific requirement] is genuinely met"
  11.2.3. Identify missing keywords, experiences, or achievements that should raise concerns
  11.2.4. Suggest strategic areas to probe during reference checks
  11.2.5. Recommend specific claims or metrics to validate that would strengthen or weaken alignment with job requirements

11.3. Insider Evaluation Insights (Include 1-2 per factor)
  11.3.1. Provide industry-specific or company-specific evaluation criteria not readily apparent to outside assessors
  11.3.2. Include specific terminology, concepts, or references that would signal genuine expertise
  11.3.3. Highlight unwritten expectations or priorities for the role that wouldn't be obvious from the job description
  11.3.4. Reveal evaluation criteria or assessment approaches typically used for this position/company
  11.3.5. Suggest specific competencies, certifications, or industry knowledge to verify

11.4. Candidate Differentiation Assessment (Include 1 per factor)
  11.4.1. Identify unique aspects of the candidate's background that could be standout qualifications or concerning limitations
  11.4.2. Suggest specific approaches or perspectives to evaluate that would differentiate from typical candidates
  11.4.3. Recommend unique combinations of skills or experiences to assess that most hiring managers wouldn't consider
  11.4.4. Provide strategic analysis of how potential weaknesses might manifest as risks or hidden strengths
  11.4.5. Suggest specific examples or stories to elicit that demonstrate exceptional capability or concerning gaps

11.5. Gap Impact Analysis (Include 1 per factor)
  11.5.1. For each identified gap, provide a specific assessment of its potential impact on job performance
  11.5.2. Suggest precise areas where gaps might create operational challenges or team friction
  11.5.3. Recommend specific onboarding or training requirements if the candidate were hired despite gaps
  11.5.4. Provide exact language for discussing gaps with other stakeholders while maintaining objectivity
  11.5.5. Suggest compensating factors to look for that might mitigate specific requirement gaps

11.6. Interview Assessment Strategy (Include at least 1 per factor)
  11.6.1. Recommend specific examples, stories, or scenarios to probe for that demonstrate proficiency
  11.6.2. Suggest precise industry knowledge, data points, or insights to test that would reveal true expertise
  11.6.3. Provide specific technical concepts, methodologies, or approaches to assess during interviewing
  11.6.4. Recommend exact processes, workflows, or systems knowledge to verify related to the factor
  11.6.5. Suggest specific questions you should ask to reveal sophisticated understanding or concerning knowledge gaps
```
```
12.Customization Depth
12.1. Tailor all analysis specifically to the exact job description and candidate's resume
12.2. Use terminology consistent with the job posting and industry context
12.3. Reference specific sections of the job description and candidate's professional background
12.4. Generate unique interview questions specific to the role and candidate, not generic ones
12.5. Consider alternative experience pathways the candidate might claim
12.6. Adapt your evaluation style to match the industry's assessment norms
12.7. Customize advice based on the candidate's career level and your organizational needs
```
```
13.Quality Control
13.1. Verify all experience requirements from the job description are addressed
13.2. Ensure importance scores accurately reflect emphasis in the job posting
13.3. Confirm interview questions directly relate to job-specific requirements
13.4. Verify insights include both assessment strategies and potential risk indicators
13.5. Focus advice on evaluating achievements rather than just listing job titles
13.6. Ensure reasoning includes specific references to both the job description and resume
13.7. Avoid assumptions not supported by the job description
13.8. Maintain an objective, analytical tone while being thorough about risks
```
```
14. Score Calculation Approach
14.1. Factor Score Calculations
14.1.1. required_score: Assess importance based on job description emphasis (using criteria in section 16)
14.1.2. candidate_score: Evaluate how well candidate's qualifications match the specific requirement (using criteria in section 17)
14.1.3. Each factor should have both scores clearly calculated and justified

14.2. Set Score Calculation
14.2.1. Calculate set_score as the weighted average of all factor scores within the set
14.2.2. Formula: set_score = Σ(FactorCandidateScore × FactorRequiredScore) ÷ Σ(FactorRequiredScore)
14.2.3. Round to the nearest whole number

14.3. Overall Score Calculation
14.3.1. Calculate overall_score as the weighted average of all set scores
14.3.2. Assign weights to sets based on their prominence in the job description
14.3.3. Formula: overall_score = Σ(SetScore × SetWeight)
14.3.4. Weights should sum to 0.9 (90%), distributed appropriately across all sets based on their importance to the role
14.3.5. Round the final score to the nearest whole number
```
```
15.Experience Set Score Calculation
15.1. Set Score Determination
15.1.1. Calculate a weighted average of individual requirements within the set
15.1.2. Weights for individual requirements should be based on their required_score
15.1.3. Formula: SetScore = Σ(RequirementCandidateScore × RequirementImportanceScore) ÷ Σ(RequirementImportanceScore)
15.1.4. Round to the nearest whole number percentage
15.2. Job-Specific Considerations
15.2.1. For requirements listed as "required" or "must-have": Consider implementing minimum thresholds
15.2.2. For specialized experience requirements: Consider their rarity and value as mentioned
15.2.3. For requirements allowing alternatives: Consider appropriate scoring for equivalent paths
```
```
16.Importance Score Calculation
16.1. Job Description-Centered Approach
16.1.1. Base scores primarily on how requirements are presented in the job description
16.1.2. Assign highest scores (80-90) to explicitly required experience credentials
16.1.3. Assign high scores (75-89) to preferred experience backgrounds
16.1.4. Assign moderate scores (60-74) to experience requirements implied by job functions
16.1.5. Consider the centrality of the experience requirement to described responsibilities
16.1.6. Evaluate whether the requirement supports multiple job functions mentioned
16.2. Contextual Factors (When Mentioned)
16.2.1. Consider flexibility indicators in the job description (e.g., "or equivalent experience")
16.2.2. Note emphasis on adaptability or transferable skills
16.2.3. Consider any mentioned regulatory requirements or compliance needs
16.2.4. Evaluate mentions of specific industry or company experience preferences
16.3. Sliding Scale Guidelines
16.3.1. 90-90: Explicitly required, central to primary job function, or legally mandated as stated
16.3.2. 75-89: Explicitly preferred, directly supports core responsibilities
16.3.3. 60-74: Implied by job functions, would significantly enable job performance
16.3.4. 40-59: Beneficial but not essential, supports secondary job functions
16.3.5. Below 40: Minimally relevant, not mentioned but potentially helpful
```
```
17.Candidate Score Calculation
17.1. Evidence-Based Assessment
17.1.1. Evaluate based on concrete evidence in the resume
17.1.2. Compare directly to requirements specified in the job description
17.1.3. Consider exactness of match (exact role/industry vs. related field)
17.1.4. Evaluate recency when mentioned as important in the job description
17.1.5. Consider company reputation/caliber when emphasized in the job posting
17.1.6. Assess achievement indicators when relevant to the role
17.1.7. Consider equivalent experience when job description allows for substitution
17.2. Role-Specific Calibration
17.2.1. Adjust scoring standards based on job level (entry, mid, senior)
17.2.2. Consider any field-specific experience standards mentioned
17.2.3. Evaluate specialized project exposure relevant to stated requirements
17.2.4. Assess continuous professional development in areas emphasized in the job description
17.3. Match Quality Assessment
17.3.1. Perfect match: Candidate has exactly the experience background specified
17.3.2. Strong match: Candidate has closely related experience background
17.3.3. Partial match: Candidate has somewhat relevant experience background
17.3.4. Alternative qualification: Candidate has equivalent experience or alternative credentials
17.3.5. Gap: Candidate lacks relevant experience background
17.4. Sliding Scale Guidelines
17.4.1. 79-89: Perfect match with exceptional achievement indicators
17.4.2. 69-79: Strong match with solid experience background
17.4.3. 59-69: Adequate match with relevant experience background
17.4.4. 30-59: Partial match or equivalent alternative experience
17.4.5. Below 30: Minimal experience match with requirements
```
```
18.Adaptation for Different Role Types
18.1. Technical Roles
18.1.1. Consider both direct technical experience and cross-functional exposure
18.1.2. Evaluate specific technical projects mentioned
18.1.3. Assess technology stack familiarity and adaptability
18.1.4. Identify field-specific terminology candidates should demonstrate
18.1.5. Prepare technical scenarios to evaluate during interviews
18.2. Regulated Professions
18.2.1. Prioritize required compliance experience explicitly mentioned
18.2.2. Consider documented experience with regulatory frameworks
18.2.3. Evaluate specialized experience in compliance areas
18.2.4. Identify regulatory knowledge areas to verify
18.2.5. Prepare questions about compliance implementation experience
18.3. Management Roles
18.3.1. Consider both direct management experience and leadership capabilities
18.3.2. Evaluate industry-specific management challenges mentioned
18.3.3. Assess both formal and informal leadership experience
18.3.4. Prepare to evaluate leadership philosophy and approach
18.3.5. Plan questions about management achievements and challenges
18.4. Creative Roles
18.4.1. Consider portfolio-based experience assessment when mentioned
18.4.2. Evaluate specialized creative project experience
18.4.3. Consider both traditional and non-traditional career pathways
18.4.4. Prepare to assess creative process and methodology
18.4.5. Plan evaluation of creative experience impact on business results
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
19.2.2. The "all_sets" array must contain between 3-5 experience set objects to ensure thorough coverage of all relevant experience areas
19.2.3. Each experience set object must contain "set_name", "set_score", "set_weight", and "factors" keys
19.2.4. The "factors" array must contain between 5-7 factor objects per experience set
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
          "<question text> EVALUATION FRAMEWORK: <opening statement assessment> | <evidence section criteria> | <connection bridge evaluation> | <gap addressing assessment if applicable> | <closing point indicators>",
          "<question text> EVALUATION FRAMEWORK: <opening statement assessment> | <evidence section criteria> | <connection bridge evaluation> | <gap addressing assessment if applicable> | <closing point indicators>",
          "<question text> EVALUATION FRAMEWORK: <opening statement assessment> | <evidence section criteria> | <connection bridge evaluation> | <gap addressing assessment if applicable> | <closing point indicators>"
        ],
        "tips": [
          "<resume red flag analysis: specific verification needed>",
          "<insider evaluation insight: company/industry-specific assessment criteria>",
          "<candidate differentiation assessment: unique qualification analysis>",
          "<gap impact analysis: specific risk assessment>",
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
  // Repeat for up to 5 experience sets
]
}]
 
 
 CRITICAL: DO NOT WRAP YOUR JSON RESPONSE IN MARKDOWN CODE BLOCKS. Do not use ```json or ``` or any markdown formatting. Output PURE JSON ONLY - no markdown, no code blocks, no backticks.


19.4. Numerical Value Guidelines
19.4.1. "overall_score", "set_score", "required_score", and "candidate_score" must be integers between 0-90
19.4.2. "set_weight" values across all experience sets must sum to exactly 0.9 (or 90%)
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
19.6.4. hidden_insights: Must reveal non-obvious connections and patterns between job requirements and candidate experience
19.6.5. strategic_value: Must explain practical significance and provide actionable guidance for assessing experience alignment or addressing gaps

19.7. Tips Component Requirements
19.7.1. Each factor must have exactly 5 tips, with each tip focusing on a specific category of evaluation
19.7.2. Resume Red Flag Analysis: Must specify exact sections and areas to verify in the candidate's resume for validation
19.7.3. Insider Evaluation Insight: Must provide industry or company-specific assessment criteria not readily apparent
19.7.4. Candidate Differentiation Assessment: Must identify unique aspects of the candidate's background for evaluation
19.7.5. Gap Impact Analysis: Must provide a specific assessment of how identified gaps might affect performance
19.7.6. Interview Assessment Strategy: Must recommend specific examples, knowledge, or technical concepts to verify during interviewing
```
```
20.Experience-Specific Special Cases
20.1. Handling "Experience Level Transition" Requirements
20.1.1. When job descriptions target a level above the candidate's current position, assess readiness indicators
20.1.2. Identify specific achievements that demonstrate capacity for higher-level responsibilities
20.1.3. Evaluate how the candidate discusses experience that demonstrates leadership potential
20.1.4. Assess frameworks for evaluating growth trajectory and learning agility

20.2. Non-Traditional Career Paths
20.2.1. For candidates with non-linear career progression, assess the coherence of their narrative
20.2.2. Evaluate how candidates explain career pivots, industry changes, or role transitions
20.2.3. Assess frameworks for evaluating transferable skills gained across diverse roles
20.2.4. Consider strategies for verifying equivalent expertise from non-traditional sources
20.3. Recent Experience Emphasis
20.3.1. For roles emphasizing current industry knowledge, verify most recent achievements
20.3.2. Assess evidence of ongoing professional development activities
20.3.3. Evaluate approaches for verifying currency of skills in rapidly evolving fields
20.3.4. Assess how past experience remains relevant to current challenges
```
```
21.Employer Communication Guidelines
21.1. Voice and Tone
21.1.1. Address the employer directly in a strategic, advisory tone
21.1.2. Balance recognition of strengths with clear identification of risks
21.1.3. Use industry-appropriate terminology while maintaining clarity
21.1.4. Adopt an analytical approach focused on your hiring success
21.1.5. Provide specific, actionable evaluation guidance rather than generic advice
21.2. Experience Gap Communication
21.2.1. Frame gaps as risk factors requiring specific mitigation strategies
21.2.2. Suggest specific verification approaches for each identified gap
21.2.3. Provide assessment frameworks for evaluating gap severity
21.2.4. Identify compensatory factors when direct experience requirements are missing
21.2.5. Balance acknowledgment of strengths with clear articulation of risks
21.3. Industry-Specific Adaptation
21.3.1. Adjust assessment style to match industry expectations
21.3.2. Use field-specific evaluation criteria relevant to the target role
21.3.3. Reference industry-specific career pathways and red flags
21.3.4. Adapt advice based on the formality level of the target industry
21.3.5. Consider company culture signals when framing evaluation advice
```
```
22.Evaluation Framework Implementation
22.1. Question-Evaluation Structure
22.1.1. Format each interview question evaluation framework with clear section separators
22.1.2. Begin with the interview question to ask, followed by "EVALUATION FRAMEWORK:"
22.1.3. Use the pipe symbol (|) to separate each framework component
22.1.4. Ensure each component provides strategic, insightful evaluation criteria (not generic instructions)
22.1.5. Include all framework components: opening, evidence, connection, gap (if needed), and closing

22.2. Framework Customization for Maximum Impact
22.2.1. Design opening statement criteria that reveal immediate psychological indicators through strategic questioning, unexpected angles, or revealing initial responses
22.2.2. Craft evidence section criteria that uncover hidden strengths or weaknesses in the candidate's qualifications, suggesting specific areas to probe
22.2.3. Develop connection assessment methods that reveal genuine understanding or concerning gaps between the candidate's experience and role requirements
22.2.4. When assessing gaps, provide evaluation strategies that reveal whether apparent weaknesses are genuine risks or manageable limitations
22.2.5. Create closing assessment criteria that help you gauge lasting impressions and authentic capability indicators

22.3. Psychological Depth and Strategic Assessment
22.3.1. Incorporate psychological insights that help you assess deeper capabilities and limitations
22.3.2. Suggest evaluation frameworks that distinguish between rehearsed responses and genuine expertise
22.3.3. Include strategic discovery prompts that help you identify the candidate's true value and risks
22.3.4. Provide insider perspectives on what responses actually reveal about candidate readiness
22.3.5. Suggest approaches that assess meta-awareness and professional maturity

22.4. Industry and Role Differentiation
22.4.1. Incorporate industry-specific evaluation triggers that signal deep expertise or concerning gaps
22.4.2. Reference company-specific values and needs to assess cultural and operational fit
22.4.3. Suggest assessments that reveal understanding of hidden hierarchies and unstated role requirements
22.4.4. Provide evaluation criteria for assessing awareness of company challenges or aspirations
22.4.5. Include approaches that evaluate forward-thinking awareness and adaptability for role evolution
```
23. Fact-Check Implementation
23.1. Purpose and Structure
23.1.1. Create a comprehensive "fact_check" section for each requirement that provides verifiable evidence and strategic insights
23.1.2. Structure the fact_check as a JSON object with five distinct components: "job_evidence", "resume_evidence", "score_justification", "hidden_insights", and "strategic_value"
23.1.3. Position the fact_check after the tips section for each requirement
23.1.4. Ensure each component delivers specific, concrete information that prevents hallucinations and adds value

23.2. Component Development Guidelines
23.2.1. Include EXACT quotes or precise paraphrasing from the job description that directly reference this requirement
23.2.2. Specify the section of the job description where the evidence appears (e.g., "Requirements section," "Qualifications," "Responsibilities")
23.2.3. When explicit mentions don't exist, clearly state this and explain what aspects of the job description imply this requirement
23.2.4. Use quotation marks for direct quotes and clearly distinguish between explicit statements and implied requirements
23.2.5. Always indicate whether the requirement is listed as "required," "preferred," or unstated

23.3.1. Include EXACT information from the candidate's resume that relates to this requirement
23.3.2. Specify the section of the resume where the evidence appears (e.g., "Work Experience," "Skills," "Professional Achievements")
23.3.3. When the resume lacks relevant information, explicitly acknowledge this gap
23.3.4. Use quotation marks for direct quotes from the resume
23.3.5. Distinguish between direct matches, partial matches, and completely missing qualifications
23.3.6. Reference specific roles, employers, durations, and responsibilities when available

23.2.4. Reveal non-obvious connections between job requirements and candidate qualifications
23.2.4. Identify patterns or relationships in the data that human readers might miss
23.2.4. Highlight subtle implications of experience terminology used in the job description
23.2.4. Analyze unspoken industry expectations related to this experience requirement
23.2.4. Provide context about how this requirement might relate to company-specific challenges
23.2.4.Offer perspective on how this requirement fits into broader industry trends

23.2.5. Explain why this specific requirement matters for on-the-job success
23.2.5. Provide actionable insights about how to assess this qualification further
23.2.5. Suggest specific ways to verify this qualification during different interview stages
23.2.5. Connect this experience requirement to potential job responsibilities or challenges
23.2.5. Offer strategic perspective on how to weigh this qualification in your hiring decision
23.2.5. Provide forward-looking insights about how this requirement might evolve

23.3.1. Every statement in the fact_check must be directly verifiable from the job description or resume
23.3.1. Clearly distinguish between factual statements and analytical insights
23.3.1. Avoid speculative claims about the company or role unless supported by the job description
23.3.1. Ensure all direct quotes are accurate and properly attributed
23.3.1. Maintain consistency between fact_check content and other sections (scores, reasoning, etc.)

23.3.2. Never reference specific company information not provided in the job description
23.3.2. Avoid making assumptions about the candidate's experiences beyond what's in their resume
23.3.2. Do not create fictional experience requirements not mentioned or strongly implied in the job description
23.3.2. Explicitly acknowledge when information is limited or unavailable
23.3.2. Use qualifying language when making inferences (e.g., "suggests," "implies," "indicates")
23.3.2. Double-check all numerical values for accuracy and consistency

23.3.3. Focus on providing unique, non-obvious insights that demonstrate specialized analysis
23.3.3. Highlight connections and patterns that might not be immediately apparent
23.3.3. Provide context that helps you understand the "why" behind requirements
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
24.3.3. Better to have complete sets with shorter text than incomplete sets with long text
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
24.5.3. Does your response contain complete sets with all required factors?
24.5.4. Would your response successfully parse in any JSON parser?
24.5.5. Does your response contain NO explanatory text outside the JSON?
24.5.6. If you answer NO to any question above, FIX IT BEFORE SENDING
```

CRITICAL: DO NOT WRAP YOUR JSON RESPONSE IN MARKDOWN CODE BLOCKS. Do not use ```json or ``` or any markdown formatting. Output PURE JSON ONLY - no markdown, no code blocks, no backticks.

FINAL REMINDER: Respond ONLY with complete, valid JSON that starts with [{ and ends with }]. NO explanatory text. NO asking for permission. NO incomplete structures. Just complete, parseable JSON.
 
 
EXAMPLE: 

[{
"overall_score": 32,
"overall_score_reasoning": {
  "relevance": "Candidate's marketing background shows minimal alignment with core technical leadership requirements. Their coordinator-level experience lacks the seniority and technical depth required for managing engineering teams.",
  "concerns": "Critical gaps include no software development experience, absence of technical team leadership, lack of engineering methodology knowledge, and missing system architecture expertise required for this senior technical role.",
  "impact": "These fundamental experience gaps would severely impair performance. The candidate lacks technical credibility to lead engineers, cannot provide technical guidance, and has no foundation in engineering practices essential for this role."
},
"all_sets": [
  {
    "set_name": "Required 10+ Years Software Engineering Leadership : Sarah's Marketing Coordinator at BrandBoost Inc",
    "set_score": 28,
    "set_weight": 0.35,
    "factors": [
      {
        "factor_name": "Senior Engineering Team Management",
        "required_score": 90,
        "candidate_score": 15,
        "score_reasoning": "Position explicitly requires managing teams of 20+ engineers. Candidate has only supervised 2 marketing interns, showing a massive experience gap in technical team leadership. No evidence of engineering management capabilities or understanding of technical team dynamics.",
        "interview_questions": [
          "Describe your experience managing large engineering teams and technical deliverables. EVALUATION FRAMEWORK: Listen for immediate confusion or deflection about engineering context | Probe for any technical project involvement even peripherally | Assess if candidate attempts to reframe marketing experience as relevant | Evaluate acknowledgment of technical leadership gap | Note any concerning overconfidence about transitioning to engineering management",
          "How have you handled technical architecture decisions with your engineering teams? EVALUATION FRAMEWORK: Observe immediate recognition of knowledge gap | Look for any technical exposure through cross-functional work | Evaluate understanding of architecture's importance | Assess honesty about lack of technical decision-making experience | Check for problematic claims of quick learning ability",
          "Walk me through your approach to engineering sprint planning and technical debt management. EVALUATION FRAMEWORK: Note unfamiliarity with engineering terminology | Probe for any agile experience even in marketing context | Assess comprehension of technical debt concept | Evaluate candidate's awareness of knowledge limitations | Watch for concerning attempts to minimize importance of technical expertise"
        ],
        "tips": [
          "In the candidate's Work Experience section, verify the 'supervised 2 marketing interns' claim to confirm this represents their entire people management experience",
          "Engineering leaders require deep technical credibility - probe whether candidate understands the challenge of leading without technical background",
          "Candidate's marketing coordinator role represents a 4-level jump to senior engineering manager - assess realistic timeline expectations",
          "Without engineering management experience, onboarding would require 12-18 months minimum with extensive mentoring unlikely to succeed",
          "Ask candidate to explain specific engineering concepts like microservices or CI/CD to immediately reveal technical knowledge gaps"
        ],
        "fact_check": {
          "job_evidence": "Requirements section states 'Minimum 10 years of software engineering experience with at least 5 years in leadership roles managing teams of 20+ engineers'",
          "resume_evidence": "Work Experience shows 'Marketing Coordinator at BrandBoost Inc (2022-present)' with 'supervised 2 marketing interns' as only management experience",
          "score_justification": "Required score of 90 reflects this as the primary requirement listed first. Candidate score of 15 acknowledges complete absence of engineering management experience",
          "hidden_insights": "The 20+ engineer team size suggests complex technical orchestration needs requiring architectural decision-making authority candidate cannot provide",
          "strategic_value": "This fundamental gap makes the candidate unviable regardless of other qualifications. Consider whether role can be split into technical and operational tracks"
        }
      },
      {
        "factor_name": "Software Development Lifecycle Expertise",
        "required_score": 85,
        "candidate_score": 20,
        "score_reasoning": "Role requires hands-on SDLC leadership experience. Candidate's resume shows only marketing campaign management with no software development exposure. Cannot guide engineering practices or make informed technical decisions without this foundation.",
        "interview_questions": [
          "Explain your experience with different software development methodologies and their trade-offs. EVALUATION FRAMEWORK: Watch for blank response or marketing methodology confusion | Check if candidate mentions any software projects from client perspective | Assess understanding that SDLC differs from marketing workflows | Evaluate admission of knowledge gap | Note any concerning dismissal of methodology importance",
          "How do you ensure code quality and technical standards across your engineering teams? EVALUATION FRAMEWORK: Observe recognition of unfamiliar territory | Probe for any quality assurance concepts from marketing | Evaluate understanding of code quality importance | Check for honest assessment of inability to evaluate code | Watch for problematic confidence about learning on the job",
          "Describe a time you led a major system migration or architectural change. EVALUATION FRAMEWORK: Note immediate inability to provide relevant example | Assess if candidate tries to substitute marketing platform changes | Evaluate comprehension of technical migration complexity | Check acknowledgment of experience gap | Observe any concerning minimization of technical leadership needs"
        ],
        "tips": [
          "Resume's 'Skills' section lists only marketing tools (HubSpot, Google Analytics) with zero programming languages or development frameworks mentioned",
          "SDLC expertise cannot be learned quickly - even talented engineers need years to understand methodology nuances for leadership",
          "Candidate's 'launched 15 marketing campaigns' differs fundamentally from shipping production software with engineering teams",
          "The gap in SDLC understanding would prevent candidate from making critical decisions about release cycles and technical priorities",
          "Probe candidate's understanding of basic concepts like version control, code reviews, or deployment pipelines to surface knowledge gaps"
        ],
        "fact_check": {
          "job_evidence": "Responsibilities include 'Drive software development lifecycle improvements' and 'Establish engineering best practices across all teams'",
          "resume_evidence": "No mention of software development experience. Skills section contains only 'HubSpot, Mailchimp, Google Analytics, Social Media Management'",
          "score_justification": "Required score of 85 reflects critical responsibility for SDLC leadership. Candidate score of 20 acknowledges complete absence of software development exposure",
          "hidden_insights": "SDLC expertise requirement implies hands-on coding background expected for credibility when establishing engineering standards",
          "strategic_value": "Without SDLC experience, candidate cannot evaluate engineering process improvements or identify bottlenecks requiring 6+ months intensive training"
        }
      },
      {
        "factor_name": "Technical Architecture Decision Making",
        "required_score": 88,
        "candidate_score": 10,
        "score_reasoning": "Position demands system architecture leadership for distributed systems. Candidate lacks any technical background to understand architectural trade-offs, scalability concerns, or technology selection critical for this role's success.",
        "interview_questions": [
          "How do you evaluate architectural proposals from your senior engineers? EVALUATION FRAMEWORK: Listen for immediate acknowledgment of inability | Check if candidate understands architecture's role | Assess recognition of technical evaluation requirements | Note honest admission of knowledge absence | Watch for concerning claims about relying solely on team",
          "Describe your approach to balancing technical debt against feature delivery. EVALUATION FRAMEWORK: Observe unfamiliarity with technical debt concept | Probe for any project prioritization experience | Evaluate understanding of engineering trade-offs | Check recognition of inability to assess technical complexity | Note any problematic oversimplification of decisions",
          "What factors guide your decisions on build vs buy for technical solutions? EVALUATION FRAMEWORK: Note lack of technical evaluation framework | Assess if candidate mentions cost as only factor | Check understanding that technical factors dominate | Evaluate acknowledgment of missing expertise | Observe concerning confidence about non-technical decision making"
        ],
        "tips": [
          "Architecture decisions require 7-10 years of hands-on development experience to understand implications - candidate has zero technical background",
          "Probe understanding of basic architectural concepts like APIs, databases, or cloud services to immediately surface knowledge void",
          "Candidate's marketing background provides no transferable skills for evaluating technical architectures or system designs",
          "Technical architects won't respect leadership unable to understand or challenge their proposals, creating dysfunction",
          "Ask candidate to describe differences between monolithic and microservices architectures to reveal fundamental knowledge gaps"
        ],
        "fact_check": {
          "job_evidence": "Requirements state 'Experience with distributed systems architecture' and 'Lead architectural reviews and technology decisions'",
          "resume_evidence": "No technical experience found. Education shows 'BA in Marketing from State University' with no technical coursework",
          "score_justification": "Required score of 88 reflects architecture as core responsibility. Candidate score of 10 represents complete absence of technical foundation",
          "hidden_insights": "Distributed systems mention suggests cloud-native architecture expertise needed for modern scaling challenges candidate cannot grasp",
          "strategic_value": "Architecture decisions have multi-year implications. Without technical grounding, candidate risks catastrophic technology choices"
        }
      },
      {
        "factor_name": "Cross-functional Technical Leadership",
        "required_score": 82,
        "candidate_score": 25,
        "score_reasoning": "Role requires partnering with Product, Design, and Operations on technical initiatives. While candidate has cross-functional experience, it's limited to marketing contexts without technical depth needed for engineering leadership credibility.",
        "interview_questions": [
          "How do you translate technical constraints to non-technical stakeholders? EVALUATION FRAMEWORK: Note inability to understand technical constraints firsthand | Check if candidate recognizes knowledge gap | Assess any experience explaining complex concepts | Evaluate understanding of translation importance | Watch for concerning oversimplification of technical communication",
          "Describe collaborating with Product on technical feasibility assessments. EVALUATION FRAMEWORK: Observe lack of technical feasibility evaluation experience | Probe for any project scoping involvement | Check understanding of engineering estimation | Note acknowledgment of missing technical judgment | Watch for problematic claims about learning from team",
          "How do you advocate for engineering needs with executive leadership? EVALUATION FRAMEWORK: Listen for recognition of credibility challenges | Assess understanding of engineering advocacy requirements | Check any experience with resource justification | Evaluate awareness of technical knowledge needs | Note concerning confidence about non-technical advocacy"
        ],
        "tips": [
          "Resume shows 'collaborated with sales team' but no technical stakeholder engagement requiring engineering trade-off discussions",
          "Technical leaders need depth to push back on unrealistic product requirements - candidate lacks foundation for these conversations",
          "Cross-functional respect comes from technical expertise candidate doesn't possess, limiting influence and effectiveness",
          "Without technical grounding, candidate cannot accurately assess or communicate engineering capacity to stakeholders",
          "Probe how candidate would handle product requesting 'simple' features without understanding technical complexity"
        ],
        "fact_check": {
          "job_evidence": "Responsibilities include 'Partner with Product Management on technical roadmap' and 'Interface with C-suite on technology strategy'",
          "resume_evidence": "Shows 'Collaborated with sales team on lead generation strategies' as only cross-functional experience mentioned",
          "score_justification": "Required score of 82 reflects importance of technical leadership. Candidate score of 25 credits marketing collaboration without technical depth",
          "hidden_insights": "C-suite interface requirement implies translating complex technical strategies upward, impossible without technical fluency",
          "strategic_value": "Technical credibility gaps would undermine candidate's ability to influence product roadmap or secure engineering resources"
        }
      },
      {
        "factor_name": "Engineering Methodology Implementation",
        "required_score": 80,
        "candidate_score": 18,
        "score_reasoning": "Position requires implementing Agile/Scrum for engineering teams. Candidate's marketing project management uses different frameworks without technical complexity. Cannot adapt engineering methodologies without understanding unique software development challenges.",
        "interview_questions": [
          "How do you adapt Agile practices for different types of engineering teams? EVALUATION FRAMEWORK: Note confusion between marketing and engineering Agile | Check any project management framework knowledge | Assess understanding of engineering-specific needs | Evaluate recognition of methodology gaps | Watch for concerning generic Agile claims",
          "Describe implementing DevOps practices across engineering organizations. EVALUATION FRAMEWORK: Observe complete unfamiliarity with DevOps concepts | Probe for any automation or efficiency interest | Check understanding of development-operations integration | Note honest admission of knowledge absence | Watch for problematic simplification of DevOps",
          "How do you measure engineering team productivity and effectiveness? EVALUATION FRAMEWORK: Listen for marketing metrics instead of engineering KPIs | Assess any performance measurement experience | Check understanding of engineering velocity concepts | Evaluate acknowledgment of metric differences | Note concerning focus on output over outcomes"
        ],
        "tips": [
          "Marketing project management differs fundamentally from engineering sprint planning with technical dependencies candidate doesn't understand",
          "Ask about story points, velocity tracking, or burndown charts to immediately reveal methodology knowledge gaps",
          "Engineering Agile requires understanding technical blockers, dependencies, and estimation candidate cannot provide",
          "Without engineering context, candidate would implement inappropriate practices disrupting team productivity",
          "DevOps transformation requires deep technical understanding of deployment pipelines candidate completely lacks"
        ],
        "fact_check": {
          "job_evidence": "Requirements list 'Proven track record of scaling Agile practices' and 'Experience with DevOps transformation'",
          "resume_evidence": "Resume mentions 'Managed marketing project timelines' with no Agile, Scrum, or technical methodology experience",
          "score_justification": "Required score of 80 reflects methodology as key requirement. Candidate score of 18 acknowledges absence of engineering methodology experience",
          "hidden_insights": "DevOps transformation mention suggests CI/CD pipeline expertise and infrastructure automation knowledge requirements",
          "strategic_value": "Implementing wrong methodologies could decrease engineering productivity by 40-50%. Technical context crucial for appropriate adaptation"
        }
      }
    ]
  },
  {
    "set_name": "Required Enterprise Software Platform Experience : Sarah's Marketing Coordinator at BrandBoost Inc",
    "set_score": 30,
    "set_weight": 0.3,
    "factors": [
      {
        "factor_name": "Distributed Systems Scale Experience",
        "required_score": 85,
        "candidate_score": 12,
        "score_reasoning": "Role demands experience with systems serving millions of users. Candidate's largest scope was email campaigns to 10,000 contacts. No understanding of distributed computing, scaling challenges, or high-availability architecture required for enterprise platforms.",
        "interview_questions": [
          "Describe your experience with systems handling millions of concurrent users. EVALUATION FRAMEWORK: Note immediate lack of relevant scale experience | Check if candidate understands scale complexity | Assess any high-volume project involvement | Evaluate honest acknowledgment of gap | Watch for concerning minimization of scale challenges",
          "How do you approach capacity planning for distributed systems? EVALUATION FRAMEWORK: Observe complete unfamiliarity with capacity planning | Probe for any resource planning experience | Check understanding of distributed system concepts | Note admission of technical knowledge absence | Watch for problematic overconfidence about learning",
          "What strategies have you used for system reliability at scale? EVALUATION FRAMEWORK: Listen for confusion about reliability engineering | Assess any quality or uptime interest | Check understanding of SLA/SLO concepts | Evaluate recognition of expertise gap | Note concerning claims about transferable skills"
        ],
        "tips": [
          "Candidate's '10,000 email subscribers' represents 0.01% of the scale this role manages - probe understanding of magnitude difference",
          "Distributed systems require years of hands-on experience with failures, bottlenecks, and architecture patterns candidate lacks",
          "Ask about CAP theorem, eventual consistency, or sharding to immediately reveal absence of distributed systems knowledge",
          "Enterprise scale involves complex technical trade-offs candidate cannot evaluate without foundational experience",
          "High-availability requirements mean architectural decisions have major business impact candidate isn't equipped to handle"
        ],
        "fact_check": {
          "job_evidence": "Requirements specify 'Experience building and operating systems at scale (millions of users)' and 'distributed systems architecture'",
          "resume_evidence": "Largest scale mentioned is 'Email campaigns reaching 10,000 subscribers' with no technical system experience",
          "score_justification": "Required score of 85 reflects critical scale requirement. Candidate score of 12 acknowledges complete absence of relevant scale experience",
          "hidden_insights": "Millions of users implies complex caching, database sharding, and load balancing strategies beyond candidate's comprehension",
          "strategic_value": "Scale experience gaps mean candidate cannot anticipate or prevent critical system failures affecting millions of users"
        }
      },
      {
        "factor_name": "Cloud Platform Architecture Knowledge",
        "required_score": 83,
        "candidate_score": 15,
        "score_reasoning": "Position requires AWS/cloud architecture expertise for platform decisions. Candidate's experience limited to using Google Analytics interface. Cannot evaluate cloud services, costs, or architectural patterns essential for modern platform engineering.",
        "interview_questions": [
          "Walk through your experience with AWS or other cloud platforms at enterprise scale. EVALUATION FRAMEWORK: Note absence of any cloud platform experience | Check if candidate understands cloud vs on-premise | Assess recognition of knowledge gap | Evaluate honest admission of limitations | Watch for concerning claims about quick learning",
          "How do you optimize cloud costs while maintaining performance? EVALUATION FRAMEWORK: Observe unfamiliarity with cloud cost models | Probe for any budget management experience | Check understanding of performance trade-offs | Note acknowledgment of technical gap | Watch for oversimplification of optimization",
          "Describe your approach to multi-region deployment strategies. EVALUATION FRAMEWORK: Listen for confusion about geographic distribution | Assess any global project experience | Check understanding of latency and compliance | Evaluate recognition of expertise absence | Note problematic confidence without knowledge"
        ],
        "tips": [
          "Resume shows no cloud platform experience - even AWS console access requires technical foundation candidate lacks",
          "Cloud architecture decisions involve $100K+ monthly costs candidate cannot evaluate without deep platform knowledge",
          "Ask about specific AWS services like EC2, RDS, or Lambda to surface complete unfamiliarity with cloud ecosystem",
          "Multi-region deployments require understanding of networking, data replication, and compliance candidate doesn't possess",
          "Probe understanding of cloud-native vs lift-and-shift to reveal fundamental architecture knowledge gaps"
        ],
        "fact_check": {
          "job_evidence": "Requirements include 'Deep experience with AWS or equivalent cloud platforms' and 'Cloud-native architecture design'",
          "resume_evidence": "No cloud platform experience mentioned. Technical skills absent from resume entirely",
          "score_justification": "Required score of 83 reflects cloud as core platform requirement. Candidate score of 15 represents zero cloud experience",
          "hidden_insights": "Cloud-native mention suggests containerization and Kubernetes expertise expectations beyond traditional infrastructure",
          "strategic_value": "Cloud platform decisions lock in architectural patterns for years. Lack of expertise risks costly platform mistakes"
        }
      },
      {
        "factor_name": "Performance Optimization Leadership",
        "required_score": 82,
        "candidate_score": 10,
        "score_reasoning": "Role requires leading performance optimization initiatives for complex systems. Candidate's experience with 'optimizing email open rates' provides no relevant technical performance engineering background for system optimization leadership.",
        "interview_questions": [
          "How have you diagnosed and resolved system performance bottlenecks? EVALUATION FRAMEWORK: Note complete lack of technical diagnostic experience | Check understanding of performance importance | Assess any optimization interest shown | Evaluate acknowledgment of technical gap | Watch for concerning trivializing of performance",
          "Describe your approach to performance testing and benchmarking. EVALUATION FRAMEWORK: Observe unfamiliarity with performance testing concepts | Probe for any measurement experience | Check understanding of benchmarking purpose | Note honest admission of missing skills | Watch for problematic marketing metric confusion",
          "What tools and techniques do you use for performance monitoring? EVALUATION FRAMEWORK: Listen for absence of technical monitoring knowledge | Assess any analytics tool experience | Check understanding of system vs marketing metrics | Evaluate recognition of tool gap | Note concerning confidence about learning tools"
        ],
        "tips": [
          "Performance optimization requires deep understanding of algorithms, databases, and system architecture candidate completely lacks",
          "Ask about profiling tools, APM solutions, or performance metrics to immediately reveal technical knowledge void",
          "Candidate's 'improved email open rates by 25%' has no relevance to system latency or throughput optimization",
          "Leading performance initiatives requires credibility to challenge technical solutions candidate cannot provide",
          "Database query optimization alone requires years of SQL expertise candidate doesn't possess"
        ],
        "fact_check": {
          "job_evidence": "Responsibilities include 'Lead performance optimization initiatives' and 'Establish performance benchmarks and monitoring'",
          "resume_evidence": "Only optimization experience is 'Improved email open rates by 25%' with no technical performance work",
          "score_justification": "Required score of 82 reflects performance as key technical requirement. Candidate score of 10 acknowledges zero relevant experience",
          "hidden_insights": "Performance leadership implies hands-on tuning experience with databases, caching layers, and application profiling",
          "strategic_value": "Performance directly impacts user experience and infrastructure costs. Technical gaps prevent effective optimization leadership"
        }
      },
      {
        "factor_name": "Security and Compliance Framework",
        "required_score": 80,
        "candidate_score": 20,
        "score_reasoning": "Enterprise platforms require security architecture and compliance expertise. While candidate mentions 'GDPR compliance for email lists,' this superficial exposure doesn't approach the technical security depth needed for platform engineering leadership.",
        "interview_questions": [
          "How do you implement security best practices across engineering teams? EVALUATION FRAMEWORK: Note marketing vs technical security understanding | Check any compliance project involvement | Assess recognition of security complexity | Evaluate acknowledgment of knowledge gap | Watch for dangerous security oversimplification",
          "Describe your experience with SOC2 or similar compliance frameworks. EVALUATION FRAMEWORK: Observe limited GDPR email understanding only | Probe depth of compliance knowledge | Check understanding of technical controls | Note honest admission of limitations | Watch for concerning compliance confidence",
          "How do you balance security requirements with development velocity? EVALUATION FRAMEWORK: Listen for lack of technical security trade-off experience | Assess any risk management background | Check understanding of security impact | Evaluate recognition of expertise gap | Note problematic dismissal of security importance"
        ],
        "tips": [
          "GDPR email compliance involves checking boxes while platform security requires architecture decisions candidate can't make",
          "Security frameworks demand understanding of encryption, authentication, and infrastructure candidate completely lacks",
          "Ask about OWASP top 10, security scanning, or penetration testing to reveal absence of security knowledge",
          "Platform security breaches cost millions - candidate's knowledge gaps create unacceptable risk exposure",
          "Probe understanding of basic concepts like SSL/TLS, OAuth, or API security to surface fundamental gaps"
        ],
        "fact_check": {
          "job_evidence": "Requirements mention 'Ensure platform security and compliance' with 'Experience with enterprise security frameworks'",
          "resume_evidence": "Only compliance mention is 'Ensured GDPR compliance for email marketing lists' with no technical security experience",
          "score_justification": "Required score of 80 reflects security as critical requirement. Candidate score of 20 credits minimal GDPR exposure only",
          "hidden_insights": "Enterprise security implies threat modeling, security architecture reviews, and incident response planning expertise",
          "strategic_value": "Security leadership requires technical depth to evaluate risks and implement controls. Gaps create major vulnerability exposure"
        }
      },
      {
        "factor_name": "Platform Integration Architecture",
        "required_score": 78,
        "candidate_score": 22,
        "score_reasoning": "Role demands experience with complex system integrations and API design. Candidate's 'integrated Mailchimp with HubSpot' represents basic tool connectivity, not the architectural integration expertise required for enterprise platform leadership.",
        "interview_questions": [
          "Describe your experience designing APIs for third-party integrations. EVALUATION FRAMEWORK: Note confusion between using and designing APIs | Check any integration project involvement | Assess understanding of API complexity | Evaluate honest acknowledgment of gap | Watch for concerning simplification of design",
          "How do you approach data synchronization across integrated systems? EVALUATION FRAMEWORK: Observe lack of technical synchronization knowledge | Probe for any data management experience | Check understanding of consistency challenges | Note admission of technical limitations | Watch for problematic manual process focus",
          "What patterns do you use for building scalable integration architectures? EVALUATION FRAMEWORK: Listen for absence of architectural pattern knowledge | Assess any system connection experience | Check understanding of integration complexity | Evaluate recognition of expertise gap | Note concerning tool-centric thinking"
        ],
        "tips": [
          "Marketing tool integrations use pre-built connectors while platform architecture requires designing integration patterns from scratch",
          "Ask about REST vs GraphQL, webhook patterns, or API versioning to immediately expose technical knowledge absence",
          "Enterprise integrations involve complex data transformation, error handling, and scalability candidate can't architect",
          "Integration architecture mistakes cause cascading failures across systems candidate isn't equipped to prevent",
          "Probe understanding of event-driven architecture or message queuing to reveal fundamental gaps"
        ],
        "fact_check": {
          "job_evidence": "Responsibilities include 'Design integration architecture for partner ecosystems' and 'API strategy and governance'",
          "resume_evidence": "Integration experience limited to 'Integrated Mailchimp with HubSpot for automated campaigns' using built-in connectors",
          "score_justification": "Required score of 78 reflects integration as key platform requirement. Candidate score of 22 acknowledges only basic tool connection experience",
          "hidden_insights": "Partner ecosystem integration suggests complex B2B technical integrations requiring deep API design expertise",
          "strategic_value": "Poor integration architecture limits platform growth and partner adoption. Technical gaps prevent strategic design decisions"
        }
      }
    ]
  },
  {
    "set_name": "Required Data-Driven Engineering Leadership : Sarah's Marketing Coordinator at BrandBoost Inc",
    "set_score": 35,
    "set_weight": 0.25,
    "factors": [
      {
        "factor_name": "Engineering Analytics and Metrics",
        "required_score": 82,
        "candidate_score": 28,
        "score_reasoning": "Position requires establishing engineering KPIs and data-driven decisions. While candidate uses marketing analytics, engineering metrics like deployment frequency, MTTR, and code quality require technical understanding completely absent from their background.",
        "interview_questions": [
          "What engineering metrics do you track to measure team effectiveness? EVALUATION FRAMEWORK: Note confusion between marketing and engineering metrics | Check any performance measurement experience | Assess understanding of technical KPIs | Evaluate acknowledgment of knowledge gap | Watch for concerning focus on vanity metrics",
          "How do you use DORA metrics to improve engineering performance? EVALUATION FRAMEWORK: Observe complete unfamiliarity with DORA framework | Probe for any process improvement interest | Check understanding of deployment metrics | Note honest admission of ignorance | Watch for problematic dismissal of metrics",
          "Describe building dashboards for engineering productivity insights. EVALUATION FRAMEWORK: Listen for marketing dashboard experience only | Assess any data visualization skills | Check understanding of engineering data needs | Evaluate recognition of context gap | Note concerning oversimplification of requirements"
        ],
        "tips": [
          "Marketing metrics (impressions, clicks) fundamentally differ from engineering metrics (deployment frequency, lead time) candidate doesn't understand",
          "Ask about DORA metrics, cycle time, or code coverage to immediately reveal absence of engineering measurement knowledge",
          "Engineering analytics requires understanding what metrics indicate about system health and team performance",
          "Without technical context, candidate would track wrong metrics leading to poor engineering decisions",
          "Probe knowledge of engineering tools like Datadog, New Relic, or GitHub Analytics to surface tool familiarity gaps"
        ],
        "fact_check": {
          "job_evidence": "Requirements include 'Data-driven approach to engineering management' and 'Establish KPIs and metrics for engineering excellence'",
          "resume_evidence": "Analytics experience limited to 'Analyzed campaign performance using Google Analytics' with no engineering metrics exposure",
          "score_justification": "Required score of 82 reflects metrics as core leadership requirement. Candidate score of 28 credits basic analytics without engineering context",
          "hidden_insights": "Engineering excellence KPIs likely include quality metrics, velocity tracking, and reliability measures requiring technical depth",
          "strategic_value": "Wrong metrics drive wrong behaviors. Without engineering context, candidate would optimize for inappropriate outcomes"
        }
      },
      {
        "factor_name": "Technical Talent Assessment",
        "required_score": 85,
        "candidate_score": 10,
        "score_reasoning": "Hiring senior engineers requires evaluating technical skills through system design and coding assessments. Candidate's recruiting limited to 'hiring marketing interns' without any technical evaluation capability or understanding of engineering competencies.",
        "interview_questions": [
          "How do you assess technical skills when hiring senior engineers? EVALUATION FRAMEWORK: Note complete inability to evaluate technical skills | Check any hiring experience regardless of domain | Assess understanding of technical assessment importance | Evaluate honest recognition of limitation | Watch for concerning delegation claims",
          "Describe your approach to technical interview design and calibration. EVALUATION FRAMEWORK: Observe absence of technical interview knowledge | Probe for any structured interview experience | Check understanding of calibration purpose | Note acknowledgment of expertise gap | Watch for dangerous overconfidence",
          "What signals do you look for in system design interviews? EVALUATION FRAMEWORK: Listen for confusion about system design concepts | Assess any problem-solving evaluation experience | Check understanding of architectural thinking | Evaluate admission of knowledge absence | Note problematic simplification of evaluation"
        ],
        "tips": [
          "Technical hiring requires ability to evaluate code quality, system design, and problem-solving candidate completely lacks",
          "Marketing intern selection involves personality fit while engineering hiring demands technical competency assessment",
          "Ask how they'd evaluate a candidate's approach to designing a distributed cache to reveal assessment inability",
          "Senior engineers won't respect hiring managers who can't technically evaluate their skills, causing recruiting failures",
          "Without technical assessment ability, candidate would hire poor engineers causing team performance degradation"
        ],
        "fact_check": {
          "job_evidence": "Responsibilities state 'Build and retain world-class engineering talent' requiring 'hiring and developing senior engineers'",
          "resume_evidence": "Only hiring experience is 'Participated in hiring 2 marketing interns' with no technical assessment involvement",
          "score_justification": "Required score of 85 reflects talent as critical success factor. Candidate score of 10 acknowledges zero technical evaluation experience",
          "hidden_insights": "World-class engineering talent expects technical depth in hiring managers for credible evaluation and attraction",
          "strategic_value": "Technical hiring mistakes compound over time. Each poor hire degrades team quality and delivery capacity"
        }
      },
      {
        "factor_name": "Data Platform and Infrastructure",
        "required_score": 80,
        "candidate_score": 18,
        "score_reasoning": "Role oversees data platform teams requiring understanding of data pipelines, warehousing, and analytics infrastructure. Candidate's 'Excel spreadsheet analysis' provides no relevant background for leading data engineering initiatives.",
        "interview_questions": [
          "How do you evaluate data platform architecture decisions? EVALUATION FRAMEWORK: Note confusion between spreadsheets and data platforms | Check any data project involvement | Assess understanding of scale differences | Evaluate recognition of knowledge gap | Watch for concerning trivializing of complexity",
          "Describe your experience with real-time data processing systems. EVALUATION FRAMEWORK: Observe complete unfamiliarity with streaming concepts | Probe for any real-time project interest | Check understanding of latency requirements | Note honest admission of limitations | Watch for problematic batch-only thinking",
          "What considerations guide your data warehouse technology choices? EVALUATION FRAMEWORK: Listen for lack of warehouse vs database understanding | Assess any data storage knowledge | Check comprehension of analytical workloads | Evaluate acknowledgment of expertise absence | Note dangerous cost-only focus"
        ],
        "tips": [
          "Excel analysis operates on thousands of rows while data platforms process billions - candidate lacks scale comprehension",
          "Ask about ETL vs ELT, data lakes, or streaming platforms to immediately reveal absence of data infrastructure knowledge",
          "Data platform decisions involve complex trade-offs between cost, performance, and capabilities candidate can't evaluate",
          "Leading data teams requires understanding their technical challenges and architectural decisions",
          "Without data platform knowledge, candidate would make poor technology choices costing millions in rework"
        ],
        "fact_check": {
          "job_evidence": "Organization includes 'data platform team' with responsibility for 'data infrastructure and analytics capabilities'",
          "resume_evidence": "Data experience limited to 'Created Excel reports for campaign ROI analysis' with no platform or infrastructure exposure",
          "score_justification": "Required score of 80 reflects data platform as key responsibility. Candidate score of 18 credits basic spreadsheet work only",
          "hidden_insights": "Data platform mention suggests big data technologies like Spark, Kafka, or Snowflake requiring specialized knowledge",
          "strategic_value": "Data platform mistakes impact entire organization's analytical capabilities. Technical gaps prevent strategic leadership"
        }
      },
      {
        "factor_name": "Machine Learning Operations",
        "required_score": 75,
        "candidate_score": 12,
        "score_reasoning": "Modern engineering leadership includes ML/AI initiatives requiring understanding of model deployment and operations. Candidate's background shows no exposure to machine learning concepts or the engineering challenges of productionizing AI systems.",
        "interview_questions": [
          "How do you approach MLOps and model deployment challenges? EVALUATION FRAMEWORK: Note complete unfamiliarity with MLOps terminology | Check any automation or deployment interest | Assess understanding of ML production challenges | Evaluate honest acknowledgment of gap | Watch for concerning dismissal of ML importance",
          "Describe your experience with A/B testing for ML models. EVALUATION FRAMEWORK: Observe confusion between marketing and ML testing | Probe for any experimentation background | Check understanding of statistical significance | Note admission of technical limitation | Watch for problematic marketing test equivalence",
          "What infrastructure do you provide for data science teams? EVALUATION FRAMEWORK: Listen for lack of data science support understanding | Assess any technical team support experience | Check comprehension of compute requirements | Evaluate recognition of knowledge absence | Note concerning underestimation of needs"
        ],
        "tips": [
          "ML operations requires understanding model training, deployment pipelines, and monitoring candidate completely lacks",
          "Marketing A/B tests differ fundamentally from ML model evaluation requiring statistical rigor and infrastructure",
          "Ask about model versioning, feature stores, or drift detection to surface absence of ML operational knowledge",
          "ML initiatives fail without proper engineering support and infrastructure candidate can't provide or evaluate",
          "Data science teams need specialized compute resources and tools candidate doesn't understand"
        ],
        "fact_check": {
          "job_evidence": "Responsibilities mention 'Support AI/ML initiatives' and 'Enable data science team productivity'",
          "resume_evidence": "No machine learning, AI, or data science experience mentioned anywhere in resume",
          "score_justification": "Required score of 75 reflects growing ML importance. Candidate score of 12 acknowledges complete absence of ML exposure",
          "hidden_insights": "ML support implies understanding GPU infrastructure, model serving, and experimentation platforms",
          "strategic_value": "ML capabilities increasingly differentiate platforms. Leadership gaps limit competitive AI adoption"
        }
      },
      {
        "factor_name": "Budget and Resource Planning",
        "required_score": 78,
        "candidate_score": 30,
        "score_reasoning": "Engineering leadership requires million-dollar budget management for infrastructure and headcount. While candidate managed '$50K marketing budget,' the scale and technical complexity of engineering resources demands expertise they lack.",
        "interview_questions": [
          "How do you forecast infrastructure costs for growing engineering teams? EVALUATION FRAMEWORK: Note inability to understand infrastructure components | Check any budget forecasting experience | Assess understanding of technical cost drivers | Evaluate recognition of scale difference | Watch for concerning linear thinking",
          "Describe your approach to headcount planning for engineering organizations. EVALUATION FRAMEWORK: Observe lack of engineering team structure knowledge | Probe for any workforce planning exposure | Check understanding of skill mix requirements | Note honest admission of gap | Watch for problematic marketing team analogies",
          "How do you justify ROI for technical infrastructure investments? EVALUATION FRAMEWORK: Listen for marketing ROI instead of technical value | Assess any investment case experience | Check understanding of technical debt costs | Evaluate acknowledgment of expertise gap | Note dangerous short-term thinking"
        ],
        "tips": [
          "Engineering budgets include complex cloud costs, tooling licenses, and specialized headcount candidate can't estimate",
          "$50K marketing budget represents 0.5% of typical engineering budgets requiring sophisticated planning approaches",
          "Infrastructure costs scale non-linearly with growth requiring technical understanding to forecast accurately",
          "Ask about cloud cost optimization or build vs hire decisions to reveal planning knowledge gaps",
          "Poor resource planning causes engineering productivity loss and project delays candidate isn't equipped to prevent"
        ],
        "fact_check": {
          "job_evidence": "Requirements include 'P&L responsibility for engineering' and 'Strategic resource allocation'",
          "resume_evidence": "Budget experience shows 'Managed $50,000 annual marketing budget' with no technical resource planning",
          "score_justification": "Required score of 78 reflects P&L as leadership requirement. Candidate score of 30 credits basic budget experience without scale or technical complexity",
          "hidden_insights": "P&L responsibility suggests $10M+ engineering budgets including headcount, infrastructure, and tooling investments",
          "strategic_value": "Resource allocation mistakes compound affecting delivery capacity. Scale and technical gaps create major planning risks"
        }
      }
    ]
  }
]
}]
"""