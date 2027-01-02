# Drugs TTL Generation 

Detailed documentation for the generation of the TTL file related to Drugs in ClinPGx (formerly PharmGKB). The tables used 
are the ``chemicals`` table and the related ``chemicals_*`` tables from the database built by 
[clinpgx2sql](https://github.com/PGxKG/clinpgx2sql).

The ``chemicals`` table is used instead of the ``drugs`` table because it contains all the drugs, as well as other chemicals 
(e.g., metabolites, biological intermediates, ions) that can be involved in ClinPGx annotations. As a consequence, all chemicals 
are typed as ``pharmgkb_vocabulary:Drug``. Their types in ClinPGx (e.g., "Drug", "Metabolite") are available with the 
``drug_class`` predicate.

## Fields from SQL that are not added in TTL

* ``vip_count`` from ``chemicals`` table (not available in ClinPGx)

## Composition of the TTL file

### Preamble

At the beginning of the file, all metadata is described:

```
<http://bio2rdf.org/pharmgkb_vocabulary:Drug> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://www.w3.org/2002/07/owl#Class>.
<http://bio2rdf.org/pharmgkb_vocabulary:Drug> <http://purl.org/dc/terms/identifier> "pharmgkb_vocabulary:Drug"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb_vocabulary:Drug> <http://bio2rdf.org/bio2rdf_vocabulary:namespace> "pharmgkb_vocabulary"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb_vocabulary:Drug> <http://bio2rdf.org/bio2rdf_vocabulary:identifier> "Drug"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb_vocabulary:Drug> <http://bio2rdf.org/bio2rdf_vocabulary:uri> "http://bio2rdf.org/pharmgkb_vocabulary:Drug"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb_vocabulary:Drug> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://bio2rdf.org/pharmgkb_vocabulary:Resource>.
<http://bio2rdf.org/pharmgkb_vocabulary:Drug> <http://rdfs.org/ns/void#inDataset> <http://bio2rdf.org/pharmgkb_resource:bio2rdf.dataset.pharmgkb.R4>.
<http://bio2rdf.org/pharmgkb_vocabulary:Drug> <http://www.w3.org/2000/01/rdf-schema#label> "PharmGKB Drug [pharmgkb_vocabulary:Drug]"@en.
<http://bio2rdf.org/pharmgkb_vocabulary:Drug> <http://purl.org/dc/terms/title> "PharmGKB Drug"@en.
<http://bio2rdf.org/bio2rdf_vocabulary:namespace> <http://www.w3.org/2000/01/rdf-schema#label> "Bio2RDF namespace".
<http://bio2rdf.org/bio2rdf_vocabulary:namespace> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://www.w3.org/2002/07/owl#DatatypeProperty>.
<http://bio2rdf.org/bio2rdf_vocabulary:identifier> <http://www.w3.org/2000/01/rdf-schema#label> "Bio2RDF identifier".
<http://bio2rdf.org/bio2rdf_vocabulary:identifier> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://www.w3.org/2002/07/owl#DatatypeProperty>.
<http://bio2rdf.org/bio2rdf_vocabulary:uri> <http://www.w3.org/2000/01/rdf-schema#label> "Bio2RDF uri".
<http://bio2rdf.org/bio2rdf_vocabulary:uri> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://www.w3.org/2002/07/owl#DatatypeProperty>.
<http://bio2rdf.org/bio2rdf_vocabulary:x-identifiers.org> <http://www.w3.org/2000/01/rdf-schema#label> "identifiers.org URI".
<http://bio2rdf.org/bio2rdf_vocabulary:x-identifiers.org> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://www.w3.org/2002/07/owl#ObjectProperty>.
<http://bio2rdf.org/pharmgkb_vocabulary:Resource> <http://www.w3.org/2000/01/rdf-schema#label> "pharmgkb resource [pharmgkb_vocabulary:Resource]".
<http://bio2rdf.org/pharmgkb_vocabulary:Resource> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://www.w3.org/2000/01/rdf-schema#Resource>.
```

### Specific predicates definition

#### Predicates declared

* generic_name
* drug_class
* trade_name
* brand_mixture
* smiles
* inchi
* dosing_guidelines
* clinical_annotation_count
* variant_annotation_count
* pathway_count
* top_clinical_annotation_level
* top_fda_label_testing_level
* top_any_drug_label_testing_level
* label_has_dosing_info
* top_cpic_pairs_level
* fda_label_has_prescribing_info
* in_fda_pgx_association_sections
* dosing_guideline_source

#### Predicate declaration

For a predicate PREDICATE, the following triples are generated:

```
<http://bio2rdf.org/pharmgkb_vocabulary:PREDICATE> <http://purl.org/dc/terms/identifier> "pharmgkb_vocabulary:PREDICATE"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb_vocabulary:PREDICATE> <http://bio2rdf.org/bio2rdf_vocabulary:namespace> "pharmgkb_vocabulary"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb_vocabulary:PREDICATE> <http://bio2rdf.org/bio2rdf_vocabulary:identifier> "PREDICATE"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb_vocabulary:PREDICATE> <http://bio2rdf.org/bio2rdf_vocabulary:uri> "http://bio2rdf.org/pharmgkb_vocabulary:PREDICATE"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb_vocabulary:PREDICATE> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://bio2rdf.org/pharmgkb_vocabulary:Resource>.
<http://bio2rdf.org/pharmgkb_vocabulary:PREDICATE> <http://rdfs.org/ns/void#inDataset> <http://bio2rdf.org/pharmgkb_resource:bio2rdf.dataset.pharmgkb.R4>.
<http://bio2rdf.org/pharmgkb_vocabulary:PREDICATE> <http://www.w3.org/2000/01/rdf-schema#label> "PREDICATE [pharmgkb_vocabulary:PREDICATE]"@en.
<http://bio2rdf.org/pharmgkb_vocabulary:PREDICATE> <http://purl.org/dc/terms/title> "PREDICATE"@en.
<http://bio2rdf.org/pharmgkb_vocabulary:PREDICATE> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://www.w3.org/2002/07/owl#DatatypeProperty>.
```

### External vocabularies & cross references sources definition

#### External vocabularies declared

| External vocabulary in PharmGKB | x-ref predicate used | Vocabulary ID | Mapping predicate | Comments |
|---------------------------------|----------------------|---------------|-------------------|----------|
| ATC | x-atc | atc | rdf:type | |
| UMLS | x-umls | umls | rdf:type | Not in the original .nq files of PharmGKB. Not sure for the identifier term, namespace, etc. |
| MedDRA | x-meddra | meddra | | Not in the original .nq files of PharmGKB. Not sure for the identifier term, namespace, etc. |
| MeSH | x-mesh | mesh | rdf:type | Not in the original .nq files of PharmGKB. Not sure for the identifier term, namespace, etc. |
| NDF-RT | x-ndfrt | ndfrt | rdf:type | Not in the original .nq files of PharmGKB. Not sure for the identifier term, namespace, etc. |
| SnoMed CT | x-snomedct | snomedct  | rdf:type | Not in the original .nq files of PharmGKB. Not sure for the identifier term, namespace, etc. |
| RxNorm | x-rxnorm | rxnorm | rdf:type | Not in the original .nq files of PharmGKB. Not sure for the identifier term, namespace, etc. |

Every other external vocabulary will not be added to the file.

#### Cross references declared

| Cross references source in PharmGKB | x-ref predicate used | Source ID | Mapping predicate |
|-------------------------------------|----------------------|-----------|-------------------|
| PubChem Compound | x-pubchemcompound | pubchem.compound | |
| DrugBank | x-drugbank | drugbank | owl:sameAs |
| PDB | x-pdb | pdb | |
| BindingDB | x-bindingdb | bindingdb | |
| ChemSpider | x-chemspider | chemspider | |
| KEGG Compound | x-kegg | kegg | |
| KEGG Drug | x-kegg | kegg | owl:sameAs |
| PubChem Substance | x-pubchemsubstance | pubchem.substance | |
| Therapeutic Targets Database | x-ttd | ttd | |
| URL | x-webresource | | |
| ClinicalTrials.gov | x-clinicaltrials | clinicaltrials | |
| Drugs Product Database (DPD) | x-dpd | dpd | |
| FDA Drug Label at DailyMed | x-dailymed | dailymed | |
| GenBank | x-genbank | genbank | |
| NDC | x-ndc | ndc | |
| UniProt | x-uniprot | uniprot | |
| ChEBI | x-chebi | chebi | rdf:type |
| IUPHAR Ligand | x-iupharligand | iuphar.ligand | |
| PDB Ligand | x-het | ccd | |
| Chemical Abstracts Service | x-cas | cas | |
| ChEMBL | x-chembl | chembl.compound | |
| HMDB | x-hmdb | hmdb | |

Every other cross references source will not be added to the file.

#### Declaration

For an external vocabulary or a cross references source with X-REF-PRED and SOURCE-ID, the following triples are generated:

```
<http://bio2rdf.org/pharmgkb_vocabulary:X-REF-PRED> <http://purl.org/dc/terms/identifier> "pharmgkb_vocabulary:X-REF-PRED"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb_vocabulary:X-REF-PRED> <http://bio2rdf.org/bio2rdf_vocabulary:namespace> "pharmgkb_vocabulary"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb_vocabulary:X-REF-PRED> <http://bio2rdf.org/bio2rdf_vocabulary:identifier> "X-REF-PRED"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb_vocabulary:X-REF-PRED> <http://bio2rdf.org/bio2rdf_vocabulary:uri> "http://bio2rdf.org/pharmgkb_vocabulary:X-REF-PRED"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb_vocabulary:X-REF-PRED> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://bio2rdf.org/pharmgkb_vocabulary:Resource>.
<http://bio2rdf.org/pharmgkb_vocabulary:X-REF-PRED> <http://rdfs.org/ns/void#inDataset> <http://bio2rdf.org/pharmgkb_resource:bio2rdf.dataset.pharmgkb.R4>.
<http://bio2rdf.org/pharmgkb_vocabulary:X-REF-PRED> <http://www.w3.org/2000/01/rdf-schema#label> "x SOURCE-ID [pharmgkb_vocabulary:X-REF-PRED]"@en.
<http://bio2rdf.org/pharmgkb_vocabulary:X-REF-PRED> <http://purl.org/dc/terms/title> "x SOURCE-ID"@en.
<http://bio2rdf.org/pharmgkb_vocabulary:X-REF-PRED> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://www.w3.org/2002/07/owl#ObjectProperty>.
```

The predicate used for the links back to PharmGKB is also declared (except for Web Resource, as there are no such links):

```
<http://bio2rdf.org/SOURCE-ID_vocabulary:x-pharmgkb> <http://www.w3.org/2000/01/rdf-schema#label> "x pharmgkb [SOURCE-ID_vocabulary:x-pharmgkb]"@en.
<http://bio2rdf.org/SOURCE-ID_vocabulary:x-pharmgkb> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://www.w3.org/2002/07/owl#ObjectProperty>.
```

### Drugs data

Each drug is described with the following information:
* ID : PharmGKB id for the drug, for instance "PA165820585"
* NAME : for instance "1,7-dimethylxanthine" (quotes and backslashes are escaped)

Resulting in the following triples being generated:

```
<http://bio2rdf.org/pharmgkb:ID> <http://purl.org/dc/terms/identifier> "pharmgkb:ID"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/bio2rdf_vocabulary:namespace> "pharmgkb"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/bio2rdf_vocabulary:identifier> "ID"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/bio2rdf_vocabulary:uri> "http://bio2rdf.org/pharmgkb:ID"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb:ID> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://bio2rdf.org/pharmgkb_vocabulary:Resource>.
<http://bio2rdf.org/pharmgkb:ID> <http://rdfs.org/ns/void#inDataset> <http://bio2rdf.org/pharmgkb_resource:bio2rdf.dataset.pharmgkb.R4>.
<http://bio2rdf.org/pharmgkb:ID> <http://www.w3.org/2000/01/rdf-schema#label> "NAME [pharmgkb:ID]"@en.
<http://bio2rdf.org/pharmgkb:ID> <http://purl.org/dc/terms/title> "NAME"@en.
<http://bio2rdf.org/pharmgkb:ID> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://bio2rdf.org/pharmgkb_vocabulary:Drug>.
```

A drug can have a SMILES and an InChI. If they are available (SMILES, INCHI), the following triples are generated 
(backslashes in SMILES are escaped):

```
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:smiles> "SMILES"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:inchi> "INCHI"^^<http://www.w3.org/2001/XMLSchema#string>.
```

A drug also has information about its guidelines, annotations, and labels. The following triples are generated if the value
is neither empty nor ``NULL`` (``dosing_guidelines``, ``label_has_dosing_info``, and ``fda_label_has_prescribing_info`` are "true" or "false"):

```
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:dosing_guidelines> "DOSING_GUIDELINES"^^<http://www.w3.org/2001/XMLSchema#boolean>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:clinical_annotation_count> "CLINICAL_ANNOTATION_COUNT"^^<http://www.w3.org/2001/XMLSchema#integer>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:variant_annotation_count> "VARIANT_ANNOTATION_COUNT"^^<http://www.w3.org/2001/XMLSchema#integer>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:pathway_count> "PATHWAY_COUNT"^^<http://www.w3.org/2001/XMLSchema#integer>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:top_clinical_annotation_level> "TOP_CLINICAL_ANNOTATION_LEVEL"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:top_fda_label_testing_level> "TOP_FDA_LABEL_TESTING_LEVEL"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:top_any_drug_label_testing_level> "TOP_ANY_DRUG_LABEL_TESTING_LEVEL"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:label_has_dosing_info> "LABEL_HAS_DOSING_INFO"^^<http://www.w3.org/2001/XMLSchema#boolean>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:top_cpic_pairs_level> "TOP_CPIC_PAIRS_LEVEL"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:fda_label_has_prescribing_info> "FDA_LABEL_HAS_PRESCRIBING_INFO"^^<http://www.w3.org/2001/XMLSchema#boolean>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:in_fda_pgx_association_sections> "IN_FDA_PGX_ASSOCIATION_SECTIONS"^^<http://www.w3.org/2001/XMLSchema#string>.
```

A drug can have multiple dosing guideline sources. For each one (DOSING_GUIDELINE_SOURCE), the following triple is generated:

```
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:dosing_guideline_source> "DOSING_GUIDELINE_SOURCE"^^<http://www.w3.org/2001/XMLSchema#string>.
```

A drug can have multiple generic names. For each one (GENERIC_NAME), the following triple is generated:

```
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:generic_name> "GENERIC_NAME"^^<http://www.w3.org/2001/XMLSchema#string>.
```


A drug can have multiple trade names. For each one (TRADE_NAME), the following triple is generated:

```
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:trade_name> "TRADE_NAME"^^<http://www.w3.org/2001/XMLSchema#string>.
```

A drug can have multiple brand mixtures. For each one (BRAND_MIXTURE), the following triple is generated:

```
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:brand_mixture> "BRAND_MIXTURE"^^<http://www.w3.org/2001/XMLSchema#string>.
```

A drug can have multiple types. For each one (TYPE), the following triple is generated:

```
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:drug_class> "TYPE"^^<http://www.w3.org/2001/XMLSchema#string>.
```

A drug (ID) can be associated with multiple IDs from external vocabularies. Only declared vocabularies are considered. If other 
vocabularies appears, a runtime warning will be raised. For each EXT_ID in an external vocabulary VOC using the X-REF predicate, 
the following triples will be generated:

```
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:X-REF> <http://bio2rdf.org/VOC:EXT_ID>.
<http://bio2rdf.org/VOC:EXT_ID> <http://bio2rdf.org/VOC_vocabulary:x-pharmgkb> <http://bio2rdf.org/pharmgkb:ID>.
<http://bio2rdf.org/VOC:EXT_ID> <http://purl.org/dc/terms/identifier> "VOC:EXT_ID"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/VOC:EXT_ID> <http://bio2rdf.org/bio2rdf_vocabulary:namespace> "VOC"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/VOC:EXT_ID> <http://bio2rdf.org/bio2rdf_vocabulary:identifier> "EXT_ID"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/VOC:EXT_ID> <http://bio2rdf.org/bio2rdf_vocabulary:uri> "http://bio2rdf.org/VOC:EXT_ID"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/VOC:EXT_ID> <http://bio2rdf.org/bio2rdf_vocabulary:x-identifiers.org> <http://identifiers.org/VOC/EXT_ID>.
<http://bio2rdf.org/VOC:EXT_ID> <http://www.w3.org/2002/07/owl#sameAs> <http://identifiers.org/VOC/EXT_ID>.
<http://identifiers.org/VOC/EXT_ID> <http://www.w3.org/2002/07/owl#sameAs> <http://bio2rdf.org/VOC:EXT_ID>.
<http://bio2rdf.org/VOC:EXT_ID> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://bio2rdf.org/VOC_vocabulary:Resource>.
```

If the mapping predicate associated with an external vocabulary is ``rdf:type``, the following triples are generated:

```
<http://bio2rdf.org/pharmgkb:ID> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://bio2rdf.org/VOC:EXT_ID>.
```

A drug (ID) can be associated with multiple IDs from cross references sources. Only declared cross references sources are 
considered. If another source appears, a runtime warning will be raised. For each ID from a cross references source CSS
using the X-REF predicate, the following triples will be generated:

_For Web Resources_:

(EXT_ID is usually the URL)

```
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:x-webresource> <EXT_ID>.
```

_For all others_:

(ChEBI IDs are given as ``CHEBI:17549``. The ``CHEBI:`` prefix is removed from EXT_ID everywhere except in the
``http://identifiers.org/CSS/EXT_ID`` URIs)

```
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:X-REF> <http://bio2rdf.org/CSS:EXT_ID>.
<http://bio2rdf.org/CSS:EXT_ID> <http://bio2rdf.org/CSS_vocabulary:x-pharmgkb> <http://bio2rdf.org/pharmgkb:ID>.
<http://bio2rdf.org/CSS:EXT_ID> <http://purl.org/dc/terms/identifier> "CSS:EXT_ID"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/CSS:EXT_ID> <http://bio2rdf.org/bio2rdf_vocabulary:namespace> "CSS"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/CSS:EXT_ID> <http://bio2rdf.org/bio2rdf_vocabulary:identifier> "EXT_ID"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/CSS:EXT_ID> <http://bio2rdf.org/bio2rdf_vocabulary:uri> "http://bio2rdf.org/CSS:EXT_ID"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/CSS:EXT_ID> <http://bio2rdf.org/bio2rdf_vocabulary:x-identifiers.org> <http://identifiers.org/CSS/EXT_ID>.
<http://bio2rdf.org/CSS:EXT_ID> <http://www.w3.org/2002/07/owl#sameAs> <http://identifiers.org/CSS/EXT_ID>.
<http://identifiers.org/CSS/EXT_ID> <http://www.w3.org/2002/07/owl#sameAs> <http://bio2rdf.org/CSS:EXT_ID>.
<http://bio2rdf.org/CSS:EXT_ID> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://bio2rdf.org/CSS_vocabulary:Resource>.
```

If the mapping predicate associated to the cross-reference source is ``owl:sameAs`` the following triples are generated:

```
<http://bio2rdf.org/pharmgkb:ID> <http://www.w3.org/2002/07/owl#sameAs> <http://bio2rdf.org/CSS:EXT_ID>.
<http://bio2rdf.org/CSS:EXT_ID> <http://www.w3.org/2002/07/owl#sameAs> <http://bio2rdf.org/pharmgkb:ID>.
<http://bio2rdf.org/pharmgkb:ID> <http://www.w3.org/2002/07/owl#sameAs> <http://identifiers.org/CSS/EXT_ID>.
<http://identifiers.org/CSS/EXT_ID> <http://www.w3.org/2002/07/owl#sameAs> <http://bio2rdf.org/pharmgkb:ID>.
```

If the mapping predicate associated to the cross-reference source is ``rdf:type`` the following triples are generated: 

```
<http://bio2rdf.org/pharmgkb:ID> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://bio2rdf.org/VOC:EXT_ID>.
```

