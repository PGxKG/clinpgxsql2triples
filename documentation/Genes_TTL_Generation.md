# Genes TTL Generation 

Detailed documentation for the generation of the TTL file related to Genes in ClinPGx (formerly PharmGKB). The tables used 
are the ``genes`` table and the related ``genes_*`` tables from the database built by 
[clinpgx2sql](https://github.com/PGxKG/clinpgx2sql).

## Fields from SQL that are not added in TTL

* ``is_vip`` from ``genes`` table (all genes are marked as VIP)

## Composition of the TTL file

### Preamble

At the beginning of the file, all metadata will be described:

```
<http://bio2rdf.org/pharmgkb_vocabulary:Gene> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://www.w3.org/2002/07/owl#Class>.
<http://bio2rdf.org/pharmgkb_vocabulary:Gene> <http://purl.org/dc/terms/identifier> "pharmgkb_vocabulary:Gene"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb_vocabulary:Gene> <http://bio2rdf.org/bio2rdf_vocabulary:namespace> "pharmgkb_vocabulary"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb_vocabulary:Gene> <http://bio2rdf.org/bio2rdf_vocabulary:identifier> "Gene"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb_vocabulary:Gene> <http://bio2rdf.org/bio2rdf_vocabulary:uri> "http://bio2rdf.org/pharmgkb_vocabulary:Gene"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb_vocabulary:Gene> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://bio2rdf.org/pharmgkb_vocabulary:Resource>.
<http://bio2rdf.org/pharmgkb_vocabulary:Gene> <http://rdfs.org/ns/void#inDataset> <http://bio2rdf.org/pharmgkb_resource:bio2rdf.dataset.pharmgkb.R4>.
<http://bio2rdf.org/pharmgkb_vocabulary:Gene> <http://www.w3.org/2000/01/rdf-schema#label> "PharmGKB Gene [pharmgkb_vocabulary:Gene]"@en.
<http://bio2rdf.org/pharmgkb_vocabulary:Gene> <http://purl.org/dc/terms/title> "PharmGKB Gene"@en.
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

* has-variant-annotation
* symbol
* name
* cpic-dosing-guideline
* chromosome
* chromosome-start-grch37
* chromosome-end-grch37
* chromosome-start-grch38
* chromosome-end-grch38
* alternate-symbol
* alternate-name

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

### Cross references sources definition

#### Cross references sources declared

| Cross references source in PharmGKB | x-ref predicate used | Source ID | Mapping predicate |
|-------------------------------------|----------------------|-----------|-------------------|
| NCBI Gene | x-ncbigene | ncbigene | owl:sameAs |
| ALFRED | x-alfred | alfred | |
| Comparative Toxicogenomics Database | x-ctd | ctd | owl:sameAs |
| GO | x-go | go | rdf:type |
| Ensembl | x-ensembl | ensembl | |
| GenAtlas | x-genatlas | genatlas | |
| GenBank | x-genbank | genbank | |
| GeneCard | x-genecards | genecards | |
| HGNC | x-hgnc | hgnc | |
| HuGE | x-huge | huge | |
| HumanCyc Gene | x-humancyc | humancyc | |
| ModBase | x-modbase | modbase | |
| MutDB | x-mutdb | mutdb | |
| OMIM | x-omim | omim | |
| RefSeq DNA | x-refseq | refseq | |
| RefSeq Protein | x-refseq | refseq | |
| RefSeq RNA | x-refseq | refseq | |
| UCSC Genome Browser | x-refseq | refseq | |
| UniProtKB | x-uniprot | uniprot | |
| IUPHAR Receptor | x-iupharreceptor | iuphar.receptor | |
| PharmVar Gene | x-pharmvar | pharmvar | |
| URL | x-webresource | | |

Every other cross references source will not be added to the file.

#### Declaration

For a cross references source with X-REF-PRED and SOURCE-ID, the following triples are generated:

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

### Genes data

Each gene is described with the following information:
* ID: PharmGKB ID for the gene
* HAS_VARIANT_ANNOTATION: boolean
* HAS_CPIC_DOSING_GUIDELINES: boolean
* CHROMOSOME
* CHROMOSOME_START_GRCH37: position on GRCh37
* CHROMOSOME_STOP_GRCH37: position on GRCh37
* CHROMOSOME_START_GRCH38: position on GRCh38
* CHROMOSOME_STOP_GRCH38: position on GRCh38
* NAME
* SYMBOL

Resulting in the following triples being generated:

```
<http://bio2rdf.org/pharmgkb:ID> <http://purl.org/dc/terms/identifier> "pharmgkb:ID"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/bio2rdf_vocabulary:namespace> "pharmgkb"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/bio2rdf_vocabulary:identifier> "ID"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/bio2rdf_vocabulary:uri> "http://bio2rdf.org/pharmgkb:ID"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb:ID> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://bio2rdf.org/pharmgkb_vocabulary:Resource>.
<http://bio2rdf.org/pharmgkb:ID> <http://rdfs.org/ns/void#inDataset> <http://bio2rdf.org/pharmgkb_resource:bio2rdf.dataset.pharmgkb.R4>.
<http://bio2rdf.org/pharmgkb:ID> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://bio2rdf.org/pharmgkb_vocabulary:Gene>.
<http://bio2rdf.org/pharmgkb:ID> <http://www.w3.org/2000/01/rdf-schema#seeAlso> <http://pharmgkb.org/gene/ID>.
<http://bio2rdf.org/pharmgkb:ID> <http://www.w3.org/2000/01/rdf-schema#seeAlso> <http://www4.wiwiss.fu-berlin.de/diseasome/resource/genes/ID>.
<http://bio2rdf.org/pharmgkb:ID> <http://www.w3.org/2000/01/rdf-schema#seeAlso> <http://dbpedia.org/resource/ID>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:has-variant-annotation> "HAS_VARIANT_ANNOTATION"^^<http://www.w3.org/2001/XMLSchema#boolean>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:cpic-dosing-guideline> "HAS_CPIC_DOSING_GUIDELINES"^^<http://www.w3.org/2001/XMLSchema#boolean>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:chromosome-start-grch37> "CHROMOSOME_START_GRCH37"^^<http://www.w3.org/2001/XMLSchema#integer>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:chromosome-end-grch37> "CHROMOSOME_STOP_GRCH37"^^<http://www.w3.org/2001/XMLSchema#integer>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:chromosome-start-grch38> "CHROMOSOME_START_GRCH38"^^<http://www.w3.org/2001/XMLSchema#integer>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:chromosome-end-grch38> "CHROMOSOME_STOP_GRCH38"^^<http://www.w3.org/2001/XMLSchema#integer>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:chromosome> "CHROMOSOME"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb:ID> <http://www.w3.org/2000/01/rdf-schema#label> "NAME [pharmgkb:ID]"@en.
<http://bio2rdf.org/pharmgkb:ID> <http://purl.org/dc/terms/title> "NAME"@en.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:name> "NAME"^^<http://www.w3.org/2001/XMLSchema#string>.
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:symbol> "SYMBOL"^^<http://www.w3.org/2001/XMLSchema#string>.
```

The triples for the chromosome and the positions are only generated if the value is not empty.

A gene (ID) can have multiple alternate names. For each alternate name ALTERNATE_NAME different from NAME, the following 
triple is generated:

```
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:alternate-name> "ALTERNATE_NAME"^^<http://www.w3.org/2001/XMLSchema#string>.
```

A gene (ID) can have multiple alternate symbols. For each alternate symbol ALTERNATE_SYMBOL different from SYMBOL, the 
following triple is generated:

```
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:alternate-symbol> "ALTERNATE_SYMBOL"^^<http://www.w3.org/2001/XMLSchema#string>.
```

A gene (ID) can be associated with multiple IDs from cross references sources. Only declared cross references sources are 
considered. If another source appears, a runtime warning will be raised. For each ID from a cross references source CSS
using the X-REF predicate, the following triples will be generated:

_For Web Resources_:

(EXT_ID is usually the URL)

```
<http://bio2rdf.org/pharmgkb:ID> <http://bio2rdf.org/pharmgkb_vocabulary:x-webresource> <EXT_ID>.
```

_For all others_:

(HGNC IDs are given as ``HGNC:100``. The ``HGNC:`` prefix is removed from EXT_ID)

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
