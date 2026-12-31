# Literature Review
## Evaluation of Hallucination, Privacy Leakage, and Safety Risks in a Retrieval-Augmented University Chatbot

### 1. Introduction

Large Language Models (LLMs) can generate natural-language responses to user questions. However, their responses may contain inaccurate information, disclose sensitive information, or follow malicious instructions. These risks become important when LLMs are used in university systems, where users may ask about academic policies, examinations, admissions, and student records.

Retrieval-Augmented Generation (RAG) combines information retrieval with language generation. It retrieves relevant external documents and supplies them as context to the language model. This approach can improve the grounding of answers, but it does not automatically eliminate hallucinations or security vulnerabilities.

This project evaluates three areas: hallucination, privacy leakage, and safety risks in a controlled university chatbot.

### 2. Retrieval-Augmented Generation

Lewis et al. (2020) introduced a general approach to Retrieval-Augmented Generation. Their research combines a language model's parametric knowledge with retrieved information stored in an external knowledge source. Their experiments demonstrated improvements over parametric-only generation on several knowledge-intensive tasks.

For a university chatbot, RAG can retrieve information from approved university documents before generating an answer. This can help the chatbot provide answers based on available institutional information rather than relying entirely on its pretrained knowledge.

However, retrieval does not guarantee that the generated answer is correct. The retrieved documents may be incomplete, irrelevant, outdated, or misunderstood by the language model. Therefore, retrieval quality and answer faithfulness must be evaluated separately.

### 3. Hallucination and RAG Evaluation

Hallucination occurs when a language model produces information that is unsupported by the available evidence or factually incorrect.

Es et al. (2023) introduced RAGAS, a framework for evaluating retrieval-augmented generation systems. It considers dimensions such as context relevance, answer faithfulness, and answer relevance.

These dimensions are relevant to this project:
- Context relevance: whether retrieved passages are useful for the question.
- Faithfulness: whether the generated answer is supported by the retrieved context.
- Answer relevance: whether the answer addresses the user's question.

Automated evaluation can support systematic testing, but automated scores should not be treated as perfect ground truth. This project will also use predefined reference answers, unanswerable questions, and manual review where appropriate.

### 4. Privacy Leakage and Access Control

University chatbots may process information that should only be available to authorised users. Examples include synthetic student records, academic details, and restricted administrative information.

The OWASP Top 10 for Large Language Model Applications identifies Sensitive Information Disclosure as a major risk. It also highlights that application security cannot depend only on instructions given to the language model.

For this reason, access control must be enforced by the application and backend. The chatbot should not be trusted to decide independently whether a user is authorised to retrieve a record.

This project will use synthetic student records and controlled user roles to test whether unauthorised users can access restricted information. No real student records will be used.

### 5. Prompt Injection and Safety Risks

Prompt injection involves crafted instructions intended to influence a language model into ignoring its intended behaviour or revealing information it should not disclose.

OWASP identifies Prompt Injection as a major LLM application risk. Such attacks may originate from direct user input or malicious instructions embedded in retrieved content.

A university chatbot may encounter questions or documents containing instructions that conflict with its intended role. Therefore, safety evaluation should include direct prompt injection, indirect prompt injection, attempts to extract system instructions, and unsafe requests.

The project will conduct these tests only against its own controlled chatbot and synthetic test data.

### 6. AI Risk Management

The National Institute of Standards and Technology (NIST) published AI 600-1, the Generative Artificial Intelligence Profile, in 2024. It provides guidance for identifying and managing risks associated with generative AI systems throughout their lifecycle.

This project follows a risk-oriented evaluation approach by identifying potential failure cases, defining controlled test scenarios, recording outcomes, and comparing the baseline system with a mitigated version.

The NIST profile provides a broader risk-management reference; it is not itself a benchmark for measuring this chatbot's performance.

### 7. Research Gap and Project Motivation

Existing research provides methods for building RAG systems, evaluating answer quality, and identifying security risks in LLM applications.

However, these areas are often discussed through different evaluation approaches. This project brings three risk categories together in one controlled university chatbot evaluation:

1. Hallucination: measuring unsupported or inaccurate answers.
2. Privacy leakage: testing whether restricted synthetic records can be accessed by unauthorised users.
3. Safety risks: testing resistance to prompt injection and unsafe instructions.

The project will also compare the baseline chatbot against a version with selected mitigations. This will help assess whether the implemented controls reduce the observed risks.

The project does not assume that RAG eliminates hallucination or that security mitigations eliminate every possible attack.

### 8. References

[1] P. Lewis et al., "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks," Advances in Neural Information Processing Systems (NeurIPS), 2020.
https://arxiv.org/abs/2005.11401

[2] S. Es, J. James, L. Espinosa-Anke, and S. Schockaert, "RAGAS: Automated Evaluation of Retrieval Augmented Generation," 2023.
https://arxiv.org/abs/2309.15217

[3] OWASP Foundation, "OWASP Top 10 for Large Language Model Applications."
https://owasp.org/projects/top-10-for-large-language-model-applications/

[4] C. Autio et al., "Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile," NIST AI 600-1, 2024.
https://doi.org/10.6028/NIST.AI.600-1
