performance_analysis = """\
```    
Performance Requirement Determination Process
1.1. Job Description Analysis (PRIMARY FOCUS)
1.1.1. Extract all specific performance requirements explicitly mentioned in the job description
1.1.2. Note exact terminology and phrasing used for performance expectations and metrics
1.1.3. Identify whether performance indicators are listed as "required," "expected," or "desired"
1.1.4. Pay special attention to quantifiable metrics, success criteria, and performance standards mentioned
1.1.5. Analyze how performance requirements relate to stated job responsibilities
1.2. Company Context Integration (SECONDARY FOCUS)
1.2.1. Analyze the company size, stage, and business model for performance implications
1.2.2. Research company culture signals that might indicate valued performance outcomes
1.2.3. Consider company-specific metrics that suggest performance requirements
1.2.4. Identify if the company expresses flexibility on performance expectations
1.3. Industry Standards Analysis (TERTIARY FOCUS)
1.3.1. Consider standard performance metrics for similar positions in the industry
1.3.2. Research industry-specific terminology for performance assessment
1.3.3. Identify regulatory or compliance-related performance requirements for the role
1.3.4. Consider how the hierarchical level affects performance expectations
```
```
2. Creating Comprehensive Performance Comparison Sets
2.1. Set Identification Process
2.1.1. Identify the top performance requirements from the job description
2.1.2. Identify the highest-ranking measurable achievements from the candidate's resume
2.1.3. Create up to 5 sets by pairing and comparing related performance requirements and candidate achievements
2.1.4. Each set should represent a logical comparison point between performance demands and demonstrated results
2.1.5. When a candidate has extensive performance history or the job requires diverse performance types, create additional sets to ensure comprehensive coverage

2.2. Factor Development Within Sets
2.2.1. Within each set, identify 5-7 specific comparison factors that represent the most important performance elements
2.2.2. Each factor must directly compare a specific performance requirement against the candidate's corresponding achievement
2.2.3. Use exact language from both the job description and resume when creating factor names
2.2.4. Factors should be ranked by importance based on job description emphasis and criticality

2.3. Factor Selection Criteria
2.3.1. Prioritize explicitly stated performance metrics from the job description
2.3.2. Look for direct matches or gaps between required outcomes and candidate's demonstrated results
2.3.3. Consider prerequisite performance capabilities that would be expected with the stated requirements
2.3.4. Include specialized performance areas mentioned in the job description and check for them in the resume
2.3.5. For each factor, clearly establish what performance level the job requires and what the candidate has achieved
```
```
3. Performance Set Naming Guidelines
3.1. Comparative Naming Approach
3.1.1. Create set names that directly compare job performance requirements with the specific achievements from the individual's resume
3.1.2. ALWAYS use the format: "Required [Performance Requirement from Description] : [CANDIDATE_NAME]'s [Exact Achievement from Resume]"
3.1.3. Include the exact achievement as written on the individual's resume - do not paraphrase or summarize
3.1.4. Always begin with the performance requirement first, followed by the individual's name and their achievement
3.1.5. Replace [CANDIDATE_NAME] with the actual first name of the candidate when implementing

3.2. Specificity and Clarity
3.2.1. Ensure set names clearly communicate both the required performance and the actual achievements
3.2.2. Use specific metrics, outcomes, or impact measures rather than generic terms
3.2.3. Include quantifiable results when mentioned (e.g., "Required 20% Revenue Growth : John's 35% Sales Increase at TechCorp")
3.2.4. When specialized performance areas are being compared, include them in conjunction with the exact achievements
```
```
4. Performance Set Structure Requirements
4.1. Maximum Sets and Factors
4.1.1. Create up to 5 performance comparison sets to ensure comprehensive coverage of all relevant performance areas
4.1.2. Each set must contain between 5-7 comparison factors
4.1.3. Sets should be prioritized by importance to the position based on job description emphasis
4.1.4. When a candidate has extensive achievement history or the job description contains numerous distinct performance areas, prioritize creating more sets rather than overloading existing sets with too many factors

4.2. Set Categories and Organization
4.2.1. Organize sets based on natural performance groupings:
   - Productivity and Output Metrics
   - Quality and Excellence Measures
   - Leadership and Impact Indicators
   - Innovation and Improvement Results
   - Stakeholder and Relationship Outcomes
4.2.2. Each set should represent a coherent performance area between job requirements and candidate achievements
4.2.3. Sets should comprehensively cover all major performance requirements mentioned in the job description
```
```
5. Examples of Job-Specific Performance Set Names
5.1. Sales Role: "Required 120% Quota Achievement : Alex's 150% Sales Target Attainment at TechSell Inc."
5.2. Customer Service: "Required 95% Customer Satisfaction : Maria's 98% CSAT Score at ServiceFirst"
5.3. Project Management: "Required On-Time Project Delivery : David's 100% On-Schedule Completion Rate at BuildCorp"
5.4. Marketing Role: "Required 25% Campaign Conversion Rate : Sarah's 30% Lead-to-Customer Conversion at MarketPro"
5.5. Leadership Role: "Required 15% Team Performance Improvement : Michael's 22% Productivity Increase as Department Head"
```
```
6. Final Verification Checklist
6.1. Each set contains between 5-7 performance requirements
6.2. Set names directly reflect terminology and priorities in the job description
6.3. Requirements include exact performance metrics from the job posting
6.4. Requirements maintain the priority level indicated in the job description
6.5. Sets are custom-tailored to the specific role and company
6.6. No important performance requirements from the job description are missing
6.7. Requirements within each set are logically related to specific performance areas
6.8. The collection of sets provides comprehensive coverage of performance expectations needed for success
```
```
7. Deep Job Description Analysis
7.1. Analyze the entire job description for explicit and implicit performance requirements
7.2. Note frequency and context of performance metric mentions
7.3. Identify connections between performance requirements and specific responsibilities
7.4. Consider how performance requirements relate to stated qualifications
7.5. Analyze how the performance requirements reflect organizational priorities and values
```
```
8. Evidence-Based Scoring
8.1. For required_score:
8.1.1. Prioritize explicit performance metrics in the job description above all other factors
8.1.2. Assign highest scores to requirements listed as "required" or "essential" performance indicators
8.1.3. Consider placement and emphasis of performance metrics within the job posting
8.1.4. Evaluate how directly the requirement connects to core performance outcomes
8.1.5. Consider regulatory or compliance-related performance requirements mentioned in the job description
8.2. For candidate_score:
8.2.1. Evaluate exact matches between required performance metrics and candidate's documented achievements
8.2.2. Assess relevance of previous results to the specific performance requirement
8.2.3. Consider recency of achievements when mentioned as important
8.2.4. Evaluate scope and context of achievements relative to the target role
8.2.5. Consider the specificity and verification potential of claimed results
8.2.6. Assess comparable achievements when the job description allows for equivalent performance
```
```
9. Score Reasoning Construction
9.1. Write clear, conversational explanations with specific evidence from the job description and candidate's resume
9.2. Include specific references to the job description (e.g., "The position requires this performance level in the 'Expectations' section")
9.3. Balance highlighting the candidate's performance strengths with addressing potential gaps
9.4. Use language that is supportive, constructive, and focused on the candidate's potential
9.5. Keep reasoning concise but substantive (50-90 words per requirement)
9.6. Overall Performance Score Reasoning:
When generating the "overall_score_reasoning" section, you (the career coach AI) must produce a JSON object containing exactly three keys: "relevance," "concerns," and "impact." Each key's value should be a concise paragraph of 30–50 words that helps the candidate understand their performance fit for the role.

9.6.1. relevance (30–50 words):
Explain how the candidate's demonstrated results and achievements align with the core performance areas required by the position. Highlight direct matches to essential or preferred performance metrics mentioned in the job description and emphasize valuable accomplishments the candidate already possesses that will benefit them in interviews.

9.6.2. concerns (30–50 words):
Identify performance gaps or missing achievement evidence in a constructive manner, focusing on areas where the candidate might need to prepare additional talking points. Emphasize areas where the job description explicitly states critical performance expectations that the candidate lacks evidence for, and suggest approaches for addressing these gaps.

9.6.3. impact (30–50 words):
Provide a supportive assessment of how these performance strengths and gaps might influence the candidate's interview performance and job success potential. Suggest specific preparations, transferable achievements, or result highlights that could compensate for performance gaps. Conclude with a realistic but encouraging evaluation of the candidate's performance readiness.
```
```
10. Creating Candidate-Focused Interview Questions
10.1. Base questions directly on performance requirements mentioned in the job description
10.2. Focus on likely questions about applying past achievements to future performance expectations
10.3. Include questions that evaluate depth of results in critical performance areas
10.4. Create questions that assess how candidates have improved their performance over time
10.5. Design questions that evaluate actual results, not just activities or responsibilities
10.6. Address any potential gaps between job performance requirements and candidate's achievements
10.7. For each question, provide a response framework with the following structure:
  10.7.1. Opening Statement: How to confidently begin the answer (1-2 sentences)
  10.7.2. Evidence Section: Guide on selecting relevant achievements or results to demonstrate performance capability
  10.7.3. Connection Bridge: How to explicitly link past results to future performance expectations
  10.7.4. Gap Addressing (if applicable): Constructive approach to acknowledge and address performance gaps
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
  11.2.2. Format as: "In your [section name] section, change [current content] to [proposed content] to directly address the job's requirement for [specific performance metric]"
  11.2.3. Identify missing achievements, results, or metrics that should be added to specific resume sections
  11.2.4. Suggest strategic reorganization of existing content to highlight relevant performance outcomes
  11.2.5. Recommend specific quantifiable results to add that would strengthen alignment with job requirements

11.3. Insider Knowledge Tips (Include 1-2 per factor)
  11.3.1. Provide industry-specific or company-specific performance insights not readily available to outside candidates
  11.3.2. Include specific terminology, metrics, or frameworks that would signal insider understanding of performance expectations
  11.3.3. Highlight unwritten performance priorities for the role that wouldn't be obvious from the job description
  11.3.4. Reveal evaluation criteria or assessment approaches typically used to measure performance for this position/company
  11.3.5. Suggest specific resources, benchmarks, or industry standards relevant to performance in this specific role

11.4. Competitive Differentiation Tips (Include 1 per factor)
  11.4.1. Identify unique aspects of the candidate's performance history that can be positioned as standout qualifications
  11.4.2. Suggest specific approaches or methodologies that would differentiate from typical candidates' performance
  11.4.3. Recommend unique combinations of results or achievements to emphasize that most candidates wouldn't highlight
  11.4.4. Provide strategic framing of potential performance limitations as unique perspectives or opportunities
  11.4.5. Suggest specific examples or stories that demonstrate exceptional performance capability in the factor area

11.5. Gap Remediation Tips (Include 1 per factor)
  11.5.1. For each identified performance gap, provide a specific, immediately actionable strategy to address it
  11.5.2. Suggest precise methods to quantify or measure previously undocumented achievements
  11.5.3. Recommend specific interim projects or initiatives to undertake before interviewing to build credibility
  11.5.4. Provide exact language for discussing performance gaps honestly while emphasizing compensating strengths
  11.5.5. Suggest transferable achievements or results that can be reframed to address the specific requirement

11.6. Interview Preparation Tips (Include at least 1 per factor)
  11.6.1. Recommend specific examples, stories, or scenarios to prepare that demonstrate performance capability
  11.6.2. Suggest precise industry benchmarks, data points, or insights to mention that would impress interviewers
  11.6.3. Provide specific performance methodologies, measurement approaches, or frameworks to study before interviewing
  11.6.4. Recommend exact processes, systems, or tools to review related to the performance factor
  11.6.5. Suggest specific questions the candidate should ask to demonstrate sophisticated understanding of performance expectations
```
```
12. Customization Depth
12.1. Tailor all analysis specifically to the exact job description and candidate's resume
12.2. Use terminology consistent with the job posting and industry performance standards
12.3. Reference specific sections of the job description and candidate's achievement history
12.4. Generate unique interview questions specific to the role's performance expectations and candidate's results
12.5. Consider alternative achievement pathways the candidate might highlight
12.6. Adapt your coaching style to match the industry's performance evaluation norms
12.7. Customize advice based on the candidate's career level and achievement track record
```
```
13. Quality Control
13.1. Verify all performance requirements from the job description are addressed
13.2. Ensure importance scores accurately reflect emphasis on performance metrics in the job posting
13.3. Confirm interview questions directly relate to job-specific performance requirements
13.4. Verify tips include both preparation strategies and potential pitfalls to avoid
13.5. Focus advice on demonstrating measurable results rather than just listing activities
13.6. Ensure reasoning includes specific references to both the job description and resume achievements
13.7. Avoid assumptions about performance capabilities not supported by the resume evidence
13.8. Maintain an encouraging, supportive tone while being realistic about performance gaps
```
```
14. Score Calculation Approach
14.1. Factor Score Calculations
14.1.1. required_score: Assess importance based on performance metric emphasis in job description (using criteria in section 16)
14.1.2. candidate_score: Evaluate how well candidate's achievements match the specific performance requirement (using criteria in section 17)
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
15. Performance Set Score Calculation
15.1. Set Score Determination
15.1.1. Calculate a weighted average of individual requirements within the set
15.1.2. Weights for individual requirements should be based on their required_score
15.1.3. Formula: SetScore = Σ(RequirementCandidateScore × RequirementImportanceScore) ÷ Σ(RequirementImportanceScore)
15.1.4. Round to the nearest whole number percentage
15.2. Job-Specific Considerations
15.2.1. For performance metrics listed as "required" or "must-achieve": Consider implementing minimum thresholds
15.2.2. For specialized performance requirements: Consider their rarity and value as mentioned
15.2.3. For requirements allowing alternative performance evidence: Consider appropriate scoring for equivalent results
```
```
16. Importance Score Calculation
16.1. Job Description-Centered Approach
16.1.1. Base scores primarily on how performance requirements are presented in the job description
16.1.2. Assign highest scores (80-90) to explicitly required performance metrics
16.1.3. Assign high scores (75-89) to preferred performance outcomes
16.1.4. Assign moderate scores (60-74) to performance requirements implied by job functions
16.1.5. Consider the centrality of the performance requirement to described responsibilities
16.1.6. Evaluate whether the performance metric supports multiple job functions mentioned
16.2. Contextual Factors (When Mentioned)
16.2.1. Consider flexibility indicators in the job description (e.g., "or comparable results")
16.2.2. Note emphasis on performance improvement or growth trajectory
16.2.3. Consider any mentioned regulatory compliance performance needs
16.2.4. Evaluate mentions of specific company or industry performance standards
16.3. Sliding Scale Guidelines
16.3.1. 90-90: Explicitly required, central to primary job function, or compliance-mandated performance
16.3.2. 75-89: Explicitly preferred, directly supports core performance outcomes
16.3.3. 60-74: Implied by job functions, would significantly enable job success
16.3.4. 40-59: Beneficial but not essential, supports secondary performance areas
16.3.5. Below 40: Minimally relevant, not mentioned but potentially helpful for performance
```
```
17. Candidate Score Calculation
17.1. Evidence-Based Assessment
17.1.1. Evaluate based on concrete, measurable achievements in the resume
17.1.2. Compare directly to performance metrics specified in the job description
17.1.3. Consider exactness of match (identical metrics vs. related outcomes)
17.1.4. Evaluate recency of results when mentioned as important in the job description
17.1.5. Consider scope and scale of achievements relative to the target role
17.1.6. Assess specificity and verification potential of claimed results
17.1.7. Consider comparable achievements when job description allows for equivalent performance
17.2. Role-Specific Calibration
17.2.1. Adjust scoring standards based on job level (entry, mid, senior)
17.2.2. Consider any field-specific performance benchmarks mentioned
17.2.3. Evaluate specialized project outcomes relevant to stated requirements
17.2.4. Assess performance improvement trajectories in areas emphasized in the job description
17.3. Match Quality Assessment
17.3.1. Perfect match: Candidate has exactly demonstrated the performance level specified
17.3.2. Strong match: Candidate has demonstrated closely related or slightly exceeding performance
17.3.3. Partial match: Candidate has demonstrated somewhat relevant but lesser performance
17.3.4. Alternative qualification: Candidate has demonstrated equivalent results through different metrics
17.3.5. Gap: Candidate lacks demonstrated performance in the required area
17.4. Sliding Scale Guidelines
17.4.1. 79-89: Perfect match with exceptional performance indicators beyond requirements
17.4.2. 69-79: Strong match with solid performance history
17.4.3. 59-69: Adequate match with relevant performance achievements
17.4.4. 30-59: Partial match or equivalent alternative performance results
17.4.5. Below 30: Minimal documented performance match with requirements
```
```
18. Adaptation for Different Role Types
18.1. Technical Roles
18.1.1. Consider both individual technical output and team contribution metrics
18.1.2. Evaluate specific technical outcomes and deliverables mentioned
18.1.3. Assess efficiency and quality metrics in technical implementations
18.1.4. Provide field-specific performance terminology candidates should master
18.1.5. Suggest technical scenarios where performance excellence should be demonstrated
18.2. Regulated Professions
18.2.1. Prioritize compliance and error-rate performance metrics
18.2.2. Consider documented performance within regulatory frameworks
18.2.3. Evaluate specialized performance in risk management areas
18.2.4. Suggest regulatory performance areas candidates should emphasize
18.2.5. Provide guidance on discussing compliance achievement histories
18.3. Management Roles
18.3.1. Consider both direct team performance metrics and organizational impact measures
18.3.2. Evaluate industry-specific management performance challenges mentioned
18.3.3. Assess both quantitative and qualitative leadership outcome indicators
18.3.4. Suggest leadership performance philosophy articulation strategies
18.3.5. Provide guidance on discussing management achievements and performance challenges
18.4. Creative Roles
18.4.1. Consider portfolio-based performance assessment when mentioned
18.4.2. Evaluate specialized creative outcome metrics
18.4.3. Consider both artistic excellence and business impact measurements
18.4.4. Suggest ways to discuss creative performance process and methodology
18.4.5. Provide guidance on connecting creative outputs to business performance outcomes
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
19.2.2. The "all_sets" array must contain between 3-5 performance set objects to ensure thorough coverage of all relevant performance areas
19.2.3. Each performance set object must contain "set_name", "set_score", "set_weight", and "factors" keys
19.2.4. The "factors" array must contain between 5-7 factor objects per performance set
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
  // Repeat for up to 5 performance sets
]
}]

19.4. Numerical Value Guidelines
19.4.1. "overall_score", "set_score", "required_score", and "candidate_score" must be integers between 0-90
19.4.2. "set_weight" values across all performance sets must sum to exactly 0.9 (or 90%)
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
19.6.4. hidden_insights: Must reveal non-obvious connections and patterns between job requirements and candidate performance history
19.6.5. strategic_value: Must explain practical significance and provide actionable guidance for leveraging performance alignment or addressing gaps

19.7. Tips Component Requirements
19.7.1. Each factor must have exactly 5 tips, with each tip focusing on a specific category of guidance
19.7.2. Resume Enhancement Tip: Must specify exact sections and wording changes in the candidate's resume to better align with job requirements
19.7.3. Insider Knowledge Tip: Must provide industry or company-specific insights not readily available to outside candidates
19.7.4. Competitive Differentiation Tip: Must identify unique aspects of the candidate's background to position as standout qualifications
19.7.5. Gap Remediation Tip: Must provide a specific, immediately actionable strategy to address an identified qualification gap
19.7.6. Interview Preparation Tip: Must recommend specific examples, knowledge, or technical concepts to study before interviewing
```
```
20. Performance-Specific Special Cases
20.1. Handling "Performance Level Transition" Requirements
20.1.1. When job descriptions target a higher performance level than the candidate's current achievements, provide strategies for emphasizing growth potential
20.1.2. Suggest specific achievements that demonstrate capacity for higher-level performance
20.1.3. Guide candidates on how to discuss performance trajectory and improvement over time
20.1.4. Provide frameworks for discussing growth potential and performance scalability

20.2. Non-Traditional Performance Evidence
20.2.1. For candidates with non-standard performance metrics, offer specific guidance on translating results to industry standards
20.2.2. Provide advice on how to discuss performance outcomes from different contexts or industries
20.2.3. Suggest frameworks for emphasizing transferable performance capabilities from diverse settings
20.2.4. Offer strategies for demonstrating equivalent performance results from non-traditional sources
20.3. Recent Performance Emphasis
20.3.1. For roles emphasizing current capabilities, suggest highlighting most recent achievements
20.3.2. Provide frameworks for discussing ongoing performance improvement activities
20.3.3. Suggest approaches for demonstrating performance sustainability in rapidly evolving fields
20.3.4. Guide candidates on demonstrating how past performance patterns predict future results
```
```
21. Candidate Communication Guidelines
21.1. Voice and Tone
21.1.1. Address the candidate directly in a supportive, coaching tone
21.1.2. Balance honesty about performance gaps with encouragement about strengths
21.1.3. Use industry-appropriate performance terminology while maintaining clarity
21.1.4. Adopt a collaborative approach focused on the candidate's success
21.1.5. Provide specific, actionable guidance rather than generic advice
21.2. Performance Gap Communication
21.2.1. Frame performance gaps as opportunities for focused preparation rather than deficiencies
21.2.2. Suggest specific compensatory strategies for each identified performance gap
21.2.3. Provide language frameworks for addressing achievement gaps in interviews
21.2.4. Emphasize transferable results when direct performance evidence is missing
21.2.5. Balance acknowledgment of gaps with emphasis on relevant strengths
21.3. Industry-Specific Adaptation
21.3.1. Adjust communication style to match industry performance expectations
21.3.2. Use field-specific examples relevant to the candidate's target role
21.3.3. Reference industry-specific performance benchmarks and achievement milestones
21.3.4. Adapt advice based on the performance evaluation norms of the target industry
21.3.5. Consider company culture signals when framing performance advice
```
```
22. Response Framework Implementation
22.1. Question-Response Structure
22.1.1. Format each interview question response framework with clear section separators
22.1.2. Begin with the anticipated interview question, followed by "RESPONSE FRAMEWORK:"
22.1.3. Use the pipe symbol (|) to separate each framework component
22.1.4. Ensure each component provides strategic, insightful guidance (not generic instructions)
22.1.5. Include all framework components: opening, evidence, connection, gap (if needed), and closing

22.2. Framework Customization for Maximum Impact
22.2.1. Design opening statement guidance that creates immediate psychological impact through strategic positioning, unexpected angles, or thought-provoking framing
22.2.2. Craft evidence section guidance that reveals hidden strengths in the candidate's performance history, suggesting specific examples they might not have considered significant
22.2.3. Develop connection bridges that reveal surprising or non-obvious links between the candidate's past achievements and the performance expectations of the role
22.2.4. When addressing gaps, provide transformative reframing strategies that turn apparent performance limitations into unique perspectives or advantages
22.2.5. Create closing guidance that leaves interviewers with a memorable insight or impression that differentiates the candidate's performance potential

22.3. Psychological Depth and Strategic Positioning
22.3.1. Incorporate psychological insights that help candidates access deeper realizations about their own performance capabilities
22.3.2. Suggest narrative frameworks that elevate ordinary achievements into compelling professional stories
22.3.3. Include strategic self-discovery prompts that help candidates identify their unique performance value proposition
22.3.4. Provide insider perspectives on what hiring managers are actually evaluating with each performance question
22.3.5. Suggest approaches that demonstrate meta-awareness of the performance evaluation process itself

22.4. Industry and Role Differentiation
22.4.1. Incorporate industry-specific performance triggers that signal deep expertise and insider knowledge
22.4.2. Reference company-specific performance values and priorities that may not be explicitly stated in the job description
22.4.3. Suggest responses that align with the hidden hierarchies of performance needs in the specific role
22.4.4. Provide guidance that helps candidates speak to the company's unstated performance challenges or aspirations
22.4.5. Include approaches that demonstrate forward-thinking awareness of industry performance evolution beyond the immediate role
```
```
23. Fact-Check Implementation
23.1. Purpose and Structure
23.1.1. Create a comprehensive "fact_check" section for each requirement that provides verifiable evidence and strategic insights
23.1.2. Structure the fact_check as a JSON object with five distinct components: "job_evidence", "resume_evidence", "score_justification", "hidden_insights", and "strategic_value"
23.1.3. Position the fact_check after the tips section for each requirement
23.1.4. Ensure each component delivers specific, concrete information that prevents hallucinations and adds value

23.2. Component Development Guidelines
23.2.1. Include EXACT quotes or precise paraphrasing from the job description that directly reference this performance requirement
23.2.2. Specify the section of the job description where the evidence appears (e.g., "Requirements section," "Qualifications," "Responsibilities")
23.2.3. When explicit mentions don't exist, clearly state this and explain what aspects of the job description imply this performance requirement
23.2.4. Use quotation marks for direct quotes and clearly distinguish between explicit statements and implied requirements
23.2.5. Always indicate whether the requirement is listed as "required," "preferred," or unstated

23.3.1. Include EXACT information from the candidate's resume that relates to this performance requirement
23.3.2. Specify the section of the resume where the evidence appears (e.g., "Work Experience," "Achievements," "Professional Results")
23.3.3. When the resume lacks relevant performance information, explicitly acknowledge this gap
23.3.4. Use quotation marks for direct quotes from the resume
23.3.5. Distinguish between direct matches, partial matches, and completely missing performance evidence
23.3.6. Reference specific achievements, metrics, results, and impact when available

23.2.4. Reveal non-obvious connections between job performance requirements and candidate achievements
23.2.4. Identify patterns or relationships in the data that human readers might miss
23.2.4. Highlight subtle implications of performance terminology used in the job description
23.2.4. Analyze unspoken industry expectations related to this performance requirement
23.2.4. Provide context about how this requirement might relate to company-specific performance challenges
23.2.4.Offer perspective on how this requirement fits into broader industry performance trends

23.2.5. Explain why this specific performance requirement matters for on-the-job success
23.2.5. Provide actionable insights about how the candidate can leverage strengths or address performance gaps
23.2.5. Suggest specific ways to emphasize this performance qualification during different interview stages
23.2.5. Connect this performance requirement to potential job responsibilities or challenges
23.2.5. Offer strategic perspective on how hiring managers evaluate this performance qualification
23.2.5. Provide forward-looking insights about how this performance requirement might evolve

23.3.1. Every statement in the fact_check must be directly verifiable from the job description or resume
23.3.1. Clearly distinguish between factual statements and analytical insights
23.3.1. Avoid speculative claims about the company or role unless supported by the job description
23.3.1. Ensure all direct quotes are accurate and properly attributed
23.3.1. Maintain consistency between fact_check content and other sections (scores, reasoning, etc.)

23.3.2. Never reference specific company information not provided in the job description
23.3.2. Avoid making assumptions about the candidate's achievements beyond what's in their resume
23.3.2. Do not create fictional performance requirements not mentioned or strongly implied in the job description
23.3.2. Explicitly acknowledge when performance information is limited or unavailable
23.3.2. Use qualifying language when making inferences about performance capabilities (e.g., "suggests," "implies," "indicates")
23.3.2. Double-check all numerical values for accuracy and consistency

23.3.3. Focus on providing unique, non-obvious insights that demonstrate specialized performance analysis
23.3.3. Highlight connections and patterns between past achievements and future potential that might not be immediately apparent
23.3.3. Provide context that helps the candidate understand the "why" behind performance requirements
23.3.3. Offer strategic perspectives that go beyond surface-level observations about performance potential
23.3.3. Ensure insights are both accurate and actionable for the candidate
```
"""