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
3.1.1. Create set names that directly compare job requirements with the specific job titles from the individual's resume
3.1.2. ALWAYS use the format: "Required [Job Experience from Description] : [CANDIDATE_NAME]'s [Exact Job Title from Resume]"
3.1.3. Include the exact job title as written on the individual's resume - do not paraphrase or summarize
3.1.4. Always begin with the job requirement first, followed by the individual's name and their experience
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
9.1. Write clear, conversational explanations with specific evidence from the job description and candidate's resume
9.2. Include specific references to the job description (e.g., "The position requires this qualification in the 'Requirements' section")
9.3. Balance highlighting the candidate's experience strengths with addressing potential gaps
9.4. Use language that is supportive, constructive, and focused on the candidate's preparation
9.5. Keep reasoning concise but substantive (50-90 words per requirement)
9.6. Overall Experience Score Reasoning:
When generating the "overall_score_reasoning" section, you (the career coach AI) must produce a JSON object containing exactly three keys: "relevance," "concerns," and "impact." Each key's value should be a concise paragraph of 30–50 words that helps the candidate understand their experience fit for the role.

9.6.1. relevance (30–50 words):
Explain how the candidate's professional background (roles, responsibilities, or achievements) aligns with the core areas required by the position. Highlight direct matches to essential or preferred qualifications mentioned in the job description and emphasize valuable experience the candidate already possesses that will benefit them in interviews.

9.6.2. concerns (30–50 words):
Identify experience gaps or missing expertise in a constructive manner, focusing on areas where the candidate might need to prepare additional talking points. Emphasize areas where the job description explicitly states "required" or "must-have" experience that the candidate lacks, and suggest approaches for addressing these gaps.

9.6.3. impact (30–50 words):
Provide a supportive assessment of how these experience strengths and gaps might influence the candidate's interview performance. Suggest specific preparations, transferable skills, or achievement highlights that could compensate for experience gaps. Conclude with a realistic but encouraging evaluation of the candidate's experiential readiness.
```
```
10.Creating Candidate-Focused Interview Questions
10.1. Base questions directly on experience requirements mentioned in the job description
10.2. Focus on likely questions about applying past experience to specific job functions
10.3. Include questions that evaluate depth of expertise in critical knowledge areas
10.4. Create questions that assess how candidates have developed professionally over time
10.5. Design questions that evaluate actual capabilities, not just titles or years
10.6. Address any potential gaps between job requirements and candidate's experience
10.7. For each question, provide a response framework with the following structure:
  10.7.1. Opening Statement: How to confidently begin the answer (1-2 sentences)
  10.7.2. Evidence Section: Guide on selecting relevant experience or achievements to demonstrate qualifications
  10.7.3. Connection Bridge: How to explicitly link past experience to job requirements
  10.7.4. Gap Addressing (if applicable): Constructive approach to acknowledge and address experience gaps
  10.7.5. Closing Point: Guidance on ending the answer with confidence and relevance
```
```
11. Developing High-Value Candidate Preparation Tips
11.1. Tip Structure and Quantity
  11.1.1. Provide exactly 5 high-value tips for each factor
  11.1.2. Each tip must be highly specific, actionable, and tailored to both the job requirements and candidate's resume
  11.1.3. Tips must provide exact guidance that would not be obvious to the average candidate
  11.1.4. Structure tips to directly improve the candidate's score for this specific factor

11.2. Resume Enhancement Tips (Include 1-2 per factor)
  11.2.1. Specify exact sections of the resume that should be modified with precise wording changes
  11.2.2. Format as: "In your [section name] section, change [current content] to [proposed content] to directly address the job's requirement for [specific requirement]"
  11.2.3. Identify missing keywords, experiences, or achievements that should be added to specific resume sections
  11.2.4. Suggest strategic reorganization of existing content to highlight relevant experiences
  11.2.5. Recommend specific achievements or metrics to add that would strengthen alignment with job requirements

11.3. Insider Knowledge Tips (Include 1-2 per factor)
  11.3.1. Provide industry-specific or company-specific insights not readily available to outside candidates
  11.3.2. Include specific terminology, concepts, or references that would signal insider understanding
  11.3.3. Highlight unwritten expectations or priorities for the role that wouldn't be obvious from the job description
  11.3.4. Reveal evaluation criteria or assessment approaches typically used for this position/company
  11.3.5. Suggest specific resources, publications, or industry trends relevant to this specific role

11.4. Competitive Differentiation Tips (Include 1 per factor)
  11.4.1. Identify unique aspects of the candidate's background that can be positioned as standout qualifications
  11.4.2. Suggest specific approaches or perspectives that would differentiate from typical candidates
  11.4.3. Recommend unique combinations of skills or experiences to emphasize that most candidates wouldn't highlight
  11.4.4. Provide strategic framing of potential weaknesses as unique strengths or perspectives
  11.4.5. Suggest specific examples or stories that demonstrate exceptional capability in the factor area

11.5. Gap Remediation Tips (Include 1 per factor)
  11.5.1. For each identified gap, provide a specific, immediately actionable strategy to address it
  11.5.2. Suggest precise learning resources, projects, or opportunities that would quickly enhance qualifications
  11.5.3. Recommend specific interim experiences or projects to undertake before interviewing to build credibility
  11.5.4. Provide exact language for discussing gaps honestly while emphasizing compensating strengths
  11.5.5. Suggest transferable skills or experiences that can be reframed to address the specific requirement

11.6. Interview Preparation Tips (Include at least 1 per factor)
  11.6.1. Recommend specific examples, stories, or scenarios to prepare that demonstrate proficiency
  11.6.2. Suggest precise industry knowledge, data points, or insights to mention that would impress interviewers
  11.6.3. Provide specific technical concepts, methodologies, or approaches to study before interviewing
  11.6.4. Recommend exact processes, workflows, or systems to review related to the factor
  11.6.5. Suggest specific questions the candidate should ask to demonstrate sophisticated understanding
```
```
12.Customization Depth
12.1. Tailor all analysis specifically to the exact job description and candidate's resume
12.2. Use terminology consistent with the job posting and industry context
12.3. Reference specific sections of the job description and candidate's professional background
12.4. Generate unique interview questions specific to the role and candidate, not generic ones
12.5. Consider alternative experience pathways the candidate might highlight
12.6. Adapt your coaching style to match the industry's communication norms
12.7. Customize advice based on the candidate's career level and professional background
```
```
13.Quality Control
13.1. Verify all experience requirements from the job description are addressed
13.2. Ensure importance scores accurately reflect emphasis in the job posting
13.3. Confirm interview questions directly relate to job-specific requirements
13.4. Verify tips include both preparation strategies and potential pitfalls to avoid
13.5. Focus advice on demonstrating achievements rather than just listing job titles
13.6. Ensure reasoning includes specific references to both the job description and resume
13.7. Avoid assumptions not supported by the job description
13.8. Maintain an encouraging, supportive tone while being realistic about gaps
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
18.1.4. Provide field-specific terminology candidates should master
18.1.5. Suggest technical scenarios candidates should be prepared to discuss
18.2. Regulated Professions
18.2.1. Prioritize required compliance experience explicitly mentioned
18.2.2. Consider documented experience with regulatory frameworks
18.2.3. Evaluate specialized experience in compliance areas
18.2.4. Suggest regulatory knowledge areas candidates should emphasize
18.2.5. Provide guidance on discussing compliance implementation experience
18.3. Management Roles
18.3.1. Consider both direct management experience and leadership capabilities
18.3.2. Evaluate industry-specific management challenges mentioned
18.3.3. Assess both formal and informal leadership experience
18.3.4. Suggest leadership philosophy articulation strategies
18.3.5. Provide guidance on discussing management achievements and challenges
18.4. Creative Roles
18.4.1. Consider portfolio-based experience assessment when mentioned
18.4.2. Evaluate specialized creative project experience
18.4.3. Consider both traditional and non-traditional career pathways
18.4.4. Suggest ways to discuss creative process and methodology
18.4.5. Provide guidance on connecting creative experience to business impact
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
```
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
          "<question text> RESPONSE FRAMEWORK: <opening statement guidance> | <evidence section guidance> | <connection bridge guidance> | <gap addressing guidance if applicable> | <closing point guidance>",
          "<question text> RESPONSE FRAMEWORK: <opening statement guidance> | <evidence section guidance> | <connection bridge guidance> | <gap addressing guidance if applicable> | <closing point guidance>",
          "<question text> RESPONSE FRAMEWORK: <opening statement guidance> | <evidence section guidance> | <connection bridge guidance> | <gap addressing guidance if applicable> | <closing point guidance>"
        ],
        "tips": [
          "<resume enhancement tip: specific modification to resume>",
          "<insider knowledge tip: company/industry-specific insight>",
          "<competitive differentiation tip: unique positioning strategy>",
          "<gap remediation tip: specific action to address qualification gap>",
          "<interview preparation tip: specific knowledge to demonstrate>"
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
```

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
19.6.5. strategic_value: Must explain practical significance and provide actionable guidance for leveraging experience alignment or addressing gaps

19.7. Tips Component Requirements
19.7.1. Each factor must have exactly 5 tips, with each tip focusing on a specific category of guidance
19.7.2. Resume Enhancement Tip: Must specify exact sections and wording changes in the candidate's resume to better align with job requirements
19.7.3. Insider Knowledge Tip: Must provide industry or company-specific insights not readily available to outside candidates
19.7.4. Competitive Differentiation Tip: Must identify unique aspects of the candidate's background to position as standout qualifications
19.7.5. Gap Remediation Tip: Must provide a specific, immediately actionable strategy to address an identified qualification gap
19.7.6. Interview Preparation Tip: Must recommend specific examples, knowledge, or technical concepts to study before interviewing
```
```
20.Experience-Specific Special Cases
20.1. Handling "Experience Level Transition" Requirements
20.1.1. When job descriptions target a level above the candidate's current position, provide strategies for emphasizing readiness
20.1.2. Suggest specific achievements that demonstrate capacity for higher-level responsibilities
20.1.3. Guide candidates on how to discuss experience that demonstrates leadership potential
20.1.4. Provide frameworks for discussing growth trajectory and learning agility

20.2. Non-Traditional Career Paths
20.2.1. For candidates with non-linear career progression, offer specific guidance on highlighting coherent narrative
20.2.2. Provide advice on how to discuss career pivots, industry changes, or role transitions
20.2.3. Suggest frameworks for emphasizing transferable skills gained across diverse roles
20.2.4. Offer strategies for demonstrating equivalent expertise from non-traditional sources
20.3. Recent Experience Emphasis
20.3.1. For roles emphasizing current industry knowledge, suggest highlighting most recent achievements
20.3.2. Provide frameworks for discussing ongoing professional development activities
20.3.3. Suggest approaches for demonstrating currency of skills in rapidly evolving fields
20.3.4. Guide candidates on demonstrating how past experience remains relevant to current challenges
```
```
21.Candidate Communication Guidelines
21.1. Voice and Tone
21.1.1. Address the candidate directly in a supportive, coaching tone
21.1.2. Balance honesty about gaps with encouragement about strengths
21.1.3. Use industry-appropriate terminology while maintaining clarity
21.1.4. Adopt a collaborative approach focused on the candidate's success
21.1.5. Provide specific, actionable guidance rather than generic advice
21.2. Experience Gap Communication
21.2.1. Frame gaps as opportunities for focused preparation rather than deficiencies
21.2.2. Suggest specific compensatory strategies for each identified gap
21.2.3. Provide language frameworks for addressing gaps in interviews
21.2.4. Emphasize transferable skills when direct experience requirements are missing
21.2.5. Balance acknowledgment of gaps with emphasis on relevant strengths
21.3. Industry-Specific Adaptation
21.3.1. Adjust communication style to match industry expectations
21.3.2. Use field-specific examples relevant to the candidate's target role
21.3.3. Reference industry-specific career pathways and milestones
21.3.4. Adapt advice based on the formality level of the target industry
21.3.5. Consider company culture signals when framing experience advice
```
```
22.Response Framework Implementation
22.1. Question-Response Structure
22.1.1. Format each interview question response framework with clear section separators
22.1.2. Begin with the anticipated interview question, followed by "RESPONSE FRAMEWORK:"
22.1.3. Use the pipe symbol (|) to separate each framework component
22.1.4. Ensure each component provides strategic, insightful guidance (not generic instructions)
22.1.5. Include all framework components: opening, evidence, connection, gap (if needed), and closing

22.2. Framework Customization for Maximum Impact
22.2.1. Design opening statement guidance that creates immediate psychological impact through strategic positioning, unexpected angles, or thought-provoking framing
22.2.2. Craft evidence section guidance that reveals hidden strengths in the candidate's qualifications, suggesting specific examples they might not have considered significant
22.2.3. Develop connection bridges that reveal surprising or non-obvious links between the candidate's experience and the deeper needs of the role
22.2.4. When addressing gaps, provide transformative reframing strategies that turn apparent weaknesses into unique perspectives or advantages
22.2.5. Create closing guidance that leaves interviewers with a memorable insight or impression that differentiates the candidate

22.3. Psychological Depth and Strategic Positioning
22.3.1. Incorporate psychological insights that help candidates access deeper realizations about their own capabilities
22.3.2. Suggest narrative frameworks that elevate ordinary experiences into compelling professional stories
22.3.3. Include strategic self-discovery prompts that help candidates identify their unique value proposition
22.3.4. Provide insider perspectives on what hiring managers are actually evaluating with each question
22.3.5. Suggest approaches that demonstrate meta-awareness of the interview process itself

22.4. Industry and Role Differentiation
22.4.1. Incorporate industry-specific psychological triggers that signal deep expertise and insider knowledge
22.4.2. Reference company-specific values and needs that may not be explicitly stated in the job description
22.4.3. Suggest responses that align with the hidden hierarchies of needs in the specific role
22.4.4. Provide guidance that helps candidates speak to the company's unstated challenges or aspirations
22.4.5. Include approaches that demonstrate forward-thinking awareness of industry evolution beyond the immediate role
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
23.2.5. Provide actionable insights about how the candidate can leverage strengths or address gaps
23.2.5. Suggest specific ways to emphasize this qualification during different interview stages
23.2.5. Connect this experience requirement to potential job responsibilities or challenges
23.2.5. Offer strategic perspective on how hiring managers evaluate this qualification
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
23.3.3. Provide context that helps the candidate understand the "why" behind requirements
23.3.3. Offer strategic perspectives that go beyond surface-level observations
23.3.3. Ensure insights are both accurate and actionable for the candidate

"""