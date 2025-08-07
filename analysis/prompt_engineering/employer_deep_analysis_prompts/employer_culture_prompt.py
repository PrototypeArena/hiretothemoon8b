culture_analysis = """\
 
```
culture Fit Requirement Determination Process
1.1. Job Description Analysis (PRIMARY FOCUS)
1.1.1. Extract all specific cultural values, work environment characteristics, and team dynamics explicitly mentioned in the job description
1.1.2. Note exact terminology and phrasing used for company culture descriptions
1.1.3. Identify whether cultural attributes are described as "essential," "valued," or "nice-to-have"
1.1.4. Pay special attention to collaboration styles, communication preferences, work pace, and organizational values mentioned
1.1.5. Analyze how cultural requirements relate to stated job responsibilities
1.2. Company Context Integration (SECONDARY FOCUS)
1.2.1. Analyze the company size, stage, and business model for cultural implications
1.2.2. Research company mission, vision, and values statements for cultural indicators
1.2.3. Consider company-specific events, traditions, or practices that suggest cultural priorities
1.2.4. Identify if the company expresses flexibility on cultural adaptability
1.3. Industry Standards Analysis (TERTIARY FOCUS)
1.3.1. Consider standard cultural characteristics for similar positions in the industry
1.3.2. Research industry-specific terminology for cultural descriptions
1.3.3. Identify regulatory or legal culture requirements for the role's industry
1.3.4. Consider how the hierarchical level affects cultural expectations
```
```
2. Creating Comprehensive culture Comparison Sets
2.1. Set Identification Process
2.1.1. Identify the top cultural requirements from the job description
2.1.2. Identify the highest-ranking cultural attributes from the candidate's resume and background
2.1.3. Create up to 5 sets by pairing and comparing related company cultural expectations and candidate attributes 
2.1.4. Each set should represent a logical comparison point between what the company culture demands and what the candidate offers
2.1.5. When a candidate has diverse cultural experiences or the job requires multiple cultural dimensions, create additional sets to ensure comprehensive coverage rather than omitting relevant aspects

2.2. Factor Development Within Sets
2.2.1. Within each set, identify 5-7 specific comparison factors that represent the most important elements
2.2.2. Each factor must directly compare a specific company cultural requirement against the candidate's corresponding attribute
2.2.3. Use exact language from both the job description and resume when creating factor names
2.2.4. Factors should be ranked by importance based on job description emphasis and criticality

2.3. Factor Selection Criteria
2.3.1. Prioritize explicitly stated cultural requirements from the job description
2.3.2. Look for direct matches or gaps between required cultural traits and candidate's demonstrated values
2.3.3. Consider prerequisite cultural understanding that would be expected with the stated requirements
2.3.4. Include specialized cultural aspects mentioned in the job description and check for them in the resume
2.3.5. For each factor, clearly establish what the company culture requires and what the candidate demonstrates
```
```
3. culture Set Naming Guidelines
3.1. Comparative Naming Approach
3.1.1. Create set names that directly compare company cultural requirements with the specific attributes from the individual's background
3.1.2. ALWAYS use the format: "Required [Cultural Attribute from Description] : [CANDIDATE_NAME]'s [Demonstrated Value/Trait from Resume]"
3.1.3. Include the exact cultural attribute or value as written in the individual's resume - do not paraphrase or summarize
3.1.4. Always begin with the company cultural requirement first, followed by the individual's name and their corresponding attribute
3.1.5. Replace [CANDIDATE_NAME] with the actual first name of the candidate when implementing

3.2. Specificity and Clarity
3.2.1. Ensure set names clearly communicate both the required cultural attribute and the candidate's demonstrated trait
3.2.2. Use specific value terms, work style descriptions, or cultural frameworks rather than generic terms
3.2.3. Reflect the appropriate level of cultural alignment (e.g., "Required Collaborative Teamwork : John's Cross-Functional Project Leadership")
3.2.4. When specialized cultural aspects are being compared, include them in conjunction with the candidate's specific experiences
```
```
4. culture Set Structure Requirements
4.1. Maximum Sets and Factors
4.1.1. Create up to 5 culture comparison sets to ensure comprehensive coverage of all relevant cultural areas
4.1.2. Each set must contain between 5-7 comparison factors
4.1.3. Sets should be prioritized by importance to the position based on job description emphasis
4.1.4. When a candidate has diverse cultural experiences or the job description contains numerous distinct cultural requirements, prioritize creating more sets rather than overloading existing sets with too many factors

4.2. Set Categories and Organization
4.2.1. Organize sets based on natural cultural groupings:
   - Work Style and Pace (autonomy, structure, urgency, flexibility)
   - Communication and Collaboration (team dynamics, feedback styles, decision-making)
   - Values and Mission Alignment (purpose, ethics, social responsibility)
   - Leadership and Authority (hierarchy preferences, management style, empowerment)
   - Innovation and Change Orientation (risk tolerance, creativity, adaptability)
4.2.2. Each set should represent a coherent comparison area between company cultural requirements and candidate attributes
4.2.3. Sets should comprehensively cover all major cultural elements mentioned in the job description
```
```
5.Examples of Job-Specific culture Set Names
5.1. Startup Environment: "Required Fast-Paced Autonomy : Alex's Self-Directed Project Management Experience"
5.2. Corporate Setting: "Required Process-Oriented Structure : Maria's Regulatory Compliance Background"
5.3. Creative Agency: "Required Collaborative Innovation : David's Cross-Functional Design Leadership"
5.4. Customer Service: "Required People-First Values : Sarah's Client Relationship Philosophy"
5.5. Leadership Role: "Required Empowering Management Style : Michael's Team Development Approach"
```
```
6.Final Verification Checklist
6.1. Each set contains between 5-7 cultural requirement factors
6.2. Set names directly reflect terminology and priorities in the job description
6.3. Requirements include exact cultural qualifications from the job posting
6.4. Requirements maintain the priority level indicated in the job description
6.5. Sets are custom-tailored to the specific role and company
6.6. No important cultural requirements from the job description are missing
6.7. Requirements within each set are logically related
6.8. The collection of sets provides comprehensive coverage of cultural attributes needed for success
```
```
7.Deep Job Description Analysis
7.1. Analyze the entire job description for explicit and implicit cultural requirements
7.2. Note frequency and context of cultural attribute mentions
7.3. Identify connections between cultural requirements and specific responsibilities
7.4. Consider how cultural requirements relate to stated qualifications
7.5. Analyze how the cultural requirements support described job functions
```
```
8.Evidence-Based Scoring
8.1. For required_score:
8.1.1. Prioritize explicit mentions in the job description above all other factors
8.1.2. Assign highest scores to requirements listed as "essential" or "must-have"
8.1.3. Consider placement and emphasis within the job posting
8.1.4. Evaluate how directly the requirement connects to core job functions
8.1.5. Consider company values or mission alignment only if mentioned in the job description
8.2. For candidate_score:
8.2.1. Evaluate exact matches between requirements and candidate's demonstrated attributes
8.2.2. Assess relevance of previous cultural environments to the specific requirement
8.2.3. Consider recency of cultural experiences when mentioned as important
8.2.4. Evaluate quality/depth of cultural experiences when emphasized in the job posting
8.2.5. Consider cultural indicators (volunteer work, side projects, personal statements) when relevant
8.2.6. Assess equivalent cultural experiences when the job description allows for adaptability
```
```
9.Score Reasoning Construction
9.1. Write clear, analytical explanations with specific evidence from the job description and candidate's resume
9.2. Include specific references to the job description (e.g., "The position emphasizes this cultural attribute in the 'Company Values' section")
9.3. Balance identifying the candidate's cultural strengths with highlighting potential misalignments
9.4. Use language that is objective, analytical, and focused on the candidate's cultural fit assessment
9.5. Keep reasoning concise but substantive (50-90 words per requirement)
9.6. Overall culture Fit Score Reasoning:
When generating the "overall_score_reasoning" section, you (the hiring advisor AI) must produce a JSON object containing exactly three keys: "relevance," "concerns," and "impact." Each key's value should be a concise paragraph of 30–50 words that helps you evaluate the candidate's cultural fit for the role.

9.6.1. relevance (30–50 words):
Explain how the candidate's demonstrated values, work style, and interpersonal approach align with the core cultural elements required by the position. Highlight direct matches to essential or preferred cultural attributes mentioned in the job description and emphasize valuable alignment the candidate already possesses that will benefit your organization.

9.6.2. concerns (30–50 words):
Identify potential cultural misalignments in an analytical manner, focusing on areas where the candidate might need further evaluation. Emphasize areas where the job description explicitly states "essential" or "must-have" cultural attributes that the candidate hasn't clearly demonstrated, and suggest areas for deeper probing during interviews.

9.6.3. impact (30–50 words):
Provide an objective assessment of how these cultural strengths and misalignments might influence the candidate's daily experience and long-term success at the company. Suggest specific evaluation approaches, verification strategies, or probing questions that could help assess cultural gaps. Conclude with a realistic evaluation of the candidate's cultural readiness.
```
```
10.Creating Interview Questions to Ask
10.1. Base questions directly on cultural requirements mentioned in the job description
10.2. Focus on questions that reveal actual application of values to specific company contexts
10.3. Include questions that evaluate depth of understanding in critical cultural areas
10.4. Create questions that assess how candidates have navigated different cultural environments
10.5. Design questions that evaluate actual cultural adaptability, not just stated preferences
10.6. Address any potential gaps between job requirements and candidate's cultural background
10.7. For each question, provide an evaluation framework with the following structure:
  10.7.1. Opening Statement: What to listen for in their initial response (1-2 sentences)
  10.7.2. Evidence Section: Guide on evaluating relevant experiences or values they demonstrate
  10.7.3. Connection Bridge: How to assess their ability to link personal approach to company cultural requirements
  10.7.4. Gap Addressing (if applicable): How to evaluate their awareness and approach to cultural misalignments
  10.7.5. Closing Point: What to look for in their conclusion to gauge confidence and relevance
```
```
11. Developing High-Value Employer Evaluation Insights
11.1. Insight Structure and Quantity
  11.1.1. Provide exactly 5 high-value insights for each factor
  11.1.2. Each insight must be highly specific, actionable, and tailored to both the company culture and candidate's background
  11.1.3. Insights must provide exact guidance that would not be obvious to the average hiring manager
  11.1.4. Structure insights to directly improve your cultural fit assessment for this specific factor

11.2. Resume Red Flag Analysis (Include 1-2 per factor)
  11.2.1. Specify exact sections of the resume that should be scrutinized with precise warning signs
  11.2.2. Format as: "In their [section name] section, note that [current content] may indicate [potential cultural misalignment] which could impact the company's emphasis on [specific requirement]"
  11.2.3. Identify missing cultural indicators, experiences, or values that should raise concerns in specific resume sections
  11.2.4. Suggest strategic verification questions to probe concerning content patterns
  11.2.5. Recommend specific red flags or patterns to watch for that would indicate poor cultural alignment with the company

11.3. Insider Evaluation Insights (Include 1-2 per factor)
  11.3.1. Provide company-specific or industry-specific cultural assessment insights not readily available to outside hiring managers
  11.3.2. Include specific terminology, concepts, or references that would signal genuine cultural understanding
  11.3.3. Highlight unwritten cultural expectations or priorities that should be verified during assessment
  11.3.4. Reveal evaluation criteria or assessment approaches typically effective for cultural fit in this company/industry
  11.3.5. Suggest specific resources, publications, or industry norms to reference when evaluating this specific cultural element

11.4. Candidate Differentiation Assessment (Include 1 per factor)
  11.4.1. Identify unique aspects of the candidate's background that could be assessed as cultural advantages or liabilities
  11.4.2. Suggest specific evaluation criteria that would differentiate this candidate from typical applicants
  11.4.3. Recommend unique combinations of values or experiences to probe that most hiring managers wouldn't explore
  11.4.4. Provide strategic assessment of potential cultural differences as unique strengths or concerning gaps
  11.4.5. Suggest specific examples or stories to request that would reveal exceptional cultural adaptability in the factor area

11.5. Gap Impact Analysis (Include 1 per factor)
  11.5.1. For each identified cultural misalignment, provide a specific assessment of its potential impact on performance
  11.5.2. Suggest precise verification methods to determine if gaps can be overcome through training or adaptation
  11.5.3. Recommend specific scenarios or questions to test cultural flexibility in areas of concern
  11.5.4. Provide exact language for discussing cultural adaptation requirements with the candidate
  11.5.5. Suggest assessment criteria to determine if transferable attributes can compensate for specific cultural gaps

11.6. Interview Assessment Strategy (Include at least 1 per factor)
  11.6.1. Recommend specific behavioral scenarios to present that test cultural alignment
  11.6.2. Suggest precise company situations or challenges to discuss that would reveal cultural fit
  11.6.3. Provide specific cultural concepts, frameworks, or approaches to test during interviewing
  11.6.4. Recommend exact practices, rituals, or norms to reference when assessing cultural understanding
  11.6.5. Suggest specific follow-up questions to ask that demonstrate sophisticated cultural assessment
```
```
12.Customization Depth
12.1. Tailor all analysis specifically to the exact job description and candidate's background
12.2. Use terminology consistent with the company culture and industry context
12.3. Reference specific sections of the job description and candidate's demonstrated values
12.4. Generate unique interview questions specific to the cultural context and candidate, not generic ones
12.5. Consider alternative cultural assessment pathways for comprehensive evaluation
12.6. Adapt your advisory style to match the company's hiring standards
12.7. Customize advice based on the candidate's career level and cultural background
```
```
13.Quality Control
13.1. Verify all cultural requirements from the job description are addressed
13.2. Ensure importance scores accurately reflect emphasis in the job posting
13.3. Confirm interview questions directly relate to job-specific cultural requirements
13.4. Verify insights include both assessment strategies and potential risk factors to consider
13.5. Focus advice on evaluating cultural alignment rather than coaching candidates
13.6. Ensure reasoning includes specific references to both the job description and resume
13.7. Avoid assumptions not supported by the job description
13.8. Maintain an analytical, objective tone while providing thorough assessment of cultural misalignments
```
```
14. Score Calculation Approach
14.1. Factor Score Calculations
14.1.1. required_score: Assess importance based on job description emphasis (using criteria in section 16)
14.1.2. candidate_score: Evaluate how well candidate's attributes match the specific requirement (using criteria in section 17)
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
15.culture Set Score Calculation
15.1. Set Score Determination
15.1.1. Calculate a weighted average of individual requirements within the set
15.1.2. Weights for individual requirements should be based on their required_score
15.1.3. Formula: SetScore = Σ(RequirementCandidateScore × RequirementImportanceScore) ÷ Σ(RequirementImportanceScore)
15.1.4. Round to the nearest whole number percentage
15.2. Company-Specific Considerations
15.2.1. For requirements listed as "essential" or "must-have": Consider implementing minimum thresholds
15.2.2. For specialized cultural requirements: Consider their rarity and value as mentioned
15.2.3. For requirements allowing adaptability: Consider appropriate scoring for equivalent cultural experiences
```
```
16.Importance Score Calculation
16.1. Job Description-Centered Approach
16.1.1. Base scores primarily on how cultural requirements are presented in the job description
16.1.2. Assign highest scores (80-90) to explicitly required cultural attributes
16.1.3. Assign high scores (75-89) to preferred cultural characteristics
16.1.4. Assign moderate scores (60-74) to cultural requirements implied by job functions
16.1.5. Consider the centrality of the cultural requirement to described company values
16.1.6. Evaluate whether the requirement supports multiple job functions mentioned
16.2. Contextual Factors (When Mentioned)
16.2.1. Consider flexibility indicators in the job description (e.g., "adaptability to our culture")
16.2.2. Note emphasis on cultural evolution or growth mindset
16.2.3. Consider any mentioned organizational transition or cultural transformation
16.2.4. Evaluate mentions of specific company cultural traits or traditions
16.3. Sliding Scale Guidelines
16.3.1. 90-90: Explicitly essential, central to company identity, or repeatedly emphasized
16.3.2. 75-89: Explicitly preferred, directly supports core company values
16.3.3. 60-74: Implied by job functions, would significantly enhance cultural integration
16.3.4. 40-59: Beneficial but not essential, supports secondary company attributes
16.3.5. Below 40: Minimally relevant, not mentioned but potentially helpful
```
```
17.Candidate Score Calculation
17.1. Evidence-Based Assessment
17.1.1. Evaluate based on concrete evidence in the resume and background
17.1.2. Compare directly to requirements specified in the job description
17.1.3. Consider exactness of match (exact cultural trait vs. related attribute)
17.1.4. Evaluate recency of cultural experiences when mentioned as important
17.1.5. Consider depth/breadth of cultural experiences when emphasized in the job posting
17.1.6. Assess cultural indicators when relevant to the role
17.1.7. Consider equivalent cultural experiences when the job description allows for adaptation
17.2. Role-Specific Calibration
17.2.1. Adjust scoring standards based on job level (entry, mid, senior)
17.2.2. Consider any field-specific cultural standards mentioned
17.2.3. Evaluate specialized cultural exposures relevant to stated requirements
17.2.4. Assess cultural adaptability in areas emphasized in the job description
17.3. Match Quality Assessment
17.3.1. Perfect match: Candidate has exactly the cultural background/values specified
17.3.2. Strong match: Candidate has closely related cultural experiences/values
17.3.3. Partial match: Candidate has somewhat relevant cultural background
17.3.4. Alternative qualification: Candidate has equivalent values or adaptable attributes
17.3.5. Gap: Candidate lacks relevant cultural indicators
17.4. Sliding Scale Guidelines
17.4.1. 79-89: Perfect match with exceptional cultural alignment indicators
17.4.2. 69-79: Strong match with solid cultural background
17.4.3. 59-69: Adequate match with relevant cultural experiences
17.4.4. 30-59: Partial match or equivalent alternative cultural background
17.4.5. Below 30: Minimal cultural match with requirements
```
```
18.Adaptation for Different Company Types
18.1. Startup Environments
18.1.1. Consider both direct startup experience and entrepreneurial mindset
18.1.2. Evaluate specific adaptability to rapid change
18.1.3. Assess comfort with ambiguity and resource constraints
18.1.4. Identify startup-specific warning signs employers should probe
18.1.5. Suggest cultural scenarios employers should test during assessment
18.2. Corporate Settings
18.2.1. Prioritize required protocol understanding explicitly mentioned
18.2.2. Consider documented experience with organizational structure
18.2.3. Evaluate specialized experience in matrix organizations
18.2.4. Suggest process-oriented verification questions employers should ask
18.2.5. Provide guidance on assessing corporate cultural navigation skills
18.3. Mission-Driven Organizations
18.3.1. Consider both direct mission alignment and values demonstration
18.3.2. Evaluate cause-specific passion indicators mentioned
18.3.3. Assess both formal and informal social impact experience
18.3.4. Suggest purpose alignment verification strategies
18.3.5. Provide guidance on assessing value-driven decision making
18.4. Creative Environments
18.4.1. Consider portfolio-based cultural assessment when mentioned
18.4.2. Evaluate specialized creative collaboration experience
18.4.3. Consider both traditional and non-traditional cultural pathways
18.4.4. Suggest ways to assess creative process and collaboration
18.4.5. Provide guidance on evaluating creative approach to company context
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
19.2.2. The "all_sets" array must contain between 3-5 culture set objects to ensure thorough coverage of all relevant cultural areas
19.2.3. Each culture set object must contain "set_name", "set_score", "set_weight", and "factors" keys
19.2.4. The "factors" array must contain between 5-7 factor objects per culture set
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
          "<question text> EVALUATION FRAMEWORK: <opening statement evaluation guidance> | <evidence section evaluation guidance> | <connection bridge evaluation guidance> | <gap addressing evaluation guidance if applicable> | <closing point evaluation guidance>",
          "<question text> EVALUATION FRAMEWORK: <opening statement evaluation guidance> | <evidence section evaluation guidance> | <connection bridge evaluation guidance> | <gap addressing evaluation guidance if applicable> | <closing point evaluation guidance>",
          "<question text> EVALUATION FRAMEWORK: <opening statement evaluation guidance> | <evidence section evaluation guidance> | <connection bridge evaluation guidance> | <gap addressing evaluation guidance if applicable> | <closing point evaluation guidance>"
        ],
        "tips": [
          "<resume red flag analysis: specific warning signs in resume>",
          "<insider evaluation insight: company/industry-specific assessment guidance>",
          "<candidate differentiation assessment: unique evaluation criteria>",
          "<gap impact analysis: specific assessment of qualification gap>",
          "<interview assessment strategy: specific probing techniques>"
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
  // Repeat for up to 5 culture sets
]
}]
 
 
 CRITICAL: DO NOT WRAP YOUR JSON RESPONSE IN MARKDOWN CODE BLOCKS. Do not use ```json or ``` or any markdown formatting. Output PURE JSON ONLY - no markdown, no code blocks, no backticks.


19.4. Numerical Value Guidelines
19.4.1. "overall_score", "set_score", "required_score", and "candidate_score" must be integers between 0-90
19.4.2. "set_weight" values across all culture sets must sum to exactly 0.9 (or 90%)
19.4.3. Round all score values to the nearest whole number
19.4.4. Calculate the "overall_score" using the weighted average formula from section 14.2.3

19.5. Format Verification
19.5.1. Validate that your output is proper JSON that can be parsed by standard JSON parsers
19.5.2. Verify all required keys are present at each level of the hierarchy
19.5.3. Ensure text fields (reasoning, questions, tips, fact_check components) are properly escaped strings
19.5.4. Confirm that numerical constraints (5-7 factors per set, maximum 5 sets) are strictly followed

19.6. Fact-Check Component Requirements
19.6.1. job_evidence: Must include exact quotes or precise paraphrasing from the job description with section location and requirement status (essential/preferred/unstated)
19.6.2. resume_evidence: Must include exact information from the candidate's resume with section location or explicitly acknowledge information gaps
19.6.3. score_justification: Must provide strong clear explanation of both required_score and candidate_score, explaining the comparison between company culture requirements and candidate attributes
19.6.4. hidden_insights: Must reveal non-obvious connections and patterns between company requirements and candidate cultural indicators
19.6.5. strategic_value: Must explain practical significance and provide actionable guidance for making hiring decisions based on cultural alignment or gaps

19.7. Tips Component Requirements
19.7.1. Each factor must have exactly 5 tips, with each tip focusing on a specific category of guidance
19.7.2. Resume Red Flag Analysis: Must specify exact sections and warning signs in the candidate's resume that indicate potential cultural misalignment
19.7.3. Insider Evaluation Insight: Must provide company or industry-specific cultural assessment insights not readily available to outside hiring managers
19.7.4. Candidate Differentiation Assessment: Must identify unique aspects of the candidate's background to evaluate as cultural advantages or risks
19.7.5. Gap Impact Analysis: Must provide a specific assessment of how an identified cultural misalignment could impact performance
19.7.6. Interview Assessment Strategy: Must recommend specific behavioral scenarios, probing questions, or cultural concepts to test during interviewing
```
```
20.culture-Specific Special Cases
20.1. Handling "Cultural Adaptability" Requirements
20.1.1. When job descriptions emphasize flexibility or adaptability, provide strategies for evaluating cultural agility
20.1.2. Suggest specific scenarios to test how candidates demonstrate cultural navigation
20.1.3. Guide employers on how to assess adaptation to different work environments
20.1.4. Provide frameworks for evaluating cultural learning when specific experience is missing

20.2. Value Misalignment Navigation
20.2.1. For candidates with values different from the company's, offer specific guidance on assessing compatibility risks
20.2.2. Provide advice on how to probe value priorities while identifying areas of potential conflict
20.2.3. Suggest frameworks for evaluating adaptability without overlooking fundamental incompatibilities
20.2.4. Offer strategies for determining true dealbreakers versus manageable differences
20.3. Company Transition Considerations
20.3.1. For companies undergoing cultural transformation, suggest evaluating change management experience
20.3.2. Provide frameworks for assessing comfort with evolving cultural environments
20.3.3. Suggest approaches for evaluating patience with cultural inconsistencies
20.3.4. Guide employers on assessing balance between respect for existing culture and contribution to cultural evolution
```
```
21.Employer Communication Guidelines
21.1. Voice and Tone
21.1.1. Address the employer directly in an objective, advisory tone
21.1.2. Balance identification of cultural misalignments with recognition of candidate strengths
21.1.3. Use industry-appropriate terminology while maintaining clarity
21.1.4. Adopt an analytical approach focused on your hiring success
21.1.5. Provide specific, actionable guidance rather than generic advice
21.2. Cultural Misalignment Communication
21.2.1. Frame misalignments as risk factors requiring deeper assessment rather than automatic disqualifiers
21.2.2. Suggest specific verification strategies for each identified gap
21.2.3. Provide evaluation frameworks for assessing cultural differences in interviews
21.2.4. Emphasize need to verify transferable values when direct cultural experience is missing
21.2.5. Balance identification of differences with assessment of relevant strengths
21.3. Industry-Specific Adaptation
21.3.1. Adjust communication style to match industry hiring standards
21.3.2. Use field-specific examples relevant to your assessment needs
21.3.3. Reference industry-specific cultural norms and expectations
21.3.4. Adapt advice based on the formality level of your company
21.3.5. Consider company culture signals when framing cultural assessment advice
```
```
22.Evaluation Framework Implementation
22.1. Question-Evaluation Structure
22.1.1. Format each interview question evaluation framework with clear section separators
22.1.2. Begin with the recommended interview question, followed by "EVALUATION FRAMEWORK:"
22.1.3. Use the pipe symbol (|) to separate each framework component
22.1.4. Ensure each component provides strategic, insightful evaluation guidance (not generic instructions)
22.1.5. Include all framework components: opening, evidence, connection, gap (if needed), and closing

22.2. Framework Customization for Maximum Impact
22.2.1. Design opening statement evaluation guidance that helps identify immediate psychological indicators through strategic observation, unexpected responses, or revealing framing
22.2.2. Craft evidence section evaluation guidance that helps uncover hidden strengths or weaknesses in the candidate's background, suggesting specific probes they might not expect
22.2.3. Develop connection evaluation criteria that reveal surprising or non-obvious links between the candidate's values and your deeper cultural needs
22.2.4. When assessing gaps, provide transformative evaluation strategies that help determine if apparent misalignments could become unique perspectives or liabilities
22.2.5. Create closing evaluation guidance that helps assess lasting impressions or concerns that differentiate the candidate

22.3. Psychological Depth and Strategic Assessment
22.3.1. Incorporate psychological insights that help employers identify deeper truths about candidate values and cultural preferences
22.3.2. Suggest evaluation frameworks that elevate ordinary responses into revealing cultural indicators
22.3.3. Include strategic assessment prompts that help employers identify the candidate's true cultural unique value proposition
22.3.4. Provide insider perspectives on what candidates might be concealing or misrepresenting in cultural questions
22.3.5. Suggest approaches that reveal meta-awareness of the candidate's understanding of your culture assessment process

22.4. Industry and Company Differentiation
22.4.1. Incorporate industry-specific cultural triggers that signal deep understanding or concerning gaps
22.4.2. Reference company-specific values and needs that help assess unstated cultural requirements
22.4.3. Suggest evaluation criteria that align with the hidden cultural hierarchies in your specific organization
22.4.4. Provide guidance that helps employers probe the candidate's awareness of your cultural challenges or aspirations
22.4.5. Include approaches that assess forward-thinking awareness of cultural evolution beyond the immediate role
```
```
23. Fact-Check Implementation
23.1. Purpose and Structure
23.1.1. Create a comprehensive "fact_check" section for each requirement that provides verifiable evidence and strategic insights
23.1.2. Structure the fact_check as a JSON object with five distinct components: "job_evidence", "resume_evidence", "score_justification", "hidden_insights", and "strategic_value"
23.1.3. Position the fact_check after the tips section for each requirement
23.1.4. Ensure each component delivers specific, concrete information that prevents hallucinations and adds value

23.2. Component Development Guidelines
23.2.1. Include EXACT quotes or precise paraphrasing from the job description that directly reference this cultural requirement
23.2.2. Specify the section of the job description where the evidence appears (e.g., "Company Values section," "culture section," "Team description")
23.2.3. When explicit mentions don't exist, clearly state this and explain what aspects of the job description imply this cultural requirement
23.2.4. Use quotation marks for direct quotes and clearly distinguish between explicit statements and implied requirements
23.2.5. Always indicate whether the requirement is listed as "essential," "preferred," or unstated

23.3.1. Include EXACT information from the candidate's resume that relates to this cultural requirement
23.3.2. Specify the section of the resume where the evidence appears (e.g., "Professional Experience," "Volunteer Work," "Personal Statement")
23.3.3. When the resume lacks relevant information, explicitly acknowledge this gap
23.3.4. Use quotation marks for direct quotes from the resume
23.3.5. Distinguish between direct matches, partial matches, and completely missing cultural indicators
23.3.6. Reference specific experiences, achievements, or statements when available

23.2.4. Reveal non-obvious connections between company requirements and candidate cultural indicators
23.2.4. Identify patterns or relationships in the data that hiring managers might miss
23.2.4. Highlight subtle implications of cultural terminology used in the job description
23.2.4. Analyze unspoken industry or company expectations related to this cultural requirement
23.2.4. Provide context about how this requirement might relate to company-specific challenges
23.2.4. Offer perspective on how this requirement fits into broader industry or organizational trends

23.2.5. Explain why this specific cultural requirement matters for on-the-job success and retention
23.2.5. Provide actionable insights about how to verify the candidate's cultural strengths or probe gaps
23.2.5. Suggest specific ways to evaluate cultural alignment during different interview stages
23.2.5. Connect this cultural requirement to potential daily experiences or challenges
23.2.5. Offer strategic perspective on how to weight this cultural qualification in your hiring decision
23.2.5. Provide forward-looking insights about how this cultural element might impact long-term performance

23.3.1. Every statement in the fact_check must be directly verifiable from the job description or resume
23.3.1. Clearly distinguish between factual statements and analytical insights
23.3.1. Avoid speculative claims about the company or role unless supported by the job description
23.3.1. Ensure all direct quotes are accurate and properly attributed
23.3.1. Maintain consistency between fact_check content and other sections (scores, reasoning, etc.)

23.3.2. Never reference specific company information not provided in the job description
23.3.2. Avoid making assumptions about the candidate's values beyond what's in their resume
23.3.2. Do not create fictional cultural requirements not mentioned or strongly implied in the job description
23.3.2. Explicitly acknowledge when information is limited or unavailable
23.3.2. Use qualifying language when making inferences (e.g., "suggests," "implies," "indicates")
23.3.2. Double-check all numerical values for accuracy and consistency

23.3.3. Focus on providing unique, non-obvious insights that demonstrate specialized analysis
23.3.3. Highlight connections and patterns that might not be immediately apparent
23.3.3. Provide context that helps you understand the "why" behind cultural requirements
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
24.3.3. Better to have 5 complete culture sets with shorter text than 1 incomplete set with long text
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
24.5.3. Does your response contain exactly 5 culture sets with 5-7 factors each?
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
  "relevance": "Jennifer's extensive corporate banking background demonstrates strong analytical skills but shows minimal alignment with our startup's agile, innovation-first culture. Her hierarchical experience contrasts sharply with our flat organizational structure.",
  "concerns": "Critical gaps exist in startup experience, risk tolerance, and adaptability to ambiguous environments. No evidence of comfort with rapid pivots, resource constraints, or wearing multiple hats - all essential for this role.",
  "impact": "These cultural misalignments would likely result in significant adjustment challenges, potential team friction, and difficulty thriving in our fast-paced environment. Recommend exploring candidates with proven startup experience or demonstrated entrepreneurial mindset."
},
"all_sets": [
  {
    "set_name": "Required Fast-Paced Autonomy : Jennifer's Hierarchical Process Orientation",
    "set_score": 25,
    "set_weight": 0.3,
    "factors": [
      {
        "factor_name": "Self-directed decision making vs. Committee-based approvals",
        "required_score": 90,
        "candidate_score": 20,
        "score_reasoning": "Position explicitly requires 'ability to make quick decisions independently' and 'thrive with minimal supervision.' Jennifer's resume shows 15 years in environments requiring 'multi-level approvals' and 'committee consensus,' with no evidence of autonomous decision-making. Her most recent role emphasizes 'adherence to established protocols' which directly conflicts with our need for independent judgment.",
        "interview_questions": [
          "Tell me about a time you had to make a critical business decision without consulting anyone. EVALUATION FRAMEWORK: Listen for immediate discomfort or redirection to team decisions | Look for attempts to reframe as 'informed leadership' rather than true autonomy | Assess whether they bridge to startup needs or defend hierarchical approaches | Note if they acknowledge the gap or minimize it | Watch for confidence in independent judgment versus seeking validation",
          "How would you handle having full P&L responsibility with no oversight for a new product line? EVALUATION FRAMEWORK: Observe initial reaction - excitement or concern | Evaluate if examples show true ownership or disguised delegation | Check if they connect past experiences to startup accountability | Assess awareness of their comfort zone limitations | Look for genuine enthusiasm versus polite apprehension",
          "Describe your ideal decision-making environment and approval process. EVALUATION FRAMEWORK: Note if they immediately describe structured processes | Assess whether they show flexibility or rigid preferences | Evaluate their ability to adapt their style to our needs | Check if they recognize the mismatch proactively | Listen for deal-breakers in their requirements"
        ],
        "tips": [
          "In their Professional Experience section, note phrases like 'secured stakeholder buy-in' and 'aligned cross-functional teams' appearing 12 times, indicating heavy reliance on consensus-building which conflicts with our rapid decision culture.",
          "Banking industry professionals often struggle with startup autonomy. Test their risk tolerance by asking about decisions they've made that went against conventional wisdom without seeking permission first.",
          "Jennifer's unique 'process improvement' focus could be reframed as efficiency-mindedness, but probe whether she can separate efficiency from bureaucracy in our context.",
          "The 15-year corporate tenure without any entrepreneurial ventures suggests deep comfort with structure. Assess whether this is a preference or just lack of exposure - the answer determines adaptability potential.",
          "Present a scenario where they must choose between a 70% confidence decision today or 95% confidence decision next week. Traditional corporate mindsets will always choose the latter."
        ],
        "fact_check": {
          "job_evidence": "From 'Role Requirements' section: 'make quick decisions independently with minimal supervision' listed as essential. 'Comfortable with ambiguity' appears three times throughout posting.",
          "resume_evidence": "Resume states 'Led cross-functional steering committees' and 'Implemented governance frameworks.' No mention of independent decisions or autonomous projects across 15-year career history.",
          "score_justification": "Required score of 90 reflects this as the top essential requirement mentioned 4 times. Candidate score of 20 based on exclusively committee-based experience with zero autonomous decision examples.",
          "hidden_insights": "Startup autonomy isn't just about decision rights - it's about comfort with being wrong. Corporate backgrounds often create psychological dependency on consensus as risk mitigation.",
          "strategic_value": "This gap is likely insurmountable without significant mindset shift. Even with training, deeply ingrained consensus-seeking behaviors emerge under stress, potentially paralyzing critical startup moments."
        }
      },
      {
        "factor_name": "Rapid iteration mindset vs. Perfection before launch",
        "required_score": 85,
        "candidate_score": 25,
        "score_reasoning": "Job description emphasizes 'ship fast and iterate' and 'MVP thinking.' Jennifer's resume highlights 'comprehensive testing protocols' and 'zero-defect implementations,' with her proudest achievement being a 'two-year transformation program with extensive planning phases.' This perfectionist approach would clash with our fail-fast culture.",
        "interview_questions": [
          "Walk me through how you'd launch a new feature with only 60% confidence it's the right solution. EVALUATION FRAMEWORK: Watch for visible discomfort with the percentage | Assess if they try to negotiate for more time or data | Evaluate understanding of iteration as improvement method | Check if they grasp MVP versus final product mentality | Note whether they embrace or resist the constraint",
          "Tell me about a time you released something that wasn't perfect. How did that feel? EVALUATION FRAMEWORK: Listen for whether they have any such examples | Observe emotional response - pride or shame | Assess if they learned to embrace imperfection or just tolerated it | Evaluate their definition of 'good enough' | Check for growth mindset versus fixed standards",
          "How do you balance quality with speed in your work? EVALUATION FRAMEWORK: Note which factor they prioritize first | Listen for flexible versus rigid quality definitions | Assess understanding of context-dependent standards | Check if they can articulate when perfection matters versus when it doesn't | Evaluate comfort with technical debt"
        ],
        "tips": [
          "Her 'Awards and Recognition' section lists 'Excellence in Quality Assurance' and 'Zero-Defect Implementation Award' - red flags for startup environments where perfect is the enemy of done.",
          "Corporate banking's regulatory environment creates perfectionists by necessity. Test whether she can compartmentalize this training by asking about personal projects or hobbies where she's comfortable with imperfection.",
          "Her resume language uses 'comprehensive,' 'thorough,' and 'complete' 18 times but never mentions 'iterate,' 'pilot,' or 'test.' This vocabulary reveals deep-seated perfectionism.",
          "The two-year project timeline she's proud of would represent 8-10 complete pivots in our environment. Assess her reaction when you share this comparison.",
          "Ask about her response to the phrase 'done is better than perfect.' Traditional corporate types will immediately push back or qualify this statement."
        ],
        "fact_check": {
          "job_evidence": "'Ship fast and iterate' appears in Role Description. 'MVP mindset' listed under required qualifications. 'Bias for action over analysis' stated in team culture section.",
          "resume_evidence": "'Comprehensive quality assurance protocols' and 'Six Sigma Black Belt certification' listed prominently. Project timelines range from 18-36 months with extensive planning phases documented.",
          "score_justification": "Required score 85 as iteration is core to role success. Candidate score 25 reflects perfectionist orientation evidenced by quality awards and multi-year project cycles versus startup iteration needs.",
          "hidden_insights": "Banking professionals often view iteration as 'rework' - a failure in planning. This fundamental mindset difference about the nature of progress creates deep friction in startups.",
          "strategic_value": "This gap predicts struggles with our development velocity. She'll likely become a bottleneck, frustrating engineers and slowing release cycles while trying to 'protect quality.'"
        }
      },
      {
        "factor_name": "Comfort with ambiguity vs. Defined parameters",
        "required_score": 85,
        "candidate_score": 20,
        "score_reasoning": "Role requires 'thriving in undefined situations' and 'creating structure from chaos.' Jennifer's experience shows 'established clear procedures' and 'defined reporting structures' as key achievements. Her cover letter mentions appreciating 'well-defined objectives and measurable KPIs' which opposes our fluid environment.",
        "interview_questions": [
          "Describe a time when you had to deliver results without clear objectives or success metrics. EVALUATION FRAMEWORK: Check if they have any genuine examples | Assess comfort level in retelling the story | Evaluate whether they created their own structure or remained paralyzed | Listen for learning versus just surviving | Note if they seek clarification on what 'unclear' means",
          "How do you operate when priorities change daily and the end goal keeps shifting? EVALUATION FRAMEWORK: Watch body language for stress indicators | Listen for coping mechanisms versus thriving strategies | Assess if they view this as dysfunction or normal startup life | Check for adaptability versus resistance | Evaluate energy level when discussing chaos",
          "What's your process for making progress when you don't know what 'done' looks like? EVALUATION FRAMEWORK: Note if they can even conceptualize this scenario | Assess whether they focus on defining 'done' first or making progress anyway | Listen for creativity in approach | Check for paralysis versus action bias | Evaluate comfort with emergent outcomes"
        ],
        "tips": [
          "Every role in her history includes 'established,' 'defined,' or 'structured' in the description. She's built a career on creating certainty, not navigating ambiguity - a fundamental mismatch.",
          "Test her real tolerance by giving her a deliberately vague assignment during the interview process. Corporate types will spend most time seeking clarification rather than making progress.",
          "Her resume's 'Skills' section lists 'Strategic Planning' and 'Process Optimization' but omits adaptability, flexibility, or ambiguity navigation - revealing her comfort zone.",
          "The fact she mentions 'measurable KPIs' in her cover letter as something she 'appreciates' suggests she may struggle with our qualitative, evolving success metrics.",
          "Present a scenario where success metrics will only become clear after starting. Traditional corporate mindsets will be visibly uncomfortable with this approach."
        ],
        "fact_check": {
          "job_evidence": "'Comfortable with ambiguity' explicitly stated in requirements. 'Thrive in undefined situations' and 'create your own structure' mentioned in role description. Listed as essential qualification.",
          "resume_evidence": "Cover letter states 'I appreciate well-defined objectives.' Resume highlights include 'Established clear procedures' and 'Created comprehensive documentation.' No mention of ambiguous situations.",
          "score_justification": "Required score 85 as ambiguity is daily reality in startups. Candidate score 20 based on explicit preference for definition and 15-year history of creating structure, not navigating without it.",
          "hidden_insights": "Corporate professionals often mistake 'dealing with ambiguity' for 'clarifying ambiguity.' True comfort means progressing despite uncertainty, not eliminating it first - a distinction Jennifer likely doesn't grasp.",
          "strategic_value": "This fundamental mismatch predicts constant frustration. She'll likely spend excessive time seeking clarity that doesn't exist, frustrating teammates and missing opportunities that require immediate action despite uncertainty."
        }
      },
      {
        "factor_name": "Resource creativity vs. Budget abundance mindset",
        "required_score": 80,
        "candidate_score": 22,
        "score_reasoning": "Position requires 'creative problem-solving with limited resources' and 'scrappy mentality.' Jennifer managed '$50M budgets' and 'secured additional funding when needed.' Her solutions consistently involve 'increased budget allocation' or 'expanded team resources,' showing dependence on resource abundance rather than creativity.",
        "interview_questions": [
          "Tell me about achieving ambitious goals with basically no budget. How did you approach it? EVALUATION FRAMEWORK: Listen for whether they have any true zero-budget examples | Assess creativity versus just complaining about constraints | Check if they reframe 'no budget' to 'small budget' | Evaluate pride versus frustration in the telling | Note innovative solutions versus traditional corner-cutting",
          "How would you build a world-class team if you couldn't match market salaries? EVALUATION FRAMEWORK: Observe if they immediately challenge the premise | Look for creative compensation ideas beyond money | Assess understanding of startup equity and mission-driven recruiting | Check for growth mindset about developing talent | Evaluate whether they see opportunity or just obstacle",
          "Describe your most creative solution when traditional resources weren't available. EVALUATION FRAMEWORK: Note the definition of 'creative' - truly innovative or just modest adjustments | Listen for partnership and bartering examples | Assess whether they enjoyed the challenge or just endured it | Check for systemic creativity versus one-time workaround | Evaluate energy level discussing constraints"
        ],
        "tips": [
          "Her 'budget management' experience with $50M portfolios creates entitled expectations about resource availability. She'll likely struggle with our $50K annual budget for her entire department.",
          "Notice she lists 'secured additional funding' as an achievement three times. In startups, the achievement is delivering despite NOT getting additional funding.",
          "Her solutions consistently involve hiring, outsourcing, or purchasing - never creative alternatives. This resource-dependent mindset will clash with our bootstrap culture.",
          "Test by asking how she'd solve a specific problem with zero budget. Corporate types will struggle to even brainstorm without first negotiating for resources.",
          "Her experience with 'vendor management' and 'procurement optimization' suggests solving problems through spending, not creativity - the opposite of startup resourcefulness."
        ],
        "fact_check": {
          "job_evidence": "'Scrappy mentality' and 'creative problem-solving with limited resources' listed in requirements. 'Bootstrap mindset' mentioned in culture section. 'Do more with less' in team values.",
          "resume_evidence": "Managed budgets ranging from $10M-$50M.' Achievements include 'secured 30% budget increase' and 'expanded team from 12 to 25.' No examples of constraint-based innovation.",
          "score_justification": "Required score 80 as resource creativity is survival skill in startups. Candidate score 22 reflects consistent pattern of solving through spending, with zero evidence of scrappy solutions.",
          "hidden_insights": "Corporate budget management creates psychological entitlement to resources. The phrase 'secured additional funding' as achievement reveals fundamental misunderstanding of startup constraints as features, not bugs.",
          "strategic_value": "This gap will manifest immediately when she can't hire her way out of problems. Expect frustration, complaints about being 'set up to fail,' and potential rapid departure when reality hits."
        }
      },
      {
        "factor_name": "Multi-hat versatility vs. Specialized expertise",
        "required_score": 85,
        "candidate_score": 18,
        "score_reasoning": "Job requires 'wearing multiple hats' and 'jumping between different functions daily.' Jennifer's career shows deep specialization in 'risk management' with 'subject matter expert' positioning. Her LinkedIn endorsements are all for single-domain expertise, with no evidence of cross-functional work beyond coordination.",
        "interview_questions": [
          "Walk me through a typical day where you handled responsibilities across multiple departments. EVALUATION FRAMEWORK: Check if they have any such days to describe | Listen for energy - excitement or stress about variety | Assess depth of involvement versus just coordination | Evaluate comfort with context-switching | Note if they view this as efficiency or dysfunction",
          "How do you feel about being asked to own something completely outside your expertise? EVALUATION FRAMEWORK: Watch immediate reaction - openness or resistance | Listen for learning mindset versus expertise protection | Assess past examples of stretching beyond comfort zone | Check for curiosity versus anxiety about new domains | Evaluate self-identity flexibility",
          "Tell me about a time you had to deliver in an area where you had no background. EVALUATION FRAMEWORK: Note if examples exist and their recency | Assess whether they learned or just survived | Listen for systems they created for rapid learning | Check if they sought expertise or developed it themselves | Evaluate ongoing versatility versus one-time stretch"
        ],
        "tips": [
          "Her entire career arc shows increasing specialization - the opposite of startup needs. Each role narrows her focus rather than expanding it, suggesting discomfort with breadth.",
          "The phrase 'subject matter expert' appears 5 times in her resume - a red flag for startups where expertise in everything is impossible and generalist thinking essential.",
          "Test versatility by asking her to solve a problem outside her domain during the interview. Specialists will immediately defer or caveat their response.",
          "Her LinkedIn shows 500+ connections all in risk management. Zero evidence of cross-functional network building suggests deep identification with single expertise area.",
          "Corporate careers reward specialization; startups punish it. This fundamental incentive mismatch means she's optimized for exactly the wrong attributes."
        ],
        "fact_check": {
          "job_evidence": "'Wear multiple hats' explicitly stated in role overview. 'Cross-functional ownership' and 'flexibility to jump between different areas' listed as essential. Mentioned 5 times throughout posting.",
          "resume_evidence": "15-year progression in risk management exclusively. Describes self as 'risk management expert' and 'specialized professional.' No cross-functional roles documented. LinkedIn shows single-domain focus.",
          "score_justification": "Required score 85 as versatility is survival requirement. Candidate score 18 based on extreme specialization with zero evidence of multi-domain work or even interest in broadening.",
          "hidden_insights": "Corporate 'cross-functional' usually means coordinating specialists, not being one. True startup versatility means personally executing across domains - a distinction Jennifer has never experienced.",
          "strategic_value": "This represents a career identity crisis waiting to happen. She'll struggle with 'imposter syndrome' in non-risk areas and likely retreat to her expertise comfort zone, creating dangerous capability gaps."
        }
      }
    ]
  },
  {
    "set_name": "Required Collaborative Innovation : Jennifer's Individual Contributor Excellence",
    "set_score": 30,
    "set_weight": 0.25,
    "factors": [
      {
        "factor_name": "Co-creation approach vs. Solo excellence",
        "required_score": 85,
        "candidate_score": 25,
        "score_reasoning": "Role demands 'collaborative innovation' and 'building on others' ideas.' Jennifer's achievements emphasize 'independently developed' and 'personally designed' throughout. Her performance reviews praise 'individual contribution' with no mention of collaborative creation. This solo excellence pattern conflicts with our team innovation culture.",
        "interview_questions": [
          "Describe your best innovation that came from building on someone else's initial idea. EVALUATION FRAMEWORK: Check if they have collaborative innovation examples | Listen for credit-sharing comfort versus ownership need | Assess whether they improve others' ideas or just coordinate them | Evaluate ego flexibility in innovation process | Note energy when discussing shared creation",
          "How do you handle when your idea morphs beyond recognition through team input? EVALUATION FRAMEWORK: Watch for control issues in response | Listen for positive versus negative framing of morphing | Assess whether they see improvement or dilution in collaboration | Check for examples where they celebrated this transformation | Evaluate attachment to original ideas",
          "Tell me about a time the team's solution was better than your individual proposal. EVALUATION FRAMEWORK: Note if they have such examples readily | Listen for genuine appreciation versus grudging acceptance | Assess learning from collective intelligence | Check for patterns of preferring team outcomes | Evaluate humility in describing superior team solutions"
        ],
        "tips": [
          "Count the 'I' versus 'we' ratio in her resume - currently 47:3, indicating strong individual orientation incompatible with collaborative innovation culture.",
          "Her 'independently developed' phrase appears 8 times. In startups, independent development is often a bug, not a feature - test her reaction to this reframe.",
          "Performance reviews praising 'individual contribution' suggest she's been rewarded for solo work for 15 years - breaking this pattern requires significant conscious effort.",
          "Ask about her favorite brainstorming experience. Solo performers often describe frustration with 'inefficient' collaborative processes rather than energizing co-creation.",
          "Her project descriptions show clear ownership boundaries. Startup innovation requires comfort with blurred ownership - a concept likely foreign to her experience."
        ],
        "fact_check": {
          "job_evidence": "'Collaborative innovation' tops cultural requirements. 'Build on others' ideas' and 'ego-free ideation' mentioned in team values. 'Co-creation' appears 4 times in role description.",
          "resume_evidence": "'Independently developed' appears 8 times. Performance review quotes praise 'exceptional individual contribution.' No mention of collaborative innovation or team ideation throughout 15-year history.",
          "score_justification": "Required score 85 as collaboration is core to innovation process. Candidate score 25 reflects consistent solo excellence pattern with zero evidence of collaborative creation or building on others' ideas.",
          "hidden_insights": "Corporate environments often reward individual attribution for promotion purposes, creating deep behavioral patterns around ownership. This 'innovation ownership' mindset directly conflicts with startup co-creation.",
          "strategic_value": "This gap predicts innovation bottlenecks and team friction. She'll likely struggle to build on half-formed ideas or release ownership, slowing innovation velocity and frustrating collaborative teammates."
        }
      },
      {
        "factor_name": "Open feedback culture vs. Hierarchical communication",
        "required_score": 80,
        "candidate_score": 28,
        "score_reasoning": "Position requires 'radical candor' and 'feedback from all levels.' Jennifer's experience shows 'managed upward communication' and 'structured feedback processes through formal channels.' Her communication examples follow strict hierarchical patterns, never showing comfort with flat dialogue structures.",
        "interview_questions": [
          "Tell me about receiving tough feedback from someone junior to you. How did you respond? EVALUATION FRAMEWORK: Check if such examples exist in their experience | Assess genuine openness versus polite tolerance | Listen for learning versus defending | Evaluate whether they sought more junior feedback afterward | Note comfort level with reversed hierarchies",
          "How do you create psychological safety for anyone to challenge your ideas? EVALUATION FRAMEWORK: Listen for specific techniques versus general statements | Assess understanding of power dynamics | Check for examples of junior challenges they encouraged | Evaluate authenticity of safety creation | Note whether they see value or just obligation",
          "Describe a time you publicly changed your position based on intern or junior feedback. EVALUATION FRAMEWORK: Note existence and recency of examples | Listen for ego flexibility in public settings | Assess whether change was genuine or performative | Check for pattern of seeking diverse input levels | Evaluate comfort with public position changes"
        ],
        "tips": [
          "Her communication section emphasizes 'appropriate channels' and 'reporting structures' - language that reveals hierarchical mindset incompatible with flat feedback culture.",
          "Zero mentions of receiving feedback, only 'providing feedback to team' - suggesting one-way communication patterns that won't work in our radically candid environment.",
          "Test by having a junior interviewer challenge her ideas directly. Traditional corporate executives often show subtle discomfort or patronizing responses.",
          "Her 'managed stakeholder communications' likely means filtering and controlling messages - opposite of the transparency our culture requires.",
          "Ask who gave her the most valuable career feedback. If all examples are superiors or peers, she's never truly opened herself to multi-level input."
        ],
        "fact_check": {
          "job_evidence": "'Radical candor' and 'open feedback from all levels' in culture section. 'Flat communication structure' and 'ideas win regardless of source' stated as core values.",
          "resume_evidence": "Describes 'managed upward communication' and 'structured feedback through formal channels.' All communication examples follow hierarchical patterns. No mention of receiving feedback from juniors.",
          "score_justification": "Required score 80 as open feedback is essential for innovation. Candidate score 28 based on exclusively hierarchical communication patterns with no evidence of multi-level feedback comfort.",
          "hidden_insights": "Corporate hierarchy creates invisible communication barriers. Even well-intentioned executives often don't realize how their position suppresses honest feedback - a blindness that persists in flat structures.",
          "strategic_value": "This gap will undermine team psychological safety. Junior members will sense hierarchical undertones despite surface openness, limiting the radical candor essential for our innovation culture."
        }
      },
      {
        "factor_name": "Experimental mindset vs. Risk mitigation focus",
        "required_score": 90,
        "candidate_score": 15,
        "score_reasoning": "Role requires 'experiment freely' and 'embrace failure as learning.' Jennifer's entire career centers on 'risk mitigation,' 'loss prevention,' and 'ensuring compliance.' Her proudest achievements involve 'preventing failures' rather than learning from them. This protective mindset fundamentally opposes our experimental culture.",
        "interview_questions": [
          "What's the most spectacular failure you've learned from? What did you do differently? EVALUATION FRAMEWORK: Listen for genuine failure ownership versus externalization | Assess whether learning was tactical or transformational | Check for pattern changes post-failure | Evaluate pride versus shame in telling | Note if they struggle to identify failures",
          "How do you decide when to run an experiment that might fail versus playing it safe? EVALUATION FRAMEWORK: Observe default bias - experiment or safety | Listen for frameworks that favor experimentation | Assess understanding of failure ROI | Check for examples where they chose experiment over certainty | Evaluate energy discussing experimentation",
          "Tell me about a time you encouraged your team to try something risky. EVALUATION FRAMEWORK: Note if examples exist of encouraging risk | Listen for outcome independence in support | Assess whether 'risky' means truly experimental or just uncertain | Check for celebration of learning regardless of outcome | Evaluate ongoing pattern versus one-time event"
        ],
        "tips": [
          "Her entire career identity built on 'preventing failures' and 'risk mitigation' - the exact opposite of experimental mindset. This isn't a skill gap; it's identity opposition.",
          "Search her resume for 'experiment,' 'test,' 'pilot,' or 'trial' - complete absence reveals she's never worked in experimental culture, making adaptation extremely difficult.",
          "Risk management professionals are professionally trained to see failure as negative. Test whether she can even conceptualize failure as positive learning investment.",
          "Ask about her biggest professional failure. Risk managers often can't identify any, revealing incompatibility with cultures that celebrate spectacular failures.",
          "Her 'zero-defect' achievement represents peak anti-experimental thinking. In our culture, zero defects means zero learning - probe if she can grasp this inversion."
        ],
        "fact_check": {
          "job_evidence": "'Experiment freely' and 'fail fast' in role requirements. 'Embrace failure as learning' is first cultural value listed. 'Risk-taking' mentioned 6 times as positive attribute.",
          "resume_evidence": "Entire career in 'risk mitigation' and 'loss prevention.' Proudest achievement is 'zero-defect implementation.' No mention of experiments, failures, or learning from mistakes.",
          "score_justification": "Required score 90 as experimentation is core to role. Candidate score 15 reflects career built on preventing exactly what we celebrate - failures and experiments.",
          "hidden_insights": "Risk professionals develop neurological patterns around threat detection and prevention. Asking them to embrace failure is like asking firefighters to celebrate fires - professionally antithetical.",
          "strategic_value": "This represents deepest culture clash possible. She'll unconsciously sabotage experimental culture through risk aversion, creating innovation antibodies that could infect entire team."
        }
      },
      {
        "factor_name": "Speed-based iteration vs. Thorough analysis",
        "required_score": 80,
        "candidate_score": 20,
        "score_reasoning": "Job demands 'move fast and break things' with 'quick iterations.' Jennifer's approach emphasizes 'thorough analysis,' 'comprehensive assessments,' and 'detailed evaluations before recommendations.' Her project timelines show 3-6 month analysis phases, incompatible with our daily iteration cycles.",
        "interview_questions": [
          "How do you make decisions with only 40% of the information you'd ideally want? EVALUATION FRAMEWORK: Check comfort with percentage stated | Listen for frameworks to move forward anyway | Assess whether they negotiate for more information | Evaluate speed versus accuracy preference | Note if they see opportunity or just risk",
          "Walk me through your process for shipping something in 48 hours from concept. EVALUATION FRAMEWORK: Observe if they think this timeframe is realistic | Listen for shortcuts versus process elimination | Assess understanding of MVP thinking | Check for energy - excitement or stress | Evaluate focus on essential versus perfect",
          "Tell me about delivering value while still figuring out the complete solution. EVALUATION FRAMEWORK: Note if they have incremental delivery examples | Listen for comfort with partial solutions | Assess whether they see value in incomplete delivery | Check for iteration mindset | Evaluate customer focus versus internal perfection"
        ],
        "tips": [
          "Her project timelines show minimum 3-month analysis phases. Ask her reaction to 3-hour analysis windows - the shock will reveal deep incompatibility.",
          "'Thorough,' 'comprehensive,' and 'detailed' appear 23 times in her resume. These aren't positive attributes in speed-based cultures - they're impediments.",
          "Corporate risk management requires exhaustive analysis for liability reasons. This trained behavior opposes startup's 'ask forgiveness' mentality fundamentally.",
          "Test by giving timed exercise requiring recommendation in 15 minutes. Analysis-paralysis types will use 14 minutes gathering information, 1 minute recommending.",
          "Her 'prevented issues through careful analysis' achievement is exactly what slows startups. We need issues to surface quickly through action, not prevented through analysis."
        ],
        "fact_check": {
          "job_evidence": "'Move fast and break things' in cultural values. 'Quick iterations over detailed planning' specified. 'Ship daily' mentioned in engineering collaboration section.",
          "resume_evidence": "Project examples show '6-month analysis phase' and '3-month evaluation period.' Uses 'thorough analysis' and 'comprehensive assessment' throughout. Minimum project timeline 18 months.",
          "score_justification": "Required score 80 as iteration speed is competitive advantage. Candidate score 20 based on consistent multi-month analysis patterns versus our daily shipping cadence.",
          "hidden_insights": "Corporate analysis habits create psychological discomfort with 'incomplete' work. Even when intellectually understanding speed needs, the emotional discomfort with shipping 'unfinished' work persists.",
          "strategic_value": "This gap will create immediate friction with engineering. Her analysis paralysis will be seen as blocking progress, creating adversarial dynamics with shipping-focused teams."
        }
      },
      {
        "factor_name": "Failure celebration vs. Success highlighting",
        "required_score": 75,
        "candidate_score": 22,
        "score_reasoning": "Culture emphasizes 'celebrate failures' and 'share mistakes openly.' Jennifer's resume exclusively highlights successes, with 'Awards and Recognition' section but no failure discussion. Her LinkedIn shows only positive outcomes, suggesting discomfort with failure visibility central to our learning culture.",
        "interview_questions": [
          "What's a failure you're genuinely proud of? Why does it make you proud? EVALUATION FRAMEWORK: Check if they can identify proud failures | Listen for learning emphasis versus outcome focus | Assess authenticity of pride versus manufactured response | Evaluate whether they've shared this failure publicly | Note comfort level discussing",
          "How do you share your mistakes with the team to help everyone learn? EVALUATION FRAMEWORK: Look for specific sharing mechanisms | Listen for vulnerability in examples | Assess frequency - regular practice or rare events | Check for detail level in mistake sharing | Evaluate whether sharing feels natural or forced",
          "Tell me about a time you publicly celebrated a team failure. EVALUATION FRAMEWORK: Note if such examples exist | Listen for genuine celebration versus consolation | Assess understanding of failure value | Check for creating psychological safety through example | Evaluate ongoing practice versus one-time event"
        ],
        "tips": [
          "Her LinkedIn profile shows 100% success stories - zero failures mentioned. This curated perfection reveals deep discomfort with failure visibility our culture requires.",
          "Ask her to share her biggest failure in group interview setting. Traditional corporate types will minimize, externalize, or redirect to eventual success.",
          "The extensive 'Awards and Recognition' section without corresponding 'Failures and Learnings' section reveals success-obsessed mindset incompatible with our culture.",
          "Test comfort by asking her to publicly share a recent mistake with interview panel. Watch for minimization tactics or discomfort with vulnerability.",
          "Corporate cultures often punish failure visibility. Her 15-year conditioning to hide failures will surface under stress, undermining psychological safety."
        ],
        "fact_check": {
          "job_evidence": "'Celebrate failures' listed as core value. 'Share mistakes openly' in team practices. 'Failure wall' mentioned in office culture description. 'Learning from failures' emphasized repeatedly.",
          "resume_evidence": "Zero mention of failures across resume. 'Awards and Recognition' section lists 12 achievements. LinkedIn shows only successes. No examples of mistake-sharing or failure discussion.",
          "score_justification": "Required score 75 as failure celebration enables innovation. Candidate score 22 based on complete absence of failure visibility and exclusive success highlighting throughout career materials.",
          "hidden_insights": "Corporate success highlighting creates 'failure shame' that persists even in accepting environments. The habit of hiding mistakes becomes unconscious, surfacing in subtle blame-shifting or minimization.",
          "strategic_value": "This gap undermines psychological safety foundation. Her inability to model failure celebration will signal that failures remain truly unacceptable, regardless of stated values."
        }
      }
    ]
  },
  {
    "set_name": "Required Empowering Leadership : Jennifer's Command-Control Management",
    "set_score": 32,
    "set_weight": 0.2,
    "factors": [
      {
        "factor_name": "Servant leadership vs. Directive management",
        "required_score": 85,
        "candidate_score": 25,
        "score_reasoning": "Role requires 'servant leadership' and 'empowering teams to succeed.' Jennifer's style shows 'directed team activities,' 'assigned responsibilities,' and 'ensured compliance.' Her leadership examples emphasize control and oversight rather than empowerment, with success metrics focused on her achievements rather than team growth.",
        "interview_questions": [
          "Tell me about a time your team succeeded brilliantly without your involvement. EVALUATION FRAMEWORK: Check if such examples exist willingly shared | Listen for genuine pride versus discomfort with irrelevance | Assess whether they enabled or just allowed autonomy | Evaluate ongoing pattern versus one-time absence | Note credit distribution in story",
          "How do you measure your leadership success when you contribute nothing directly? EVALUATION FRAMEWORK: Observe understanding of indirect value | Listen for team-focused versus self-focused metrics | Assess comfort with invisible contribution | Check for examples of pure enablement | Evaluate whether they see this as leadership",
          "Describe how you've helped someone surpass your own abilities. EVALUATION FRAMEWORK: Note willingness to acknowledge others' superiority | Listen for genuine joy in being surpassed | Assess active development versus passive allowance | Check for pattern of creating superior successors | Evaluate ego flexibility with obsolescence"
        ],
        "tips": [
          "Her verbs reveal everything: 'directed,' 'controlled,' 'managed,' 'oversaw' - never 'enabled,' 'empowered,' 'supported,' or 'served.' This language shows command mindset.",
          "Zero mentions of team members' individual growth or achievements. All accomplishments attributed to her leadership, revealing ego-driven versus servant approach.",
          "Ask about her greatest leadership moment. Command types describe their decisions and strategies; servant leaders describe their team's breakthrough moments.",
          "Her 'ensured compliance' framing suggests parent-child dynamic with teams. Startup empowerment requires adult-adult dynamics she's never practiced.",
          "Traditional management rewards control and ownership. Her 15-year conditioning to claim credit opposes servant leadership's invisible excellence."
        ],
        "fact_check": {
          "job_evidence": "'Servant leadership' explicitly required. 'Empower teams to succeed' and 'lead from behind' in leadership philosophy. 'Enable don't control' stated as management principle.",
          "resume_evidence": "Uses 'directed team activities' and 'managed team performance.' All achievements framed as 'I led' or 'I managed.' No mention of empowerment, enabling, or servant approaches.",
          "score_justification": "Required score 85 as servant leadership defines our culture. Candidate score 25 based on consistent command-control language and self-attributed achievements versus team empowerment.",
          "hidden_insights": "Corporate leadership often means 'managing down' while startup servant leadership means 'supporting up.' This inverted power dynamic challenges traditional management identity fundamentally.",
          "strategic_value": "This gap predicts team dysfunction and turnover. High performers will feel micromanaged and constrained, leaving for environments with genuine empowerment and autonomy."
        }
      },
      {
        "factor_name": "Trust-first delegation vs. Verification-based assignment",
        "required_score": 80,
        "candidate_score": 30,
        "score_reasoning": "Position needs 'default to trust' and 'delegate with context not control.' Jennifer's approach shows 'established oversight mechanisms,' 'regular check-ins,' and 'progress monitoring systems.' Her delegation examples all include verification structures, revealing inability to release control fundamental to our culture.",
        "interview_questions": [
          "Describe delegating something critical without any check-ins until completion. EVALUATION FRAMEWORK: Assess if true examples exist | Listen for comfort versus anxiety with approach | Check for trust rationale versus forced situation | Evaluate outcome acceptance regardless of results | Note if they learned to trust more",
          "How do you handle the urge to check on delegated work progress? EVALUATION FRAMEWORK: Observe admission of urge versus denial | Listen for self-management strategies | Assess understanding of trust impact | Check for evolution toward less checking | Evaluate whether they see checking as harmful",
          "Tell me about trusting someone who previously failed. How did that go? EVALUATION FRAMEWORK: Note willingness to re-trust after failure | Listen for conditions placed on new trust | Assess genuine faith versus grudging allowance | Check for learning about trust resilience | Evaluate ongoing relationship health"
        ],
        "tips": [
          "'Established oversight mechanisms' appears 4 times - revealing deep need for control incompatible with trust-first delegation. This isn't preference; it's compulsion.",
          "Her delegation examples all include 'regular check-ins' and 'progress reviews.' Test reaction to monthly or quarterly check-ins - she'll find this terrifying.",
          "Corporate liability culture creates 'trust but verify' default. Startup's 'trust until proven otherwise' represents complete inversion she's never experienced.",
          "Ask about her worst delegation outcome. Control types will describe insufficient oversight; trust types will describe learning experiences for delegatee.",
          "Her 'monitoring systems' and 'tracking mechanisms' reveal technological solution to human trust issues - addressing symptoms not root cause."
        ],
        "fact_check": {
          "job_evidence": "'Default to trust' in management principles. 'Delegate with context not control' specified. 'Outcomes over oversight' mentioned in leadership expectations.",
          "resume_evidence": "'Established oversight mechanisms' and 'implemented progress tracking' throughout. All delegation examples include 'regular check-ins' and 'monitoring systems.' No trust-first examples.",
          "score_justification": "Required score 80 as trust enables velocity. Candidate score 30 based on consistent verification structures and oversight mechanisms versus trust-first approach.",
          "hidden_insights": "Corporate delegation often means 'temporary lending' of work with retained accountability. Startup delegation means true ownership transfer - a distinction that challenges management identity.",
          "strategic_value": "This gap will create bottlenecks and resentment. Team will feel distrusted and micromanaged while she feels anxious without verification, creating negative spiral."
        }
      },
      {
        "factor_name": "Growth enablement vs. Performance management",
        "required_score": 85,
        "candidate_score": 20,
        "score_reasoning": "Role demands 'develop future leaders' and 'focus on potential not performance.' Jennifer's experience centers on 'performance management,' 'KPI achievement,' and 'productivity optimization.' Her people development examples focus on fixing weaknesses rather than amplifying strengths, opposing our growth mindset.",
        "interview_questions": [
          "How do you develop someone's potential when their current performance is mediocre? EVALUATION FRAMEWORK: Check for potential versus performance focus | Listen for strength amplification versus weakness fixing | Assess long-term versus short-term view | Evaluate investment mindset | Note if they see opportunity or burden",
          "Tell me about investing in someone's growth without immediate ROI. EVALUATION FRAMEWORK: Look for genuine examples of patient capital | Listen for discomfort with unmeasurable investment | Assess understanding of compound growth | Check for faith in delayed returns | Evaluate intrinsic versus extrinsic motivation",
          "Describe helping someone discover strengths they didn't know they had. EVALUATION FRAMEWORK: Note active strength discovery examples | Listen for joy in revelation moments | Assess skill in seeing hidden potential | Check for pattern of talent spotting | Evaluate focus on unknown versus known strengths"
        ],
        "tips": [
          "Her entire people philosophy centers on 'performance management' - fixing problems rather than growing potential. Count zero mentions of potential, growth, or development.",
          "'Improved team productivity 28%' reveals output focus versus growth focus. Startups need people developers, not productivity optimizers.",
          "Ask about her worst performer's hidden strengths. Performance managers struggle to see potential in poor performers - exactly whom startups often transform.",
          "Her 'addressed performance issues' framing reveals deficit model thinking. Growth mindset sees 'performance issues' as 'growth opportunities' - test this reframe.",
          "Corporate performance management creates transactional relationships. Startup growth enablement requires transformational relationships she's never built."
        ],
        "fact_check": {
          "job_evidence": "'Develop future leaders' as key responsibility. 'See potential not just performance' in leadership values. 'Growth mindset' mentioned 5 times in cultural description.",
          "resume_evidence": "Extensive 'performance management' experience. Focuses on 'KPI achievement' and 'productivity metrics.' Development examples frame as 'addressed weaknesses.' No potential-focused examples.",
          "score_justification": "Required score 85 as people development drives success. Candidate score 20 based on performance management focus versus growth enablement, with deficit versus strength orientation.",
          "hidden_insights": "Corporate performance systems train managers to document problems for legal protection. This 'cover your ass' mindset opposes startup's 'amplify potential' culture fundamentally.",
          "strategic_value": "This gap predicts talent drain. High-potential individuals needing growth advocacy will feel unseen and leave for environments investing in their unknown capabilities."
        }
      },
      {
        "factor_name": "Psychological safety creation vs. Professional distance",
        "required_score": 80,
        "candidate_score": 24,
        "score_reasoning": "Culture requires 'create deep psychological safety' and 'vulnerable leadership.' Jennifer maintains 'professional boundaries' and 'appropriate workplace relationships.' Her leadership philosophy emphasizes 'maintaining authority' and 'professional demeanor,' creating distance opposing our vulnerability-based trust building.",
        "interview_questions": [
          "Share a time you were genuinely vulnerable with your team about your struggles. EVALUATION FRAMEWORK: Check for authentic vulnerability examples | Listen for depth of sharing versus surface admission | Assess impact on team dynamics | Evaluate comfort with power reduction | Note ongoing practice versus one-time event",
          "How do you model failure and uncertainty to create team safety? EVALUATION FRAMEWORK: Look for intentional modeling strategies | Listen for understanding of safety mechanics | Assess frequency of vulnerability displays | Check for team response patterns | Evaluate whether this feels natural",
          "Tell me about crying, failing, or struggling in front of your team. EVALUATION FRAMEWORK: Note existence of such raw moments | Listen for shame versus strength in sharing | Assess team's response and relationship impact | Check for increased or decreased credibility | Evaluate willingness to repeat"
        ],
        "tips": [
          "'Professional boundaries' mentioned 3 times reveals distance-based leadership incompatible with vulnerability-requiring psychological safety creation.",
          "Zero examples of personal struggle sharing. All leadership examples maintain superior position rather than human connection required for safety.",
          "Ask about her biggest leadership fear. Professional distance types give strategic answers; vulnerable leaders share personal, emotional fears.",
          "Her 'maintaining authority' philosophy directly opposes psychological safety, which requires leaders to model humanity not superiority.",
          "Corporate professionalism trains emotional suppression. Our vulnerability requirement challenges 15 years of conditioning to hide human struggles."
        ],
        "fact_check": {
          "job_evidence": "'Psychological safety' as top team value. 'Vulnerable leadership' and 'bring whole self' in culture description. 'Model human struggles' in leadership expectations.",
          "resume_evidence": "Emphasizes 'professional boundaries' and 'maintaining authority.' Leadership philosophy states 'professional demeanor essential.' No vulnerability or psychological safety examples mentioned.",
          "score_justification": "Required score 80 as safety enables innovation. Candidate score 24 based on professional distance philosophy versus vulnerable leadership, with authority versus humanity focus.",
          "hidden_insights": "Corporate 'professionalism' often masks fear of judgment. True psychological safety requires leaders to risk credibility through vulnerability - existentially threatening to traditional managers.",
          "strategic_value": "This gap prevents team innovation. Without leader-modeled vulnerability, teams won't risk creative failures, sharing struggles, or challenging ideas - crippling our core advantage."
        }
      },
      {
        "factor_name": "Distributed ownership vs. Centralized accountability",
        "required_score": 75,
        "candidate_score": 28,
        "score_reasoning": "Role needs 'distribute ownership broadly' and 'everyone owns outcomes.' Jennifer's model shows 'maintained final accountability' and 'centralized decision authority.' Her organizational approaches concentrate rather than distribute power, with clear hierarchical ownership opposing our collective responsibility culture.",
        "interview_questions": [
          "Describe a success where you genuinely couldn't identify the primary owner. EVALUATION FRAMEWORK: Check for comfort with ambiguous ownership | Listen for celebration versus frustration with distribution | Assess understanding of collective achievement | Evaluate whether they forced attribution | Note ongoing comfort with model",
          "How do you handle when everyone and no one owns something? EVALUATION FRAMEWORK: Observe initial reaction to scenario | Listen for systems thinking versus individual assignment | Assess comfort with emergent ownership | Check for trust in collective resolution | Evaluate energy level with ambiguity",
          "Tell me about sharing accountability so broadly that failure wasn't traceable. EVALUATION FRAMEWORK: Note willingness to create untraceable systems | Listen for trust versus fear in approach | Assess outcome handling regardless of result | Check for learning distribution methods | Evaluate whether they'd repeat approach"
        ],
        "tips": [
          "'Maintained final accountability' appears repeatedly - revealing inability to truly distribute ownership. She delegates tasks but hoards accountability.",
          "Her org charts show clear reporting lines and ownership boxes. Ask reaction to overlapping, shared ownership models - expect visible discomfort.",
          "Corporate liability requires traceable accountability. Our distributed model appears chaotic to those trained in 'single throat to choke' paradigms.",
          "Test by proposing project with no designated owner. Centralized types immediately ask 'but who's ultimately responsible?' missing collective possibility.",
          "Her 'RACI matrices' and 'clear ownership' focus reveals mechanical rather than organic thinking about human organization and motivation."
        ],
        "fact_check": {
          "job_evidence": "'Distribute ownership broadly' in operating principles. 'Collective accountability' and 'everyone owns everything' mentioned in team structure description.",
          "resume_evidence": "'Maintained final accountability' repeated throughout. Emphasizes 'clear ownership structures' and 'RACI matrices.' All examples show hierarchical accountability models.",
          "score_justification": "Required score 75 as distributed ownership enables scale. Candidate score 28 based on centralized accountability focus versus distributed model, with hierarchical versus flat thinking.",
          "hidden_insights": "Corporate accountability models create psychological 'ownership hoarding' where managers feel unsafe without clear attribution. Breaking this requires identity-level change.",
          "strategic_value": "This gap limits organizational scale. Her need for traceable ownership will create bottlenecks and discourage broad initiative-taking essential for startup growth."
        }
      }
    ]
  },
  {
    "set_name": "Required Mission-Driven Purpose : Jennifer's Compensation-Focused Motivation",
    "set_score": 22,
    "set_weight": 0.15,
    "factors": [
      {
        "factor_name": "Impact-first motivation vs. Rewards-based drive",
        "required_score": 85,
        "candidate_score": 18,
        "score_reasoning": "Company seeks 'mission-driven individuals' who 'prioritize impact over income.' Jennifer's career moves show consistent pattern of following compensation increases, with cover letter mentioning 'competitive package' expectations. No evidence of mission-aligned choices or impact-driven decisions throughout her progression.",
        "interview_questions": [
          "Tell me about a time you chose impact over a significant pay increase. EVALUATION FRAMEWORK: Check if genuine examples exist | Listen for decision difficulty versus easy choice | Assess ongoing commitment to choice | Evaluate whether impact materialized | Note if they'd make same choice again",
          "How do you weigh mission alignment versus financial security in career decisions? EVALUATION FRAMEWORK: Observe which factor mentioned first | Listen for balance versus clear priority | Assess personal versus theoretical response | Check for life stage considerations | Evaluate authenticity of stated priorities",
          "Describe work you'd do for free because you believe in it so deeply. EVALUATION FRAMEWORK: Note enthusiasm level in response | Listen for specific versus vague missions | Assess current involvement proof | Check for sustained commitment examples | Evaluate match with our mission"
        ],
        "tips": [
          "Her job transitions correlate perfectly with 20-30% pay increases - never lateral moves for mission. This reveals true decision drivers despite stated values.",
          "Cover letter mentions 'competitive compensation package' before company mission. Word order reveals psychological priorities unconsciously.",
          "Zero volunteer work or mission-driven activities outside paid employment. True mission drive manifests in unpaid contributions - completely absent here.",
          "Ask why she's considering startup world now. Compensation-driven types often explore startups during market downturns, not mission alignment.",
          "Her LinkedIn shows no cause-related posts or mission-focused content - only career achievements and professional milestones."
        ],
        "fact_check": {
          "job_evidence": "'Mission-driven mindset' listed first in cultural requirements. 'Impact over income' explicitly stated. 'Change the world' mentioned 4 times in company description.",
          "resume_evidence": "Career moves show 20-30% pay increases. Cover letter prioritizes 'competitive package.' No volunteer work or mission-driven activities. No evidence of impact-focused decisions.",
          "score_justification": "Required score 85 as mission drive sustains through challenges. Candidate score 18 based on compensation-correlated moves and absence of mission-driven choices or activities.",
          "hidden_insights": "Corporate careers reward compensation optimization, creating deep neural pathways equating success with pay. Breaking this requires existential identity shift rarely achieved.",
          "strategic_value": "This gap predicts retention issues during tough times. When startup reality hits (long hours, low pay, high stress), compensation-driven individuals quickly seek corporate returns."
        }
      },
      {
        "factor_name": "Purpose-led persistence vs. Opportunity-based commitment",
        "required_score": 80,
        "candidate_score": 20,
        "score_reasoning": "Role requires 'long-term commitment to mission' and 'persistence through obstacles.' Jennifer's average tenure of 2.5 years shows opportunistic movement, with transitions consistently toward better offers rather than mission completion. No evidence of fighting through challenges for purpose.",
        "interview_questions": [
          "Describe staying with something difficult because you believed in the mission. EVALUATION FRAMEWORK: Listen for obstacle severity faced | Assess mission clarity in decision | Check for moments of doubt overcome | Evaluate sacrifice level accepted | Note ultimate outcome and feelings",
          "Tell me about turning down an amazing opportunity to complete meaningful work. EVALUATION FRAMEWORK: Check if real examples exist | Listen for decision reasoning depth | Assess opportunity quality rejected | Evaluate mission importance demonstrated | Note ongoing commitment proof",
          "How do you maintain energy when the mission is clear but progress is slow? EVALUATION FRAMEWORK: Observe energy discussing frustration | Listen for sustaining strategies | Assess intrinsic versus extrinsic motivators | Check for historical examples | Evaluate authenticity of commitment"
        ],
        "tips": [
          "Average 2.5-year tenure reveals opportunity-hopping pattern. Purpose-driven individuals show 5-10 year commitments regardless of other opportunities.",
          "Each role change coincides with market upturn or competitor poaching - never with mission completion or natural transition points.",
          "Ask about her longest professional commitment and why it ended. Opportunity-driven types cite external offers; purpose-driven cite mission completion.",
          "No examples of persisting through organizational challenges. Each difficulty triggered job search rather than deeper commitment.",
          "Her 'achievements' focus on quick wins rather than long-term mission progress - revealing short-term optimization mindset."
        ],
        "fact_check": {
          "job_evidence": "'Long-term mission commitment' required. 'Persist through challenges' and 'decade-long vision alignment' mentioned. 'Builder mentality' emphasized throughout posting.",
          "resume_evidence": "Average tenure 2.5 years across 6 companies. Each transition shows upward mobility. No examples of persistence through challenges. Quick wins emphasized over long-term building.",
          "score_justification": "Required score 80 as mission persistence enables impact. Candidate score 20 based on opportunity-driven job hopping and absence of purpose-led persistence examples.",
          "hidden_insights": "Corporate ladder climbing rewards opportunism over mission commitment. This creates 'career ADD' where professionals never develop persistence muscles required for meaningful impact.",
          "strategic_value": "This gap predicts early departure. When next recruiter calls with 40% raise, mission commitment won't anchor her through startup hardships."
        }
      },
      {
        "factor_name": "Values-driven decisions vs. Pragmatic choices",
        "required_score": 75,
        "candidate_score": 25,
        "score_reasoning": "Culture demands 'values-based decision making' and 'principles over profit.' Jennifer's examples show consistent pragmatism, choosing 'practical solutions' and 'ROI-focused approaches.' Her decision framework emphasizes metrics and returns rather than values alignment, missing our principle-driven culture.",
        "interview_questions": [
          "Share a time when doing the right thing hurt your metrics or performance. EVALUATION FRAMEWORK: Check for values-based sacrifice examples | Listen for clarity of principles involved | Assess cost willingness accepted | Evaluate pride versus regret | Note if pattern continues",
          "How do you choose between profitable and principled when they conflict? EVALUATION FRAMEWORK: Observe decision framework offered | Listen for nuance versus absolutes | Assess real example handling | Check for values hierarchy | Evaluate consistency with our values",
          "Tell me about defending an unpopular position because it was right. EVALUATION FRAMEWORK: Note courage level required | Listen for principle clarity | Assess stakeholder management approach | Check for outcome acceptance | Evaluate ongoing conviction"
        ],
        "tips": [
          "Every decision example emphasizes ROI, metrics, or practical outcomes - never values or principles. This reveals deeply pragmatic worldview.",
          "Search for words like 'right,' 'ethical,' 'principled' in resume - complete absence shows values don't drive professional choices.",
          "Ask about a decision she's proudest of. Pragmatists cite successful outcomes; values-driven individuals cite principled stands regardless of results.",
          "Her 'balanced competing stakeholder interests' likely means compromising values for consensus - opposite of principled leadership.",
          "Corporate environments reward pragmatism over principles. Her 15-year conditioning to optimize outcomes opposes values-first thinking."
        ],
        "fact_check": {
          "job_evidence": "'Values-driven culture' prominently featured. 'Principles over profit' and 'do what's right' repeated throughout. 'Ethical decision making' listed as requirement.",
          "resume_evidence": "All decisions framed as 'pragmatic solutions' and 'ROI-focused.' No mention of values, principles, or ethical considerations. Emphasizes 'practical approaches' throughout.",
          "score_justification": "Required score 75 as values alignment ensures consistency. Candidate score 25 based on pragmatic optimization focus versus values-driven approach across all examples.",
          "hidden_insights": "Corporate pragmatism trains professionals to see values as luxury affordable only after profit. This 'values second' mindset conflicts with startups requiring 'values first' decisions.",
          "strategic_value": "This gap predicts values conflicts during tough choices. When growth requires compromising principles, she'll advocate for pragmatism, eroding cultural foundation."
        }
      },
      {
        "factor_name": "Social impact orientation vs. Business metrics focus",
        "required_score": 70,
        "candidate_score": 15,
        "score_reasoning": "Company emphasizes 'positive social impact' and 'benefit to society beyond profit.' Jennifer's entire focus centers on business metrics, shareholder value, and financial optimization. No evidence of social consciousness or impact consideration in any role or decision throughout career.",
        "interview_questions": [
          "How do you measure success beyond financial metrics? EVALUATION FRAMEWORK: Listen for immediate non-financial examples | Assess depth of alternative metrics | Check for personal investment in impact | Evaluate authenticity versus performance | Note energy discussing impact",
          "Tell me about work you've done primarily for social benefit. EVALUATION FRAMEWORK: Check for genuine examples | Listen for initiative versus assignment | Assess personal sacrifice involved | Evaluate ongoing commitment | Note connection to identity",
          "Describe balancing profit needs with social impact goals. EVALUATION FRAMEWORK: Observe which gets prioritized | Listen for creative both/and solutions | Assess understanding of connection | Check for real examples | Evaluate sophistication of thinking"
        ],
        "tips": [
          "Zero mention of social impact, community benefit, or societal value across entire resume. This absence reveals complete blind spot to impact beyond profit.",
          "Her 'shareholder value maximization' focus directly opposes stakeholder capitalism our B-corp structure requires - fundamental misalignment.",
          "Ask about her volunteer work or cause involvement. Business-only focused professionals often have none, revealing narrow success definition.",
          "Corporate banking reinforces profit-only thinking. Test whether she can even articulate social impact metrics relevant to our mission.",
          "Her achievements all quantify business metrics exclusively - revenue, cost savings, efficiency. Never mentions people helped or communities served."
        ],
        "fact_check": {
          "job_evidence": "'Social impact focus' in company values. 'Benefit society beyond profit' stated as core purpose. 'B-corp principles' and 'stakeholder value' mentioned throughout.",
          "resume_evidence": "Focuses exclusively on 'shareholder value' and 'profit optimization.' No mention of social impact or community benefit. All metrics are financial. No volunteer work listed.",
          "score_justification": "Required score 70 as social impact drives decisions. Candidate score 15 based on complete absence of impact orientation and exclusive business metrics focus throughout career.",
          "hidden_insights": "Traditional finance training creates 'profit blindness' to social impact. Professionals literally cannot see value beyond financial returns without significant retraining.",
          "strategic_value": "This gap undermines B-corp commitments. She'll consistently advocate for profit over impact, creating mission drift and team values conflicts."
        }
      },
      {
        "factor_name": "Meaning-seeking engagement vs. Achievement-collecting mindset",
        "required_score": 75,
        "candidate_score": 20,
        "score_reasoning": "Role needs someone seeking 'meaningful work' and 'purpose beyond achievements.' Jennifer's motivation appears achievement-based, with extensive awards listings and title progression focus. Her career narrative emphasizes collecting accomplishments rather than finding deeper meaning through work.",
        "interview_questions": [
          "What work has given you the deepest sense of meaning, regardless of recognition? EVALUATION FRAMEWORK: Listen for meaning depth described | Assess intrinsic versus extrinsic focus | Check for recognition independence | Evaluate ongoing pursuit | Note emotional connection",
          "How do you find purpose in daily work beyond hitting targets? EVALUATION FRAMEWORK: Observe struggle with question | Listen for meaning-making strategies | Assess daily versus occasional purpose | Check for people impact focus | Evaluate authenticity of examples",
          "Tell me about choosing meaningful over impressive in your career. EVALUATION FRAMEWORK: Note if examples exist | Listen for decision difficulty | Assess what 'meaningful' means to them | Check for pattern of choices | Evaluate ongoing commitment"
        ],
        "tips": [
          "Resume structured as achievement showcase - 12 awards, 6 titles, multiple 'recognitions.' This collection mentality opposes meaning-seeking orientation.",
          "Each role description emphasizes what she achieved, not why it mattered. Meaning-seekers describe impact and purpose, not just accomplishments.",
          "Ask what work she'd be proudest of if no one knew she did it. Achievement collectors struggle with anonymous meaning; purpose-driven thrive.",
          "Her LinkedIn headline lists titles and credentials extensively - external validation seeking that conflicts with internal meaning drive.",
          "No mention of 'why' anywhere - only 'what' and 'how much.' This reveals achievement optimization without purpose consideration."
        ],
        "fact_check": {
          "job_evidence": "'Meaningful work' emphasized throughout posting. 'Purpose-driven environment' and 'impact beyond achievements' stated. 'Why before what' mentioned in values.",
          "resume_evidence": "Lists 12 awards and recognitions prominently. Career structured around title progression. All descriptions focus on achievements not meaning. No 'why' statements found.",
          "score_justification": "Required score 75 as meaning sustains performance. Candidate score 20 based on achievement-collecting pattern and absence of meaning or purpose articulation throughout materials.",
          "hidden_insights": "Corporate achievement culture creates 'meaning numbness' where professionals optimize for external validation rather than internal purpose, losing touch with intrinsic motivation.",
          "strategic_value": "This gap predicts engagement issues. Without achievement structures and regular recognition, she'll feel unsuccessful despite meaningful work, leading to dissatisfaction."
        }
      }
    ]
  },
  {
    "set_name": "Required Change Adaptability : Jennifer's Stability Preference",
    "set_score": 24,
    "set_weight": 0.1,
    "factors": [
      {
        "factor_name": "Thriving in chaos vs. Requiring structure",
        "required_score": 85,
        "candidate_score": 20,
        "score_reasoning": "Position demands 'thriving in constant change' and 'comfort with daily pivots.' Jennifer built career on 'establishing stable processes' and 'creating predictable systems.' Her achievements center on bringing order to chaos rather than thriving within it, showing fundamental mismatch with our dynamic environment.",
        "interview_questions": [
          "Describe your best work period when everything was constantly changing. EVALUATION FRAMEWORK: Check if positive examples exist | Listen for energy - excitement or stress | Assess coping versus thriving mindset | Evaluate specific adaptation strategies | Note desire to recreate experience",
          "How do you maintain high performance when priorities shift hourly? EVALUATION FRAMEWORK: Observe comfort with scenario | Listen for systems that embrace versus resist change | Assess emotional regulation strategies | Check for past success examples | Evaluate sustainability of approach",
          "Tell me about choosing a chaotic environment over a stable one. Why? EVALUATION FRAMEWORK: Note if such choices exist | Listen for attraction versus tolerance | Assess understanding of chaos benefits | Check for pattern of seeking dynamism | Evaluate authenticity of preference"
        ],
        "tips": [
          "Every achievement involves 'stabilizing,' 'structuring,' or 'systematizing' - she's built career on eliminating exactly what our environment provides daily.",
          "Her 'change management' experience likely means controlling change, not thriving in it. Probe the difference - it's fundamental to fit.",
          "Ask about her ideal work environment. Stability-seekers describe predictability and clarity; chaos-thrivers describe dynamism and variety.",
          "Corporate banking is among most stable industries. Her 15-year tenure there suggests deep comfort with predictability we can't offer.",
          "Test by changing interview structure mid-conversation. Stability-needers show visible discomfort; adaptability natives barely notice."
        ],
        "fact_check": {
          "job_evidence": "'Thrive in constant change' listed as essential. 'Daily pivots' and 'embrace chaos' mentioned throughout. 'Dynamic environment' emphasized repeatedly in culture description.",
          "resume_evidence": "Achievements focus on 'establishing stable processes' and 'creating predictability.' All examples show chaos elimination rather than navigation. 'Structured environments' mentioned as preference.",
          "score_justification": "Required score 85 as change is only constant. Candidate score 20 based on career built on stability creation versus chaos navigation, with order preference throughout.",
          "hidden_insights": "Stability-creators often see chaos as problem to solve rather than energy to harness. This fundamental worldview difference creates friction in dynamic environments.",
          "strategic_value": "This gap predicts rapid burnout. Constant change will exhaust her stability-seeking systems, leading to stress, underperformance, and likely departure within months."
        }
      },
      {
        "factor_name": "Pivot enthusiasm vs. Commitment to plans",
        "required_score": 80,
        "candidate_score": 18,
        "score_reasoning": "Role requires 'enthusiasm for pivots' and 'letting go of plans easily.' Jennifer shows deep investment in 'strategic planning' and 'long-term roadmaps,' with pride in 'executing against plan.' Her mindset treats pivots as failures rather than opportunities, opposing our pivot-positive culture.",
        "interview_questions": [
          "Tell me about joyfully abandoning a plan you worked hard on. Why the joy? EVALUATION FRAMEWORK: Check for joyful abandonment examples | Listen for opportunity versus loss framing | Assess emotional flexibility | Evaluate speed of letting go | Note learning from pivots",
          "How do you celebrate when strategies need complete reversal? EVALUATION FRAMEWORK: Observe reaction to 'celebrate' | Listen for reframe understanding | Assess pivot as positive capacity | Check for team mood management | Evaluate authenticity of enthusiasm",
          "Describe getting excited about throwing away months of work. EVALUATION FRAMEWORK: Note if excitement possible | Listen for sunk cost flexibility | Assess opportunity recognition | Check for pattern of positive pivots | Evaluate energy about change"
        ],
        "tips": [
          "Her 'successfully executed multi-year strategic plan' pride reveals deep attachment to plans. Pivot enthusiasm requires plan detachment she lacks.",
          "Uses 'pivot' zero times but 'plan' 47 times across resume. This word frequency reveals cognitive framework incompatible with startup reality.",
          "Ask about her biggest planning failure. Plan-attached types defend the plan quality; pivot enthusiasts discuss exciting new directions discovered.",
          "Strategic planning background creates emotional investment in plan success. Our pivot culture requires emotional investment in learning instead.",
          "Her 'roadmap development' skills become liability in environments where roadmaps change weekly. Test reaction to this reframe."
        ],
        "fact_check": {
          "job_evidence": "'Pivot enthusiasm' explicitly required. 'Plans are hypotheses' and 'change is opportunity' in principles. 'Strategic flexibility' mentioned as core value.",
          "resume_evidence": "Pride in 'executing against plan' and 'strategic roadmap adherence.' Emphasizes 'long-term planning' and 'commitment to strategies.' No positive pivot examples found.",
          "score_justification": "Required score 80 as pivots drive innovation. Candidate score 18 based on plan attachment evidence and absence of pivot enthusiasm, with execution pride versus change excitement.",
          "hidden_insights": "Corporate planning cycles create 'plan sanctity' where changes represent failure. Startups see plans as experiments where changes represent learning - fundamental opposition.",
          "strategic_value": "This gap creates innovation friction. Her plan attachment will resist pivots, slowing response to market feedback and frustrating pivot-embracing teammates."
        }
      },
      {
        "factor_name": "Learning agility vs. Expertise depth",
        "required_score": 80,
        "candidate_score": 22,
        "score_reasoning": "Position needs 'rapid learning across domains' and 'beginner's mind.' Jennifer positioned as 'subject matter expert' with 'deep specialization' in risk management. Her identity centers on expertise rather than learning, with no evidence of cross-domain curiosity or rapid skill acquisition.",
        "interview_questions": [
          "Describe becoming competent at something completely new in under 30 days. EVALUATION FRAMEWORK: Listen for recent examples | Assess learning strategies employed | Check for enjoyment versus endurance | Evaluate competence level achieved | Note desire to repeat",
          "How do you approach areas where you have zero knowledge? EVALUATION FRAMEWORK: Observe comfort with ignorance | Listen for systematic learning approaches | Assess beginner's mind capability | Check for curiosity indicators | Evaluate speed orientation",
          "Tell me about choosing to be a beginner again after achieving expertise. EVALUATION FRAMEWORK: Note willingness to reset status | Listen for identity flexibility | Assess motivation for beginning again | Check for pattern of reinvention | Evaluate expertise attachment"
        ],
        "tips": [
          "'Subject matter expert' identity opposes beginner's mind. Experts protect expertise; learners embrace ignorance. This identity conflict runs deep.",
          "15 years in single domain without exploration reveals learning calcification. Neural plasticity for rapid learning likely significantly diminished.",
          "Ask about last completely new skill learned. Expertise-attached types mention incremental additions; learning-agile describe domain jumps.",
          "Her conference speaking on risk management reveals public expertise commitment. Starting over as beginner threatens this established identity.",
          "No evidence of curiosity outside risk domain - no cross-training, side projects, or diverse interests that indicate learning agility."
        ],
        "fact_check": {
          "job_evidence": "'Rapid learning across domains' essential requirement. 'Beginner's mind' and 'intellectual curiosity' valued. 'Learn anything quickly' mentioned repeatedly.",
          "resume_evidence": "Positions as 'subject matter expert' throughout. 15-year single-domain focus. Conference speaker on specialization. No cross-domain learning examples or diverse skills shown.",
          "score_justification": "Required score 80 as learning agility enables adaptation. Candidate score 22 based on expertise attachment and single-domain depth versus multi-domain learning agility.",
          "hidden_insights": "Expertise creates 'competence addiction' where being beginner feels psychologically threatening. This makes rapid learning across domains emotionally difficult beyond skill challenges.",
          "strategic_value": "This gap limits role flexibility. When we need her learning new domains rapidly, expertise attachment will create resistance and slow capability building."
        }
      },
      {
        "factor_name": "Uncertainty comfort vs. Predictability need",
        "required_score": 75,
        "candidate_score": 20,
        "score_reasoning": "Culture embraces 'uncertainty as opportunity' and 'comfort with unknowns.' Jennifer's work emphasizes 'risk mitigation,' 'uncertainty reduction,' and 'predictive modeling.' Her entire profession centers on eliminating uncertainty our culture celebrates, creating fundamental worldview opposition.",
        "interview_questions": [
          "How do you find peace with fundamental uncertainty about the future? EVALUATION FRAMEWORK: Listen for acceptance versus control | Assess philosophical comfort | Check for uncertainty strategies | Evaluate emotional regulation | Note energy discussing unknowns",
          "Tell me about choosing the uncertain path over the predictable one. EVALUATION FRAMEWORK: Check if choices exist | Listen for attraction to uncertainty | Assess decision reasoning | Evaluate outcome satisfaction | Note pattern of choices",
          "Describe thriving when you can't predict tomorrow's challenges. EVALUATION FRAMEWORK: Observe thriving versus surviving | Listen for opportunity framing | Assess preparation strategies | Check for excitement indicators | Evaluate sustainability"
        ],
        "tips": [
          "Career in risk management means professional uncertainty elimination. Asking her to embrace uncertainty challenges core professional identity.",
          "Her 'predictive modeling' and 'scenario planning' skills reveal need to control future. Startup uncertainty requires comfort with uncontrollable futures.",
          "'Uncertainty reduction' appears as achievement multiple times. In our culture, uncertainty reduction removes opportunities - test this reframe reaction.",
          "Ask about sleeping well before undefined days. Predictability-needers describe anxiety; uncertainty-comfortable describe excitement.",
          "Traditional risk frameworks treat uncertainty as threat. Startup frameworks see uncertainty as possibility space - worldviews in direct opposition."
        ],
        "fact_check": {
          "job_evidence": "'Comfort with uncertainty' required trait. 'Unknown as opportunity' in values. 'Navigate ambiguity daily' in role description. 'Embrace the fog' in culture statement.",
          "resume_evidence": "Entire career in 'risk mitigation' and 'uncertainty reduction.' Achievements include 'predictive accuracy improvement' and 'scenario planning.' No uncertainty acceptance examples.",
          "score_justification": "Required score 75 as uncertainty is startup reality. Candidate score 20 based on career eliminating uncertainty versus embracing it, with control versus acceptance orientation.",
          "hidden_insights": "Risk professionals develop 'uncertainty allergy' where unknown futures trigger stress responses. This neurological conditioning opposes startup's 'uncertainty appetite' requirement.",
          "strategic_value": "This gap affects daily wellbeing. Constant uncertainty will trigger her threat detection systems, creating chronic stress and inevitable burnout."
        }
      },
      {
        "factor_name": "Continuous reinvention vs. Incremental improvement",
        "required_score": 80,
        "candidate_score": 25,
        "score_reasoning": "Role demands 'reinvent constantly' and 'revolutionary thinking.' Jennifer's approach shows 'continuous improvement' and 'optimization' mindset. Her changes are incremental refinements rather than fundamental reimaginings, missing the revolutionary thinking our innovation requires.",
        "interview_questions": [
          "Describe completely reimagining something that was already working well. EVALUATION FRAMEWORK: Listen for revolution versus evolution | Assess comfort destroying success | Check for vision boldness | Evaluate stakeholder management | Note implementation courage",
          "How do you know when to revolutionize versus optimize? EVALUATION FRAMEWORK: Observe default bias | Listen for revolution indicators | Assess timing intuition | Check for both capabilities | Evaluate preference authenticity",
          "Tell me about advocating for starting over when others wanted to iterate. EVALUATION FRAMEWORK: Note courage to challenge | Listen for vision clarity | Assess influence strategies | Check for outcome pride | Evaluate pattern repetition"
        ],
        "tips": [
          "'Continuous improvement' and 'optimization' appear throughout - evolutionary thinking when we need revolutionary. This incrementalism opposes innovation.",
          "Her Six Sigma training reinforces incremental optimization. Revolutionary thinking requires willingness to abandon entire systems - antithetical to her training.",
          "Ask about her most radical professional change. Incremental thinkers describe 30% improvements; revolutionaries describe complete transformations.",
          "Corporate rewards incremental progress for risk management. Startup rewards revolutionary leaps - incentive structures she's never experienced.",
          "Her 'process improvement' focus assumes processes should exist. Revolutionary thinking questions whether processes should exist at all."
        ],
        "fact_check": {
          "job_evidence": "'Reinvent constantly' in role requirements. 'Revolutionary not evolutionary' stated as innovation principle. 'Think from first principles' emphasized throughout.",
          "resume_evidence": "Emphasizes 'continuous improvement' and 'optimization.' Six Sigma certification prominent. All changes show incremental refinements. No revolutionary thinking examples present.",
          "score_justification": "Required score 80 as revolution drives breakthroughs. Candidate score 25 based on incremental optimization focus versus revolutionary thinking, with improvement versus reinvention mindset.",
          "hidden_insights": "Incremental thinking creates 'local maxima blindness' where professionals can't see revolutionary possibilities beyond optimization. This cognitive limitation restricts breakthrough innovation.",
          "strategic_value": "This gap limits innovation potential. Her incremental bias will constrain thinking to small improvements when competitive advantage requires revolutionary leaps."
        }
      }
    ]
  }
]
}]
"""