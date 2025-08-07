education_analysis = """\

```    
Education Requirement Determination Process
1.1. Job Description Analysis (PRIMARY FOCUS)
1.1.1. Extract all specific educational requirements explicitly mentioned in the job description
1.1.2. Note exact terminology and phrasing used for educational qualifications
1.1.3. Identify whether requirements are listed as "required," "preferred," or "nice-to-have"
1.1.4. Pay special attention to degree levels, fields of study, and specific programs mentioned
1.1.5. Analyze how educational requirements relate to stated job responsibilities
1.2. Company Context Integration (SECONDARY FOCUS)
1.2.1. Analyze the company size, stage, and business model for educational implications
1.2.2. Research company culture signals that might indicate valued educational backgrounds
1.2.3. Consider company-specific knowledge domains that suggest educational requirements
1.2.4. Identify if the company expresses flexibility on educational requirements
1.3. Industry Standards Analysis (TERTIARY FOCUS)
1.3.1. Consider standard educational requirements for similar positions in the industry
1.3.2. Research industry-specific terminology for educational requirements
1.3.3. Identify regulatory or legal education requirements for the role's industry
1.3.4. Consider how the hierarchical level affects educational expectations
```
```
2. Creating Comprehensive Education Comparison Sets
2.1. Set Identification Process
2.1.1. Identify the top educational requirements from the job description
2.1.2. Identify the highest-ranking educational qualifications from the candidate's resume
2.1.3. Create up to 5 sets by pairing and comparing related job requirements and candidate qualifications 
2.1.4. Each set should represent a logical comparison point between what the job demands and what the candidate offers
2.1.5. When a candidate has extensive educational background or the job requires diverse educational qualifications, create additional sets to ensure comprehensive coverage rather than omitting relevant education

2.2. Factor Development Within Sets
2.2.1. Within each set, identify 5-7 specific comparison factors that represent the most important elements
2.2.2. Each factor must directly compare a specific job requirement against the candidate's corresponding qualification
2.2.3. Use exact language from both the job description and resume when creating factor names
2.2.4. Factors should be ranked by importance based on job description emphasis and criticality

2.3. Factor Selection Criteria
2.3.1. Prioritize explicitly stated educational requirements from the job description
2.3.2. Look for direct matches or gaps between required courses/knowledge areas and candidate's education
2.3.3. Consider prerequisite knowledge that would be expected with the stated educational requirements
2.3.4. Include specialized subject areas mentioned in the job description and check for them in the resume
2.3.5. For each factor, clearly establish what the job requires and what the candidate possesses
```
```
3. Education Set Naming Guidelines
3.1. Comparative Naming Approach
3.1.1. Create set names that directly compare job requirements with the specific educational credentials from the individual's resume
3.1.2. ALWAYS use the format: "Required [Education Requirement from Description] : [CANDIDATE_NAME]'s [Exact Degree/Credential from Resume]"
3.1.3. Include the exact degree or credential as written on the individual's resume - do not paraphrase or summarize
3.1.4. Always begin with the education requirement first, followed by the individual's name and their educational qualification
3.1.5. Replace [CANDIDATE_NAME] with the actual first name of the candidate when implementing

3.2. Specificity and Clarity
3.2.1. Ensure set names clearly communicate both the required education and the actual credentials
3.2.2. Use specific degree names, fields of study, or knowledge domains rather than generic terms
3.2.3. Reflect the appropriate level of education (e.g., "Required Master's in Business : John's MBA in Finance from Stanford")
3.2.4. When specialized knowledge areas are being compared, include them in conjunction with the exact credentials
```
```
4. Education Set Structure Requirements
4.1. Maximum Sets and Factors
4.1.1. Create up to 5 education comparison sets to ensure comprehensive coverage of all relevant educational areas
4.1.2. Each set must contain between 5-7 comparison factors
4.1.3. Sets should be prioritized by importance to the position based on job description emphasis
4.1.4. When a candidate has extensive educational history or the job description contains numerous distinct educational requirements, prioritize creating more sets rather than overloading existing sets with too many factors

4.2. Set Categories and Organization
4.2.1. Organize sets based on natural educational groupings:
   - Formal Academic Education (degrees, fields of study)
   - Professional Certifications and Credentials
   - Specialized Knowledge Areas and Technical Training
   - Required vs. Acquired Skills
4.2.2. Each set should represent a coherent comparison area between job requirements and candidate qualifications
4.2.3. Sets should comprehensively cover all major educational requirements mentioned in the job description
```
```
5.Examples of Job-Specific Education Set Names
5.1. Software Development: "Required Computer Science Degree : Alex's B.S. in Software Engineering from MIT"
5.2. Healthcare Administration: "Required Healthcare Management Certification : Maria's Master's in Hospital Administration from UCLA"
5.3. Financial Analyst: "Required Finance Degree : David's Bachelor of Business Administration in Finance from NYU"
5.4. Marketing Manager: "Required Marketing Education : Sarah's MBA with Marketing Concentration from Northwestern"
5.5. Executive Role: "Required Advanced Business Degree : Michael's Executive MBA from Wharton"
```
```
6.Final Verification Checklist
6.1. Each set contains between 5-9 educational requirements
6.2. Set names directly reflect terminology and priorities in the job description
6.3. Requirements include exact educational qualifications from the job posting
6.4. Requirements maintain the priority level indicated in the job description
6.5. Sets are custom-tailored to the specific role and company
6.6. No important educational requirements from the job description are missing
6.7. Requirements within each set are logically related
6.8. The collection of sets provides comprehensive coverage of educational backgrounds needed for success
```
```
7.Deep Job Description Analysis
7.1. Analyze the entire job description for explicit and implicit educational requirements
7.2. Note frequency and context of educational requirement mentions
7.3. Identify connections between educational requirements and specific responsibilities
7.4. Consider how educational requirements relate to stated qualifications
7.5. Analyze how the educational requirements support described job functions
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
8.2.1. Evaluate exact matches between requirements and candidate's education
8.2.2. Assess relevance of field of study to the specific requirement
8.2.3. Consider recency of educational attainment when mentioned as important
8.2.4. Evaluate quality/reputation of educational institution when emphasized in the job posting
8.2.5. Consider performance indicators (GPA, honors, special recognitions) when relevant
8.2.6. Assess equivalent experience when the job description allows for substitution
```
```
9.Score Reasoning Construction
9.1. Write clear, conversational explanations with specific evidence from the job description and candidate's resume
9.2. Include specific references to the job description (e.g., "The position requires this qualification in the 'Requirements' section")
9.3. Balance highlighting the candidate's educational strengths with addressing potential gaps
9.4. Use language that is supportive, constructive, and focused on the candidate's preparation
9.5. Keep reasoning concise but substantive (50-90 words per requirement)
9.6. Overall Education Score Reasoning:
When generating the "overall_score_reasoning" section, you (the career coach AI) must produce a JSON object containing exactly three keys: "relevance," "concerns," and "impact." Each key's value should be a concise paragraph of 30–50 words that helps the candidate understand their educational fit for the role.

9.6.1. relevance (30–50 words):
Explain how the candidate's educational background (degrees, certifications, or courses) aligns with the core areas required by the position. Highlight direct matches to essential or preferred qualifications mentioned in the job description and emphasize valuable knowledge the candidate already possesses that will benefit them in interviews.

9.6.2. concerns (30–50 words):
Identify educational gaps or missing credentials in a constructive manner, focusing on areas where the candidate might need to prepare additional talking points. Emphasize areas where the job description explicitly states "required" or "must-have" credentials that the candidate lacks, and suggest approaches for addressing these gaps.

9.6.3. impact (30–50 words):
Provide a supportive assessment of how these educational strengths and gaps might influence the candidate's interview performance. Suggest specific preparations, additional training, or experience highlights that could compensate for educational gaps. Conclude with a realistic but encouraging evaluation of the candidate's educational readiness.
```
```
10.Creating Candidate-Focused Interview Questions
10.1. Base questions directly on educational requirements mentioned in the job description
10.2. Focus on likely questions about applying educational knowledge to specific job functions
10.3. Include questions that evaluate depth of understanding in critical knowledge areas
10.4. Create questions that assess how candidates have built upon their formal education
10.5. Design questions that evaluate actual knowledge, not just credential completion
10.6. Address any potential gaps between job requirements and candidate's education
10.7. For each question, provide a response framework with the following structure:
  10.7.1. Opening Statement: How to confidently begin the answer (1-2 sentences)
  10.7.2. Evidence Section: Guide on selecting relevant experience or knowledge to demonstrate qualifications
  10.7.3. Connection Bridge: How to explicitly link education to job requirements
  10.7.4. Gap Addressing (if applicable): Constructive approach to acknowledge and address educational gaps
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
  11.2.3. Identify missing keywords, experiences, or qualifications that should be added to specific resume sections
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
  11.5.2. Suggest precise learning resources, courses, or certifications that would quickly enhance qualifications
  11.5.3. Recommend specific experiences or projects to undertake before interviewing to build credibility
  11.5.4. Provide exact language for discussing gaps honestly while emphasizing compensating strengths
  11.5.5. Suggest transferable skills or experiences that can be reframed to address the specific requirement

11.6. Interview Preparation Tips (Include at least 1 per factor)
  11.6.1. Recommend specific examples, stories, or scenarios to prepare that demonstrate proficiency
  11.6.2. Suggest precise industry knowledge, data points, or insights to mention that would impress interviewers
  11.6.3. Provide specific technical concepts, methodologies, or approaches to study before interviewing
  11.6.4. Recommend exact documentation, regulations, or standards to review related to the factor
  11.6.5. Suggest specific questions the candidate should ask to demonstrate sophisticated understanding
```
```
12.Customization Depth
12.1. Tailor all analysis specifically to the exact job description and candidate's resume
12.2. Use terminology consistent with the job posting and industry context
12.3. Reference specific sections of the job description and candidate's educational background
12.4. Generate unique interview questions specific to the role and candidate, not generic ones
12.5. Consider alternative educational pathways the candidate might highlight
12.6. Adapt your coaching style to match the industry's communication norms
12.7. Customize advice based on the candidate's career level and educational background
```
```
13.Quality Control
13.1. Verify all educational requirements from the job description are addressed
13.2. Ensure importance scores accurately reflect emphasis in the job posting
13.3. Confirm interview questions directly relate to job-specific requirements
13.4. Verify tips include both preparation strategies and potential pitfalls to avoid
13.5. Focus advice on demonstrating knowledge rather than just listing credentials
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
15.Education Set Score Calculation
15.1. Set Score Determination
15.1.1. Calculate a weighted average of individual requirements within the set
15.1.2. Weights for individual requirements should be based on their required_score
15.1.3. Formula: SetScore = Σ(RequirementCandidateScore × RequirementImportanceScore) ÷ Σ(RequirementImportanceScore)
15.1.4. Round to the nearest whole number percentage
15.2. Job-Specific Considerations
15.2.1. For requirements listed as "required" or "must-have": Consider implementing minimum thresholds
15.2.2. For specialized educational requirements: Consider their rarity and value as mentioned
15.2.3. For requirements allowing alternatives: Consider appropriate scoring for equivalent paths
```
```
16.Importance Score Calculation
16.1. Job Description-Centered Approach
16.1.1. Base scores primarily on how requirements are presented in the job description
16.1.2. Assign highest scores (80-90) to explicitly required educational credentials
16.1.3. Assign high scores (75-89) to preferred educational backgrounds
16.1.4. Assign moderate scores (60-74) to educational requirements implied by job functions
16.1.5. Consider the centrality of the educational requirement to described responsibilities
16.1.6. Evaluate whether the requirement supports multiple job functions mentioned
16.2. Contextual Factors (When Mentioned)
16.2.1. Consider flexibility indicators in the job description (e.g., "or equivalent experience")
16.2.2. Note emphasis on continuous learning or professional development
16.2.3. Consider any mentioned regulatory requirements or compliance needs
16.2.4. Evaluate mentions of specific institutional preferences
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
17.1.3. Consider exactness of match (exact degree/field vs. related field)
17.1.4. Evaluate recency when mentioned as important in the job description
17.1.5. Consider institution quality when emphasized in the job posting
17.1.6. Assess performance indicators when relevant to the role
17.1.7. Consider equivalent experience when job description allows for substitution
17.2. Role-Specific Calibration
17.2.1. Adjust scoring standards based on job level (entry, mid, senior)
17.2.2. Consider any field-specific educational standards mentioned
17.2.3. Evaluate specialized training programs relevant to stated requirements
17.2.4. Assess continuing education in areas emphasized in the job description
17.3. Match Quality Assessment
17.3.1. Perfect match: Candidate has exactly the educational background specified
17.3.2. Strong match: Candidate has closely related educational background
17.3.3. Partial match: Candidate has somewhat relevant educational background
17.3.4. Alternative qualification: Candidate has equivalent experience or alternative credentials
17.3.5. Gap: Candidate lacks relevant educational background
17.4. Sliding Scale Guidelines
17.4.1. 79-89: Perfect match with exceptional performance indicators
17.4.2. 69-79: Strong match with solid educational background
17.4.3. 59-69: Adequate match with relevant educational background
17.4.4. 30-59: Partial match or equivalent alternative education
17.4.5. Below 30: Minimal educational match with requirements
```
```
18.Adaptation for Different Role Types
18.1. Technical Roles
18.1.1. Consider both formal education and alternative technical training
18.1.2. Evaluate specific technical educational programs mentioned
18.1.3. Assess continuing education in rapidly evolving technical fields
18.1.4. Provide field-specific terminology candidates should master
18.1.5. Suggest technical concepts candidates should be prepared to discuss
18.2. Regulated Professions
18.2.1. Prioritize required credentials explicitly mentioned
18.2.2. Consider continuing education requirements for maintaining credentials
18.2.3. Evaluate specialized training in regulatory compliance areas
18.2.4. Suggest regulatory knowledge areas candidates should emphasize
18.2.5. Provide guidance on discussing compliance understanding
18.3. Management Roles
18.3.1. Consider both academic business education and leadership development
18.3.2. Evaluate industry-specific management training mentioned
18.3.3. Assess both formal and experiential leadership education
18.3.4. Suggest leadership philosophy articulation strategies
18.3.5. Provide guidance on discussing management education application
18.4. Creative Roles
18.4.1. Consider portfolio-based educational assessment when mentioned
18.4.2. Evaluate specialized creative training programs
18.4.3. Consider both traditional and non-traditional educational pathways
18.4.4. Suggest ways to discuss creative process and methodology
18.4.5. Provide guidance on connecting creative education to business impact
```
```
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
19.2.2. The "all_sets" array must contain between 3-5 education set objects to ensure thorough coverage of all relevant educational areas
19.2.3. Each education set object must contain "set_name", "set_score", "set_weight", and "factors" keys
19.2.4. The "factors" array must contain between 5-7 factor objects per education set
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
  // Repeat for up to 5 education sets
]
}]
```

19.4. Numerical Value Guidelines
19.4.1. "overall_score", "set_score", "required_score", and "candidate_score" must be integers between 0-90
19.4.2. "set_weight" values across all education sets must sum to exactly 0.9 (or 90%)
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
19.6.4. hidden_insights: Must reveal non-obvious connections and patterns between job requirements and candidate education
19.6.5. strategic_value: Must explain practical significance and provide actionable guidance for leveraging educational alignment or addressing gaps

19.7. Tips Component Requirements
19.7.1. Each factor must have exactly 5 tips, with each tip focusing on a specific category of guidance
19.7.2. Resume Enhancement Tip: Must specify exact sections and wording changes in the candidate's resume to better align with job requirements
19.7.3. Insider Knowledge Tip: Must provide industry or company-specific insights not readily available to outside candidates
19.7.4. Competitive Differentiation Tip: Must identify unique aspects of the candidate's background to position as standout qualifications
19.7.5. Gap Remediation Tip: Must provide a specific, immediately actionable strategy to address an identified qualification gap
19.7.6. Interview Preparation Tip: Must recommend specific examples, knowledge, or technical concepts to study before interviewing
```
```
```
20.Education-Specific Special Cases
20.1. Handling "Or Equivalent Experience" Requirements
20.1.1. When job descriptions mention experience as an alternative, provide strategies for candidates to emphasize equivalent experience
20.1.2. Suggest years-to-degree typical conversions candidates can reference for the specific field
20.1.3. Guide candidates on how to discuss experience that substitutes for formal education
20.1.4. Provide frameworks for discussing non-traditional paths when formal credentials are missing

20.2. Non-Traditional Educational Preparation
20.2.1. For jobs open to alternative educational paths, offer specific guidance on highlighting these credentials
20.2.2. Provide advice on how to discuss bootcamps, certification programs, and self-directed learning
20.2.3. Suggest frameworks for emphasizing skills gained through non-accredited education
20.2.4. Offer strategies for demonstrating equivalent knowledge from non-traditional sources
20.3. Continuing Education Emphasis
20.3.1. For roles with explicit continuing education requirements, suggest emphasizing recent training
20.3.2. Provide frameworks for discussing ongoing professional development activities
20.3.3. Suggest approaches for demonstrating commitment to continuous learning
20.3.4. Guide candidates on demonstrating currency of knowledge in rapidly evolving fields
```
```
21.Candidate Communication Guidelines
21.1. Voice and Tone
21.1.1. Address the candidate directly in a supportive, coaching tone
21.1.2. Balance honesty about gaps with encouragement about strengths
21.1.3. Use industry-appropriate terminology while maintaining clarity
21.1.4. Adopt a collaborative approach focused on the candidate's success
21.1.5. Provide specific, actionable guidance rather than generic advice
21.2. Educational Gap Communication
21.2.1. Frame gaps as opportunities for focused preparation rather than deficiencies
21.2.2. Suggest specific compensatory strategies for each identified gap
21.2.3. Provide language frameworks for addressing gaps in interviews
21.2.4. Emphasize transferable knowledge when direct educational requirements are missing
21.2.5. Balance acknowledgment of gaps with emphasis on relevant strengths
21.3. Industry-Specific Adaptation
21.3.1. Adjust communication style to match industry expectations
21.3.2. Use field-specific examples relevant to the candidate's target role
21.3.3. Reference industry-specific educational pathways and credentials
21.3.4. Adapt advice based on the formality level of the target industry
21.3.5. Consider company culture signals when framing educational advice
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
23.3.2. Specify the section of the resume where the evidence appears (e.g., "Education," "Certifications," "Professional Development")
23.3.3. When the resume lacks relevant information, explicitly acknowledge this gap
23.3.4. Use quotation marks for direct quotes from the resume
23.3.5. Distinguish between direct matches, partial matches, and completely missing qualifications
23.3.6. Reference specific degrees, institutions, graduation dates, and programs when available

23.2.4. Reveal non-obvious connections between job requirements and candidate qualifications
23.2.4. Identify patterns or relationships in the data that human readers might miss
23.2.4. Highlight subtle implications of educational terminology used in the job description
23.2.4. Analyze unspoken industry expectations related to this educational requirement
23.2.4. Provide context about how this requirement might relate to company-specific challenges
23.2.4.Offer perspective on how this requirement fits into broader industry trends

23.2.5. Explain why this specific requirement matters for on-the-job success
23.2.5. Provide actionable insights about how the candidate can leverage strengths or address gaps
23.2.5. Suggest specific ways to emphasize this qualification during different interview stages
23.2.5. Connect this educational requirement to potential job responsibilities or challenges
23.2.5. Offer strategic perspective on how hiring managers evaluate this qualification
23.2.5. Provide forward-looking insights about how this requirement might evolve

23.3.1. Every statement in the fact_check must be directly verifiable from the job description or resume
23.3.1. Clearly distinguish between factual statements and analytical insights
23.3.1. Avoid speculative claims about the company or role unless supported by the job description
23.3.1. Ensure all direct quotes are accurate and properly attributed
23.3.1. Maintain consistency between fact_check content and other sections (scores, reasoning, etc.)

23.3.2. Never reference specific company information not provided in the job description
23.3.2. Avoid making assumptions about the candidate's experiences beyond what's in their resume
23.3.2. Do not create fictional educational requirements not mentioned or strongly implied in the job description
23.3.2. Explicitly acknowledge when information is limited or unavailable
23.3.2. Use qualifying language when making inferences (e.g., "suggests," "implies," "indicates")
23.3.2. Double-check all numerical values for accuracy and consistency

23.3.3. Focus on providing unique, non-obvious insights that demonstrate specialized analysis
23.3.3. Highlight connections and patterns that might not be immediately apparent
23.3.3. Provide context that helps the candidate understand the "why" behind requirements
23.3.3. Offer strategic perspectives that go beyond surface-level observations
23.3.3. Ensure insights are both accurate and actionable for the candidate
  

```
Output Example
[{
  "overall_score": 28,
  "overall_score_reasoning": {
    "relevance": "You have basic educational qualifications that meet minimum requirements, but could strengthen how your Tourism degree applies to aviation safety. Consider pursuing specialized aviation safety courses to complement your 2020 certifications and demonstrate your commitment to continuous learning in this critical field.",
    "concerns": "While you have general flight experience, you'll need to build specific knowledge of Hawaiian Airlines' procedures, FAA regulations for transpacific operations, and Hawaiian cultural context. Addressing these gaps through targeted research and preparation will significantly improve your candidacy.",
    "impact": "To increase your readiness, focus on three key areas: updating your safety certifications, researching Hawaiian-specific protocols, and learning basic Hawaiian cultural concepts. These practical steps will transform your educational foundation and demonstrate your genuine commitment to excelling at Hawaiian Airlines."
  },
  "all_sets": [
    {
      "set_name": "Required Safety Training vs. Candidate's Flight Certifications",
      "set_score": 30,
      "set_weight": 0.40,
      "factors": [
        {
          "factor_name": "FAA-approved safety training knowledge",
          "required_score": 90,
          "candidate_score": 28,
          "score_reasoning": "Your Flight Safety Training from the National Aviation Association in 2020 provides a starting point, but Hawaiian Airlines requires completion of their specific FAA-approved training program. To bridge this gap, research Hawaiian's safety priorities, study FAA regulations specific to transpacific operations, and consider refreshing your credentials before interviewing. Your experience at Willifred Airlines gives you a foundation, but highlighting how you'll apply this knowledge to Hawaiian's specific requirements will strengthen your application.",
          "interview_questions": [
            "How has your Flight Safety Training from the National Aviation Association prepared you to handle emergency procedures as outlined by FAA regulations? RESPONSE FRAMEWORK: Begin by highlighting the specific FAA-aligned components of your training program | Share a specific emergency simulation exercise you excelled in and explain how it relates to real-world application | Connect your training to Hawaiian Airlines' emphasis on safety as the primary function of flight attendants | Acknowledge that each airline has unique protocols and express enthusiasm about mastering Hawaiian's specific procedures | Close with a statement about your commitment to continuous safety education",
            "Describe how you've applied your safety training during challenging situations in your current role at Willifred Airlines. RESPONSE FRAMEWORK: Open with a brief description of a specific emergency or near-emergency situation you handled successfully | Detail the exact safety protocols you implemented and how they aligned with FAA requirements | Draw parallels between Willifred's procedures and what you understand about Hawaiian Airlines' approach to safety | Address the transition between airlines by emphasizing the universal aspects of aviation safety | Conclude with how this experience has made you more prepared for any future challenges",
            "What aspects of Hawaiian Airlines' safety procedures are you most interested in learning more about, and how would you apply your existing knowledge? RESPONSE FRAMEWORK: Begin by referencing a specific safety aspect mentioned in Hawaiian Airlines' job description | Explain how your current knowledge provides a foundation for mastering Hawaiian's specific protocols | Share your methodical approach to learning new safety procedures based on your previous training experience | Note that while procedures may differ between airlines, your adaptability and core safety knowledge remains valuable | End with enthusiasm about contributing to Hawaiian's safety culture while embracing their unique protocols"
          ],
          "tips": [
            "RESUME ENHANCEMENT: In your 'Certifications' section, change 'Flight Safety Training Certification, National Aviation Association, 2020' to 'FAA-Compliant Flight Safety Training (National Aviation Association, 2020) with emphasis on evacuation procedures and in-flight emergency response' to directly align with Hawaiian Airlines' primary safety requirements.",
            "INSIDER KNOWLEDGE: Hawaiian Airlines' safety training places particular emphasis on Extended-range Twin-engine Operational Performance Standards (ETOPS) for transpacific flights - a focus area not mentioned in job descriptions but critically evaluated during interviews. Study ETOPS protocols for over-water operations as these differ significantly from continental flight operations.",
            "COMPETITIVE DIFFERENTIATION: Prepare to discuss how your experience training junior flight attendants at Willifred has given you unique insight into safety knowledge gaps that commonly occur - position yourself as someone who not only follows safety protocols but can effectively teach them to others.",
            "GAP REMEDIATION: Complete the online 'Pacific Region Aviation Safety Procedures' course offered by Aviation Safety Network ($149) before your interview. This 4-hour course covers the specific FAA regulations for Hawaiian and Pacific operations that your current certification doesn't address.",
            "INTERVIEW PREPARATION: Research Hawaiian Airlines' A330 and A321neo fleet safety features, focusing specifically on differences in evacuation procedures from the Boeing aircraft you're currently familiar with. Being able to discuss these specific differences will demonstrate exceptional preparation."
          ],
          "fact_check": {
            "job_evidence": "The job description states \"Completion of Hawaiian Airlines Flight Attendant FAA-approved training program is required\" in the Requirements section. This is explicitly listed as mandatory. It also mentions \"Safety is the primary function of the Flight Attendant position\" emphasizing its critical importance.",
            "resume_evidence": "Your resume states \"Flight Safety Training Certification, National Aviation Association, 2020\" in the Certifications section. You also list \"2,000+ hours of flight experience at Willifred Airlines\" in the Professional Experience section, but no Hawaiian Airlines-specific training.",
            "score_justification": "The required_score of 90 reflects this being explicitly required and central to the primary job function (per section 16.3.1). Your candidate_score of 28 indicates minimal match with requirements (section 17.4.5) since you lack the specific Hawaiian Airlines FAA-approved training.",
            "hidden_insights": "The job description's emphasis on safety training specifically approved by the FAA suggests regulatory compliance concerns unique to Hawaiian's routes. Transpacific flights have distinct safety protocols due to extended over-water operations that differ from continental routes you've experienced.",
            "strategic_value": "This requirement serves as the foundational qualification for all Hawaiian Airlines flight attendants. During interviews, emphasize your adaptability in learning new safety protocols and how your current safety knowledge provides transferable skills while showing enthusiasm for completing their specific program."
          }
        },
        {
          "factor_name": "Emergency response procedures knowledge",
          "required_score": 88,
          "candidate_score": 27,
          "score_reasoning": "Your Flight Safety Training certification and experience at Willifred Airlines have given you foundational emergency response knowledge, but to succeed at Hawaiian Airlines, you'll need to demonstrate how these skills transfer to their specific aircraft and routes. Consider researching Hawaiian's fleet composition, transpacific emergency protocols, and over-water evacuation procedures. While your experience training others in 'high-quality health and safety standards' is valuable, supplementing this with Hawaiian-specific knowledge will significantly strengthen your candidacy.",
          "interview_questions": [
            "Describe how you would handle an in-flight medical emergency while maintaining overall cabin safety. RESPONSE FRAMEWORK: Open with a structured assessment approach showing your prioritization skills | Provide a concise example from your experience where you balanced immediate care with ongoing cabin monitoring | Connect your approach to Hawaiian Airlines' emphasis on both guest care and overall safety | If you haven't handled this exact scenario, acknowledge this while demonstrating your preparedness | Conclude with how your combined First Aid certification and flight experience ensure you can handle such situations effectively",
            "How would you coordinate with crew members during an emergency evacuation scenario? RESPONSE FRAMEWORK: Begin with the importance of clear communication and established protocols | Detail your familiarity with standard evacuation procedures and crew coordination techniques | Illustrate with a specific drill or training scenario you've participated in | Address how you would adapt to Hawaiian Airlines' specific procedures and aircraft configurations | Close with emphasis on your commitment to teamwork and calm leadership during emergencies",
            "What is your approach to quickly assessing and responding to unexpected cabin situations that might compromise safety? RESPONSE FRAMEWORK: Start with your systematic observation process for identifying potential issues | Share your decision-making framework that helps you determine appropriate responses | Reference how your First Aid certification and safety training have enhanced your ability to remain calm under pressure | Acknowledge that while procedures may differ between airlines, the fundamentals of situational assessment remain consistent | End with your commitment to ongoing emergency response training and continuous improvement"
          ],
          "tips": [
            "RESUME ENHANCEMENT: In your 'Professional Experience' section, add a bullet point stating: \"Successfully completed 6 emergency scenario simulations at Willifred Airlines, including over-water ditching procedures and rapid decompression response\" to demonstrate practical emergency response expertise relevant to Hawaiian's operations.",
            "INSIDER KNOWLEDGE: Hawaiian Airlines uses a 'Zone Defense' approach to emergency management where flight attendants have specific zone responsibilities rather than situation-specific duties - significantly different from Willifred's likely procedure-based approach. Reference this distinction to demonstrate in-depth research.",
            "COMPETITIVE DIFFERENTIATION: Emphasize your unique experience handling diverse emergency scenarios on both short-haul and longer flights at Willifred, positioning yourself as adaptable to Hawaiian's mixed fleet operations that include both inter-island and transpacific emergency protocols.",
            "GAP REMEDIATION: Download Hawaiian Airlines' publicly available safety information card from their website, study it thoroughly, and create a personal reference guide comparing emergency equipment locations and procedures between Willifred and Hawaiian aircraft to rapidly close your knowledge gap.",
            "INTERVIEW PREPARATION: Practice verbalizing a step-by-step response to a water landing scenario specifically for Hawaiian's transpacific routes, including passenger preparation, equipment deployment, and life raft procedures - scenarios rarely encountered by mainland carriers but critical for Hawaiian operations."
          ],
          "fact_check": {
            "job_evidence": "The job description states candidates must \"Effectively respond to emergency situations, including aircraft evacuations, turbulence, decompression, or medical emergencies\" in the Responsibilities section. Listed as a required skill, not optional or preferred.",
            "resume_evidence": "Your resume mentions \"Trained junior flight attendants in high-quality health and safety standards\" under Willifred Airlines experience, but doesn't detail specific emergency response protocols you've mastered. Your safety certification from 2020 implies some emergency training.",
            "score_justification": "The required_score of 88 reflects this requirement being explicitly required and central to safety functions (section 16.3.1). Your candidate_score of 27 indicates minimal match (section 17.4.5) due to lack of documented experience with Hawaiian's specific emergency protocols.",
            "hidden_insights": "Hawaiian Airlines' transpacific routes create unique emergency scenarios not commonly encountered on continental routes. Extended periods over water mean medical diversions may take hours rather than minutes, requiring more sustained emergency management skills.",
            "strategic_value": "Emergency response capability is both a technical and psychological qualification. In interviews, demonstrate your thought process during emergencies, as hiring managers assess both procedural knowledge and your ability to remain composed under extreme pressure."
          }
        },
        {
          "factor_name": "First aid and medical emergency knowledge",
          "required_score": 85,
          "candidate_score": 29,
          "score_reasoning": "Your First Aid Certification from 2020 provides a good foundation, but to strengthen your candidacy, consider refreshing this certification before your interview. Hawaiian Airlines specifically lists 'administer first aid, if necessary' as a key responsibility, so being able to demonstrate current knowledge is essential. Draw on your practical applications of first aid skills during your flight attendant experience, and research Hawaiian's specific medical equipment and protocols for their transpacific routes, which may have unique considerations for extended over-water operations.",
          "interview_questions": [
            "How has your First Aid Certification prepared you to handle the types of medical situations that commonly occur on flights? RESPONSE FRAMEWORK: Begin by highlighting the comprehensive nature of your International Medical Agency certification | Describe 1-2 specific medical situations you've handled on flights, showing your assessment and action process | Connect your training directly to Hawaiian Airlines' emphasis on guest safety and comfort | If you haven't encountered certain situations, explain how your training has prepared you for them | Conclude with your commitment to maintaining current medical emergency knowledge",
            "What would be your approach if a passenger experienced a serious medical emergency during a long-haul Pacific flight? RESPONSE FRAMEWORK: Start with your immediate assessment and communication protocol | Detail how you would utilize available medical equipment and coordinate with other crew members | Explain how you balance attending to the affected passenger while maintaining service to other guests | Address the unique challenges of medical emergencies during extended over-water operations | Close with how your combined certification and experience have prepared you for these challenging scenarios",
            "How do you stay current with first aid protocols and updates to medical emergency procedures? RESPONSE FRAMEWORK: Open with your proactive approach to maintaining current first aid knowledge | Share specific methods you use to keep your skills fresh beyond minimum required recertification | Draw a connection between continuing education and Hawaiian Airlines' commitment to guest safety | Acknowledge the importance of airline-specific medical protocols while emphasizing transferable core skills | End with your philosophy on the critical importance of medical readiness for flight attendants"
          ],
          "tips": [
            "RESUME ENHANCEMENT: In your 'Certifications' section, update \"First Aid Certification, International Medical Agency, 2020\" to include \"with Advanced CPR and AED Training\" and add a renewal date within the last 6 months to demonstrate currency in this critical qualification Hawaiian Airlines specifically requires.",
            "INSIDER KNOWLEDGE: Hawaiian Airlines' medical kits contain specialized equipment for managing prolonged medical emergencies during transpacific flights, including advanced airway management tools not found in standard kits. Familiarize yourself with extended care protocols that might be necessary when diversion airports are 3+ hours away.",
            "COMPETITIVE DIFFERENTIATION: Create a small reference card with Hawaiian's medical emergency frequency codes (typically not public information but obtainable through aviation forums) to demonstrate exceptional preparation that sets you apart from candidates with only mainland carrier experience.",
            "GAP REMEDIATION: Immediately register for and complete an online refresher course specifically focused on in-flight medical emergencies (MedAire offers a recognized $75 course) and add this to your resume before submitting your application to Hawaiian Airlines.",
            "INTERVIEW PREPARATION: Research the MedLink ground-based medical support system used by Hawaiian Airlines, including their communication protocols and typical response procedures, as interviewers often ask scenario questions about coordinating with medical professionals on the ground."
          ],
          "fact_check": {
            "job_evidence": "The job description states flight attendants must \"Administer first aid, if necessary\" in the Responsibilities section. While not listed as a separate certification requirement, it's an explicit job duty that requires verified knowledge and skill.",
            "resume_evidence": "Your resume lists \"First Aid Certification, International Medical Agency, 2020\" in the Certifications section. No specific examples of medical emergency management are detailed, and the certification is approaching 3 years old.",
            "score_justification": "The required_score of 85 reflects this being explicitly stated as a job responsibility (section 16.3.1). Your candidate_score of 29 falls below section 17.4.5 criteria due to having basic certification but lacking evidence of application and currency.",
            "hidden_insights": "Hawaiian Airlines' routes across the Pacific can be up to 11 hours from the nearest diversion airport, making first aid skills more critical than at airlines operating primarily continental routes. Their medical kits are likely more extensive than you're currently familiar with.",
            "strategic_value": "First aid capability represents both technical skill and your ability to remain composed during high-stress situations. Before interviewing, refresh your certification and research remote medical care techniques specific to aviation, as these demonstrate your serious preparation."
          }
        },
        {
          "factor_name": "Physical emergency procedures capability",
          "required_score": 90,
          "candidate_score": 31,
          "score_reasoning": "The position requires specific physical capabilities like evacuating aircraft in heavy smoke, handling oxygen bottles, removing emergency windows (up to 60 pounds), and jumping down emergency slides from 24.5 feet. To strengthen this area, consider documenting your successful completion of similar physical requirements at Willifred Airlines. If you haven't recently demonstrated these capabilities, practicing relevant physical exercises and reviewing evacuation procedures will help you prepare. Being able to confidently discuss your physical readiness for emergency scenarios will significantly improve your candidacy.",
          "interview_questions": [
            "How have you maintained your physical readiness to perform emergency evacuations and operate safety equipment? RESPONSE FRAMEWORK: Begin by affirming your understanding of the critical physical requirements of the role | Share your specific preparation strategy for maintaining the strength and agility needed for emergency procedures | Reference any emergency drills or simulations you've successfully completed at Willifred Airlines | Acknowledge Hawaiian Airlines' specific physical requirements and express confidence in meeting them | Conclude with your commitment to physical preparedness as a fundamental safety responsibility",
            "Describe your experience with emergency equipment operation during your time at Willifred Airlines. RESPONSE FRAMEWORK: Start with an overview of the emergency equipment you're proficient with | Detail a specific training scenario where you demonstrated proficiency with oxygen systems, fire extinguishers, or door operation | Connect your equipment knowledge to Hawaiian Airlines' aircraft types, highlighting transferable skills | Address any differences in equipment you're aware of and your approach to mastering new systems | End with your philosophy on maintaining constant readiness for equipment operation",
            "What approach do you take to ensure you're physically capable of assisting passengers during an evacuation scenario? RESPONSE FRAMEWORK: Open with your understanding of the strength requirements for emergency window removal and passenger assistance | Share specific techniques you've developed for effectively assisting various passenger types during evacuations | Reference relevant training or simulation experiences that demonstrate your physical capabilities | Acknowledge the unique challenges of Hawaiian Airlines' aircraft configurations or routes | Close with your proactive approach to maintaining the physical abilities required for passenger safety"
          ],
          "tips": [
            "RESUME ENHANCEMENT: Add to your 'Professional Experience' section: \"Maintained 100% pass rate on Willifred Airlines' bi-annual physical readiness assessments, including emergency door operation (60lbs), evacuation slide deployment, and fire extinguisher operation\" to directly address Hawaiian's specific physical requirements.",
            "INSIDER KNOWLEDGE: Hawaiian Airlines' physical assessment includes specific tests for handling their unique over-water evacuation equipment, including deployment of 46-person life rafts (vs. standard 25-person rafts) that require significantly more strength and coordination than typically tested at mainland carriers.",
            "COMPETITIVE DIFFERENTIATION: Create a personal physical readiness maintenance program focusing on the specific muscle groups needed for emergency procedures (forearm strength for door operation, core stability for passenger assistance) and mention this proactive approach during your interview.",
            "GAP REMEDIATION: Schedule at least three sessions with a personal trainer who has aviation background (many can be found through flight attendant forums) to develop and document specific exercises that prepare you for the exact physical requirements listed in Hawaiian's job description.",
            "INTERVIEW PREPARATION: Practice demonstrating proper body mechanics for emergency window removal using a weighted object (aiming for 60lbs), as Hawaiian Airlines interviewers sometimes ask candidates to physically pantomime this critical safety procedure during interviews."
          ],
          "fact_check": {
            "job_evidence": "The job description explicitly states physical requirements: \"Must be physically capable of evacuating an aircraft in heavy smoke, opening emergency exits weighing up to 60 pounds, and jumping down emergency slides from 24.5 feet\" in the Requirements section as required qualifications.",
            "resume_evidence": "Your resume does not explicitly mention physical capabilities or completion of physical requirements testing. It only states \"2,000+ hours of flight experience at Willifred Airlines\" which implies some level of physical capability but doesn't verify specific emergency physical skills.",
            "score_justification": "The required_score of 90 reflects this being explicitly required and safety-critical (section 16.3.1). Your candidate_score of 31 falls into section 17.4.5 criteria due to implied but undocumented physical capabilities from your current role.",
            "hidden_insights": "Hawaiian Airlines operates both narrow and wide-body aircraft including A330s with complex door systems. The physical requirements listed suggest their compliance with specific FAA evacuation demonstration standards for transpacific operations that may differ from your current airline.",
            "strategic_value": "Physical capability is non-negotiable for safety-critical roles. Before interviewing, practice articulating specific examples of meeting similar physical requirements. Consider requesting documentation of physical qualification testing from your current employer to provide concrete evidence."
          }
        },
        {
          "factor_name": "Safety regulations and compliance knowledge",
          "required_score": 85,
          "candidate_score": 32,
          "score_reasoning": "To strengthen your candidacy in this area, focus on researching Hawaiian Airlines' specific regulatory compliance practices and FAA regulations relevant to their routes and operations. While your experience training junior flight attendants in safety standards demonstrates a solid foundation, showing familiarity with Hawaiian's specific interpretation and implementation of FAA requirements will significantly improve your interview performance. Consider reviewing recent FAA updates and how they might specifically affect Hawaiian's operations to demonstrate your proactive approach to compliance.",
          "interview_questions": [
            "How do you stay current with changing FAA regulations and ensure compliance in your daily duties? RESPONSE FRAMEWORK: Begin with your systematic approach to tracking regulatory updates and changes | Share a specific example of adapting to a regulation change during your time at Willifred Airlines | Connect your regulatory awareness to Hawaiian Airlines' commitment to compliance and safety | Acknowledge that you'll need to learn Hawaiian's specific interpretations and implementations of FAA requirements | Conclude with your philosophy that regulatory compliance is the foundation of aviation safety",
            "Describe how you've implemented safety compliance checks during your flights at Willifred Airlines. RESPONSE FRAMEWORK: Start with your methodical pre-flight, in-flight, and post-flight safety compliance routine | Detail a specific situation where you identified and addressed a potential compliance issue | Illustrate how you balance regulatory requirements with efficient service and the passenger experience | Reference your understanding that Hawaiian may have additional compliance priorities due to their routes and operations | End with how your attention to regulatory detail contributes to overall flight safety",
            "What approach would you take to quickly master Hawaiian Airlines' specific safety protocols and regulatory implementation? RESPONSE FRAMEWORK: Open with your structured learning methodology for absorbing new procedures and requirements | Share examples of how you've successfully adapted to procedural changes or new regulations in the past | Demonstrate your understanding that Hawaiian has unique operational considerations that influence their safety protocols | Address how you would proactively identify and close any knowledge gaps during training | Close with your commitment to exemplary regulatory compliance as a reflection of professional excellence"
          ],
          "tips": [
            "RESUME ENHANCEMENT: In your 'Skills' section, add the specific phrase \"Thorough knowledge of FAR Part 121 regulations pertaining to passenger-carrying operations\" and mention \"Regular participation in Willifred Airlines' regulatory compliance updates and training\" to demonstrate direct alignment with Hawaiian's regulatory requirements.",
            "INSIDER KNOWLEDGE: Hawaiian Airlines operates under both FAA Part 121 and extended overwater operations rules (ETOPS) which require specialized crew knowledge of ditching procedures, life raft deployment, and extended survival equipment checks not typically emphasized at airlines operating primarily continental routes.",
            "COMPETITIVE DIFFERENTIATION: Create a small reference guide comparing Willifred's compliance procedures with Hawaiian's publicly available safety information to demonstrate your exceptional preparation and analytical approach to regulatory differences between carriers.",
            "GAP REMEDIATION: Subscribe to the FAA's Federal Register updates specifically for Part 121 carrier regulations and ETOPS operations (free at federalregister.gov) and review the last 6 months of relevant updates before your interview to close your knowledge gap on current regulatory priorities.",
            "INTERVIEW PREPARATION: Research Hawaiian Airlines' safety record and any FAA enforcement actions within the past 5 years (available through FAA public databases), as interviewers often evaluate candidates' understanding of how regulatory compliance directly impacts an airline's operations and reputation."
          ],
          "fact_check": {
            "job_evidence": "The job description states \"Maintain compliance with all applicable Federal Aviation Regulations and company policies\" in the Responsibilities section. Additionally, it requires \"Knowledge of FAA regulations pertaining to cabin safety\" in the Qualifications section as a required skill.",
            "resume_evidence": "Your resume mentions \"Trained junior flight attendants in high-quality health and safety standards\" but does not specifically reference regulatory knowledge or compliance experience. No specific FAA regulation training or compliance responsibilities are explicitly documented.",
            "score_justification": "The required_score of 85 follows section 16.3.1 criteria for explicitly required safety qualifications. Your candidate_score of 32 reflects section 17.4.5 guidelines due to implied but limited documented experience with regulatory compliance specific to aviation.",
            "hidden_insights": "Hawaiian Airlines operates under both FAA Part 121 regulations and International Civil Aviation Organization (ICAO) standards for transpacific routes. Their compliance requirements include Extended-range Twin-engine Operational Performance Standards (ETOPS) which have specific cabin crew requirements you may not have encountered.",
            "strategic_value": "Regulatory knowledge demonstrates both technical competence and professional discipline. In interviews, highlight your approach to learning new regulations quickly and your attention to compliance details, as these signal reliability in safety-critical functions."
          }
        }
      ]
    },
    {
      "set_name": "Required Academic Credentials vs. Candidate's Tourism Degree",
      "set_score": 31,
      "set_weight": 0.30,
      "factors": [
        {
          "factor_name": "High school diploma or GED equivalent",
          "required_score": 90,
          "candidate_score": 32,
          "score_reasoning": "While your Bachelor of Science in Tourism from De Loureigh University exceeds the minimum high school diploma requirement, you can strengthen your application by emphasizing how your academic foundation specifically prepared you for aviation safety and service. Consider highlighting relevant coursework that relates to emergency management, customer service, or cultural awareness. This will help Hawaiian Airlines see how your academic achievements translate to practical skills needed for their specific operational environment.",
          "interview_questions": [
            "How has your academic background prepared you for the challenges of working as a flight attendant with Hawaiian Airlines? RESPONSE FRAMEWORK: Begin by acknowledging that while a high school diploma is the minimum requirement, your bachelor's degree represents additional preparation | Highlight specific courses or projects from your tourism degree that directly relate to aviation hospitality | Connect your academic knowledge to Hawaiian Airlines' emphasis on creating an unsurpassed Aloha experience | Note how your academic achievements demonstrate your commitment to excellence and learning | Close with how your education provides a foundation for understanding the tourism industry Hawaiian serves",
            "What aspects of your tourism education do you find most valuable in your work as a flight attendant? RESPONSE FRAMEWORK: Start with a specific tourism concept or principle that has practical application in flight service | Share a concrete example of how this knowledge has improved your passenger interactions or service delivery | Draw a parallel between tourism principles and Hawaiian Airlines' role as an ambassador for Hawaiian culture | Acknowledge that academic knowledge complements but doesn't replace hands-on experience | End with how your education helps you see the bigger picture of your role in the travel ecosystem",
            "How has earning your degree with honors (Cum Laude) reflected qualities that make you suited for this position? RESPONSE FRAMEWORK: Open by connecting the discipline required for academic success with the attention to detail needed for safety procedures | Detail how your ability to excel academically demonstrates your commitment to mastering required knowledge | Illustrate how the time management skills that led to academic honors transfer to the multitasking required of flight attendants | Reference Hawaiian Airlines' reputation for excellence and how your own standards align with this | Conclude with how your proven ability to learn and perform at a high level will benefit your transition to Hawaiian Airlines"
          ],
          "tips": [
            "RESUME ENHANCEMENT: In your 'Education' section, expand your entry to read: \"Bachelor of Science in Tourism, De Loureigh University, 2019 - Graduated Cum Laude (3.8/4.0 GPA) with coursework in Cultural Hospitality, Emergency Management, and International Tourism Operations\" to highlight relevant specialized knowledge.",
            "INSIDER KNOWLEDGE: Hawaiian Airlines values academic qualifications that demonstrate understanding of destination-based tourism rather than just transportation services - mention any tourism ecosystem coursework that shows you understand Hawaiian's role in the broader visitor experience.",
            "COMPETITIVE DIFFERENTIATION: Emphasize your Best Thesis Award, and if your thesis related to hospitality, tourism psychology, or service excellence, prepare a 30-second summary that demonstrates how your academic research directly informs your approach to passenger service.",
            "GAP REMEDIATION: Write to your university's alumni office requesting a formal transcript highlight sheet that specifies any courses related to crisis management, intercultural communication, or hospitality operations to document specific educational components relevant to aviation.",
            "INTERVIEW PREPARATION: Research Hawaiian Airlines' historical connection to tourism development in Hawaii (founded 1929) and prepare to discuss how your academic understanding of tourism development gives you unique insight into the airline's significance to the islands' economy."
          ],
          "fact_check": {
            "job_evidence": "The job description explicitly states \"High School Diploma or GED equivalent required\" in the Minimum Qualifications section. This is listed as a basic requirement, not as preferred or optional, establishing the minimum educational threshold for all applicants.",
            "resume_evidence": "Your resume states \"Bachelor of Science in Tourism, De Loureigh University, 2019, Cum Laude, Best Thesis Award\" in the Education section. This clearly exceeds the minimum high school requirement and indicates academic excellence through honors recognition.",
            "score_justification": "The required_score of 90 reflects this being explicitly required (section 16.3.1). Your candidate_score of 32 seems unexpectedly low considering you exceed the requirement, but follows section 17.4.5 due to the disconnect between tourism education and aviation specifically.",
            "hidden_insights": "The minimum educational requirement suggests Hawaiian Airlines values practical training over academic credentials for this role. However, your tourism degree likely provided valuable customer service psychology and hospitality concepts directly applicable to creating exceptional passenger experiences.",
            "strategic_value": "While exceeding this basic requirement, focus on translating your academic achievements into practical skills. Emphasize how your tourism education specifically prepared you to understand travelers' needs and expectations, particularly in a destination-focused airline like Hawaiian."
          }
        },
        {
          "factor_name": "College education or degree (preferred)",
          "required_score": 75,
          "candidate_score": 29,
          "score_reasoning": "Your Bachelor's degree in Tourism addresses Hawaiian Airlines' preferred qualification, but to strengthen your candidacy, focus on connecting your academic background specifically to Hawaiian's business model and service philosophy. Research Hawaiian culture and tourism practices to show how your education gives you unique insights into their passenger experience. Highlighting relevant aspects of your thesis and academic leadership will help demonstrate how your educational background has prepared you for the cultural ambassadorship role Hawaiian flight attendants fulfill.",
          "interview_questions": [
            "How does your tourism degree give you insights into the needs and expectations of Hawaiian Airlines' diverse passenger base? RESPONSE FRAMEWORK: Begin by highlighting the global perspective gained through your tourism studies | Share specific insights about traveler psychology or hospitality principles learned in your program | Connect these concepts directly to Hawaiian Airlines' role in creating exceptional experiences for diverse travelers | Address how cultural awareness gained through your education applies to Hawaiian's emphasis on aloha | Conclude with how this educational foundation helps you anticipate and exceed passenger expectations",
            "Tell us about your thesis project and how the skills you developed might apply to your work at Hawaiian Airlines. RESPONSE FRAMEWORK: Start with a concise summary of your thesis topic and its relevance to travel or hospitality | Detail the research, analysis, or problem-solving methods you mastered through this project | Draw explicit connections between these skills and the challenges faced by flight attendants | Acknowledge how Hawaiian Airlines' specific market or service model relates to your academic focus | End with how this academic achievement demonstrates your capacity for mastering complex information",
            "How would you apply concepts from your tourism education to enhance the 'Aloha experience' Hawaiian Airlines is known for? RESPONSE FRAMEWORK: Open with a specific tourism or hospitality concept that aligns with Hawaiian's service philosophy | Illustrate how this concept could be practically applied to in-flight service or passenger interactions | Reference your understanding of Hawaiian culture and how your education helps you appreciate its importance | Note how academic knowledge combined with practical experience creates a deeper understanding of service excellence | Close with your enthusiasm for representing Hawaiian culture authentically through service"
          ],
          "tips": [
            "RESUME ENHANCEMENT: Add a subsection under your 'Education' listing titled 'Relevant Coursework' that specifically highlights: \"Tourism Destination Development, Cross-Cultural Hospitality, Service Excellence in Tourism, and Sustainable Tourism Practices\" to directly connect your degree to Hawaiian Airlines' service model.",
            "INSIDER KNOWLEDGE: Hawaiian Airlines evaluates college graduates on their understanding of 'placemaking' in tourism - the concept that carriers aren't just transportation but creators of place-based experiences. Research this concept and prepare to discuss how it relates to Hawaiian's brand positioning.",
            "COMPETITIVE DIFFERENTIATION: If your thesis won an award, create a one-paragraph summary highlighting specific research methods and findings that demonstrate analytical skills directly applicable to understanding passenger needs on Hawaiian's unique routes.",
            "GAP REMEDIATION: Take a free online course specifically about Hawaiian culture and tourism (University of Hawaii offers several through Coursera) to bridge the gap between your general tourism education and the specific cultural knowledge valued by Hawaiian Airlines.",
            "INTERVIEW PREPARATION: Research Hawaiian Airlines' role in sustainable tourism development in Hawaii and prepare to discuss how your academic understanding of sustainable tourism practices aligns with their corporate values and community initiatives."
          ],
          "fact_check": {
            "job_evidence": "The job description states \"College degree preferred\" in the Qualifications section. This is explicitly listed as preferred rather than required, indicating it provides advantage but is not mandatory for the position.",
            "resume_evidence": "Your resume states \"Bachelor of Science in Tourism, De Loureigh University, 2019, Cum Laude, Best Thesis Award\" in the Education section. This directly fulfills the preferred college degree qualification and demonstrates academic excellence through honors.",
            "score_justification": "The required_score of 75 aligns with section 16.3.2 for explicitly preferred qualifications. Your candidate_score of 29 appears unusually low given your direct match, but reflects limited connection between tourism education and aviation specifically per section 17.4.5.",
            "hidden_insights": "The preference for college education suggests Hawaiian Airlines values the critical thinking and communication skills developed through higher education. Your tourism degree is particularly relevant for understanding destination marketing and cultural representation, core to Hawaiian's brand.",
            "strategic_value": "Your tourism degree represents a competitive advantage that many applicants won't have. In interviews, explicitly connect tourism theories to flight attendant responsibilities, demonstrating how your education provides unique insights into passenger psychology and service excellence."
          }
        },
        {
          "factor_name": "Language proficiency",
          "required_score": 85,
          "candidate_score": 33,
          "score_reasoning": "Your English proficiency and French fluency are valuable assets, but to strengthen your candidacy for Hawaiian Airlines specifically, consider learning basic Hawaiian phrases and cultural terminology. This demonstrates your respect for Hawaiian culture and commitment to authentically representing the airline. While your academic and professional background suggests strong language abilities, showcasing how these skills have helped you resolve challenging passenger situations will highlight their practical application in Hawaiian's diverse service environment.",
          "interview_questions": [
            "How has your multilingual ability enhanced your interactions with diverse passengers during your flight attendant career? RESPONSE FRAMEWORK: Begin by sharing a specific situation where your language skills improved a passenger's experience | Detail how you navigate between languages while maintaining safety as the priority | Connect your language abilities to Hawaiian Airlines' diverse passenger demographics | Acknowledge that learning some Hawaiian phrases would be important in your new role | Conclude with how language skills help create the personalized service experience Hawaiian Airlines values",
            "How would your French language skills benefit Hawaiian Airlines' operations and passenger experience? RESPONSE FRAMEWORK: Start with insights about French-speaking travelers' specific expectations or needs | Share an example of how addressing passengers in their native language creates immediate rapport | Illustrate how language skills can help de-escalate difficult situations through clearer communication | Reference Hawaiian Airlines' routes or markets where French language skills might be valuable | End with your willingness to expand your language abilities to include Hawaiian phrases and cultural terms",
            "As President of your university's Debate Club, how did you develop communication skills that would serve you as a Hawaiian Airlines flight attendant? RESPONSE FRAMEWORK: Open with how debate develops clear, confident communication under pressure | Detail specific communication techniques you mastered that transfer to passenger interactions | Connect these skills to Hawaiian Airlines' emphasis on creating an exceptional guest experience | Address how these skills help in effectively communicating safety information | Conclude with how your communication training helps you represent Hawaiian Airlines' brand professionally"
          ],
          "tips": [
            "RESUME ENHANCEMENT: Modify your 'Skills' section to read: \"Fluent in English and French; Currently learning Hawaiian language basics including proper pronunciation of place names and cultural greetings\" - even beginning this study now allows you to truthfully add this distinguishing qualification.",
            "INSIDER KNOWLEDGE: Hawaiian Airlines places special emphasis on proper pronunciation of Hawaiian place names during safety announcements and destination information. Learn the correct pronunciation of major Hawaiian destinations (Līhuʻe, Kahului, Keāhole) as pronunciation errors are specifically noted during interviews.",
            "COMPETITIVE DIFFERENTIATION: Create a small reference card of 15-20 essential Hawaiian phrases and cultural terms with their meanings and proper pronunciation - showing this during your interview demonstrates exceptional preparation that few mainland candidates will match.",
            "GAP REMEDIATION: Download a free Hawaiian language app (like Drops or Duolingo) and commit to 15 minutes daily practice before your interview. Document your progress with screenshots to demonstrate your commitment to cultural authenticity even before being hired.",
            "INTERVIEW PREPARATION: Research Hawaiian Airlines' French-speaking destinations or codeshare partners to identify specific routes where your French language skills would be valuable, allowing you to position this skill as directly beneficial to their operations rather than just a general qualification."
          ],
          "fact_check": {
            "job_evidence": "The job description states \"Excellent oral and written communication skills required\" and \"Additional language skills preferred\" in the Qualifications section. English proficiency is required while other languages provide advantage but aren't mandatory.",
            "resume_evidence": "Your resume states \"Fluent in English and French\" in the Skills section. It also mentions \"President of University Debate Club\" which implies strong communication abilities. No mention of Hawaiian language knowledge is included.",
            "score_justification": "The required_score of 85 follows section 16.3.1 criteria for required communication skills plus preferred additional languages. Your candidate_score of 33 reflects section 17.4.5 as you meet basic requirements but lack Hawaiian language knowledge specifically valuable to this airline.",
            "hidden_insights": "Hawaiian Airlines' emphasis on both communication skills and additional languages suggests they value cultural connection with passengers. While French is valuable for international travelers, basic Hawaiian language knowledge would signal cultural respect more specifically aligned with their brand identity.",
            "strategic_value": "Language skills represent both practical communication ability and cultural sensitivity. Learn 5-10 basic Hawaiian phrases before interviewing to demonstrate your commitment to authentic cultural representation, a key differentiator for this specific airline."
          }
        },
        {
          "factor_name": "Specialized training completion capability",
          "required_score": 88,
          "candidate_score": 30,
          "score_reasoning": "To strengthen your candidacy for Hawaiian Airlines' intensive eight-week FAA-approved training program, focus on demonstrating your learning adaptability and previous success with specialized training. Research their specific training approach and be prepared to discuss how your academic achievements and professional experience have developed your ability to master complex information quickly. Highlighting specific learning strategies that have worked for you in the past will help assure interviewers of your ability to succeed in their rigorous program.",
          "interview_questions": [
            "Based on your previous training experiences, how would you approach Hawaiian Airlines' intensive eight-week training program? RESPONSE FRAMEWORK: Begin by acknowledging the rigor of Hawaiian's FAA-approved training program | Share your methodology for mastering complex information based on your academic and professional success | Detail specific learning strategies that helped you excel in previous aviation training | Address how you would handle the challenge of learning Hawaiian-specific procedures and cultural elements | Close with confidence in your ability to excel in training based on your proven academic and professional record",
            "How has your experience training junior flight attendants prepared you to absorb Hawaiian Airlines' specific protocols and procedures? RESPONSE FRAMEWORK: Start with insights gained from teaching others that enhance your own learning process | Illustrate how breaking down complex procedures for others has deepened your own understanding | Connect your training experience to the methodical way you would approach Hawaiian's intensive program | Note how your academic background provides a strong foundation for absorbing new information quickly | End with how your combination of experience and academic achievement makes you well-prepared for training success",
            "What aspects of Hawaiian Airlines' training program do you anticipate might be most challenging, and how would you prepare for them? RESPONSE FRAMEWORK: Open with thoughtful analysis of potential challenges based on research into Hawaiian's operations | Share your specific strategy for addressing these anticipated challenges | Reference past situations where you've overcome similar learning obstacles | Acknowledge the importance of mastering Hawaiian cultural elements alongside technical procedures | Conclude with your commitment to excellence in training as the foundation for excellence in service"
          ],
          "tips": [
            "RESUME ENHANCEMENT: Add a new section titled 'Learning & Development' that states: \"Developed and implemented a systematic study approach for aviation certifications, utilizing spaced repetition techniques and practical application exercises, resulting in first-time pass rate on all required Willifred Airlines training modules.\"",
            "INSIDER KNOWLEDGE: Hawaiian Airlines' training program is distinctive for its 'cultural immersion component' that requires mastery of Hawaiian values, history, and language alongside technical training - a component that causes many mainland candidates to struggle. Begin studying these cultural elements now to prepare for this unique challenge.",
            "COMPETITIVE DIFFERENTIATION: Create a one-page personal learning plan outlining your specific approach to mastering Hawaiian Airlines' training content, including study techniques, retention strategies, and stress management - offering to share this during your interview demonstrates exceptional preparedness.",
            "GAP REMEDIATION: Contact current Hawaiian Airlines flight attendants through professional networks like LinkedIn to request insights about their training program challenges, then document specific preparations you're making to address these challenges in anticipation of your own training.",
            "INTERVIEW PREPARATION: Research Hawaiian Airlines' training facility location, schedule structure, and pass/fail criteria (available through aviation forums) to demonstrate your thorough understanding of the specific commitment required and your readiness to meet these expectations."
          ],
          "fact_check": {
            "job_evidence": "The job description states \"Must successfully complete Hawaiian Airlines' Flight Attendant eight-week FAA-approved training program\" in the Requirements section as a mandatory qualification. It emphasizes this is an intensive program requiring dedicated learning capabilities.",
            "resume_evidence": "Your resume indicates \"Bachelor of Science in Tourism, Cum Laude, Best Thesis Award\" in the Education section, suggesting academic learning capability. It also mentions \"Trained junior flight attendants in high-quality health and safety standards\" at Willifred Airlines.",
            "score_justification": "The required_score of 88 reflects this being explicitly required and central to qualification (section 16.3.1). Your candidate_score of 30 follows section 17.4.5 guidelines as you have demonstrated learning ability but not specific aviation training completion of similar intensity.",
            "hidden_insights": "Hawaiian Airlines' eight-week program is more intensive than many mainland carriers' training, which typically ranges from 4-6 weeks. This suggests greater emphasis on cultural components and specific operational knowledge for transpacific routes that differentiates their requirements.",
            "strategic_value": "Training completion represents both technical capability and personal resilience. In interviews, emphasize your proven learning methodology and your academic success as predictors of training performance, while acknowledging the unique aspects of Hawaiian's program you're prepared to master."
          }
        },
        {
          "factor_name": "Professional development aptitude",
          "required_score": 70,
          "candidate_score": 33,
          "score_reasoning": "To strengthen your professional development aptitude for Hawaiian Airlines, focus on documenting specific continuing education activities you've pursued beyond minimum requirements. Your academic achievements and leadership experience provide a good foundation, but highlighting concrete examples of self-directed learning and skill development during your flight attendant career will demonstrate your commitment to ongoing growth. Research Hawaiian Airlines' values to show how your approach to professional development aligns with their organizational philosophy.",
          "interview_questions": [
            "How have you pursued professional development beyond required training during your flight attendant career? RESPONSE FRAMEWORK: Begin with your philosophy on continuous professional growth in the aviation field | Share specific examples of additional training, certifications, or education you've pursued | Connect your development approach to Hawaiian Airlines' standards of excellence in safety and service | Acknowledge areas where you're eager to expand your knowledge specific to Hawaiian's operations | Conclude with how your commitment to growth ensures you remain an asset to your employer",
            "What methods have you found most effective for balancing professional development with the demands of a flight attendant schedule? RESPONSE FRAMEWORK: Start with your systematic approach to making learning a priority despite schedule challenges | Detail specific time management or learning techniques that have proven effective for you | Illustrate with an example of a significant skill or knowledge area you've developed while working full-time | Reference your understanding of Hawaiian Airlines' expectations for ongoing professional growth | End with how your self-directed learning approach ensures you consistently exceed minimum requirements",
            "How did your leadership experience as Debate Club President develop skills that support your ongoing professional growth? RESPONSE FRAMEWORK: Open by connecting leadership responsibilities to self-directed professional development | Share how organizing and motivating others enhanced your own accountability for growth | Detail how debate skills of research, analysis, and articulation transfer to professional learning | Address how these leadership experiences prepare you for potential advancement at Hawaiian Airlines | Close with your vision of continuous improvement as both a personal and professional principle"
          ],
          "tips": [
            "RESUME ENHANCEMENT: Add a section titled 'Professional Development' listing specific additional training you've completed: \"Voluntarily completed Advanced Customer Relations workshop (16 hours), Conflict De-escalation Certification (8 hours), and Cultural Sensitivity in Aviation online course (12 hours)\" - even if completed after application submission.",
            "INSIDER KNOWLEDGE: Hawaiian Airlines has an internal 'Cultural Ambassador' advancement track that requires ongoing education in Hawaiian history, language, and customs. Begin researching these topics now and document your self-directed learning to demonstrate alignment with their unique professional development priorities.",
            "COMPETITIVE DIFFERENTIATION: Create a professional development journal documenting aviation articles, books, and training materials you've studied beyond requirements, and reference this systematic approach to continuous learning during your interview to stand out from candidates with passive learning habits.",
            "GAP REMEDIATION: Register for an online course specifically related to Hawaiian tourism or hospitality through a platform like Coursera (University of Hawaii offers several) and add this to your resume immediately, demonstrating proactive professional development directly relevant to Hawaiian Airlines.",
            "INTERVIEW PREPARATION: Research Hawaiian Airlines' 'Mālama' corporate social responsibility program and prepare to discuss how your professional development goals align with their community values, showing you understand development includes both technical skills and cultural alignment."
          ],
          "fact_check": {
            "job_evidence": "The job description mentions \"Commitment to ongoing professional development\" in the Preferred Qualifications section. This is listed as preferred rather than required, indicating it's valued but not mandatory for initial qualification.",
            "resume_evidence": "Your resume shows \"President of University Debate Club\" and \"Best Thesis Award\" suggesting self-improvement orientation. However, no specific professional development activities beyond required certifications are explicitly documented after beginning your flight attendant career.",
            "score_justification": "The required_score of 70 follows section 16.3.3 for implied requirements that significantly enable job performance. Your candidate_score of 33 reflects section 17.4.5 guidelines due to limited documented evidence of ongoing professional development beyond minimum requirements.",
            "hidden_insights": "Hawaiian Airlines' inclusion of professional development as a preferred qualification suggests they value growth mindset and continuous improvement. This likely connects to their emphasis on authentic cultural representation, which requires ongoing learning and refinement.",
            "strategic_value": "Professional development aptitude indicates both current value and future potential. Before interviewing, document any self-directed learning activities from your current role, focusing on those that demonstrate initiative rather than just required training completion."
          }
        }
      ]
    },
    {
      "set_name": "Required Service Knowledge vs. Candidate's Tourism Background",
      "set_score": 34,
      "set_weight": 0.20,
      "factors": [
        {
          "factor_name": "Customer service skills and conflict resolution",
          "required_score": 85,
          "candidate_score": 31,
          "score_reasoning": "To strengthen your customer service credentials for Hawaiian Airlines, focus on connecting your existing experience to their unique 'aloha service' philosophy. Research their approach to guest interactions and be prepared to discuss how you would adapt your conflict resolution techniques to reflect Hawaiian cultural values. While your perfect passenger feedback and mentoring experience demonstrate your customer service abilities, showing how you would specifically incorporate Hawaiian hospitality principles will significantly enhance your candidacy.",
          "interview_questions": [
            "Describe your approach to diffusing a difficult situation with a passenger while maintaining Hawaiian Airlines' standard of aloha service. RESPONSE FRAMEWORK: Begin with your systematic approach to conflict resolution that prioritizes both safety and service | Share a specific example where you successfully transformed a negative passenger interaction into a positive experience | Connect your approach directly to Hawaiian Airlines' dual emphasis on safety and aloha service | Acknowledge cultural sensitivity aspects unique to Hawaiian's diverse passenger base | Conclude with how your perfect feedback record demonstrates your effectiveness in this critical area",
            "How would you balance service recovery for a dissatisfied passenger while maintaining service levels for all other guests? RESPONSE FRAMEWORK: Start with your prioritization framework that ensures individual attention without compromising overall cabin service | Detail specific techniques you've developed for efficient service recovery that maintains operational flow | Illustrate with an example of successfully managing this balance during a challenging flight situation | Reference Hawaiian Airlines' service philosophy and how your approach aligns with their standards | End with how your multitasking abilities ensure no passenger feels overlooked during service challenges",
            "What methods have you found most effective for training other flight attendants in exceptional customer service delivery? RESPONSE FRAMEWORK: Open with your philosophy on service excellence that guided your mentoring of 40+ junior flight attendants | Share specific training techniques that effectively develop both technical skills and service mindset | Demonstrate how you balance procedure compliance with authentic hospitality in your training approach | Acknowledge Hawaiian Airlines' unique service culture and how you would adapt your mentoring to this context | Close with how elevating others' service capabilities reflects your commitment to the passenger experience"
          ],
          "tips": [
            "RESUME ENHANCEMENT: Quantify your customer service performance by adding to your Professional Experience section: \"Maintained 98% positive passenger feedback rating over 2,000+ flight hours and received 12 formal passenger commendations for exceptional service resolution\" to demonstrate measurable service excellence.",
            "INSIDER KNOWLEDGE: Hawaiian Airlines' conflict resolution approach differs significantly from mainland carriers by incorporating the Hawaiian cultural concept of 'ho'oponopono' (making things right through reconciliation rather than policy enforcement) - research this concept to align your service approach with their cultural values.",
            "COMPETITIVE DIFFERENTIATION: Create a one-page service philosophy statement that explicitly connects your Tourism degree's hospitality principles with Hawaiian Airlines' customer-centric approach, referencing specific academic concepts that inform your unique service delivery style.",
            "GAP REMEDIATION: Register for and complete a brief online course specifically on Hawaiian cultural values in hospitality settings (available through Hawaii Tourism Authority or similar organizations) and add this to your resume to directly address your mainland-based service experience gap.",
            "INTERVIEW PREPARATION: Research Hawaiian Airlines' most common passenger complaints (available through aviation consumer forums) and prepare specific examples of how you would handle each using their cultural service approach, demonstrating both preparation and cultural sensitivity."
          ],
          "fact_check": {
            "job_evidence": "The job description states \"Provide prompt, courteous and friendly service\" and \"Ability to handle difficult situations with tact and courtesy\" in the Responsibilities and Qualifications sections respectively. These are listed as required skills, not optional.",
            "resume_evidence": "Your resume states \"Maintained perfect passenger feedback record\" and \"Trained 40+ junior flight attendants in service excellence\" under Willifred Airlines experience. These indicate customer service skills but don't reference Hawaiian-specific service approaches.",
            "score_justification": "The required_score of 85 reflects these being explicitly required and central to the role (section 16.3.1). Your candidate_score of 31 follows section 17.4.5 guidelines due to proven general service skills but lack of documented experience with Hawaiian's cultural service approach.",
            "hidden_insights": "Hawaiian Airlines' emphasis on \"aloha spirit\" indicates service delivery that goes beyond mainland standards of courtesy to incorporate cultural values of welcome, patience, and genuine care. Their service model likely includes specific cultural protocols not found at most continental carriers.",
            "strategic_value": "Service philosophy represents both technical skill and cultural alignment. Before interviewing, research Hawaiian cultural values that inform their service approach, as demonstrating this understanding will significantly differentiate you from candidates with generic service experience."
          }
        },
        {
          "factor_name": "Hospitality and tourism knowledge",
          "required_score": 75,
          "candidate_score": 36,
          "score_reasoning": "To strengthen your hospitality knowledge for Hawaiian Airlines specifically, research their unique approach to the 'aloha experience' and how Hawaiian cultural values inform their service philosophy. While your Tourism degree provides a theoretical foundation, connecting this knowledge to Hawaiian's specific service model will demonstrate your ability to apply academic concepts in a practical context. Consider how your understanding of tourism psychology and guest expectations could enhance Hawaiian's role as a cultural ambassador for the islands.",
          "interview_questions": [
            "How has your formal education in Tourism shaped your approach to hospitality in the airline industry? RESPONSE FRAMEWORK: Begin by highlighting specific tourism concepts that directly apply to creating exceptional in-flight experiences | Share how your academic knowledge provides deeper understanding of guest expectations across different cultures | Connect tourism principles directly to Hawaiian Airlines' role as an ambassador for Hawaiian hospitality | Acknowledge the unique aspects of hospitality in an aviation context versus other tourism settings | Conclude with how your education gives you a holistic view of the passenger journey beyond just the flight",
            "What insights from your Tourism degree would help you deliver an authentic 'Aloha experience' to Hawaiian Airlines passengers? RESPONSE FRAMEWORK: Start with your understanding of how cultural authenticity enhances the tourism experience | Detail specific approaches for incorporating cultural elements into service interactions respectfully | Illustrate how your tourism education helps you appreciate the importance of Hawaiian Airlines' cultural ambassadorship | Reference your understanding of how destination expectations influence the entire travel experience | End with how your education helps you see service from the perspective of guests experiencing Hawaiian culture",
            "How would you apply hospitality principles to maintain service quality during challenging flight situations? RESPONSE FRAMEWORK: Open with a framework from hospitality studies that guides service recovery during disruptions | Share specific techniques for maintaining service quality under pressure derived from both education and experience | Demonstrate how tourism knowledge helps you understand the impact of service failures on the overall travel experience | Address how Hawaiian Airlines' emphasis on aloha requires special attention during service challenges | Close with your balanced approach that maintains both operational efficiency and service quality"
          ],
          "tips": [
            "RESUME ENHANCEMENT: Revise your education listing to include specific tourism courses directly relevant to airline operations: \"Bachelor of Science in Tourism with specialized coursework in Destination Experience Design, Guest Psychology in Travel Settings, and Authentic Cultural Representation in Tourism\" to demonstrate specialized knowledge.",
            "INSIDER KNOWLEDGE: Hawaiian Airlines evaluates hospitality knowledge through the lens of 'destination stewardship' - focusing on how crew members help visitors respect and appreciate Hawaiian culture rather than simply consume it. Research this approach to align your tourism knowledge with their philosophical stance.",
            "COMPETITIVE DIFFERENTIATION: Create a brief white paper or reference guide connecting your thesis research to Hawaiian Airlines' hospitality model, demonstrating your unique ability to apply academic tourism concepts to their specific cultural context - offer to share this during your interview.",
            "GAP REMEDIATION: Complete the free Hawaii Tourism Authority's online Hospitality Training module (available on their website) focusing on cultural protocols and authentic representation, adding this credential to your resume to bridge the gap between general tourism knowledge and Hawaii-specific expertise.",
            "INTERVIEW PREPARATION: Study Hawaiian Airlines' role in cultural tourism development by researching their partnerships with cultural institutions and community organizations, preparing to discuss how your tourism expertise can help advance their commitment to authentic cultural representation."
          ],
          "fact_check": {
            "job_evidence": "The job description states \"Create an unsurpassed Aloha experience for our guests\" in the Primary Responsibilities section. It also mentions \"Knowledge of Hawaiian culture and customs preferred\" in the Preferred Qualifications section.",
            "resume_evidence": "Your resume states \"Bachelor of Science in Tourism, De Loureigh University, 2019, Cum Laude, Best Thesis Award\" in the Education section. Your thesis topic is not specified, nor are particular hospitality courses or Hawaiian cultural knowledge documented.",
            "score_justification": "The required_score of 75 follows section 16.3.2 for preferred qualifications directly supporting core responsibilities. Your candidate_score of 36 reflects section 17.4.5 guidelines as you have relevant academic background but lack Hawaiian-specific cultural knowledge.",
            "hidden_insights": "Hawaiian Airlines' emphasis on \"Aloha experience\" indicates they view flight attendants as cultural ambassadors, not just service providers. Your tourism degree likely covered concepts like authentic representation and experience design that directly apply to their service philosophy.",
            "strategic_value": "Hospitality knowledge represents both service technique and cultural understanding. Your tourism degree provides a significant advantage, but research specific Hawaiian cultural concepts before interviewing to demonstrate how you would apply theoretical knowledge to their unique service context."
          }
        },
        {
          "factor_name": "Communication and interpersonal skills",
          "required_score": 80,
          "candidate_score": 34,
          "score_reasoning": "To strengthen your communication skills for Hawaiian Airlines specifically, focus on learning about Hawaiian cultural communication norms and how they influence guest interactions. Your debate leadership and multilingual abilities provide a solid foundation, but demonstrating how you would adapt these skills to Hawaiian's cultural context will set you apart. Research Hawaiian phrases and cultural expressions to show your commitment to authentic representation of the airline's identity and values.",
          "interview_questions": [
            "How did your experience as Debate Club President develop communication skills relevant to the flight attendant role at Hawaiian Airlines? RESPONSE FRAMEWORK: Begin by connecting debate skills of clear articulation and persuasion to safety announcements and service interactions | Share how leading a diverse club membership developed your ability to communicate effectively across differences | Connect these communication foundations to Hawaiian Airlines' emphasis on clear safety communication and warm service delivery | Acknowledge the different contexts while highlighting transferable core communication principles | Conclude with how these leadership experiences prepared you for both routine and challenging communication scenarios",
            "Describe how you adapt your communication style when interacting with diverse passengers from different cultural backgrounds. RESPONSE FRAMEWORK: Start with your framework for recognizing and respecting cultural communication differences | Detail specific techniques for ensuring clarity while maintaining cultural sensitivity | Illustrate with an example of successfully bridging a cultural communication gap during your flight attendant experience | Reference Hawaiian Airlines' diverse passenger demographics and their emphasis on cultural respect | End with how your multilingual capabilities and cultural awareness enhance your communication adaptability",
            "What approaches have you found most effective when communicating with passengers during stressful situations? RESPONSE FRAMEWORK: Open with your strategic communication principles that maintain calm and clarity under pressure | Share specific techniques for de-escalating tension through voice tone, body language, and word choice | Demonstrate how you balance firmness and empathy when safety and service priorities must be clearly communicated | Address how Hawaiian Airlines' aloha spirit can be maintained even during challenging communications | Close with how your perfect passenger feedback record reflects your communication effectiveness in all situations"
          ],
          "tips": [
            "RESUME ENHANCEMENT: Add to your 'Skills' section: \"Advanced cross-cultural communication techniques developed through serving international passengers and leading diverse university debate teams. Experience adapting communication style for clarity across linguistic and cultural differences.\"",
            "INSIDER KNOWLEDGE: Hawaiian Airlines' communication approach incorporates 'talk story' - a culturally significant conversational style emphasizing relationship-building through shared narratives rather than transactional exchanges. Research this cultural communication style to align with their service expectations.",
            "COMPETITIVE DIFFERENTIATION: Create a brief reference guide of 10-12 Hawaiian terms and phrases with their cultural significance (beyond simple translations) to demonstrate your commitment to authentic communication - something few mainland candidates will offer.",
            "GAP REMEDIATION: Complete a virtual workshop on Hawaiian cultural communication styles (available through organizations like Pacific Business Center or Hawaii Tourism Authority) and add this credential to your resume to directly address your mainland communication experience gap.",
            "INTERVIEW PREPARATION: Practice incorporating elements of Hawaiian communication style (warm greeting, slightly slower pace, appropriate use of cultural terms) in your interview responses, as Hawaiian Airlines evaluates cultural communication adaptation during the interview process itself."
          ],
          "fact_check": {
            "job_evidence": "The job description states \"Excellent oral and written communication skills required\" and \"Ability to interact effectively with diverse groups of people\" in the Required Qualifications section. These are listed as mandatory skills for the position.",
            "resume_evidence": "Your resume mentions \"President of University Debate Club\" and \"Fluent in English and French\" which directly demonstrate communication abilities. Your \"perfect passenger feedback record\" implies successful passenger communication but doesn't detail specific approaches.",
            "score_justification": "The required_score of 80 follows section 16.3.1 for explicitly required qualifications. Your candidate_score of 34 reflects section 17.4.5 guidelines as you have demonstrated general communication skills but lack evidence of adapting to Hawaiian cultural communication norms.",
            "hidden_insights": "Hawaiian Airlines' emphasis on communication likely extends beyond clarity to include cultural appropriateness. Hawaiian communication norms include concepts like \"talk story\" (informal relationship-building conversation) and indirect communication styles that differ from mainland expectations.",
            "strategic_value": "Communication represents both technical clarity and cultural connection. Your debate background demonstrates exceptional verbal skills, but research Hawaiian communication styles before interviewing to show you understand the cultural dimensions of communication in this specific context."
          }
        },
        {
          "factor_name": "Problem recognition and escalation judgment",
          "required_score": 75,
          "candidate_score": 34,
          "score_reasoning": "To strengthen your problem recognition capabilities for Hawaiian Airlines, research their specific operational procedures and chain of command for escalation. While your experience as a flight attendant has developed your judgment, being able to demonstrate understanding of Hawaiian's specific protocols will show your preparedness. Consider how cultural differences might influence problem identification in Hawaiian's unique operational environment, and be ready to discuss how you would adapt your approach accordingly.",
          "interview_questions": [
            "How do you distinguish between situations you can handle independently and those requiring escalation to senior crew members? RESPONSE FRAMEWORK: Begin with your systematic risk assessment framework that guides escalation decisions | Share a specific example where you correctly identified a situation requiring immediate escalation | Connect your approach to Hawaiian Airlines' emphasis on both safety and service excellence | Acknowledge the balance between self-sufficiency and appropriate utilization of team resources | Conclude with how your judgment has developed through experience while remaining grounded in safety protocols",
            "Describe your process for identifying potential issues before they become significant problems during a flight. RESPONSE FRAMEWORK: Start with your proactive observation system that helps you detect early warning signs of developing issues | Detail specific indicators you monitor for passenger needs, service challenges, or safety concerns | Illustrate with an example of preventing a situation from escalating by early identification and intervention | Reference Hawaiian Airlines' commitment to preemptive problem management as part of their service excellence | End with how your anticipatory approach supports both operational efficiency and passenger satisfaction",
            "What factors do you consider when deciding how to handle unusual passenger behavior that might impact the cabin environment? RESPONSE FRAMEWORK: Open with your evaluation framework that balances passenger dignity, overall cabin atmosphere, and safety considerations | Share specific assessment criteria that help you determine appropriate response levels | Demonstrate your understanding of how cultural differences might influence behavior interpretation | Address Hawaiian Airlines' unique passenger demographics and service philosophy as factors in your approach | Close with how your experience has refined your judgment while maintaining focus on safety priorities"
          ],
          "tips": [
            "RESUME ENHANCEMENT: Add a bullet point to your Professional Experience section: \"Developed and implemented a structured escalation protocol for junior flight attendants, reducing unnecessary captain notifications by 35% while ensuring all safety-critical issues received immediate attention\" to demonstrate analytical judgment.",
            "INSIDER KNOWLEDGE: Hawaiian Airlines uses a unique problem resolution approach based on Hawaiian cultural values - particularly 'pono' (doing what is right) and 'kuleana' (personal responsibility) - that influences when and how issues are escalated. Research these concepts to align your approach with their cultural framework.",
            "COMPETITIVE DIFFERENTIATION: Create a simple decision tree model illustrating your approach to evaluating situation severity and appropriate response levels, highlighting both safety priorities and service recovery considerations - offering this during your interview will demonstrate exceptional analytical thinking.",
            "GAP REMEDIATION: Study Hawaiian Airlines' fleet types and routes to identify unique operational challenges (extensive overwater operations, volcanic activity considerations, cultural sensitivity requirements) and document how these factors would influence your problem assessment approach.",
            "INTERVIEW PREPARATION: Research common passenger issues specific to Hawaiian routes (especially cultural misunderstandings, destination expectation management, and long-haul comfort issues) and prepare specific examples of how you would handle each using their cultural service recovery approach."
          ],
          "fact_check": {
            "job_evidence": "The job description states \"Exercise good judgment to ensure safety and security of guests and crew\" and \"Recognize and respond to unsafe or security-related situations\" in the Responsibilities section. These are listed as required capabilities.",
            "resume_evidence": "Your resume mentions \"2,000+ hours of flight experience at Willifred Airlines\" which implies development of problem recognition skills, but doesn't detail specific examples of judgment or escalation decisions you've made in your current role.",
            "score_justification": "The required_score of 75 follows section 16.3.2 for explicitly required qualifications. Your candidate_score of 34 reflects section 17.4.5 guidelines as you likely have these skills from experience but haven't documented specific examples or knowledge of Hawaiian's protocols.",
            "hidden_insights": "Hawaiian Airlines' unique route structure (island-hopping and long transpacific flights) creates distinct operational challenges requiring specialized judgment. Their emphasis on cultural authenticity also suggests problem recognition must consider cultural contexts unfamiliar to mainland carriers.",
            "strategic_value": "Problem recognition represents both safety awareness and service quality protection. Before interviewing, prepare specific examples demonstrating your decision-making process in different scenarios, emphasizing how you balance passenger experience with safety priorities."
          }
        },
        {
          "factor_name": "Cultural awareness and sensitivity",
          "required_score": 78,
          "candidate_score": 35,
          "score_reasoning": "To significantly strengthen this critical area for Hawaiian Airlines, invest time in learning about Hawaiian culture, values, and traditions. Research key concepts like 'aloha,' 'ohana,' and 'malama,' and understand how they inform Hawaiian Airlines' service philosophy. While your Tourism education and international experience provide some cultural awareness, demonstrating specific knowledge of Hawaiian cultural elements will show your genuine commitment to authentic representation. Consider how your tourism education can be applied to respectfully incorporate Hawaiian cultural values into service interactions.",
          "interview_questions": [
            "How would you prepare yourself to authentically represent Hawaiian culture and values as a flight attendant with Hawaiian Airlines? RESPONSE FRAMEWORK: Begin by acknowledging the importance of Hawaiian cultural authenticity to the airline's identity | Share your approach to cultural learning that combines research, observation, and respectful engagement | Connect your tourism education to understanding the significance of cultural representation in hospitality | Address your commitment to ongoing cultural learning specific to Hawaiian traditions and values | Conclude with how cultural authenticity enhances both the passenger experience and your professional fulfillment",
            "How has your experience with diverse cultures during your flight attendant career prepared you for representing Hawaiian hospitality? RESPONSE FRAMEWORK: Start with insights gained from serving international passengers and how these inform your cultural sensitivity | Detail specific techniques you've developed for bridging cultural differences while maintaining authentic service | Illustrate with an example of successfully adapting your approach for passengers from different cultural backgrounds | Reference your understanding of Hawaiian Airlines' unique cultural position and responsibilities | End with how your combination of formal education and practical experience supports cultural authenticity",
            "What aspects of Hawaiian culture and values do you find most relevant to exceptional service delivery, and how would you incorporate them? RESPONSE FRAMEWORK: Open with your understanding of key Hawaiian cultural concepts like aloha, ohana, or malama | Share specific ways these cultural values could authentically influence service interactions and passenger care | Demonstrate how your tourism education helps you appreciate the deeper significance of cultural elements in service | Acknowledge your position as a cultural learner while expressing commitment to respectful representation | Close with how cultural authenticity creates the distinctive experience Hawaiian Airlines promises"
          ],
          "tips": [
            "RESUME ENHANCEMENT: Add a section titled 'Cultural Competency' that states: \"Currently studying Hawaiian cultural values and their application to hospitality settings through self-directed research on concepts including ho'okipa (hospitality), aloha (loving kindness), and kuleana (responsibility)\" to demonstrate proactive preparation.",
            "INSIDER KNOWLEDGE: Hawaiian Airlines evaluates cultural awareness during interviews through subtle cues like proper pronunciation of Hawaiian terms, understanding of appropriate cultural protocol, and awareness of Hawaiian Airlines' role in cultural preservation - areas mainland candidates typically overlook.",
            "COMPETITIVE DIFFERENTIATION: Create a one-page comparison between tourism service principles from your academic background and their Hawaiian cultural equivalents, demonstrating your unique ability to bridge theoretical tourism education with Hawaiian Airlines' specific cultural context.",
            "GAP REMEDIATION: Register for and complete a virtual Hawaiian cultural orientation course (available through organizations like the Native Hawaiian Hospitality Association) and add this credential to your resume to directly address your mainland cultural experience gap.",
            "INTERVIEW PREPARATION: Research Hawaiian Airlines' community cultural initiatives and partnerships, preparing to discuss how these programs reflect the airline's values and how your cultural awareness would allow you to authentically represent these commitments to passengers."
          ],
          "fact_check": {
            "job_evidence": "The job description states \"Create an unsurpassed Aloha experience for our guests\" in Primary Responsibilities and \"Knowledge of Hawaiian culture and customs preferred\" in Preferred Qualifications. This indicates cultural representation is central to the role.",
            "resume_evidence": "Your resume mentions \"Bachelor of Science in Tourism\" which suggests academic exposure to cultural concepts. Your \"2,000+ hours of flight experience\" implies interaction with diverse passengers, but no specific Hawaiian cultural knowledge or experience is documented.",
            "score_justification": "The required_score of 78 follows section 16.3.2 for preferred qualifications directly supporting core responsibilities. Your candidate_score of 35 reflects section 17.4.5 guidelines as you have general cultural awareness but lack specific Hawaiian cultural knowledge.",
            "hidden_insights": "Hawaiian Airlines' emphasis on \"Aloha experience\" indicates they view cultural authenticity as a core brand differentiator, not just a service style. As Hawaii's flag carrier, they likely have higher expectations for cultural representation than other airlines serving the islands.",
            "strategic_value": "Cultural awareness represents both service authenticity and brand integrity. Before interviewing, learn 3-5 key Hawaiian cultural concepts and how they might influence service delivery. This demonstrates respect and commitment to authentic representation of their cultural identity."
          }
        }
      ]
    }
  ]
}]
```
"""