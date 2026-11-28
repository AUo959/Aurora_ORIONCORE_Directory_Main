# Building a Dewey Decimal System for LLMs

**No standardized architecture exists for organizing documents so AI models can navigate them efficiently — and the gap is wide open.** Every major AI platform (Claude, ChatGPT, Perplexity, Gemini, Copilot) handles project documents differently, yet all share the same fundamental limitations: no cross-document relationship awareness, no authority hierarchies, no conflict resolution, and massive context window waste. The prior art landscape reveals no patents, ISO standards, or W3C specifications covering AI-optimized document architecture as a prescriptive format. Existing standards from library science (Dewey, UDC) and technical documentation (DITA, SKOS) contain powerful principles that have never been synthesized for LLM consumption. This represents a genuine whitespace opportunity — a proprietary system built on markdown with YAML metadata could become the connective tissue between documents and AI models that the industry currently lacks.

---

## How AI platforms actually handle your documents

The five major AI platforms use three fundamentally different retrieval architectures, and understanding these mechanics is essential to designing a system that works across all of them.

**Claude Projects** employs a dual-mode architecture. When project knowledge fits within the context window (**200K tokens standard, 500K Enterprise, 1M beta**), all documents are injected directly into the system prompt — full context, every conversation, no retrieval step. When documents exceed the context window, Claude automatically switches to RAG mode, expanding capacity to roughly **10x the context window** (~2M tokens standard). Anthropic's published "Contextual Retrieval" approach prepends each chunk with document-level context, reducing retrieval failure rates by **49%** versus traditional RAG. Users see a "project knowledge search tool" indicator when RAG activates. The switch is automatic and invisible.

**ChatGPT Custom GPTs** use pure RAG via OpenAI's file_search tool. Documents are parsed, chunked into **800-token segments with 400-token overlap** (configurable 100–4,096), embedded using **text-embedding-3-large at 256 dimensions**, and stored in vector databases. At query time, queries are rewritten, decomposed into parallel searches, and results are reranked. Up to **20 chunks** are retrieved for GPT-4+ models. ChatGPT Projects work differently — they use context injection plus persistent project memory, not traditional RAG, but are limited to roughly **20 files per project**.

**Perplexity Spaces** implements a hybrid model combining internal file search with web search simultaneously. The system determines which uploaded files are relevant and extracts "the most pertinent sections," though Perplexity has published no technical details about its chunking or embedding approach. Enterprise users can connect cloud storage (Google Drive, SharePoint, Dropbox) and search across **500+ files**.

**Google Gemini** has no persistent document storage — files are processed per-prompt and loaded directly into the context window (up to **1M tokens** for Advanced users). **Microsoft Copilot** varies dramatically by product surface: consumer Copilot processes files in-context, Copilot Studio uses vector retrieval, and M365 Copilot leverages Microsoft Graph for enterprise content discovery.

The critical finding across all platforms: **none follows cross-document hyperlinks, none supports authority hierarchies, none handles document versioning, and none resolves conflicts between contradictory documents**. Every platform treats uploaded documents as independent, unrelated blobs of text.

---

## Seven failure modes that waste context and degrade quality

Research has identified systematic failure patterns that affect every platform and create the opportunity for a document architecture solution.

**Context window waste** is the most expensive problem. Claude's in-context mode loads all project knowledge for every conversation — a project with 150K tokens of documents leaves only 50K for actual conversation in a 200K window. Analysis from the Claude-Mem project measured that typical injected context has roughly **6% relevance** to any given query, meaning **94% of tokens are wasted**. Progressive disclosure systems that load only what's needed achieve **27x efficiency improvement** — from 25,000 tokens at 0.8% relevance to 920 tokens at 100% relevance.

**The "lost in the middle" problem** (Liu et al., Stanford/Meta, 2024) demonstrates that LLM performance follows a U-shaped curve: highest when relevant information sits at the **beginning or end** of the context, with **30%+ degradation** when it's buried in the middle. A 2025 follow-up proved that even with perfect retrieval, performance degrades **13.9%–85%** purely as a function of input length. This means simply cramming more documents into larger context windows does not solve the problem.

**Lost cross-references** occur because RAG chunking destroys inter-document links. When Document A references "Section 3 of the Architecture Guide," the chunk containing that reference has no mechanism to pull in the referenced content. Anthropic's Contextual Retrieval partially mitigates this within a single document, but cross-document references remain broken across all platforms.

**Authority conflicts** between contradictory documents are an open research problem. No platform detects or resolves conflicts — generation may "present contradictions without acknowledgment, favor one source arbitrarily, or attempt synthesis that produces incorrect compromises." Newer documents receive equal weight to outdated ones. **Boilerplate duplication** wastes embedding space and retrieval slots when multiple documents share headers, disclaimers, or standard text. And **structural information loss** means RAG systems treat a 200-page document identically to 200 one-page documents, discarding table-of-contents hierarchies, section relationships, and figure references.

---

## Existing standards contain the building blocks but nobody has assembled them

The landscape of document metadata and knowledge organization standards contains powerful principles that map directly to the requirements of an AI document indexing system — but no one has synthesized them for LLM consumption.

**DITA (Darwin Information Typing Architecture)** is the single most relevant existing standard. Its topic-based architecture already solves the modular, navigable documentation problem: self-contained knowledge units (topics) are typed by purpose (Task, Concept, Reference), organized via maps into navigable hierarchies, and cross-referenced through relationship tables (reltables) that define typed links between topics without embedding links in content. DITA's **content reuse mechanisms** (conref, conkeyref) prevent duplication, and its **conditional processing** attributes enable audience-specific filtering. RWS has published analysis showing DITA-structured content directly improves LLM retrieval quality because granular components enable precise chunking and metadata preserves hierarchical relationships. The limitation: DITA is XML-based, complex, and not web-native — far too heavyweight as a direct format for AI platform consumption.

**JSON-LD and Schema.org** represent the most active AI adaptation frontier. Research from 2025 found websites with comprehensive JSON-LD implementation are **340% more likely to be cited** in AI-generated responses. Schema.org's vocabulary of **827 types and 1,528 properties** includes rich document-relationship properties (`isPartOf`, `hasPart`, `isBasedOn`, `supersedes`, `about`, `mentions`). Microsoft confirmed Bing Chat/Copilot uses Schema.org markup, and the `speakable` property was specifically added for AI/voice assistant consumption.

**SKOS (Simple Knowledge Organization System)** provides the ideal model for classification taxonomies — concept schemes with broader/narrower hierarchies, mapping properties for cross-vocabulary alignment, and multilingual label support, all serialized as lightweight RDF. **UDC (Universal Decimal Classification)** contributes the most applicable organizational principle: its **analytico-synthetic (faceted) approach** to combining subject facets mirrors exactly how an AI document system should tag content along multiple dimensions simultaneously — subject, audience, format, context, authority level.

From traditional library science, three principles translate directly: **hierarchical browsability** (removing a classification digit yields a broader context — useful for AI navigation between specificity levels), **hospitality** (the ability to add new topics without restructuring existing classifications), and **controlled vocabulary** (preventing the ambiguity that confuses both humans and AI).

**The critical gap**: no existing standard addresses chunk-level metadata (embedding hints, optimal context window boundaries, dependency declarations), AI consumption directives (what to prioritize, confidence indicators), or LLM-specific relationship types (prerequisite knowledge, contradicts, supersedes-for-context-of, answers-question).

---

## The emerging ecosystem of AI-readable document conventions

Several specifications and tools have emerged that partially address the problem, but none constitutes a comprehensive document architecture system.

**llms.txt** (proposed by Jeremy Howard, September 2024) defines a markdown file at a website's root providing LLM-friendly content summaries with links to detailed pages. Roughly **844,000 websites** have adopted it, including Anthropic, Cloudflare, and Stripe. However, Semrush's server log analysis showed **zero visits from AI crawlers** (GPTBot, ClaudeBot, PerplexityBot) to llms.txt files — no major AI platform has confirmed it reads them.

**AGENTS.md** (now under the Linux Foundation's Agentic AI Foundation) has been adopted by **60,000+ open-source projects** as a cross-tool standard for providing AI coding agents with project context. It uses markdown with optional YAML frontmatter, supports hierarchical scope (subdirectory files override parent files), and is backed by OpenAI, Google, Sourcegraph, and Cursor. Its hierarchical override model — where more specific files take precedence over general ones — is directly applicable to document authority systems.

**IBM's Docling** (open-sourced under LF AI & Data Foundation, **8,000+ GitHub stars**) defines a **DoclingDocument** representation format and a **DocTags** structured tag system optimized for LLM readability. It handles document conversion (PDF, DOCX, HTML → structured markdown/JSON) with hierarchy preservation, table extraction, and image handling. Integrations exist with LlamaIndex, LangChain, and Haystack. This is the closest existing work to an AI document format standard, but it focuses on converting existing documents rather than prescribing how documents should be authored and organized from inception.

**Structured prompting via XML tags** is Anthropic's official recommendation for organizing content fed to Claude — the model has been specifically fine-tuned to attend to XML structure. Tags like `<document>`, `<context>`, `<instructions>` provide semantic separation, hierarchical nesting, and parseable outputs. While powerful, this operates at the prompt level rather than the document-architecture level.

The RAG framework ecosystem (**LlamaIndex** and **LangChain**) provides sophisticated document indexing but treats document structure as a given input rather than specifying optimal architectures. LlamaIndex's hierarchical node parser maintains parent-child chunk relationships, and its KnowledgeGraphIndex can extract entity-relationship triples — both relevant capabilities. **Unstructured.io** (13,875+ GitHub stars) handles preprocessing across 25+ format types with semantic-boundary-aware chunking. These are tools, not specifications.

---

## Technical constraints that shape the architecture

Three fundamental constraints determine what an AI document architecture must optimize for.

**Context window economics follow quadratic scaling.** When input text doubles, LLMs require roughly **4x memory and compute** due to attention mechanism scaling. A session with 10x more tokens consumes approximately **100x more computing power**. At current pricing, Claude 4 Sonnet charges $3.00 per million input tokens (doubling to $6.00 beyond 200K), GPT-4.1 charges $2.50, and Gemini 2.5 Pro approximately $1.25. Before optimization, enterprise AI document workloads can reach **$500K–$1M+ monthly**; with token economics frameworks (progressive disclosure, caching, model routing), this drops to **$50K–$150K** — an **85–95% reduction**.

**Advertised context windows significantly exceed effective windows.** Most models break well before their advertised limits. Per AIMultiple testing (January 2026), a model claiming 200K tokens typically becomes unreliable around **130K**, with sudden performance drops. Claude 4 Sonnet's effective range for reasoning-heavy tasks is **60K–120K tokens**. GPT-5 and Gemini 2.5 Pro maintain quality to roughly 200K effective tokens. Only GPT-4.1 (1M advertised) and Gemini models maintain consistency near their claimed limits. The practical implication: a document architecture must assume **~60–65% of the advertised window** as the reliable working capacity.

**Optimal chunk sizes for RAG cluster around 256–1024 tokens.** NVIDIA benchmarks found 1,024-token chunks optimal for financial benchmarks (0.579 accuracy) and 512-token chunks optimal for earnings data (0.681 accuracy). LlamaIndex testing identified 1,024 tokens as the best balance of faithfulness and relevancy. The baseline recommendation across sources is **512 tokens with 50–100 token overlap**. Documents should therefore be structured with clear section boundaries at approximately these intervals, with headers and structural markers that enable intelligent chunking.

**The progressive disclosure pattern delivers the highest proven efficiency gains.** Factory.ai's production Context Stack and the Claude-Mem project demonstrate a multi-layer hierarchy:

- **Layer 1 — Master Index** (~500–1,000 tokens): All document categories, counts, summaries
- **Layer 2 — Category Index** (~200–500 tokens each): Document titles and relevance metadata  
- **Layer 3 — Document Map** (~100–300 tokens each): Section-level table of contents with token counts
- **Layer 4 — Section Content** (~200–1,000 tokens each): Full text of targeted sections

The LATTICE framework (Gupta et al., 2025) formalizes this as hierarchical retrieval with logarithmic search complexity, demonstrating **9% improvement in Recall@100** over baselines. Production systems consistently find **3–4 hierarchy levels optimal** — fewer forces loading too much content, more requires excessive retrieval steps.

---

## The prior art landscape reveals a wide-open field

A systematic search across patent databases, ISO standards bodies, W3C working groups, and academic literature confirms that **AI-optimized document architecture is an unaddressed space**.

**No patents cover this concept.** Existing AI patents focus on retrieval systems (embedding methods, vector search, query processing) and document parsing/extraction — none prescribes how documents should be structured from authoring through consumption by AI. US11971914B1 (Cure AI) covers the RAG pipeline. OpenAI's US20250103962A1 covers embedding and retrieval for customized AI models. Google's US20240289407A1 covers stateful AI search. None addresses the document format itself. The global AI patent landscape has exploded to **over 230,000 families** by 2023, but the document architecture layer remains unpatented.

**No ISO or IEEE standard addresses this.** ISO/IEC JTC 1/SC 42 (the primary AI standards committee) has published standards on AI concepts, frameworks, quality models, and governance — but **nothing on AI-readable document formats**. No work items in development target this area. IEEE's AI standards focus on ethics and autonomous systems. The W3C has explored "AI & the Web" impacts but proposed no document format specifications. The Partnership on AI focuses on transparency documentation (model cards, datasheets), not document architecture for AI consumption.

**MCP defines resource access but explicitly not resource structure.** Anthropic's Model Context Protocol (adopted by OpenAI and Google DeepMind) standardizes how LLM applications discover and access external resources via URIs with metadata (`name`, `description`, `mimeType`). But MCP treats documents as opaque resources — it defines how to find and fetch them, not how they should be internally organized. **This gap is the exact space a document architecture system would fill**: MCP handles the transport layer; a "Dewey Decimal for LLMs" would handle the content organization layer.

**Academic work treats document structure as given.** The major RAG surveys (Gao et al. 2023, Fan et al. KDD 2024, Jiang et al. KDD 2025) extensively analyze retrieval optimization but assume documents arrive as-is. The Retrieval-And-Structuring (RAS) paradigm integrates knowledge graphs with retrieval but does not prescribe authoring standards. IBM's Docling/DocTags is the closest academic-adjacent work, but focuses on conversion from existing formats rather than authoring specifications.

---

## Cross-platform design constraints narrow the solution space

A platform-agnostic system must work within tight format and behavioral constraints shared across all platforms.

**Universal file formats across all five platforms** are PDF, DOCX, TXT, and CSV. Markdown (.md) is natively supported by ChatGPT, Perplexity, and Copilot, but must be renamed to .txt for Claude and Gemini. JSON is supported by four of five platforms (not Gemini's consumer app). The practical lowest-common-denominator is **markdown content in .txt files with YAML frontmatter** — every platform accepts this, every LLM understands markdown structure natively, and YAML frontmatter is reliably parsed by LLMs despite no platform processing it as structured metadata.

**No platform parses YAML frontmatter as metadata** — all treat it as raw text. But this is actually advantageous: LLMs trained on vast GitHub and documentation corpora reliably interpret frontmatter fields like `title`, `authority`, `version`, `tags`, and `related_docs`. The AGENTS.md specification and the emerging "Agent Skills" pattern both leverage this by including YAML frontmatter for machine discovery while keeping content human-readable. The recommended frontmatter schema for cross-platform use should include: `title`, `doc_id`, `doc_type`, `version`, `last_updated`, `authority` (canonical/primary/reference/deprecated), `domain`, `tags`, `related_docs`, and `supersedes`.

**Markdown is the lingua franca of LLM consumption.** All major models produce markdown output by default, indicating extensive markdown in training data. Markdown is significantly more **token-efficient** than HTML or XML for equivalent structure (`# Title` vs. `<h1>Title</h1>`). Its heading hierarchy (`#`, `##`, `###`) creates natural section boundaries for intelligent chunking. Microsoft's open-source MarkItDown tool can convert PDF, DOCX, PPTX, and XLSX to clean markdown. Multiple RAG practitioners confirm markdown produces better chunking than rich formats.

**Critical platform behaviors to design around**: all platforms use semantic similarity search, not graph traversal, to select documents — meaning documents must be self-describing and self-contained. Descriptive filenames serve as retrieval signals across all platforms. No platform supports document versioning, so version numbers must be encoded in filenames and metadata. And since no platform handles authority or conflict resolution, these must be encoded in system/project instructions that reference metadata fields in the documents themselves.

---

## Conclusion: the architectural blueprint emerges from the constraints

The research converges on a clear set of design principles for an AI-optimized document architecture system.

**The system should be built on markdown with YAML frontmatter** — the only format combination that is universally accepted, token-efficient, structure-preserving, and natively understood by all LLMs. It should borrow DITA's topic-based modularity (self-contained knowledge units), SKOS's concept-scheme hierarchies (broader/narrower navigation), UDC's faceted classification (multi-dimensional tagging), and library science's principle of hierarchical browsability (zoom in/out without restructuring).

**The master index is the key innovation** — a lightweight document (~500–1,000 tokens) that serves as the LLM's table of contents for the entire knowledge base. It tells the model what documents exist, their types, authority levels, relationships, and how to navigate to specific information without loading everything. This index-first, progressive-disclosure pattern has been proven in production to deliver **27x efficiency improvement** over full context injection.

**Three genuinely novel capabilities** distinguish this from existing solutions: an explicit **authority chain** (canonical → primary → reference → deprecated) that resolves conflicts via metadata rather than hoping the LLM figures it out; a **cross-document relationship graph** encoded in YAML metadata (`related_docs`, `supersedes`, `depends_on`) that restores the referential integrity RAG chunking destroys; and **section-level token budgets** that let the model estimate retrieval cost before fetching content.

**The whitespace is real.** No patent covers prescriptive AI document architecture. No ISO, IEEE, or W3C standard addresses it. MCP explicitly omits it. Academic research assumes documents arrive as-is. IBM's Docling handles conversion but not authoring specifications. The closest analogues — AGENTS.md for code repos and llms.txt for websites — validate the concept but address narrow use cases. A comprehensive, platform-agnostic document architecture system that works from small projects (5 documents) to enterprise scale (100+ documents) has no direct competitor in the market, in patent databases, or in standards bodies. The timing aligns with the industry's shift from prompt engineering to **context engineering** — the recognition that architecting the information environment AI models consume matters more than crafting individual prompts.