# Annotation Guidelines

## Automatic Scientific Paper Organization Assessment and Review Recommendation System

**Version:** 0.1 --- Pilot draft

## 1. Purpose

Create a consistent human-annotated dataset describing the visible
organization of scientific research papers. Record paper metadata,
headings, hierarchy, normalized categories, reading order, page
boundaries, presence status, and explanations for ambiguous decisions.

Annotation describes the paper's structure. It is not a judgment of
scientific correctness, originality, writing quality, or research
quality.

## 2. Scope and eligibility

For the initial dataset, include full-text English scientific research
articles in PDF format with extractable text and lawful access for
project use.

Exclude abstract-only records, posters, slides, editorials, opinion
pieces, duplicates, corrupted or password-protected PDFs that cannot be
processed, and image-only scans requiring OCR (unless the project later
expands its scope). Record exclusion reasons in the paper manifest.

## 3. Standard normalized categories

  -----------------------------------------------------------------------
  Category                Typical heading         Guidance
                          examples                
  ----------------------- ----------------------- -----------------------
  `Abstract`              Abstract, Summary       Concise overview of the
                                                  paper.

  `Introduction`          Introduction,           Introduces context,
                          Background              problem, motivation, or
                                                  objectives.

  `Literature Review`     Literature Review,      Reviews prior research.
                          Related Work, Previous  
                          Studies                 

  `Methodology`           Methodology, Methods,   Explains research
                          Research Design,        design, data, methods,
                          Materials and Methods   or procedures.

  `Results`               Results, Findings,      Presents findings,
                          Experimental Results    measurements, or
                                                  outcomes.

  `Discussion`            Discussion, Discussion  Interprets findings and
                          of Results              implications.

  `Conclusion`            Conclusion,             Summarizes conclusions
                          Conclusions, Concluding or contributions.
                          Remarks                 

  `References`            References,             Lists cited sources.
                          Bibliography, Works     
                          Cited                   

  `Other`                 Any meaningful heading  Preserve the heading
                          not covered above       and explain it in
                                                  `notes`.
  -----------------------------------------------------------------------

These examples are clues, not automatic synonyms. Inspect context and
content when needed.

### Classification rules

1.  Preserve the exact printed heading in `original_heading`.
2.  Assign a normalized category only when its role is reasonably clear.
3.  Do not classify from wording alone when the content suggests another
    role.
4.  Use `Other` for meaningful headings that do not fit.
5.  Record uncertainty rather than guessing.
6.  Do not force every paper to contain every category.
7.  Do not assume all papers follow one standard order.

Examples: - `Related Work` will usually be `Literature Review`. -
`Research Design` may be `Methodology` if it explains how the research
was conducted. - `Background` may belong to Introduction or Literature
Review; inspect its function. - `Performance Evaluation` may be
`Results` when it reports measured outcomes. - `Security Analysis` is
not automatically `Discussion`. - A technical design section may be
`Other` rather than `Methodology`.

## 4. Main sections and subsections

Use `section_level`: - `1` = main section. - `2` = subsection directly
under a main section. - `3` = sub-subsection, if the team extends the
schema consistently.

For the initial dataset, record main sections and level-2 subsections.
If deeper nesting occurs, preserve it in notes or agree on a schema
extension before continuing.

A subsection belongs to the nearest preceding parent section. Do not
treat a subsection as a new main section just because it has a number or
letter. Preserve numbering and punctuation in `original_heading`, such
as `II. Related Work` or `A. System Model`.

Do not record figure captions, table titles, equation labels, running
headers, or ordinary paragraph text as section headings.

**Recommended schema improvement:** Add `parent_section_id` to
`section_annotations.csv`. Leave it blank for main sections; populate it
with the parent section's ID for subsections.

## 5. Presence status

  -----------------------------------------------------------------------
  Value                   Meaning                 When to use
  ----------------------- ----------------------- -----------------------
  `present`               Section is explicitly   A heading and its
                          present.                section can be
                                                  identified.

  `absent`                No distinct section for There is no
                          the expected category.  identifiable separate
                                                  section.

  `uncertain`             Evidence is             The heading or content
                          inconclusive.           could reasonably fit
                                                  multiple categories.

  `not_applicable`        Category does not       Use only with a clear
                          reasonably apply to     reason, not merely
                          this paper type.        because a heading is
                                                  missing.
  -----------------------------------------------------------------------

### Recording absent categories

For an absent expected main category, create a row with: -
`original_heading` blank. - `normalized_category` set to the absent
category. - `section_level` = `1`. - `start_page`, `end_page`, and
`order_index` blank. - `presence_status` = `absent`. - `notes`
explaining the decision.

Do not create absent rows for every possible subsection. Initially,
missing-section checks concern agreed main-section categories.

### Missing heading versus missing content

A missing heading does not prove that the topic is completely missing
from the paper. Related material may be integrated into another section.
Annotate the distinct section as absent when appropriate and explain
possible integration in `notes`.

For example, if there is no separate Discussion heading but implications
are discussed in the Conclusion, record Discussion as `absent` and note
that related content may be integrated elsewhere.

## 6. Reading order and page boundaries

### Reading order

Assign `order_index` according to the sequence in which a reader
encounters sections and subsections. A subsection follows its parent and
precedes the next sibling or main section. Do not assign an order index
to absent sections.

Example:

    order_index Heading                 Level
  ------------- --------------------- -------
              1 Introduction                1
              2 Background                  2
              3 Research Objectives         2
              4 Related Work                1

A parent section's page range may include its subsections. Parent and
child page ranges can therefore overlap.

### Page numbers

Use **1-based PDF page numbers**: - The first physical page in the PDF
is page 1. - Count cover pages and front matter. - Do not substitute
printed journal page numbers for PDF page numbers. - If a repository
cover precedes the article, record this in paper-level notes. - Record
the first and last PDF pages containing the section's content.

Do not estimate character offsets manually. Add character positions
later from a consistent extracted-text representation.

## 7. Special PDF elements and layouts

Do not annotate these as main sections unless they are explicitly used
as actual section headings: - Figure captions and table titles. -
Tables, equations, and equation numbers. - Running headers and
footers. - Author affiliations and contact details. - Keywords. -
Ordinary numbered lists. - Definitions embedded in paragraphs. - In-text
citations.

Record unusual layout features in paper metadata or notes:
`single_column`, `double_column`, `mixed_column`, or `other`; sidebars
or definition boxes; large tables or figures; multi-level headings;
repository cover pages.

Annotate the logical paper structure, not the visual layout. A
two-column page still has a reading order and section hierarchy. Do not
assume a sidebar belongs to the main text without inspecting its role.

## 8. Paper-level metadata

Maintain one row per paper in `papers.csv`.

  -----------------------------------------------------------------------
  Column                              Description
  ----------------------------------- -----------------------------------
  `paper_id`                          Stable ID, e.g. `P001`.

  `filename`                          PDF filename or controlled storage
                                      filename.

  `title`                             Full paper title.

  `research_field`                    Broad discipline and optional
                                      subfield.

  `publication_year`                  Verified publication year, if
                                      available.

  `source_url`                        Stable source page or DOI URL.

  `license`                           Rights or license information; do
                                      not guess.

  `split`                             `development`, `validation`, or
                                      `evaluation`. keep it empty for now

  `pdf_status`                        Inspection/processing status.

  `layout_type`                       `single_column`, `double_column`,
                                      `mixed_column`, or `other`.

  `has_sidebar`                       `true`, `false`, or `unknown`.

  `has_tables`                        `true`, `false`, or `unknown`.

  `has_figures`                       `true`, `false`, or `unknown`.

  `extraction_quality`                `good`, `partial`, `poor`, or
                                      `not_tested`.

  `notes`                             Cover pages, unusual layout,
                                      exclusions, or observations.
  -----------------------------------------------------------------------

Use `unknown` rather than guessing.

## 9. Section annotation CSV

Maintain one row per present main section, present subsection, or absent
expected main category in `section_annotations.csv`.

  -----------------------------------------------------------------------
  Column                              Description
  ----------------------------------- -----------------------------------
  `paper_id`                          Links to `papers.csv`.

  `section_id`                        Unique ID within the paper,
                                      e.g. `S001`.

  `parent_section_id`                 Parent section ID; blank for main
                                      sections and absent categories.

  `original_heading`                  Exact printed heading; blank if
                                      absent.

  `normalized_category`               One agreed category label.

  `section_level`                     `1` for main section, `2` for
                                      subsection.

  `start_page`                        First PDF page; blank if absent.

  `end_page`                          Last PDF page; blank if absent.

  `order_index`                       Reading order; blank if absent.

  `presence_status`                   `present`, `absent`, `uncertain`,
                                      or `not_applicable`.

  `annotator_id`                      Consistent annotator identifier.

  `notes`                             Reasoning, ambiguity, or
                                      observations.
  -----------------------------------------------------------------------

Use exactly the same category names and status values across annotators.

## 10. Annotation workflow

1.  **Check eligibility:** Confirm full text, English, extractable text,
    no duplicate, and lawful access. Assign a stable paper ID.
2.  **Record metadata:** Enter title, field, year, source, license,
    layout, and unusual PDF features. Use `unknown` for unverified
    values.
3.  **Inspect the complete paper:** Identify where the actual article
    begins and ends. Do not classify from the first page alone.
4.  **List headings:** Record all main headings and subsections exactly
    as printed. Exclude captions, tables, equations, and running
    headers.
5.  **Assign hierarchy:** Identify each heading's level and parent
    section.
6.  **Assign reading order:** Number sections and subsections in actual
    reading sequence.
7.  **Classify headings:** Apply the category definitions. Inspect
    content for ambiguous headings and explain non-obvious choices.
8.  **Record page boundaries:** Use 1-based PDF page numbers. Parent and
    subsection ranges may overlap.
9.  **Record missing categories:** Add absent rows only for the agreed
    expected main categories. Use `uncertain` or `not_applicable` where
    justified.
10. **Review:** Check headings, hierarchy, parent IDs, order, page
    numbers, categories, and missing-section decisions.


## 11. Pilot example: P001

**Paper:** *Anonymous DoS-Resistant Access Control Protocol Using
Passwords for Wireless Networks*

The PDF has a repository cover page before the article. The article
begins on PDF page 2. The paper uses a two-column layout.

  ------------------------------------------------------------------------
  Original heading Normalized                       Level Status
                   category                               
  ---------------- ---------------- --------------------- ----------------
  Abstract         Abstract                             1 present

  I. Introduction  Introduction                         1 present

  II\. Related     Literature                           1 present
  Work             Review                                 

  III\. Access     Other                                1 present
  Control                                                 
  Protocols for                                           
  Wireless                                                
  Networks                                                

  A. System        Other                                2 present
  Settings and                                            
  Security                                                
  Requirements                                            

  B. The Lancaster Other                                2 present
  Access Control                                          
  Protocol                                                

  C. Our Access    Other                                2 present
  Control Protocol                                        

  D. Security      Other                                2 present
  Analysis of Our                                         
  Protocol                                                

  E. Performance   Results                              2 present
  Evaluation of                                           
  Our Protocol                                            

  IV\. Conclusions Conclusion                           1 present

  References       References                           1 present

  ---              Discussion                           1 absent
  ------------------------------------------------------------------------

Agreed pilot decisions: - `Related Work` is `Literature Review`. - The
main technical protocol section is `Other`, not automatically
`Methodology`. - `Performance Evaluation` is `Results` because it
reports comparisons and measured performance. - `Security Analysis` is
not automatically a separate `Discussion`. - `Discussion` is absent
because there is no distinct Discussion heading. - The absence of a
Methodology heading is not automatically a missing required section
until the team defines which categories are required for which paper
types.

These are pilot decisions, not universal rules for all scientific
papers.


------------------------------------------------------------------------
