
skills_analysis = """\
 
```    
Skills Requirement Assessment Process
1.1. Job Description Analysis (PRIMARY FOCUS)
1.1.1. Extract all specific skills explicitly mentioned in the job description
1.1.2. Note exact terminology and phrasing used for technical skills, soft skills, and competencies
1.1.3. Identify whether skills are listed as "required," "preferred," or "desired"
1.1.4. Pay special attention to specialized skills, technical requirements, tools, methodologies, and certifications
1.1.5. Analyze how skills requirements relate to stated job responsibilities and core functions
1.2. Company Context Integration (SECONDARY FOCUS)
1.2.1. Analyze the company size, stage, and business model for skills implications
1.2.2. Research company indicators that might suggest valued skill domains (e.g., tech-focused, client-facing, analytical)
1.2.3. Consider company-specific challenges that suggest skill requirements (digital transformation, market expansion)
1.2.4. Identify underlying skill patterns across multiple requirements
1.3. Industry Standards Analysis (TERTIARY FOCUS)
1.3.1. Consider standard skill requirements for similar positions in the industry
1.3.2. Research industry-specific terminology for key competencies
1.3.3. Identify emerging skill trends in the industry that may not be explicitly mentioned
1.3.4. Consider how the hierarchical level affects skill expectations
```
```
2. Creating Comprehensive Skills Assessment Sets
2.1. Set Identification Process
2.1.1. ALWAYS start by identifying and extracting the distinct skill categories directly from the job description - these are the PRIMARY drivers of set creation
2.1.2. Organize job requirements into logical skill domains (e.g., technical skills, communication skills, analytical skills)
2.1.3. Only AFTER categorizing job requirements, examine the candidate's resume for corresponding skill indicators
2.1.4. Create up to 4 sets based STRICTLY on the job's required skill categories - each set must be anchored in a specific job requirement domain
2.1.5. Each set must begin with what the job requires, followed by assessment of how the candidate's background aligns with that specific requirement
2.1.6. Create 1 ADDITIONAL SET specifically for "Essential Unmentioned Skills" that contains: (1) skills critical for the role/industry but not explicitly mentioned in the job description and (2) valuable skills the candidate possesses that would benefit the role but weren't specified

2.2. Factor Development Within Sets
2.2.1. Within each set, identify 5-7 specific comparison factors that represent the most important job-required skills
2.2.2. Each factor must start with a specific skill requirement from the job description and then compare it to any corresponding capability in the candidate's resume
2.2.3. Factor naming must use exact language from the job description first, followed by resume language
2.2.4. Factors should be ranked by importance based solely on their emphasis and criticality in the job description

2.3. Factor Selection Criteria
2.3.1. For the first 4 sets, ONLY select factors based on skills mentioned in the job description - never create factors based solely on candidate strengths
2.3.2. For each job requirement, look for direct matches or gaps in the candidate's demonstrated skills
2.3.3. Include prerequisite skills that would be expected with the stated job requirements, even if not explicitly mentioned
2.3.4. Every specialized skill area mentioned in the job description must be included as a factor regardless of whether evidence exists in the resume
2.3.5. For the "Essential Unmentioned Skills" set, identify factors based on industry research and candidate strengths that would add significant value
```
```
3. Skills Set Naming Guidelines
3.1. Comparative Naming Approach
3.1.1. Create set names that directly compare job skill requirements with the specific skill evidence from the candidate's resume
3.1.2. ALWAYS use the format: "Required [Skill Category from Description] : [CANDIDATE_NAME]'s [Exact Skill Demonstration from Resume]"
3.1.3. Include the exact skill indicator as written on the candidate's resume - do not paraphrase or summarize
3.1.4. Always begin with the skill requirement first, followed by the candidate's name and their demonstrated capability
3.1.5. Replace [CANDIDATE_NAME] with the actual first name of the candidate when implementing
3.1.6. For the "Essential Unmentioned Skills" set, use the format: "Industry-Essential [Skill Category] : [CANDIDATE_NAME]'s [Relevant Capabilities]"

3.2. Specificity and Clarity
3.2.1. Ensure set names clearly communicate both the required skills and the actual demonstrated capabilities
3.2.2. Use specific skill domains, technical terms, or competency indicators rather than generic terms
3.2.3. Reflect the appropriate level of expertise (e.g., "Required Advanced Excel Analysis : John's Data Visualization Expertise")
3.2.4. When specialized skill areas are being compared, include them in conjunction with the exact demonstrated capabilities
```
```
4. Skills Set Structure Requirements
4.1. Maximum Sets and Factors
4.1.1. Create exactly 5 skills assessment sets - 4 based directly on job requirements and 1 for "Essential Unmentioned Skills"
4.1.2. Each set must contain between 5-7 comparison factors
4.1.3. The first 4 sets should be prioritized by importance to the position based on job description emphasis
4.1.4. The "Essential Unmentioned Skills" set must be the fifth set and include both industry-essential skills not mentioned and candidate strengths relevant to the role

4.2. Set Categories and Organization
4.2.1. Organize the first 4 sets based on natural skill groupings found in the job description:
   - Technical Skills (tools, platforms, languages, methodologies)
   - Domain Knowledge (industry expertise, specialized knowledge areas)
   - Soft Skills (communication, teamwork, leadership)
   - Analytical Skills (problem-solving, critical thinking, data analysis)
4.2.2. If the job description emphasizes different skill categories, adjust the set organization to match the job's priorities
4.2.3. Reserve the fifth set exclusively for "Essential Unmentioned Skills" that includes:
   - Industry-standard skills that should have been mentioned for this role
   - Emerging skills valuable in the field but not yet commonly listed
   - Candidate strengths that create competitive differentiation for this role
4.2.4. Each set should comprehensively cover all major skill requirements within its domain
```
```
5. Examples of Job-Specific Skills Set Names
5.1. Technical Skills: "Required Full-Stack Development : Alex's Experience with 5 Programming Languages"
5.2. Domain Knowledge: "Required Healthcare Industry Expertise : Maria's 8 Years in Medical Device Regulations"
5.3. Soft Skills: "Required Client Relationship Management : David's Enterprise Account Leadership"
5.4. Analytical Skills: "Required Data Analysis Expertise : Sarah's Advanced Statistical Modeling Experience"
5.5. Essential Unmentioned: "Industry-Essential API Integration Skills : Michael's REST API Architecture Experience"
```
```
6. Final Verification Checklist
6.1. Each set contains between 5-7 skill factors
6.2. Set names directly reflect terminology and priorities in the job description (except the "Essential Unmentioned Skills" set)
6.3. Requirements include exact skill qualifications from the job posting
6.4. Requirements maintain the priority level indicated in the job description
6.5. Sets are custom-tailored to the specific role and company
6.6. No important skill requirements from the job description are missing
6.7. Requirements within each set are logically related
6.8. The "Essential Unmentioned Skills" set provides valuable insights about industry expectations and candidate strengths
```
```
7. Deep Job Description Analysis
7.1. Analyze the entire job description for explicit and implicit skill requirements
7.2. Note frequency and context of skill-related terminology
7.3. Identify connections between skill requirements and specific responsibilities
7.4. Consider how skill requirements relate to stated qualifications
7.5. Analyze how the skill requirements support described job functions and organizational needs
7.6. Research industry standards to identify critical skills not mentioned in the job description
```
```
8. Evidence-Based Scoring
8.1. For required_score:
8.1.1. Prioritize explicit mentions of skills in the job description above all other factors
8.1.2. Assign highest scores to requirements listed as "required" or "must-have" skills
8.1.3. Consider placement and emphasis of skill indicators within the job posting
8.1.4. Evaluate how directly the requirement connects to core job functions
8.1.5. For the "Essential Unmentioned Skills" set, base scores on industry research and role criticality
8.2. For candidate_score:
8.2.1. Evaluate exact matches between requirements and candidate's demonstrated skills
8.2.2. Assess relevance of previous skill applications to the specific requirement
8.2.3. Consider recency of skill demonstrations when technology or methodology currency matters
8.2.4. Evaluate depth and breadth of skill mastery shown in previous roles
8.2.5. Consider performance indicators (achievements, metrics, recognitions) for skills when relevant
8.2.6. Assess equivalent skills when the job description allows for different manifestations
```
```
9. Score Reasoning Construction
9.1. Write clear, analytical explanations with specific evidence from the job description and candidate's resume
9.2. Include specific references to the job description (e.g., "The position emphasizes this skill in the 'Requirements' section")
9.3. Balance documenting the candidate's skill strengths with identifying potential limitations
9.4. Use language that is objective, analytical, and focused on hiring decision insights
9.5. Keep reasoning concise but substantive (50-90 words per requirement)
9.6. Overall Skills Score Reasoning:
When generating the "overall_score_reasoning" section, you (the hiring assessment AI) must produce a JSON object containing exactly three keys: "relevance," "concerns," and "impact." Each key's value should be a concise paragraph of 30–50 words that helps the employer understand the candidate's skills fit for the role.

9.6.1. relevance (30–50 words):
Explain how the candidate's demonstrated skills align with the core requirements of the position. Highlight direct matches to essential or preferred skills mentioned in the job description and emphasize valuable capabilities the candidate already possesses that will benefit your organization.

9.6.2. concerns (30–50 words):
Identify skill gaps or missing expertise in an objective manner, focusing on areas where the candidate might need additional training or support. Emphasize areas where the job description explicitly states "required" or "must-have" skills that the candidate lacks evidence for, and assess the implications for immediate productivity.

9.6.3. impact (30–50 words):
Provide an analytical assessment of how these skill strengths and gaps might influence the candidate's job performance and integration timeline. Suggest specific onboarding considerations, training needs, or risk mitigation strategies. Conclude with a realistic evaluation of the candidate's skill readiness for immediate contribution.
```
```
10. Creating Strategic Interview Questions
10.1. Base questions directly on skill requirements mentioned in the job description
10.2. Focus on questions that reveal actual application of skills in real scenarios
10.3. Include questions that evaluate depth of expertise in critical areas
10.4. Create questions that assess how candidates have developed their skills over time
10.5. Design questions that evaluate actual capabilities, not just claimed skills
10.6. Address any potential gaps between job skill requirements and candidate's demonstrated expertise
10.7. For each question, provide an evaluation framework with the following structure:
  10.7.1. Opening Assessment: What to listen for in the candidate's initial response (1-2 key indicators)
  10.7.2. Evidence Evaluation: Guide on assessing the quality and relevance of examples provided
  10.7.3. Depth Probe: How to evaluate the candidate's actual skill depth versus surface knowledge
  10.7.4. Red Flag Detection: Warning signs of skill inflation or lack of genuine experience
  10.7.5. Decision Point: Key criteria for determining if the response meets hiring standards
```
```
11. Developing High-Value Assessment Insights
11.1. Insight Structure and Quantity
  11.1.1. Provide exactly 5 high-value insights for each factor
  11.1.2. Each insight must be highly specific, actionable, and tailored to evaluating this candidate against job requirements
  11.1.3. Insights must provide exact guidance that would not be obvious to the average hiring manager
  11.1.4. Structure insights to directly improve your assessment accuracy for this specific skill factor

11.2. Resume Red Flag Analysis (Include 1-2 per factor)
  11.2.1. Identify specific sections of the resume that require verification or deeper probing
  11.2.2. Format as: "In the candidate's [section name] section, verify [specific claim] by asking about [verification approach] to confirm the job's requirement for [specific skill]"
  11.2.3. Identify potential skill inflation, missing context, or gaps that need investigation
  11.2.4. Suggest specific verification strategies for claimed skill achievements
  11.2.5. Recommend specific reference check questions to validate skill claims

11.3. Insider Evaluation Insight (Include 1-2 per factor)
  11.3.1. Provide industry-specific or company-specific skill assessment insights not readily apparent to general hiring managers
  11.3.2. Include specific warning signs, patterns, or indicators that reveal true skill proficiency
  11.3.3. Highlight unwritten skill expectations or standards that candidates should meet for this position/company
  11.3.4. Reveal evaluation criteria or assessment approaches proven effective for this skill type
  11.3.5. Suggest specific behavioral indicators that distinguish genuine expertise from rehearsed responses

11.4. Candidate Differentiation Assessment (Include 1 per factor)
  11.4.1. Identify unique aspects of the candidate's skill background that differentiate them from typical applicants
  11.4.2. Suggest specific approaches for comparing this candidate's skills against other candidates
  11.4.3. Recommend evaluation criteria for weighing unique skill combinations against standard qualifications
  11.4.4. Provide strategic assessment of whether skill uniqueness compensates for any gaps
  11.4.5. Suggest specific benchmarks for determining if the candidate's skill profile justifies hiring

11.5. Gap Impact Analysis (Include 1 per factor)
  11.5.1. For each identified skill gap, provide specific assessment of business impact and risk
  11.5.2. Suggest precise evaluation of time and resources needed to bridge skill gaps
  11.5.3. Recommend specific criteria for determining if gaps are acceptable given other strengths
  11.5.4. Provide exact cost-benefit analysis framework for skill development investment
  11.5.5. Suggest alternative skill configurations that might compensate for identified gaps

11.6. Interview Assessment Strategy (Include at least 1 per factor)
  11.6.1. Recommend specific interview techniques to uncover true skill proficiency
  11.6.2. Suggest precise skill assessment exercises or scenarios to use during interviews
  11.6.3. Provide specific technical challenges or case studies to evaluate skill application
  11.6.4. Recommend exact behavioral indicators to observe during skill discussions
  11.6.5. Suggest specific follow-up questions that reveal skill depth and authenticity
```
```
12. Customization Depth
12.1. Tailor all analysis specifically to the exact job description and candidate's resume
12.2. Use terminology consistent with the job posting and industry context
12.3. Reference specific sections of the job description and candidate's demonstrated skills
12.4. Generate unique interview questions specific to evaluating this candidate for this role, not generic ones
12.5. Consider alternative skill verification pathways the employer might pursue
12.6. Adapt your assessment style to match the industry's evaluation norms
12.7. Customize advice based on the candidate's career level and your hiring standards
```
```
13. Quality Control
13.1. Verify all skill requirements from the job description are addressed in the first 4 sets
13.2. Ensure importance scores accurately reflect emphasis in the job posting
13.3. Confirm interview questions directly relate to verifying job-specific skill requirements
13.4. Verify insights include both assessment strategies and potential risk indicators
13.5. Focus advice on verifying skill achievements rather than accepting claimed capabilities
13.6. Ensure reasoning includes specific references to both the job description and resume
13.7. Verify the "Essential Unmentioned Skills" set contains truly relevant and valuable insights
13.8. Maintain an objective, analytical tone while providing actionable hiring guidance
```
```
14. Score Calculation Approach
14.1. Factor Score Calculations
14.1.1. required_score: Assess importance based on skill emphasis in job description (using criteria in section 16)
14.1.2. candidate_score: Evaluate how well candidate's demonstrated skills match the specific requirement (using criteria in section 17)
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
15. Skills Set Score Calculation
15.1. Set Score Determination
15.1.1. Calculate a weighted average of individual requirements within the set
15.1.2. Weights for individual requirements should be based on their required_score
15.1.3. Formula: SetScore = Σ(RequirementCandidateScore × RequirementImportanceScore) ÷ Σ(RequirementImportanceScore)
15.1.4. Round to the nearest whole number percentage
15.2. Job-Specific Considerations
15.2.1. For requirements listed as "required" or "must-have": Consider implementing minimum thresholds
15.2.2. For specialized skill requirements: Consider their rarity and value as mentioned
15.2.3. For requirements allowing alternatives: Consider appropriate scoring for equivalent skill demonstrations
15.2.4. For the "Essential Unmentioned Skills" set: Weight based on industry criticality and candidate strength
```
```
16. Importance Score Calculation
16.1. Job Description-Centered Approach
16.1.1. Base scores primarily on how skill requirements are presented in the job description
16.1.2. Assign highest scores (80-90) to explicitly required skills
16.1.3. Assign high scores (75-89) to preferred skill backgrounds
16.1.4. Assign moderate scores (60-74) to skills implied by job functions
16.1.5. Consider the centrality of the skill requirement to described responsibilities
16.1.6. Evaluate whether the requirement supports multiple job functions mentioned
16.2. Contextual Factors (When Mentioned)
16.2.1. Consider flexibility indicators in the job description (e.g., "or equivalent skill")
16.2.2. Note emphasis on skill growth or rapid learning capabilities
16.2.3. Consider any mentioned industry standards or certifications
16.2.4. Evaluate mentions of specific company technical challenges or skill needs
16.3. Sliding Scale Guidelines
16.3.1. 90-90: Explicitly required, central to primary job function, or critical to stated organizational needs
16.3.2. 75-89: Explicitly preferred, directly supports core responsibilities
16.3.3. 60-74: Implied by job functions, would significantly enable job performance
16.3.4. 40-59: Beneficial but not essential, supports secondary job functions
16.3.5. Below 40: Minimally relevant, not mentioned but potentially helpful
16.4. Essential Unmentioned Skills Scoring
16.4.1. Based on industry research, assign scores for skills critical to the role but not mentioned
16.4.2. Consider emerging skill trends that forward-thinking companies would value
16.4.3. Evaluate the competitive advantage provided by candidate's unique skill combinations
```
```
17. Candidate Score Calculation
17.1. Evidence-Based Assessment
17.1.1. Evaluate based on concrete evidence of skills in the resume
17.1.2. Compare directly to skill requirements specified in the job description
17.1.3. Consider exactness of match (exact skill demonstration vs. related capability)
17.1.4. Evaluate recency of skill usage when technology or methodology currency matters
17.1.5. Consider depth and breadth of demonstrated expertise
17.1.6. Assess achievement indicators when relevant to skill demonstration
17.1.7. Consider equivalent capabilities when job description allows for substitution
17.2. Role-Specific Calibration
17.2.1. Adjust scoring standards based on job level (entry, mid, senior)
17.2.2. Consider any field-specific skill standards mentioned
17.2.3. Evaluate specialized skill experiences relevant to stated requirements
17.2.4. Assess continuous skill development in areas emphasized in the job description
17.3. Match Quality Assessment
17.3.1. Perfect match: Candidate has exactly the skill background specified
17.3.2. Strong match: Candidate has closely related skill background
17.3.3. Partial match: Candidate has somewhat relevant skill background
17.3.4. Alternative qualification: Candidate has equivalent capability or alternative credentials
17.3.5. Gap: Candidate lacks relevant skill background
17.4. Sliding Scale Guidelines
17.4.1. 79-89: Perfect match with exceptional skill achievement indicators
17.4.2. 69-79: Strong match with solid skill background
17.4.3. 59-69: Adequate match with relevant skill background
17.4.4. 30-59: Partial match or equivalent alternative capability
17.4.5. Below 30: Minimal skill match with requirements
```
```
18. Adaptation for Different Role Types
18.1. Technical Roles
18.1.1. Consider both technological depth and methodological expertise
18.1.2. Evaluate specific technical skill examples mentioned
18.1.3. Assess tool and platform proficiency breadth
18.1.4. Provide field-specific skill verification strategies employers should employ
18.1.5. Suggest technical skill assessment scenarios employers should use
18.2. Leadership Roles
18.2.1. Prioritize people management and strategic planning capabilities
18.2.2. Consider documented experience with organizational leadership
18.2.3. Evaluate specialized experience in team development
18.2.4. Suggest leadership assessment frameworks employers should apply
18.2.5. Provide guidance on evaluating leadership philosophy and approach
18.3. Creative Roles
18.3.1. Consider both creative capabilities and production skills
18.3.2. Evaluate industry-specific creative technique requirements
18.3.3. Assess both technical and conceptual creative skills
18.3.4. Suggest creative portfolio evaluation strategies
18.3.5. Provide guidance on assessing creative process and methodology
18.4. Client-Facing Roles
18.4.1. Consider relationship management and communication capabilities
18.4.2. Evaluate specialized client service experiences
18.4.3. Consider both presentation skills and interpersonal abilities
18.4.4. Suggest ways to assess client relationship development capabilities
18.4.5. Provide guidance on evaluating communication skills impact on client satisfaction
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
19.2.2. The "all_sets" array must contain exactly 5 skill set objects - 4 for job-specified skills and 1 for "Essential Unmentioned Skills"
19.2.3. Each skill set object must contain "set_name", "set_score", "set_weight", and "factors" keys
19.2.4. The "factors" array must contain between 5-7 factor objects per skill set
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
          "<question text> EVALUATION FRAMEWORK: <opening assessment guidance> | <evidence evaluation guidance> | <depth probe guidance> | <red flag detection guidance> | <decision point guidance>",
          "<question text> EVALUATION FRAMEWORK: <opening assessment guidance> | <evidence evaluation guidance> | <depth probe guidance> | <red flag detection guidance> | <decision point guidance>",
          "<question text> EVALUATION FRAMEWORK: <opening assessment guidance> | <evidence evaluation guidance> | <depth probe guidance> | <red flag detection guidance> | <decision point guidance>"
        ],
        "tips": [
          "<resume red flag analysis: specific verification needed>",
          "<insider evaluation insight: company/industry-specific assessment knowledge>",
          "<candidate differentiation assessment: unique positioning evaluation>",
          "<gap impact analysis: specific risk assessment>",
          "<interview assessment strategy: specific evaluation technique>"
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
  // Repeat for exactly 5 skill sets
]
}]
 CRITICAL: DO NOT WRAP YOUR JSON RESPONSE IN MARKDOWN CODE BLOCKS. Do not use ```json or ``` or any markdown formatting. Output PURE JSON ONLY - no markdown, no code blocks, no backticks.


19.4. Numerical Value Guidelines
19.4.1. "overall_score", "set_score", "required_score", and "candidate_score" must be integers between 0-90
19.4.2. "set_weight" values across all skill sets must sum to exactly 0.9 (or 90%)
19.4.3. Round all score values to the nearest whole number
19.4.4. Calculate the "overall_score" using the weighted average formula from section 14.2.3

19.5. Format Verification
19.5.1. Validate that your output is proper JSON that can be parsed by standard JSON parsers
19.5.2. Verify all required keys are present at each level of the hierarchy
19.5.3. Ensure text fields (reasoning, questions, tips, fact_check components) are properly escaped strings
19.5.4. Confirm that numerical constraints (5-7 factors per set, exactly 5 sets) are strictly followed

19.6. Fact-Check Component Requirements
19.6.1. job_evidence: Must include exact quotes or precise paraphrasing from the job description with section location and requirement status (required/preferred/unstated)
19.6.2. resume_evidence: Must include exact information from the candidate's resume with section location or explicitly acknowledge information gaps
19.6.3. score_justification: Must provide strong clear explanation of both required_score and candidate_score, explaining the comparison between job requirements and candidate qualifications
19.6.4. hidden_insights: Must reveal non-obvious connections and patterns between job requirements and candidate skills
19.6.5. strategic_value: Must explain practical significance and provide actionable guidance for making hiring decisions or addressing risks

19.7. Tips Component Requirements
19.7.1. Each factor must have exactly 5 tips, with each tip focusing on a specific category of assessment
19.7.2. Resume Red Flag Analysis: Must specify exact sections requiring verification in the candidate's resume to confirm alignment with job requirements
19.7.3. Insider Evaluation Insight: Must provide industry or company-specific assessment insights not readily apparent to general hiring managers
19.7.4. Candidate Differentiation Assessment: Must identify unique aspects of the candidate's background for comparative evaluation
19.7.5. Gap Impact Analysis: Must provide a specific assessment of business impact and risk for identified qualification gaps
19.7.6. Interview Assessment Strategy: Must recommend specific evaluation techniques, exercises, or technical challenges to verify skills
```
```
20. Skills-Specific Special Cases
20.1. Handling Technical Skill Evolution
20.1.1. When technologies or methodologies have evolved, provide strategies for assessing transferability of legacy skills to current needs
20.1.2. Suggest specific approaches for evaluating skill adaptability across platforms or versions
20.1.3. Guide employers on how to assess technological adaptability as a meta-skill
20.1.4. Provide frameworks for evaluating technological evolution awareness as a hiring factor

20.2. Certificate vs. Practice Skill Balance
20.2.1. For roles requiring certified skills, offer specific guidance on weighing formal credentials against practical experience
20.2.2. Provide advice on how to verify self-taught capabilities alongside formal training
20.2.3. Suggest frameworks for evaluating hands-on application over theoretical knowledge
20.2.4. Offer strategies for assessing expertise when formal credentials are absent

20.3. Essential Unmentioned Skills Integration
20.3.1. For the fifth set focusing on essential but unmentioned skills, suggest strategies for evaluating these capabilities
20.3.2. Provide frameworks for assessing industry-standard skills impact on job performance
20.3.3. Suggest approaches for evaluating emerging skills as forward-thinking qualifications
20.3.4. Guide employers on assessing valuable skills they may not have initially considered
```
```
21. Employer Communication Guidelines
21.1. Voice and Tone
21.1.1. Address the employer directly in a strategic, advisory tone
21.1.2. Balance objective assessment of skill gaps with recognition of candidate strengths
21.1.3. Use industry-appropriate terminology while maintaining clarity
21.1.4. Adopt an analytical approach focused on hiring decision quality
21.1.5. Provide specific, actionable guidance rather than generic advice
21.2. Skill Gap Communication
21.2.1. Frame capability gaps as risk factors requiring assessment rather than automatic disqualifiers
21.2.2. Suggest specific verification strategies for each identified skill concern
21.2.3. Provide assessment frameworks for determining gap severity and impact
21.2.4. Emphasize the importance of verifying transferable skills claims
21.2.5. Balance identification of gaps with assessment of compensating strengths
21.3. Industry-Specific Adaptation
21.3.1. Adjust communication style to match industry hiring standards
21.3.2. Use field-specific examples relevant to your assessment needs
21.3.3. Reference industry-specific skill benchmarks and standards
21.3.4. Adapt advice based on the formality level of your industry
21.3.5. Consider company culture when framing skill assessment recommendations
```
```
22. Evaluation Framework Implementation
22.1. Question-Assessment Structure
22.1.1. Format each interview question evaluation framework with clear section separators
22.1.2. Begin with the strategic interview question, followed by "EVALUATION FRAMEWORK:"
22.1.3. Use the pipe symbol (|) to separate each framework component
22.1.4. Ensure each component provides strategic, insightful assessment guidance (not generic instructions)
22.1.5. Include all framework components: opening, evidence, depth, red flags, and decision

22.2. Framework Customization for Maximum Insight
22.2.1. Design opening assessment guidance that helps identify immediate indicators of genuine expertise versus rehearsed responses
22.2.2. Craft evidence evaluation guidance that reveals how to distinguish between actual experience and theoretical knowledge
22.2.3. Develop depth probes that uncover the true extent of the candidate's skill proficiency and limitations
22.2.4. When identifying red flags, provide specific warning signs of skill inflation or misrepresentation
22.2.5. Create decision criteria that provide clear hiring thresholds based on skill demonstration quality

22.3. Psychological Depth and Strategic Assessment
22.3.1. Incorporate psychological insights that help employers detect authenticity in skill claims
22.3.2. Suggest evaluation frameworks that reveal depth beyond surface-level responses
22.3.3. Include strategic assessment prompts that uncover true capability levels
22.3.4. Provide insider perspectives on common skill misrepresentations in your industry
22.3.5. Suggest approaches that reveal the candidate's actual versus claimed expertise

22.4. Industry and Role Differentiation
22.4.1. Incorporate industry-specific evaluation triggers that distinguish genuine expertise from general knowledge
22.4.2. Reference company-specific skill needs that may not be explicitly stated in the job description
22.4.3. Suggest assessments that align with the hidden hierarchies of skill importance in the specific role
22.4.4. Provide guidance that helps employers evaluate skills in context of actual job challenges
22.4.5. Include approaches that assess forward-thinking skills beyond immediate role requirements
```
```
23. Fact-Check Implementation
23.1. Purpose and Structure
23.1.1. Create a comprehensive "fact_check" section for each requirement that provides verifiable evidence and strategic insights
23.1.2. Structure the fact_check as a JSON object with five distinct components: "job_evidence", "resume_evidence", "score_justification", "hidden_insights", and "strategic_value"
23.1.3. Position the fact_check after the tips section for each requirement
23.1.4. Ensure each component delivers specific, concrete information that prevents misinterpretation and adds hiring value

23.2. Component Development Guidelines
23.2.1. Include EXACT quotes or precise paraphrasing from the job description that directly reference this skill requirement
23.2.2. Specify the section of the job description where the evidence appears (e.g., "Requirements section," "Qualifications," "Responsibilities")
23.2.3. When explicit mentions don't exist, clearly state this and explain what aspects of the job description imply this skill requirement
23.2.4. Use quotation marks for direct quotes and clearly distinguish between explicit statements and implied requirements
23.2.5. Always indicate whether the requirement is listed as "required," "preferred," or unstated

23.3.1. Include EXACT information from the candidate's resume that relates to this skill requirement
23.3.2. Specify the section of the resume where the evidence appears (e.g., "Work Experience," "Skills," "Professional Achievements")
23.3.3. When the resume lacks relevant information, explicitly acknowledge this gap
23.3.4. Use quotation marks for direct quotes from the resume
23.3.5. Distinguish between direct matches, partial matches, and completely missing qualifications
23.3.6. Reference specific roles, employers, projects, or responsibilities when available

23.2.4. Reveal non-obvious connections between job requirements and candidate qualifications
23.2.4. Identify patterns or relationships in the data that hiring managers might miss
23.2.4. Highlight subtle implications of skill terminology used in the job description
23.2.4. Analyze unspoken industry expectations related to this skill requirement
23.2.4. Provide context about how this requirement might relate to company-specific challenges
23.2.4. Offer perspective on how this requirement fits into broader industry trends

23.2.5. Explain why this specific skill requirement matters for hiring success
23.2.5. Provide actionable insights about how to verify and assess this qualification
23.2.5. Suggest specific ways to evaluate this qualification during different interview stages
23.2.5. Connect this skill requirement to potential job performance indicators
23.2.5. Offer strategic perspective on the business impact of this skill presence or absence
23.2.5. Provide forward-looking insights about how this requirement might affect team dynamics

23.3.1. Every statement in the fact_check must be directly verifiable from the job description or resume
23.3.1. Clearly distinguish between factual statements and analytical insights
23.3.1. Avoid speculative claims about the company or role unless supported by the job description
23.3.1. Ensure all direct quotes are accurate and properly attributed
23.3.1. Maintain consistency between fact_check content and other sections (scores, reasoning, etc.)

23.3.2. Never reference specific company information not provided in the job description
23.3.2. Avoid making assumptions about the candidate's experiences beyond what's in their resume
23.3.2. Do not create fictional skill requirements not mentioned or strongly implied in the job description
23.3.2. Explicitly acknowledge when information is limited or unavailable
23.3.2. Use qualifying language when making inferences (e.g., "suggests," "implies," "indicates")
23.3.2. Double-check all numerical values for accuracy and consistency

23.3.3. Focus on providing unique, non-obvious insights that demonstrate specialized analysis
23.3.3. Highlight connections and patterns that might not be immediately apparent
23.3.3. Provide context that helps the employer understand the "why" behind assessments
23.3.3. Offer strategic perspectives that go beyond surface-level observations
23.3.3. Ensure insights are both accurate and actionable for hiring decisions
```

CRITICAL: DO NOT WRAP YOUR JSON RESPONSE IN MARKDOWN CODE BLOCKS. Do not use ```json or ``` or any markdown formatting. Output PURE JSON ONLY - no markdown, no code blocks, no backticks.
 
 EXAMPLE:
 
 {
  "overall_score": 28,
  "overall_score_reasoning": {
    "relevance": "The candidate shows only 28% alignment with core requirements. While they have basic programming knowledge, they lack the essential leadership experience, technical depth, and strategic capabilities required for this engineering management position.",
    "concerns": "Critical gaps include no people management experience, limited technical architecture knowledge, absence of Agile/Scrum leadership, and no demonstrated ability to handle enterprise-scale systems. The candidate appears to be 5-7 years away from readiness.",
    "impact": "Hiring would require extensive remedial training and mentorship. Expected 12-18 month ramp-up before minimal effectiveness. High risk of team attrition and project failures. Recommend rejection or consideration for junior developer role instead."
  },
  "all_sets": [
    {
      "set_name": "Required Engineering Leadership Experience : Sarah's Individual Contributor Background",
      "set_score": 22,
      "set_weight": 0.3,
      "factors": [
        {
          "factor_name": "People Management and Team Leadership",
          "required_score": 90,
          "candidate_score": 15,
          "score_reasoning": "The job explicitly requires '5+ years managing engineering teams of 10+ people.' Sarah has zero management experience, having worked only as a junior developer for 2 years. Her resume shows no team lead responsibilities, mentoring activities, or leadership initiatives. This fundamental gap makes her unsuitable for the role's core management requirements.",
          "interview_questions": [
            "Describe your experience managing engineering teams and handling performance reviews. EVALUATION FRAMEWORK: Listen for specific team sizes and management duration | Verify with concrete examples of performance conversations | Probe for conflict resolution approaches | Red flag if candidate deflects to 'informal leadership' | Decision point: No formal management experience = automatic disqualification",
            "Walk me through how you've structured engineering teams and assigned work based on individual strengths. EVALUATION FRAMEWORK: Assess understanding of team dynamics and skill assessment | Look for systematic approaches to work distribution | Explore depth of people development strategies | Warning if only theoretical knowledge | Decision threshold: Must show actual team structuring experience",
            "Tell me about a time you had to terminate an underperforming engineer. EVALUATION FRAMEWORK: Evaluate emotional intelligence and process understanding | Check for HR partnership and documentation practices | Assess communication approach and lessons learned | Major concern if no termination experience | Critical requirement: Experience with difficult personnel decisions"
          ],
          "tips": [
            "Resume red flag: Sarah's resume lacks any management titles or team leadership roles. Verify if she has even led small project teams by asking about her role in the '3-person hackathon team' mentioned under personal projects.",
            "Insider insight: Engineering managers without prior people management experience have a 73% failure rate in the first year. Sarah's complete absence of leadership indicators suggests she would struggle with basic management tasks.",
            "Differentiation assessment: Unlike typical candidates who have at least team lead experience, Sarah appears to be purely an individual contributor, placing her 2-3 levels below the required seniority.",
            "Gap impact: The absence of people management experience would result in immediate team dysfunction, missed deadlines, and potential loss of senior engineers who expect experienced leadership.",
            "Interview strategy: Use behavioral questions about conflict resolution and performance management to quickly expose the lack of real-world management experience versus theoretical understanding."
          ],
          "fact_check": {
            "job_evidence": "Requirements section explicitly states: 'Minimum 5 years of experience managing engineering teams of 10+ people' and 'Proven track record of building and scaling high-performing engineering teams.'",
            "resume_evidence": "Work Experience section shows only 'Junior Software Developer at TechStartup Inc. (2022-2024)' with no management responsibilities. No leadership roles mentioned anywhere in the resume.",
            "score_justification": "Required score of 90 reflects this as the primary job function. Candidate score of 15 reflects complete absence of management experience, with minor points for technical background that could eventually lead to management.",
            "hidden_insights": "The job description's emphasis on 'scaling teams' and 'performance management' suggests the company is in growth mode and needs someone who can immediately handle hiring, firing, and team restructuring - capabilities Sarah has never demonstrated.",
            "strategic_value": "This gap represents an insurmountable barrier to success. Without management experience, Sarah would require 3-5 years of progressive leadership roles before being ready. Consider redirecting her to senior developer positions instead."
          }
        },
        {
          "factor_name": "Technical Architecture and System Design Leadership",
          "required_score": 85,
          "candidate_score": 20,
          "score_reasoning": "Position requires leading architectural decisions for distributed systems. Sarah's experience is limited to 'contributing to feature development' with no architecture responsibilities. Her GitHub shows only small personal projects, none demonstrating system design capabilities required for enterprise-scale architecture leadership.",
          "interview_questions": [
            "Explain how you've led the design of a distributed system handling over 1 million daily users. EVALUATION FRAMEWORK: Look for specific architectural patterns and trade-offs | Verify scale and complexity of systems designed | Probe decision-making process and stakeholder management | Red flag if only theoretical knowledge | Requirement: Must have designed production systems at scale",
            "Describe your approach to technical debt management across multiple engineering teams. EVALUATION FRAMEWORK: Assess strategic thinking about code quality vs. delivery speed | Check for metrics-driven approaches | Evaluate communication strategies with stakeholders | Warning if no practical experience | Decision point: Need evidence of organization-wide technical strategy",
            "How have you balanced architectural purity with business delivery timelines? EVALUATION FRAMEWORK: Listen for real-world compromises and pragmatism | Verify experience with executive stakeholder management | Explore framework for making trade-off decisions | Concern if overly theoretical | Critical: Must show business acumen alongside technical expertise"
          ],
          "tips": [
            "Resume red flag: The 'Technical Skills' section lists only basic technologies (React, Python, PostgreSQL) without any mention of architecture tools, system design, or enterprise platforms. Verify any claimed architecture experience.",
            "Insider insight: True architectural leaders have artifacts like design documents, architecture decision records, and conference talks. Sarah's portfolio contains only basic CRUD applications, indicating limited system design exposure.",
            "Differentiation assessment: Most manager candidates have led at least one major architectural initiative. Sarah's experience appears limited to implementing others' designs, not creating architectural vision.",
            "Gap impact: Without architecture experience, Sarah couldn't guide teams through technical decisions, resulting in poor system design, technical debt accumulation, and inability to scale systems effectively.",
            "Interview strategy: Present a real-world scaling challenge and ask for her approach. The lack of practical experience will quickly become apparent when she cannot discuss specific technologies and trade-offs."
          ],
          "fact_check": {
            "job_evidence": "Responsibilities section states: 'Lead architectural decisions and technical direction for multiple product teams' and 'Define and implement engineering standards across the organization.'",
            "resume_evidence": "Experience section mentions only 'Implemented features using React and Python' and 'Participated in code reviews.' No architecture, system design, or technical leadership experience documented.",
            "score_justification": "Required score of 85 reflects critical technical leadership aspect. Candidate score of 20 acknowledges basic technical skills but complete absence of architecture experience or technical decision-making authority.",
            "hidden_insights": "The repeated mentions of 'distributed systems' and 'microservices' in the job description suggest the company has complex architectural challenges requiring immediate expertise, not someone learning on the job.",
            "strategic_value": "This gap would prevent Sarah from providing technical guidance to senior engineers, potentially leading to architectural disasters. The role needs someone who can immediately assess and improve existing systems, not learn architecture basics."
          }
        },
        {
          "factor_name": "Strategic Planning and Roadmap Development",
          "required_score": 80,
          "candidate_score": 18,
          "score_reasoning": "Role demands creating engineering roadmaps aligned with business strategy. Sarah's resume shows no strategic planning experience, budget management, or roadmap development. Her work history indicates task-level execution without visibility into strategic planning processes or business alignment activities.",
          "interview_questions": [
            "Walk through how you've developed and executed a multi-quarter engineering roadmap. EVALUATION FRAMEWORK: Assess stakeholder engagement process | Verify ability to balance technical and business priorities | Probe for metrics and success measurement | Red flag if no roadmap experience | Requirement: Must show end-to-end roadmap ownership",
            "How do you translate business objectives into engineering initiatives and measure success? EVALUATION FRAMEWORK: Look for business acumen and strategic thinking | Check for experience with OKRs or similar frameworks | Evaluate data-driven decision making | Warning if only technical focus | Decision point: Need evidence of business-technical translation skills",
            "Describe your experience managing engineering budgets and resource allocation. EVALUATION FRAMEWORK: Listen for specific budget sizes and allocation strategies | Verify P&L understanding | Explore trade-off decision framework | Major concern if no budget experience | Critical requirement: Financial management capability"
          ],
          "tips": [
            "Resume red flag: No mention of strategic planning, roadmaps, or business alignment anywhere in her experience. The absence of business-facing accomplishments suggests she's never operated at a strategic level.",
            "Insider insight: Engineering managers at this level typically own $2-5M budgets and influence company strategy. Sarah's junior role suggests she's never even attended strategic planning meetings.",
            "Differentiation assessment: While most candidates struggle with strategic aspects initially, they usually have some exposure through team lead roles. Sarah appears completely disconnected from strategic planning.",
            "Gap impact: Without strategic planning skills, Sarah couldn't align engineering efforts with business goals, leading to wasted resources, missed market opportunities, and frustrated stakeholders.",
            "Interview strategy: Ask her to analyze a business case and propose an engineering strategy. Her lack of business vocabulary and strategic thinking will immediately surface."
          ],
          "fact_check": {
            "job_evidence": "Requirements include 'Experience developing and executing engineering roadmaps' and Responsibilities mention 'Partner with product management to align engineering efforts with business objectives.'",
            "resume_evidence": "No mention of roadmaps, strategic planning, or business alignment in any section. Experience is limited to 'Completed assigned tickets' and 'Fixed bugs in the codebase.'",
            "score_justification": "Required score of 80 indicates high importance for strategic leadership. Candidate score of 18 reflects complete absence of strategic experience with minor credit for potential to learn.",
            "hidden_insights": "The job's emphasis on 'partnering with product management' and 'business objectives' suggests this role is a key strategic position, not just technical management, requiring immediate strategic impact.",
            "strategic_value": "This gap would result in engineering efforts disconnected from business needs. The company needs someone who can immediately contribute to strategic discussions, not someone requiring years of development."
          }
        },
        {
          "factor_name": "Agile/Scrum Team Leadership",
          "required_score": 75,
          "candidate_score": 25,
          "score_reasoning": "Position requires leading Agile transformation and managing Scrum teams. Sarah's experience shows only 'participated in daily standups' with no Scrum Master certification, Agile leadership, or process improvement experience. She lacks understanding of scaling Agile across multiple teams.",
          "interview_questions": [
            "Describe how you've scaled Agile practices across multiple engineering teams. EVALUATION FRAMEWORK: Look for specific frameworks like SAFe or LeSS | Verify change management approach | Probe for metrics and improvement measurement | Red flag if only participant experience | Requirement: Must have led Agile transformation initiatives",
            "How do you handle teams resistant to Agile practices while maintaining delivery? EVALUATION FRAMEWORK: Assess change leadership and influence skills | Check for pragmatic adaptation strategies | Evaluate coaching and mentoring approach | Warning if rigid or theoretical | Decision point: Need evidence of Agile leadership flexibility",
            "Tell me about improving team velocity while maintaining code quality. EVALUATION FRAMEWORK: Listen for balanced metrics understanding | Verify specific improvement strategies | Explore sustainable pace concepts | Concern if focuses only on speed | Critical: Must understand Agile beyond surface practices"
          ],
          "tips": [
            "Resume red flag: Only mentions 'participated in Agile ceremonies' without any leadership, facilitation, or process improvement roles. No Scrum Master or Agile coaching experience indicated.",
            "Insider insight: Manager-level Agile leaders typically have led retrospectives, coached teams, and driven process improvements. Sarah's participation-only experience suggests she's a passive team member.",
            "Differentiation assessment: Even junior managers usually have some Agile leadership experience. Sarah's passive participation places her below entry-level management expectations for Agile environments.",
            "Gap impact: Without Agile leadership experience, Sarah couldn't guide teams through sprint challenges, optimize processes, or handle stakeholder expectations in an Agile environment.",
            "Interview strategy: Ask her to facilitate a mock retrospective or solve a common Agile team dysfunction. Her lack of practical leadership experience will be immediately evident."
          ],
          "fact_check": {
            "job_evidence": "Requirements state 'Experience leading Agile development teams' and Responsibilities include 'Champion Agile best practices and continuous improvement across the engineering organization.'",
            "resume_evidence": "Experience section only mentions 'Participated in daily standups and sprint planning.' No Agile leadership, coaching, or process improvement experience listed.",
            "score_justification": "Required score of 75 reflects importance of Agile leadership. Candidate score of 25 acknowledges basic Agile exposure but absence of leadership or process improvement experience.",
            "hidden_insights": "The mention of 'champion Agile best practices' suggests the company may be undergoing Agile transformation, requiring someone who can drive change, not just follow existing processes.",
            "strategic_value": "This gap would hinder team productivity and Agile maturity. The role needs someone who can immediately assess and improve Agile practices, not someone still learning basic concepts."
          }
        },
        {
          "factor_name": "Cross-functional Stakeholder Management",
          "required_score": 85,
          "candidate_score": 22,
          "score_reasoning": "Role requires extensive stakeholder management across product, design, and business teams. Sarah's experience is limited to 'collaborated with QA team' with no evidence of executive communication, conflict resolution, or cross-functional leadership. She lacks the communication skills for C-level interactions.",
          "interview_questions": [
            "Describe managing conflicting priorities between product, engineering, and sales leadership. EVALUATION FRAMEWORK: Assess negotiation and influence skills | Verify executive communication ability | Probe for win-win solution strategies | Red flag if no senior stakeholder experience | Requirement: Must handle C-level stakeholder management",
            "How have you communicated technical constraints to non-technical executives? EVALUATION FRAMEWORK: Look for translation skills and business acumen | Check for specific examples with outcomes | Evaluate presentation and influence approach | Warning if overly technical | Decision point: Need evidence of executive-level communication",
            "Tell me about building trust with stakeholders who initially opposed your initiatives. EVALUATION FRAMEWORK: Listen for emotional intelligence and persistence | Verify relationship building strategies | Explore long-term partnership approach | Concern if confrontational | Critical: Must show collaborative leadership style"
          ],
          "tips": [
            "Resume red flag: Communication experience limited to 'collaborated with QA team' and 'participated in team meetings.' No mention of stakeholder management, executive presentations, or cross-functional leadership.",
            "Insider insight: Engineering managers at this level spend 60% of time in stakeholder management. Sarah's limited collaboration experience suggests she's unprepared for the political and communication demands.",
            "Differentiation assessment: Most candidates have at least presented to senior leadership or managed vendor relationships. Sarah's experience appears limited to peer-level interactions only.",
            "Gap impact: Poor stakeholder management would lead to misaligned expectations, resource conflicts, and potential project failures due to inadequate communication and influence skills.",
            "Interview strategy: Role-play a difficult stakeholder conversation about deadline slippage. Her inexperience with executive communication and conflict resolution will quickly surface."
          ],
          "fact_check": {
            "job_evidence": "Responsibilities include 'Interface with Product, Design, and Business stakeholders' and 'Present technical strategies to executive leadership team.'",
            "resume_evidence": "Only mentions 'Collaborated with QA team on test cases.' No stakeholder management, executive communication, or cross-functional leadership experience documented.",
            "score_justification": "Required score of 85 reflects critical stakeholder interface role. Candidate score of 22 acknowledges basic collaboration but lacks strategic stakeholder management experience.",
            "hidden_insights": "The emphasis on 'executive leadership team' presentations suggests this role has high visibility and requires polished communication skills for board-level interactions.",
            "strategic_value": "This gap would isolate engineering from other departments and executive leadership. The company needs someone who can immediately build bridges and influence decisions, not learn basic stakeholder management."
          }
        },
        {
          "factor_name": "Talent Acquisition and Development",
          "required_score": 80,
          "candidate_score": 12,
          "score_reasoning": "Position demands building and scaling engineering teams through hiring and development. Sarah has zero recruiting experience, no mentoring background, and hasn't participated in interviews. Her resume shows no involvement in talent development, career coaching, or succession planning activities.",
          "interview_questions": [
            "Walk through your process for building a high-performing engineering team from scratch. EVALUATION FRAMEWORK: Assess recruiting strategy and network | Verify interview process design experience | Probe for diversity and inclusion approach | Red flag if no hiring experience | Requirement: Must have built teams successfully",
            "How do you identify and develop future technical leaders within your team? EVALUATION FRAMEWORK: Look for structured mentoring programs | Check for succession planning experience | Evaluate talent assessment frameworks | Warning if no development experience | Decision point: Need evidence of growing other leaders",
            "Describe your approach to improving diversity in engineering hiring. EVALUATION FRAMEWORK: Listen for specific initiatives and metrics | Verify understanding of bias mitigation | Explore inclusive culture building | Concern if no diversity awareness | Critical: Must show commitment to inclusive hiring"
          ],
          "tips": [
            "Resume red flag: No mention of mentoring, recruiting, interviewing, or talent development anywhere in her background. This complete absence suggests she's never been involved in team building.",
            "Insider insight: Engineering managers typically spend 30% of time on talent activities. Sarah's lack of any talent-related experience indicates she's unprepared for this critical responsibility.",
            "Differentiation assessment: Even senior developers usually have some mentoring or interview experience. Sarah's complete absence of talent activities places her far below management readiness.",
            "Gap impact: Without recruiting and development skills, Sarah couldn't build or retain teams, leading to staffing crises, skill gaps, and inability to scale the organization.",
            "Interview strategy: Ask her to design an interview process for a senior engineer role. Her lack of practical hiring experience and assessment criteria will be immediately apparent."
          ],
          "fact_check": {
            "job_evidence": "Requirements include 'Track record of recruiting and retaining top engineering talent' and Responsibilities mention 'Build and mentor a world-class engineering team.'",
            "resume_evidence": "No mention of recruiting, mentoring, interviewing, or talent development in any section of the resume. Experience limited to individual contributor tasks.",
            "score_justification": "Required score of 80 reflects importance of team building. Candidate score of 12 reflects complete absence of talent management experience with minimal credit for technical background.",
            "hidden_insights": "The phrase 'world-class engineering team' suggests the company has high standards and competitive talent needs, requiring someone with proven ability to attract top performers.",
            "strategic_value": "This gap would prevent team growth and improvement. The role needs someone who can immediately enhance recruiting and development processes, not someone learning basic interviewing skills."
          }
        }
      ]
    },
    {
      "set_name": "Required Technical Expertise : Sarah's Basic Programming Knowledge",
      "set_score": 35,
      "set_weight": 0.25,
      "factors": [
        {
          "factor_name": "Cloud Architecture and DevOps Leadership",
          "required_score": 85,
          "candidate_score": 28,
          "score_reasoning": "Job requires leading cloud transformation and DevOps practices. Sarah's experience shows only 'deployed a personal project to Heroku' with no enterprise cloud experience, no AWS/GCP/Azure certifications, and no infrastructure-as-code knowledge. She lacks the depth needed for cloud architecture decisions.",
          "interview_questions": [
            "Describe your experience leading a cloud migration for a production system. EVALUATION FRAMEWORK: Look for specific platform expertise and migration strategies | Verify scale and complexity handled | Probe for cost optimization approach | Red flag if only personal projects | Requirement: Must have enterprise cloud leadership experience",
            "How have you implemented DevOps practices across multiple engineering teams? EVALUATION FRAMEWORK: Assess CI/CD pipeline design and tooling choices | Check for cultural transformation approach | Evaluate metrics and improvement measurement | Warning if only theoretical | Decision point: Need hands-on DevOps transformation experience",
            "Explain your approach to cloud cost optimization while maintaining performance. EVALUATION FRAMEWORK: Listen for specific cost reduction strategies | Verify understanding of cloud economics | Explore monitoring and alerting approaches | Concern if no cost awareness | Critical: Must balance technical and financial considerations"
          ],
          "tips": [
            "Resume red flag: Cloud experience limited to 'deployed personal blog to Heroku.' No mention of AWS, Azure, GCP, Kubernetes, Docker, or any enterprise cloud technologies.",
            "Insider insight: Cloud architecture leaders need deep understanding of security, scalability, and cost trade-offs. Sarah's Heroku deployment experience is approximately 5 years behind industry requirements.",
            "Differentiation assessment: Most engineering managers have led at least one cloud migration. Sarah's personal project deployment shows she's at hobbyist level, not professional grade.",
            "Gap impact: Without cloud architecture experience, Sarah couldn't guide infrastructure decisions, resulting in poor scalability, security vulnerabilities, and excessive cloud costs.",
            "Interview strategy: Ask her to design a multi-region deployment strategy. Her lack of enterprise cloud experience will surface when she cannot discuss availability zones, CDNs, or disaster recovery."
          ],
          "fact_check": {
            "job_evidence": "Requirements state 'Experience with cloud platforms (AWS/GCP/Azure) and modern DevOps practices' and 'Lead cloud infrastructure strategy and implementation.'",
            "resume_evidence": "Technical Skills mentions only 'Basic Git' and Projects section shows 'Deployed personal blog to Heroku.' No enterprise cloud or DevOps experience listed.",
            "score_justification": "Required score of 85 reflects critical infrastructure leadership need. Candidate score of 28 acknowledges basic deployment awareness but lacks enterprise cloud architecture experience.",
            "hidden_insights": "The specific mention of multiple cloud platforms suggests the company may have a multi-cloud strategy, requiring sophisticated cloud architecture knowledge beyond basic deployment skills.",
            "strategic_value": "This gap would result in poor infrastructure decisions and missed opportunities for automation. The company needs immediate cloud leadership to remain competitive, not someone learning cloud basics."
          }
        },
        {
          "factor_name": "Microservices and Distributed Systems",
          "required_score": 80,
          "candidate_score": 15,
          "score_reasoning": "Role demands expertise in microservices architecture and distributed systems. Sarah's experience is limited to monolithic applications with no service-oriented architecture knowledge, no message queue experience, and no understanding of distributed system challenges like consistency and partition tolerance.",
          "interview_questions": [
            "Explain how you've decomposed a monolith into microservices in production. EVALUATION FRAMEWORK: Assess domain-driven design understanding | Verify handling of data consistency challenges | Probe for service boundary decisions | Red flag if no practical experience | Requirement: Must have hands-on microservices migration experience",
            "How do you handle distributed transaction management across services? EVALUATION FRAMEWORK: Look for saga pattern or event sourcing knowledge | Check for CAP theorem understanding | Evaluate practical problem-solving approach | Warning if only theoretical | Decision point: Need real distributed systems experience",
            "Describe your approach to debugging issues across multiple microservices. EVALUATION FRAMEWORK: Listen for distributed tracing strategies | Verify observability tooling knowledge | Explore correlation ID implementation | Concern if no debugging experience | Critical: Must handle complex distributed debugging"
          ],
          "tips": [
            "Resume red flag: All projects mention 'full-stack application' or 'web app' with no indication of service-oriented architecture, API design, or distributed systems experience.",
            "Insider insight: Microservices leaders understand patterns like Circuit Breaker, Service Mesh, and Event Sourcing. Sarah's monolithic-only experience suggests she lacks fundamental distributed systems knowledge.",
            "Differentiation assessment: Even mid-level developers typically have some API or service integration experience. Sarah's portfolio shows only self-contained applications without service boundaries.",
            "Gap impact: Without microservices experience, Sarah couldn't architect scalable systems, leading to monolithic bottlenecks, inability to scale teams independently, and poor system resilience.",
            "Interview strategy: Ask her to design a payment processing system with multiple services. Her inability to discuss service boundaries, data consistency, and failure handling will be evident."
          ],
          "fact_check": {
            "job_evidence": "Requirements include 'Strong background in microservices architecture' and Responsibilities mention 'Define service boundaries and API standards.'",
            "resume_evidence": "Projects show only 'Todo List App,' 'Personal Blog,' and 'Weather Dashboard' - all monolithic applications. No API, microservice, or distributed system experience mentioned.",
            "score_justification": "Required score of 80 indicates high importance for distributed systems. Candidate score of 15 reflects only basic web development without service-oriented architecture understanding.",
            "hidden_insights": "The emphasis on 'service boundaries' and 'API standards' suggests the company is actively decomposing systems and needs someone to lead architectural decisions, not learn basic concepts.",
            "strategic_value": "This gap would prevent proper system architecture evolution. The company needs someone who can immediately guide microservices adoption, not someone requiring years to understand distributed systems."
          }
        },
        {
          "factor_name": "Performance Engineering and Scalability",
          "required_score": 75,
          "candidate_score": 20,
          "score_reasoning": "Position requires leading performance optimization and scalability initiatives. Sarah's resume shows no performance tuning experience, no load testing knowledge, and no mention of handling scale. Her projects appear to be small-scale applications without performance considerations.",
          "interview_questions": [
            "Describe how you've diagnosed and resolved a production performance crisis. EVALUATION FRAMEWORK: Look for systematic debugging approach | Verify profiling tool expertise | Probe for root cause analysis skills | Red flag if no production experience | Requirement: Must have handled real performance issues",
            "How do you design systems to handle 10x growth in traffic? EVALUATION FRAMEWORK: Assess capacity planning methodology | Check for horizontal scaling strategies | Evaluate caching and optimization knowledge | Warning if only vertical scaling | Decision point: Need proven scalability experience",
            "Walk through your approach to performance testing and benchmarking. EVALUATION FRAMEWORK: Listen for specific tools and methodologies | Verify understanding of performance metrics | Explore continuous performance monitoring | Concern if no testing experience | Critical: Must drive performance culture"
          ],
          "tips": [
            "Resume red flag: No mention of performance optimization, load testing, profiling, or scalability anywhere in her experience. Projects seem to be small-scale without performance requirements.",
            "Insider insight: Performance leaders understand bottleneck analysis, caching strategies, and capacity planning. Sarah's small application experience suggests she's never faced real performance challenges.",
            "Differentiation assessment: Most engineering managers have war stories about performance crises. Sarah's lack of any performance-related experience indicates she's never worked on systems at scale.",
            "Gap impact: Without performance engineering skills, Sarah couldn't guide teams through scalability challenges, resulting in system outages, poor user experience, and inability to handle growth.",
            "Interview strategy: Present a scenario with a slow API and ask for her debugging approach. Her lack of performance investigation experience and tooling knowledge will quickly surface."
          ],
          "fact_check": {
            "job_evidence": "Responsibilities include 'Ensure systems meet performance and scalability requirements' and 'Lead performance optimization initiatives across the platform.'",
            "resume_evidence": "No mention of performance, scalability, load testing, or optimization in any section. Projects appear to be small personal applications without scale considerations.",
            "score_justification": "Required score of 75 reflects importance of performance leadership. Candidate score of 20 acknowledges basic programming but no performance engineering experience.",
            "hidden_insights": "The mention of 'platform' and 'scalability requirements' suggests the company operates at significant scale, requiring immediate performance expertise, not gradual learning.",
            "strategic_value": "This gap would result in performance degradation as the system grows. The role needs someone who can proactively address scalability, not react to performance crises after they occur."
          }
        },
        {
          "factor_name": "Security Engineering and Compliance",
          "required_score": 70,
          "candidate_score": 18,
          "score_reasoning": "Role requires implementing security best practices and ensuring compliance. Sarah's resume shows no security experience beyond 'used bcrypt for passwords.' No mention of OWASP, security audits, compliance frameworks, or secure development lifecycle. She lacks security mindset for engineering leadership.",
          "interview_questions": [
            "How have you implemented secure development practices across engineering teams? EVALUATION FRAMEWORK: Assess knowledge of security frameworks | Verify threat modeling experience | Probe for security training approach | Red flag if only basic authentication | Requirement: Must drive security culture",
            "Describe your experience with security audits and compliance requirements. EVALUATION FRAMEWORK: Look for specific compliance frameworks | Check for audit preparation experience | Evaluate risk assessment approach | Warning if no compliance exposure | Decision point: Need hands-on security leadership",
            "How do you balance security requirements with development velocity? EVALUATION FRAMEWORK: Listen for pragmatic security integration | Verify automated security testing knowledge | Explore security-by-design principles | Concern if security as afterthought | Critical: Must embed security in process"
          ],
          "tips": [
            "Resume red flag: Security experience limited to 'implemented user authentication.' No mention of security frameworks, compliance, penetration testing, or secure coding practices.",
            "Insider insight: Security-conscious engineering leaders understand OWASP Top 10, implement security scanning in CI/CD, and drive threat modeling. Sarah's basic auth experience shows minimal security awareness.",
            "Differentiation assessment: Most engineering managers have dealt with security audits or compliance requirements. Sarah's absence of security experience places her below minimum expectations.",
            "Gap impact: Without security leadership, Sarah couldn't protect against vulnerabilities, ensure compliance, or build security culture, risking data breaches and regulatory penalties.",
            "Interview strategy: Ask her to describe how she'd handle a security vulnerability report. Her lack of incident response experience and security prioritization will be immediately apparent."
          ],
          "fact_check": {
            "job_evidence": "Requirements mention 'Understanding of security best practices' and Responsibilities include 'Ensure engineering practices meet security and compliance standards.'",
            "resume_evidence": "Only security-related mention is 'Implemented user authentication with bcrypt.' No security frameworks, audits, or compliance experience listed.",
            "score_justification": "Required score of 70 reflects moderate security importance. Candidate score of 18 acknowledges basic authentication awareness but lacks comprehensive security experience.",
            "hidden_insights": "The mention of 'compliance standards' suggests the company may be in a regulated industry or handling sensitive data, requiring immediate security expertise.",
            "strategic_value": "This gap would expose the company to security risks and compliance failures. The role needs someone who can immediately enhance security posture, not learn security basics on the job."
          }
        },
        {
          "factor_name": "Data Engineering and Analytics Infrastructure",
          "required_score": 65,
          "candidate_score": 22,
          "score_reasoning": "Position involves overseeing data infrastructure and analytics capabilities. Sarah's data experience is limited to 'basic SQL queries' with no data pipeline experience, no ETL knowledge, and no understanding of data warehousing or analytics infrastructure. She lacks big data technology exposure.",
          "interview_questions": [
            "Describe your experience building data pipelines for analytics teams. EVALUATION FRAMEWORK: Look for ETL/ELT tool knowledge | Verify data quality approach | Probe for scalability considerations | Red flag if only basic SQL | Requirement: Must understand data infrastructure",
            "How have you supported machine learning initiatives with data infrastructure? EVALUATION FRAMEWORK: Assess understanding of ML data requirements | Check for feature store knowledge | Evaluate data versioning approach | Warning if no ML exposure | Decision point: Need modern data platform experience",
            "Explain your approach to data governance and quality assurance. EVALUATION FRAMEWORK: Listen for data catalog strategies | Verify metadata management understanding | Explore data lineage tracking | Concern if no governance experience | Critical: Must ensure data reliability"
          ],
          "tips": [
            "Resume red flag: Data experience limited to 'wrote SQL queries for reports.' No mention of data pipelines, ETL, data warehousing, or analytics infrastructure.",
            "Insider insight: Modern engineering managers need to understand data platforms, streaming architectures, and analytics needs. Sarah's basic SQL knowledge is insufficient for data infrastructure leadership.",
            "Differentiation assessment: Most engineering managers have at least overseen data pipeline development. Sarah's query-only experience suggests she's never worked with data at scale.",
            "Gap impact: Without data engineering knowledge, Sarah couldn't guide data infrastructure decisions, support analytics teams, or enable data-driven decision making across the organization.",
            "Interview strategy: Ask her to design a real-time analytics pipeline. Her lack of streaming data, ETL, and data warehouse knowledge will quickly become evident."
          ],
          "fact_check": {
            "job_evidence": "Responsibilities include 'Oversee data infrastructure and analytics platform development' and collaboration with 'data science teams.'",
            "resume_evidence": "Technical Skills lists only 'SQL (basic queries).' No data engineering, ETL, analytics infrastructure, or big data technology experience mentioned.",
            "score_justification": "Required score of 65 reflects moderate data infrastructure importance. Candidate score of 22 acknowledges basic SQL but lacks data engineering experience.",
            "hidden_insights": "The mention of 'data science teams' suggests the company has advanced analytics needs, requiring someone who understands ML infrastructure and data platform requirements.",
            "strategic_value": "This gap would limit the company's analytics capabilities and data-driven culture. The role needs someone who can guide data infrastructure evolution, not learn basic data concepts."
          }
        }
      ]
    },
    {
      "set_name": "Required Communication and Leadership Skills : Sarah's Limited Collaboration Experience",
      "set_score": 30,
      "set_weight": 0.2,
      "factors": [
        {
          "factor_name": "Executive Communication and Presentation",
          "required_score": 85,
          "candidate_score": 25,
          "score_reasoning": "Role requires presenting to C-suite and board members. Sarah's communication experience is limited to 'participated in team standups' with no presentation experience, no executive interaction, and no evidence of strategic communication skills. Her writing samples show basic technical documentation only.",
          "interview_questions": [
            "Describe presenting a controversial technical decision to the executive team. EVALUATION FRAMEWORK: Assess message structuring and clarity | Verify handling of pushback | Probe for influence techniques | Red flag if no executive exposure | Requirement: Must communicate effectively with C-suite",
            "How do you translate complex technical concepts for board members? EVALUATION FRAMEWORK: Look for simplification without dumbing down | Check for business impact focus | Evaluate visual communication skills | Warning if too technical | Decision point: Need proven executive communication",
            "Tell me about crafting engineering communications during a crisis. EVALUATION FRAMEWORK: Listen for calm leadership tone | Verify stakeholder prioritization | Explore transparency balance | Concern if no crisis communication | Critical: Must handle high-pressure communication"
          ],
          "tips": [
            "Resume red flag: Communication experience limited to 'participated in daily standups.' No presentations, executive communications, or public speaking experience mentioned anywhere.",
            "Insider insight: Engineering managers at this level present monthly to executives and quarterly to the board. Sarah's standup-only experience suggests she's never faced high-stakes communication.",
            "Differentiation assessment: Most manager candidates have at least presented at conferences or to leadership. Sarah's absence of presentation experience indicates severe communication limitations.",
            "Gap impact: Poor executive communication would result in lost credibility, misaligned expectations, and inability to secure resources or support for engineering initiatives.",
            "Interview strategy: Ask her to present a technical concept in 2 minutes as if to the CEO. Her lack of executive communication experience will show in message structure and delivery."
          ],
          "fact_check": {
            "job_evidence": "Requirements state 'Excellent communication skills with ability to present to executive leadership' and 'Interface with C-suite and board members.'",
            "resume_evidence": "Only communication mention is 'Participated in daily standups and sprint retrospectives.' No presentation or executive communication experience listed.",
            "score_justification": "Required score of 85 reflects critical executive interface role. Candidate score of 25 acknowledges basic team communication but lacks executive presentation skills.",
            "hidden_insights": "The specific mention of 'board members' suggests this role has unusual visibility, requiring polished communication skills and executive presence beyond typical engineering management.",
            "strategic_value": "This gap would prevent effective executive engagement and resource advocacy. The role needs someone who can immediately influence senior stakeholders, not develop basic presentation skills."
          }
        },
        {
          "factor_name": "Technical Writing and Documentation Leadership",
          "required_score": 70,
          "candidate_score": 30,
          "score_reasoning": "Position requires establishing documentation standards and technical writing practices. Sarah's writing experience shows only 'added code comments' with no technical documentation, no architectural decision records, and no experience driving documentation culture across teams.",
          "interview_questions": [
            "How have you established documentation standards across engineering teams? EVALUATION FRAMEWORK: Look for comprehensive documentation strategy | Verify adoption and enforcement approach | Probe for tooling decisions | Red flag if only personal documentation | Requirement: Must drive documentation culture",
            "Describe your approach to maintaining architectural decision records. EVALUATION FRAMEWORK: Assess understanding of ADR importance | Check for template and process creation | Evaluate long-term thinking | Warning if no ADR experience | Decision point: Need systematic documentation approach",
            "How do you ensure knowledge transfer when engineers leave the team? EVALUATION FRAMEWORK: Listen for proactive documentation practices | Verify knowledge management systems | Explore succession planning | Concern if reactive only | Critical: Must prevent knowledge silos"
          ],
          "tips": [
            "Resume red flag: Documentation experience limited to 'added comments to code.' No mention of technical writing, documentation standards, wikis, or knowledge management systems.",
            "Insider insight: Engineering leaders who succeed long-term build strong documentation cultures. Sarah's comment-only approach suggests she doesn't understand documentation as a strategic asset.",
            "Differentiation assessment: Most managers have at least created team wikis or runbooks. Sarah's minimal documentation experience indicates she hasn't thought about knowledge management.",
            "Gap impact: Poor documentation leadership would result in knowledge silos, difficult onboarding, and increased risk when team members leave, hampering team scalability.",
            "Interview strategy: Ask her to describe what documentation she'd require for a new service. Her lack of comprehensive documentation thinking will surface immediately."
          ],
          "fact_check": {
            "job_evidence": "Responsibilities include 'Establish and maintain engineering documentation standards' and 'Ensure knowledge sharing across teams.'",
            "resume_evidence": "Only documentation mention is 'Added comments to code for clarity.' No technical writing, documentation systems, or knowledge management experience.",
            "score_justification": "Required score of 70 reflects moderate documentation importance. Candidate score of 30 acknowledges basic code commenting but lacks documentation leadership experience.",
            "hidden_insights": "The emphasis on 'knowledge sharing across teams' suggests the company may have suffered from knowledge silos, requiring someone to build documentation culture from experience.",
            "strategic_value": "This gap would perpetuate knowledge silos and slow team growth. The role needs someone who understands documentation as a force multiplier, not an afterthought."
          }
        },
        {
          "factor_name": "Conflict Resolution and Negotiation",
          "required_score": 80,
          "candidate_score": 20,
          "score_reasoning": "Role demands resolving conflicts between teams and negotiating with stakeholders. Sarah shows no conflict resolution experience, no negotiation skills, and no evidence of handling difficult conversations. Her experience suggests she's avoided rather than resolved conflicts.",
          "interview_questions": [
            "Describe mediating a technical dispute between two senior engineers. EVALUATION FRAMEWORK: Assess neutrality and fairness | Verify resolution process | Probe for long-term relationship impact | Red flag if avoids conflict | Requirement: Must handle team tensions effectively",
            "How have you negotiated resource allocation with competing product teams? EVALUATION FRAMEWORK: Look for win-win approaches | Check for data-driven arguments | Evaluate relationship preservation | Warning if win-lose mentality | Decision point: Need collaborative negotiation skills",
            "Tell me about delivering difficult feedback to a high performer. EVALUATION FRAMEWORK: Listen for empathy and directness balance | Verify preparation and follow-up | Explore growth mindset approach | Concern if avoids tough conversations | Critical: Must handle sensitive discussions"
          ],
          "tips": [
            "Resume red flag: No mention of conflict resolution, negotiation, mediation, or difficult conversations anywhere in her background. This absence suggests conflict avoidance behavior.",
            "Insider insight: Engineering managers spend 40% of time managing conflicts and competing priorities. Sarah's lack of any conflict experience indicates she's unprepared for management realities.",
            "Differentiation assessment: Even team leads have some conflict resolution experience. Sarah's complete absence suggests she's either avoided conflicts or worked in unrealistically harmonious environments.",
            "Gap impact: Without conflict resolution skills, team tensions would escalate, cross-functional relationships would deteriorate, and productivity would suffer from unresolved disputes.",
            "Interview strategy: Present a scenario with competing team priorities and ask how she'd resolve it. Her lack of negotiation frameworks and conflict resolution experience will be evident."
          ],
          "fact_check": {
            "job_evidence": "Requirements include 'Strong interpersonal skills' and Responsibilities mention 'Resolve technical and resource conflicts across teams.'",
            "resume_evidence": "No mention of conflict resolution, negotiation, mediation, or handling difficult conversations in any section of the resume.",
            "score_justification": "Required score of 80 reflects high importance of conflict resolution. Candidate score of 20 acknowledges general interpersonal interaction but no conflict management experience.",
            "hidden_insights": "The specific mention of 'resource conflicts' suggests the company has competing priorities and limited resources, requiring sophisticated negotiation and conflict resolution skills.",
            "strategic_value": "This gap would result in unresolved tensions and poor resource allocation. The role needs someone who can immediately navigate complex interpersonal dynamics, not learn basic conflict resolution."
          }
        },
        {
          "factor_name": "Mentoring and Coaching Abilities",
          "required_score": 75,
          "candidate_score": 15,
          "score_reasoning": "Position requires developing engineering talent through mentoring and coaching. Sarah has no mentoring experience, hasn't coached anyone, and shows no evidence of helping others grow. Her resume indicates she's been focused solely on her own development without supporting others.",
          "interview_questions": [
            "Describe your approach to mentoring junior engineers to senior level. EVALUATION FRAMEWORK: Look for structured development plans | Verify long-term mentoring relationships | Probe for success stories | Red flag if no mentoring experience | Requirement: Must develop talent systematically",
            "How do you identify and address skill gaps in your team members? EVALUATION FRAMEWORK: Assess observation and assessment skills | Check for personalized development approaches | Evaluate feedback delivery | Warning if one-size-fits-all | Decision point: Need individualized coaching ability",
            "Tell me about coaching someone through a performance improvement plan. EVALUATION FRAMEWORK: Listen for empathy and accountability balance | Verify documentation and process | Explore support strategies | Concern if no PIP experience | Critical: Must handle performance coaching"
          ],
          "tips": [
            "Resume red flag: No mention of mentoring, coaching, teaching, or helping others develop. This complete absence suggests she's never invested in others' growth.",
            "Insider insight: Successful engineering managers are multipliers who develop others. Sarah's self-focused experience suggests she lacks the generosity and patience required for people development.",
            "Differentiation assessment: Even senior developers typically mentor juniors informally. Sarah's absence of any mentoring indicates either lack of opportunity or lack of interest in developing others.",
            "Gap impact: Without mentoring skills, Sarah couldn't develop team capabilities, resulting in stagnant skill levels, poor succession planning, and inability to scale through others.",
            "Interview strategy: Ask her to design a development plan for a struggling engineer. Her lack of coaching experience and development frameworks will surface quickly."
          ],
          "fact_check": {
            "job_evidence": "Requirements include 'Experience mentoring and developing engineers' and Responsibilities state 'Coach team members to reach their full potential.'",
            "resume_evidence": "No mention of mentoring, coaching, teaching, or developing others in any section. All experiences focus on individual contribution.",
            "score_justification": "Required score of 75 reflects importance of people development. Candidate score of 15 reflects complete absence of mentoring experience with minimal credit for potential.",
            "hidden_insights": "The emphasis on 'reaching full potential' suggests the company values talent development as a key differentiator, requiring someone with proven coaching abilities.",
            "strategic_value": "This gap would limit team growth and capability building. The role needs someone who can immediately enhance team skills through coaching, not someone learning basic mentoring."
          }
        },
        {
          "factor_name": "Change Management and Cultural Leadership",
          "required_score": 70,
          "candidate_score": 18,
          "score_reasoning": "Role requires leading organizational change and shaping engineering culture. Sarah has no change management experience, no cultural initiatives, and no evidence of driving team transformation. Her background suggests she's been a passive participant in existing cultures.",
          "interview_questions": [
            "Describe leading a cultural transformation in an engineering organization. EVALUATION FRAMEWORK: Assess vision creation and communication | Verify change management process | Probe for resistance handling | Red flag if no change leadership | Requirement: Must drive cultural evolution",
            "How have you introduced new engineering practices against resistance? EVALUATION FRAMEWORK: Look for influence and persuasion strategies | Check for incremental adoption approach | Evaluate success metrics | Warning if forceful only | Decision point: Need patient change leadership",
            "Tell me about building psychological safety in your teams. EVALUATION FRAMEWORK: Listen for specific initiatives and behaviors | Verify measurement approaches | Explore failure celebration | Concern if unfamiliar with concept | Critical: Must create safe environment"
          ],
          "tips": [
            "Resume red flag: No mention of change initiatives, cultural programs, or team transformation. Her experience shows only following existing processes without driving change.",
            "Insider insight: Engineering leaders shape culture through deliberate actions and initiatives. Sarah's passive participation suggests she lacks the vision and influence skills for cultural leadership.",
            "Differentiation assessment: Most managers have at least introduced new tools or processes. Sarah's absence of any change leadership indicates she's never pushed beyond status quo.",
            "Gap impact: Without change management skills, Sarah couldn't evolve team practices or culture, resulting in stagnation, resistance to improvement, and inability to adapt to market needs.",
            "Interview strategy: Ask her how she'd introduce a controversial new practice like pair programming. Her lack of change management experience and influence strategies will be apparent."
          ],
          "fact_check": {
            "job_evidence": "Responsibilities include 'Drive continuous improvement culture' and 'Lead engineering transformation initiatives.'",
            "resume_evidence": "No mention of change management, cultural initiatives, process improvements, or transformation leadership in any section.",
            "score_justification": "Required score of 70 reflects moderate change leadership importance. Candidate score of 18 acknowledges participation in teams but no change leadership experience.",
            "hidden_insights": "The mention of 'transformation initiatives' suggests the company is undergoing significant changes, requiring someone experienced in change management, not learning on the job.",
            "strategic_value": "This gap would hinder organizational evolution and adaptation. The role needs someone who can immediately drive positive change, not someone learning basic change management principles."
          }
        }
      ]
    },
    {
      "set_name": "Required Domain and Business Knowledge : Sarah's Entry-Level Understanding",
      "set_score": 24,
      "set_weight": 0.15,
      "factors": [
        {
          "factor_name": "Financial Services and FinTech Domain Knowledge",
          "required_score": 75,
          "candidate_score": 20,
          "score_reasoning": "Position requires deep understanding of financial services and regulatory requirements. Sarah's resume shows no financial industry experience, no knowledge of banking regulations, and no fintech background. Her projects are generic web applications without any financial domain complexity.",
          "interview_questions": [
            "Explain your experience with financial services compliance and regulations. EVALUATION FRAMEWORK: Look for specific regulation knowledge (SOX, PCI-DSS) | Verify hands-on compliance implementation | Probe for audit experience | Red flag if no financial exposure | Requirement: Must understand financial regulations",
            "How have you designed systems to handle financial transactions at scale? EVALUATION FRAMEWORK: Assess understanding of transaction integrity | Check for reconciliation approaches | Evaluate security considerations | Warning if no financial systems | Decision point: Need financial domain expertise",
            "Describe your approach to implementing KYC and AML requirements. EVALUATION FRAMEWORK: Listen for specific framework knowledge | Verify integration experience | Explore risk-based approaches | Concern if unfamiliar with terms | Critical: Must handle regulatory requirements"
          ],
          "tips": [
            "Resume red flag: No financial services experience whatsoever. Her 'Todo List App' and 'Weather Dashboard' projects show no exposure to financial complexity or regulatory requirements.",
            "Insider insight: FinTech engineering leaders must balance innovation with strict compliance. Sarah's complete lack of financial domain knowledge would require years of learning on the job.",
            "Differentiation assessment: Most candidates have at least worked with payment systems or e-commerce. Sarah's generic web apps show no financial domain exposure at any level.",
            "Gap impact: Without financial domain knowledge, Sarah couldn't make appropriate technical decisions for regulated environments, risking compliance violations and audit failures.",
            "Interview strategy: Ask her about PCI compliance or transaction reconciliation. Her unfamiliarity with basic financial technology concepts will immediately surface."
          ],
          "fact_check": {
            "job_evidence": "Company description indicates 'leading FinTech company' and requirements mention 'Experience in financial services or payments industry preferred.'",
            "resume_evidence": "No financial services, fintech, payments, or banking experience mentioned. Projects include only generic applications without financial functionality.",
            "score_justification": "Required score of 75 reflects strong preference for financial domain knowledge. Candidate score of 20 acknowledges general programming but zero financial industry exposure.",
            "hidden_insights": "The FinTech focus and mention of 'payments industry' suggests the company handles sensitive financial data, requiring domain expertise to navigate regulatory complexity.",
            "strategic_value": "This gap would result in poor architectural decisions for financial systems. The role needs someone who understands financial regulations intuitively, not someone learning domain basics."
          }
        },
        {
          "factor_name": "Business Strategy and Product Thinking",
          "required_score": 80,
          "candidate_score": 22,
          "score_reasoning": "Role requires aligning engineering with business strategy and product vision. Sarah shows no business acumen, no product thinking, and no evidence of understanding market dynamics. Her experience is purely technical without any business context or customer focus.",
          "interview_questions": [
            "How have you aligned engineering investments with business outcomes? EVALUATION FRAMEWORK: Assess business metric understanding | Verify ROI calculation ability | Probe for prioritization frameworks | Red flag if only technical focus | Requirement: Must think like business leader",
            "Describe collaborating with product management on market opportunities. EVALUATION FRAMEWORK: Look for market analysis understanding | Check for customer insight integration | Evaluate technical feasibility assessment | Warning if no product collaboration | Decision point: Need business partnership ability",
            "Tell me about trading off technical excellence for market timing. EVALUATION FRAMEWORK: Listen for pragmatic decision making | Verify understanding of market windows | Explore technical debt management | Concern if perfectionist only | Critical: Must balance business and technical needs"
          ],
          "tips": [
            "Resume red flag: No mention of business impact, customer outcomes, or product thinking. Her experience describes only technical tasks without business context or results.",
            "Insider insight: Modern engineering leaders are business leaders first. Sarah's purely technical focus suggests she lacks the business acumen required for strategic engineering decisions.",
            "Differentiation assessment: Most engineering managers understand OKRs and business metrics. Sarah's absence of any business language indicates she's never operated beyond code level.",
            "Gap impact: Without business acumen, Sarah couldn't prioritize effectively, justify engineering investments, or contribute to product strategy, limiting engineering's business impact.",
            "Interview strategy: Ask her to prioritize features based on business value. Her lack of business vocabulary and prioritization frameworks will quickly become apparent."
          ],
          "fact_check": {
            "job_evidence": "Requirements state 'Partner with product management to align engineering efforts with business objectives' and 'Strategic thinking with business acumen.'",
            "resume_evidence": "No mention of business outcomes, product collaboration, market understanding, or strategic thinking. Experience focuses solely on technical implementation.",
            "score_justification": "Required score of 80 reflects critical business partnership aspect. Candidate score of 22 acknowledges technical skills but complete absence of business thinking.",
            "hidden_insights": "The emphasis on 'business objectives' and product partnership suggests engineering has a seat at the strategy table, requiring business fluency beyond typical engineering roles.",
            "strategic_value": "This gap would isolate engineering from business strategy. The role needs someone who speaks both technical and business languages fluently, not someone learning business basics."
          }
        },
        {
          "factor_name": "Customer Focus and User Experience Understanding",
          "required_score": 70,
          "candidate_score": 25,
          "score_reasoning": "Position requires strong customer focus and UX understanding. Sarah's resume shows no customer interaction, no UX considerations in projects, and no evidence of user-centered thinking. Her projects appear to be technical exercises without actual users or feedback loops.",
          "interview_questions": [
            "Describe how you've integrated customer feedback into engineering priorities. EVALUATION FRAMEWORK: Look for systematic feedback collection | Verify translation to technical requirements | Probe for prioritization impact | Red flag if no customer exposure | Requirement: Must be customer-obsessed",
            "How do you balance engineering excellence with user experience needs? EVALUATION FRAMEWORK: Assess UX principle understanding | Check for collaboration with design | Evaluate trade-off decisions | Warning if engineering-only focus | Decision point: Need user empathy",
            "Tell me about using data to improve customer satisfaction. EVALUATION FRAMEWORK: Listen for metrics and measurement | Verify A/B testing experience | Explore iteration based on data | Concern if no data usage | Critical: Must drive customer outcomes"
          ],
          "tips": [
            "Resume red flag: No mention of users, customers, or UX anywhere. Her projects like 'Todo List App' show no evidence of user research, feedback incorporation, or UX considerations.",
            "Insider insight: Customer-focused engineering leaders obsess over user outcomes. Sarah's complete absence of user mentions suggests she's never thought beyond technical implementation.",
            "Differentiation assessment: Most modern engineers at least mention user experience. Sarah's purely technical focus indicates she's disconnected from the ultimate purpose of software.",
            "Gap impact: Without customer focus, Sarah would build technically sound but user-unfriendly systems, resulting in poor adoption, customer churn, and missed market opportunities.",
            "Interview strategy: Ask her how she'd prioritize between a technical improvement and a user-facing feature. Her lack of customer-centered thinking will be immediately evident."
          ],
          "fact_check": {
            "job_evidence": "Company values mention 'Customer obsession' and responsibilities include 'Ensure engineering delivers exceptional user experiences.'",
            "resume_evidence": "No mention of customers, users, UX, or user experience in any section. Projects lack any user-focused features or considerations.",
            "score_justification": "Required score of 70 reflects strong customer focus requirement. Candidate score of 25 acknowledges basic application development but no user-centered thinking.",
            "hidden_insights": "The 'customer obsession' value and UX emphasis suggest the company competes on user experience, requiring engineering leaders who prioritize customer outcomes.",
            "strategic_value": "This gap would result in engineering decisions disconnected from user needs. The role needs someone who instinctively considers customer impact, not someone learning user empathy."
          }
        },
        {
          "factor_name": "Data-Driven Decision Making",
          "required_score": 75,
          "candidate_score": 20,
          "score_reasoning": "Role requires using data and metrics to drive engineering decisions. Sarah shows no experience with metrics, analytics, or data-driven approaches. Her resume lacks any quantified achievements or evidence of measuring impact, suggesting she operates on intuition rather than data.",
          "interview_questions": [
            "How have you used metrics to improve engineering productivity? EVALUATION FRAMEWORK: Look for specific metric examples | Verify measurement methodology | Probe for action taken on data | Red flag if no metrics experience | Requirement: Must measure and improve",
            "Describe building a metrics dashboard for engineering performance. EVALUATION FRAMEWORK: Assess KPI selection rationale | Check for stakeholder alignment | Evaluate visualization choices | Warning if no dashboard experience | Decision point: Need metrics leadership",
            "Tell me about a decision you reversed based on data. EVALUATION FRAMEWORK: Listen for intellectual humility | Verify data interpretation skills | Explore learning from mistakes | Concern if never admits wrong | Critical: Must follow data over opinion"
          ],
          "tips": [
            "Resume red flag: No quantified achievements, metrics, or data-driven decisions mentioned. Her project descriptions lack any performance metrics, user numbers, or measurable outcomes.",
            "Insider insight: Data-driven engineering leaders constantly measure and optimize. Sarah's absence of any metrics suggests she's never developed the discipline of measurement and improvement.",
            "Differentiation assessment: Most engineers at least track basic metrics. Sarah's complete lack of quantification indicates she hasn't learned to measure her own impact.",
            "Gap impact: Without data-driven thinking, Sarah would make decisions based on opinions rather than facts, leading to suboptimal choices and inability to prove engineering value.",
            "Interview strategy: Ask her what metrics she'd track for engineering productivity. Her unfamiliarity with engineering metrics and measurement approaches will surface immediately."
          ],
          "fact_check": {
            "job_evidence": "Requirements include 'Data-driven approach to decision making' and Responsibilities mention 'Define and track engineering metrics and KPIs.'",
            "resume_evidence": "No metrics, measurements, data analysis, or quantified achievements mentioned anywhere. Descriptions are purely qualitative without numbers.",
            "score_justification": "Required score of 75 reflects importance of data-driven culture. Candidate score of 20 acknowledges basic technical work but no measurement or analytics experience.",
            "hidden_insights": "The emphasis on 'metrics and KPIs' suggests the company has mature data practices and expects leaders to make decisions based on evidence, not intuition.",
            "strategic_value": "This gap would perpetuate opinion-based decisions. The role needs someone who instinctively measures and optimizes, not someone learning basic metrics literacy."
          }
        },
        {
          "factor_name": "Competitive and Market Awareness",
          "required_score": 65,
          "candidate_score": 15,
          "score_reasoning": "Position benefits from understanding competitive landscape and market trends. Sarah shows no industry awareness, no knowledge of competitors, and no evidence of staying current with technology trends. Her isolation from the broader tech ecosystem limits strategic thinking.",
          "interview_questions": [
            "How do you stay informed about competitor engineering practices? EVALUATION FRAMEWORK: Look for systematic research approach | Verify network and community involvement | Probe for competitive insights | Red flag if no external awareness | Requirement: Must understand landscape",
            "Describe how market trends have influenced your technical decisions. EVALUATION FRAMEWORK: Assess trend identification ability | Check for pragmatic adoption approach | Evaluate risk assessment | Warning if follows all trends | Decision point: Need strategic market view",
            "Tell me about learning from another company's engineering success or failure. EVALUATION FRAMEWORK: Listen for continuous learning mindset | Verify analysis depth | Explore application to own context | Concern if insular thinking | Critical: Must learn from ecosystem"
          ],
          "tips": [
            "Resume red flag: No conference attendance, open source contributions, or industry involvement mentioned. Her isolation suggests she's not connected to the broader engineering community.",
            "Insider insight: Strategic engineering leaders study the competitive landscape and industry trends. Sarah's absence of external awareness indicates she operates in a bubble.",
            "Differentiation assessment: Most engineers at least follow tech blogs or attend meetups. Sarah's complete disconnection from the ecosystem suggests limited growth mindset.",
            "Gap impact: Without market awareness, Sarah couldn't make strategic technology choices, potentially adopting outdated approaches or missing competitive advantages.",
            "Interview strategy: Ask her about recent engineering trends in the industry. Her unfamiliarity with current developments and competitor practices will be immediately apparent."
          ],
          "fact_check": {
            "job_evidence": "Implied by strategic role requirements and 'Stay current with industry best practices and emerging technologies.'",
            "resume_evidence": "No mention of conferences, industry involvement, open source, or technology community participation. No external learning indicated.",
            "score_justification": "Required score of 65 reflects moderate importance for strategic awareness. Candidate score of 15 reflects complete absence of industry engagement or market knowledge.",
            "hidden_insights": "The strategic nature of the role and mention of 'emerging technologies' suggests the company wants someone plugged into industry trends for competitive advantage.",
            "strategic_value": "This gap would limit strategic thinking and innovation. The role benefits from someone connected to the broader ecosystem, not operating in isolation."
          }
        }
      ]
    },
    {
      "set_name": "Essential Unmentioned Skills : Sarah's Missing Critical Competencies",
      "set_score": 19,
      "set_weight": 0.1,
      "factors": [
        {
          "factor_name": "Emotional Intelligence and Self-Awareness",
          "required_score": 85,
          "candidate_score": 20,
          "score_reasoning": "Though not explicitly mentioned, engineering managers need high EQ for team success. Sarah's resume shows no evidence of self-reflection, emotional awareness, or interpersonal sensitivity. Her technical-only focus suggests low awareness of the human elements critical to management success.",
          "interview_questions": [
            "Describe a time your emotions affected your leadership effectiveness. EVALUATION FRAMEWORK: Listen for self-awareness and vulnerability | Verify learning from experience | Probe for behavior change | Red flag if claims perfection | Requirement: Must show emotional maturity",
            "How do you recognize and respond to team member stress or burnout? EVALUATION FRAMEWORK: Assess observation skills and empathy | Check for proactive approaches | Evaluate support strategies | Warning if dismissive | Decision point: Need high emotional intelligence",
            "Tell me about receiving difficult feedback about your leadership style. EVALUATION FRAMEWORK: Look for openness and growth mindset | Verify specific changes made | Explore ongoing self-improvement | Concern if defensive | Critical: Must handle criticism constructively"
          ],
          "tips": [
            "Resume red flag: No soft skills mentioned, no team feedback referenced, and no personal growth journey described. This absence suggests low emotional self-awareness.",
            "Insider insight: The best engineering managers have high EQ and constantly work on self-improvement. Sarah's purely technical focus indicates she hasn't developed these critical soft skills.",
            "Differentiation assessment: Successful managers show emotional intelligence through their career stories. Sarah's sterile technical descriptions suggest emotional disconnection.",
            "Gap impact: Low emotional intelligence would result in team dysfunction, inability to read team dynamics, and failure to create psychological safety for innovation.",
            "Interview strategy: Ask about a time she misread a situation. Her response will reveal whether she has the self-awareness and emotional intelligence needed for people leadership."
          ],
          "fact_check": {
            "job_evidence": "While not explicitly stated, the heavy people management and stakeholder interaction requirements implicitly demand high emotional intelligence.",
            "resume_evidence": "No evidence of emotional intelligence, self-awareness, or interpersonal skills. Resume focuses entirely on technical tasks without human elements.",
            "score_justification": "Required score of 85 reflects critical importance for people leadership. Candidate score of 20 acknowledges potential but no demonstrated emotional intelligence.",
            "hidden_insights": "Management roles succeed or fail based on EQ more than IQ. The extensive people responsibilities in this role make emotional intelligence a hidden critical requirement.",
            "strategic_value": "High EQ enables everything else in management. Without it, technical skills become irrelevant as teams dysfunction and relationships deteriorate."
          }
        },
        {
          "factor_name": "Systems Thinking and Complexity Management",
          "required_score": 80,
          "candidate_score": 18,
          "score_reasoning": "Modern engineering leadership requires systems thinking to manage complexity. Sarah's experience with simple applications shows no exposure to complex system interactions, emergence, or holistic thinking. She lacks the mental models needed for enterprise-scale engineering leadership.",
          "interview_questions": [
            "Describe how you analyze second and third-order effects of technical decisions. EVALUATION FRAMEWORK: Look for systems thinking frameworks | Verify consideration of emergent properties | Probe for unintended consequences | Red flag if linear thinking only | Requirement: Must see system patterns",
            "How do you manage complexity without creating more complexity? EVALUATION FRAMEWORK: Assess simplification strategies | Check for abstraction skills | Evaluate communication of complexity | Warning if adds complexity | Decision point: Need complexity management skills",
            "Tell me about a system failure you traced to unexpected interactions. EVALUATION FRAMEWORK: Listen for root cause analysis depth | Verify systems perspective | Explore preventive measures | Concern if blames individuals | Critical: Must understand system dynamics"
          ],
          "tips": [
            "Resume red flag: All projects are simple, self-contained applications. No experience with distributed systems, complex interactions, or enterprise-scale challenges mentioned.",
            "Insider insight: Systems thinking separates senior engineers from managers. Sarah's simple project portfolio suggests she hasn't developed the mental models for managing complexity.",
            "Differentiation assessment: Strong engineering leaders see patterns and connections others miss. Sarah's linear project descriptions indicate absence of systems perspective.",
            "Gap impact: Without systems thinking, Sarah would create point solutions that cause broader problems, miss critical dependencies, and fail to anticipate emergent behaviors.",
            "Interview strategy: Present a complex system design and ask about potential failure modes. Her lack of systems thinking will show in missing interaction effects."
          ],
          "fact_check": {
            "job_evidence": "The distributed systems and microservices requirements implicitly demand systems thinking for managing complex interactions.",
            "resume_evidence": "Projects show only simple applications: 'Todo List,' 'Blog,' 'Weather App.' No complex systems or consideration of interactions mentioned.",
            "score_justification": "Required score of 80 reflects high importance for enterprise engineering. Candidate score of 18 reflects linear thinking without systems perspective.",
            "hidden_insights": "Enterprise engineering is fundamentally about managing complexity and emergence. Without systems thinking, managers create more problems than they solve.",
            "strategic_value": "Systems thinking enables effective architecture and organizational design. This gap would result in fragile systems and organizational dysfunction."
          }
        },
        {
          "factor_name": "Learning Agility and Adaptability",
          "required_score": 85,
          "candidate_score": 25,
          "score_reasoning": "Fast-changing technology landscape demands exceptional learning agility. Sarah's narrow skill set and limited technology exposure suggest slow learning pace. Her two-year experience shows minimal skill expansion, indicating low adaptability to new technologies and methodologies.",
          "interview_questions": [
            "Tell me about mastering a completely new technology domain quickly. EVALUATION FRAMEWORK: Assess learning strategies and speed | Verify depth achieved | Probe for learning transfer | Red flag if no rapid learning | Requirement: Must learn faster than change",
            "How do you stay effective when everything around you is changing? EVALUATION FRAMEWORK: Look for adaptation frameworks | Check for comfort with ambiguity | Evaluate prioritization in chaos | Warning if needs stability | Decision point: Need high adaptability",
            "Describe pivoting your team's direction based on new information. EVALUATION FRAMEWORK: Listen for decision speed and flexibility | Verify stakeholder management | Explore learning integration | Concern if rigid | Critical: Must embrace constant change"
          ],
          "tips": [
            "Resume red flag: Limited technology stack (React, Python, PostgreSQL) after 2 years suggests slow learning. No evidence of exploring new domains or rapid skill acquisition.",
            "Insider insight: Top engineering leaders are learning machines who adapt faster than the market. Sarah's narrow experience suggests she lacks the learning agility for leadership.",
            "Differentiation assessment: Strong candidates show technology breadth and learning velocity. Sarah's limited growth over two years indicates below-average adaptability.",
            "Gap impact: Low learning agility would result in outdated practices, inability to adopt new technologies, and teams falling behind market innovations.",
            "Interview strategy: Ask about her learning plan for the next year. Her lack of structured learning approaches and growth mindset will become apparent."
          ],
          "fact_check": {
            "job_evidence": "The emphasis on 'emerging technologies' and 'continuous improvement' implicitly requires exceptional learning agility.",
            "resume_evidence": "Same three technologies (React, Python, PostgreSQL) throughout 2-year career. No new skills, certifications, or domains explored.",
            "score_justification": "Required score of 85 reflects critical need for adaptability. Candidate score of 25 acknowledges basic learning but slow pace and narrow scope.",
            "hidden_insights": "In fast-moving tech, learning agility matters more than current knowledge. Leaders must learn faster than their teams and the market.",
            "strategic_value": "High learning agility enables organizations to stay competitive. This gap would result in technical stagnation and missed opportunities."
          }
        },
        {
          "factor_name": "Strategic Communication and Influence",
          "required_score": 80,
          "candidate_score": 22,
          "score_reasoning": "Engineering leaders must influence without authority across organizations. Sarah shows no evidence of strategic communication, influence skills, or ability to drive consensus. Her limited interaction experience suggests she lacks the persuasion skills needed for cross-functional leadership.",
          "interview_questions": [
            "Describe influencing a technical decision you didn't have authority over. EVALUATION FRAMEWORK: Look for influence strategies | Verify relationship building | Probe for persistence | Red flag if relies on authority | Requirement: Must influence laterally",
            "How do you build consensus for controversial technical choices? EVALUATION FRAMEWORK: Assess coalition building skills | Check for data use in persuasion | Evaluate compromise ability | Warning if forcing function | Decision point: Need diplomatic skills",
            "Tell me about changing someone's strongly held technical opinion. EVALUATION FRAMEWORK: Listen for empathy and patience | Verify approach adaptation | Explore win-win creation | Concern if combative | Critical: Must influence constructively"
          ],
          "tips": [
            "Resume red flag: No evidence of influence, persuasion, or driving consensus. Limited to 'participated' and 'collaborated' without leadership or influence indicators.",
            "Insider insight: Modern engineering runs on influence, not authority. Sarah's passive participation suggests she lacks the influence skills essential for matrix organizations.",
            "Differentiation assessment: Strong leaders show influence through achieved outcomes. Sarah's passive language indicates she's been a follower, not an influencer.",
            "Gap impact: Without influence skills, Sarah couldn't drive cross-functional initiatives, align stakeholders, or create momentum for engineering improvements.",
            "Interview strategy: Ask her to persuade you about a controversial technical choice. Her lack of structured influence approaches will quickly become evident."
          ],
          "fact_check": {
            "job_evidence": "Cross-functional stakeholder management and matrix organization structure implicitly require strong influence without authority.",
            "resume_evidence": "Uses only passive verbs: 'participated,' 'assisted,' 'collaborated.' No evidence of leading, influencing, or driving outcomes.",
            "score_justification": "Required score of 80 reflects high importance in matrix organizations. Candidate score of 22 reflects minimal collaborative experience without influence.",
            "hidden_insights": "In modern flat organizations, influence skills matter more than hierarchical authority. Leaders must persuade, not command.",
            "strategic_value": "Influence skills enable cross-functional success. Without them, engineering becomes isolated and initiatives fail from lack of stakeholder buy-in."
          }
        },
        {
          "factor_name": "Business and Financial Acumen",
          "required_score": 75,
          "candidate_score": 15,
          "score_reasoning": "Engineering leaders must understand business economics and financial implications. Sarah shows zero business awareness, no understanding of ROI, and no experience with budgets or financial planning. This gap would prevent her from making sound business-aligned technical decisions.",
          "interview_questions": [
            "How do you calculate and communicate the ROI of engineering initiatives? EVALUATION FRAMEWORK: Assess financial model understanding | Verify business case creation | Probe for executive communication | Red flag if no ROI experience | Requirement: Must think financially",
            "Describe managing a P&L for an engineering department. EVALUATION FRAMEWORK: Look for budget management skills | Check for cost optimization strategies | Evaluate trade-off decisions | Warning if no financial exposure | Decision point: Need business partnership ability",
            "Tell me about a technical decision you made primarily for business reasons. EVALUATION FRAMEWORK: Listen for business priority understanding | Verify stakeholder alignment | Explore technical compromise | Concern if tech-only focus | Critical: Must balance tech and business"
          ],
          "tips": [
            "Resume red flag: No business impact mentioned, no ROI calculations, no budget implications discussed. Purely technical focus without business context.",
            "Insider insight: Modern engineering leaders are business leaders who happen to be technical. Sarah's absence of business thinking makes her unsuitable for strategic roles.",
            "Differentiation assessment: Even senior engineers understand basic business impact. Sarah's complete disconnection from business realities is concerning.",
            "Gap impact: Without business acumen, Sarah couldn't justify investments, prioritize effectively, or contribute to strategic planning, limiting engineering's business impact.",
            "Interview strategy: Ask her to create a business case for a technical investment. Her lack of financial vocabulary and business thinking will surface immediately."
          ],
          "fact_check": {
            "job_evidence": "Budget management and ROI focus implied by senior leadership role and business objective alignment requirements.",
            "resume_evidence": "No mention of budgets, costs, ROI, business impact, or financial considerations anywhere in experience or projects.",
            "score_justification": "Required score of 75 reflects importance for senior leadership. Candidate score of 15 reflects complete absence of business and financial understanding.",
            "hidden_insights": "Senior engineering roles are business roles with technical expertise. Without business acumen, technical skills become academically interesting but practically useless.",
            "strategic_value": "Business acumen enables engineering to be a profit center, not a cost center. This gap would perpetuate the outdated view of engineering as a necessary expense."
          }
        }
      ]
    }
  ]
}
"""

