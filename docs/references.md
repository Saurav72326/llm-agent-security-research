# Selected Research and Security References

1. Zhan, Q., Liang, Z., Ying, Z., & Kang, D. (2024). *InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents*. Findings of ACL 2024 (arXiv:2403.02691). https://aclanthology.org/2024.findings-acl.624/  
   Relevance: benchmark with 1,054 test cases (17 user tools, 62 attacker tools); tool-integrated agent attacks and data exfiltration/direct-harm categories.

2. Debenedetti, E., Zhang, J., Balunovic, M., Beurer-Kellner, L., Fischer, M., & Tramèr, F. (2024). *AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents*. NeurIPS 2024 Datasets and Benchmarks Track (arXiv:2406.13352). https://proceedings.neurips.cc/paper_files/paper/2024/hash/97091a5177d8dc64b1da8bf3e1f6fb54-Abstract-Datasets_and_Benchmarks_Track.html  
   Relevance: dynamic evaluation environment; 97 tasks and 629 security test cases.

3. OWASP. *Top 10 for Large Language Model Applications* (check the edition you cite; the 2025 list covers prompt injection, sensitive information disclosure and excessive agency, while the 2023 v1.1 list also had "Insecure Plugin Design"). https://owasp.org/projects/top-10-for-large-language-model-applications  
   Relevance: security vocabulary for prompt injection and excessive agency.

4. Hu, E. J., et al. (2022). *LoRA: Low-Rank Adaptation of Large Language Models*. ICLR 2022. https://arxiv.org/abs/2106.09685  
   Relevance: parameter-efficient adaptation by freezing pretrained weights and training low-rank matrices.

## Reading order

1. Read the OWASP prompt-injection and excessive-agency entries to establish the security vocabulary.
2. Read InjecAgent for attack categories and benchmark design.
3. Read AgentDojo for task-based evaluation and defense comparisons.
4. Read LoRA only after the baseline and dataset design are clear.

## Research integrity note

These references motivate the project but do not establish that the proposed defense is novel or effective. Novelty must be assessed through a broader literature review, and effectiveness must be established by experiments.
