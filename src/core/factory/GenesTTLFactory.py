import tqdm

from core.factory.AbstractTTLFactory import AbstractTTLFactory

__author__ = "Pierre Monnin"


class GenesTTLFactory(AbstractTTLFactory):
    _cross_references_sources = {
        'NCBI Gene': {
            'voc_x_predicate': 'x-ncbigene',
            'voc_id': 'ncbigene',
            'write_definition': True,
            'mapping_predicate': 'owl:sameAs',
            'mapping_condition': ''
        },
        'ALFRED': {
            'voc_x_predicate': 'x-alfred',
            'voc_id': 'alfred',
            'write_definition': True,
            'mapping_predicate': '',
            'mapping_condition': ''
        },
        'Comparative Toxicogenomics Database': {
            'voc_x_predicate': 'x-ctd',
            'voc_id': 'ctd',
            'write_definition': True,
            'mapping_predicate': 'owl:sameAs',
            'mapping_condition': ''
        },
        'GO': {
            'voc_x_predicate': 'x-go',
            'voc_id': 'go',
            'write_definition': True,
            'mapping_predicate': 'rdf:type',
            'mapping_condition': ''
        },
        'Ensembl': {
            'voc_x_predicate': 'x-ensembl',
            'voc_id': 'ensembl',
            'write_definition': True,
            'mapping_predicate': '',
            'mapping_condition': ''
        },
        'GenAtlas': {
            'voc_x_predicate': 'x-genatlas',
            'voc_id': 'genatlas',
            'write_definition': True,
            'mapping_predicate': '',
            'mapping_condition': ''
        },
        'GenBank': {
            'voc_x_predicate': 'x-genbank',
            'voc_id': 'genbank',
            'write_definition': True,
            'mapping_predicate': '',
            'mapping_condition': ''
        },
        'GeneCard': {
            'voc_x_predicate': 'x-genecards',
            'voc_id': 'genecards',
            'write_definition': True,
            'mapping_predicate': '',
            'mapping_condition': ''
        },
        'HGNC': {
            'voc_x_predicate': 'x-hgnc',
            'voc_id': 'hgnc',
            'write_definition': True,
            'mapping_predicate': '',
            'mapping_condition': ''
        },
        'HuGE': {
            'voc_x_predicate': 'x-huge',
            'voc_id': 'huge',
            'write_definition': True,
            'mapping_predicate': '',
            'mapping_condition': ''
        },
        'HumanCyc Gene': {
            'voc_x_predicate': 'x-humancyc',
            'voc_id': 'humancyc',
            'write_definition': True,
            'mapping_predicate': '',
            'mapping_condition': ''
        },
        'ModBase': {
            'voc_x_predicate': 'x-modbase',
            'voc_id': 'modbase',
            'write_definition': True,
            'mapping_predicate': '',
            'mapping_condition': ''
        },
        'MutDB': {
            'voc_x_predicate': 'x-mutdb',
            'voc_id': 'mutdb',
            'write_definition': True,
            'mapping_predicate': '',
            'mapping_condition': ''
        },
        'OMIM': {
            'voc_x_predicate': 'x-omim',
            'voc_id': 'omim',
            'write_definition': True,
            'mapping_predicate': '',
            'mapping_condition': ''
        },
        'RefSeq DNA': {
            'voc_x_predicate': 'x-refseq',
            'voc_id': 'refseq',
            'write_definition': True,
            'mapping_predicate': '',
            'mapping_condition': ''
        },
        'RefSeq Protein': {
            'voc_x_predicate': 'x-refseq',
            'voc_id': 'refseq',
            'write_definition': False,
            'mapping_predicate': '',
            'mapping_condition': ''
        },
        'RefSeq RNA': {
            'voc_x_predicate': 'x-refseq',
            'voc_id': 'refseq',
            'write_definition': False,
            'mapping_predicate': '',
            'mapping_condition': ''
        },
        'UCSC Genome Browser': {
            'voc_x_predicate': 'x-refseq',
            'voc_id': 'refseq',
            'write_definition': False,
            'mapping_predicate': '',
            'mapping_condition': ''
        },
        'UniProtKB': {
            'voc_x_predicate': 'x-uniprot',
            'voc_id': 'uniprot',
            'write_definition': True,
            'mapping_predicate': '',
            'mapping_condition': ''
        },
        'IUPHAR Receptor': {
            'voc_x_predicate': 'x-iupharreceptor',
            'voc_id': 'iuphar.receptor',
            'write_definition': True,
            'mapping_predicate': '',
            'mapping_condition': ''
        },
        'URL': {
            'voc_x_predicate': 'x-webresource',
            'voc_id': '',
            'write_definition': False,
            'mapping_predicate': '',
            'mapping_condition': ''
        }
    }

    _predicates = [
        "has-variant-annotation",
        "symbol",
        "name",
        "cpic-dosing-guideline",
        "chromosome",
        "chromosome-start-grch37",
        "chromosome-end-grch37",
        "chromosome-start-grch38",
        "chromosome-end-grch38",
        "alternate-symbol",
        "alternate-name"
    ]

    def __init__(self, db_path, ttl_path):
        AbstractTTLFactory.__init__(self, db_path, ttl_path)

    def generate_ttl(self, logger):
        self._write_preamble()
        self._write_predicates_declarations()
        self._write_cross_references_predicates_definitions()

        self._write_genes(logger)

        self._close()

    def _write_preamble(self):
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:Gene>",
                           "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                           "<http://www.w3.org/2002/07/owl#Class>")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:Gene>",
                           "<http://purl.org/dc/terms/identifier>",
                           "\"pharmgkb_vocabulary:Gene\"^^<http://www.w3.org/2001/XMLSchema#string>")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:Gene>",
                           "<http://bio2rdf.org/bio2rdf_vocabulary:namespace>",
                           "\"pharmgkb_vocabulary\"^^<http://www.w3.org/2001/XMLSchema#string>")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:Gene>",
                           "<http://bio2rdf.org/bio2rdf_vocabulary:identifier>",
                           "\"Gene\"^^<http://www.w3.org/2001/XMLSchema#string>")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:Gene>",
                           "<http://bio2rdf.org/bio2rdf_vocabulary:uri>",
                           "\"http://bio2rdf.org/pharmgkb_vocabulary:Gene\"^^<http://www.w3.org/2001/XMLSchema#string>")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:Gene>",
                           "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                           "<http://bio2rdf.org/pharmgkb_vocabulary:Resource>")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:Gene>",
                           "<http://rdfs.org/ns/void#inDataset>",
                           "<http://bio2rdf.org/pharmgkb_resource:bio2rdf.dataset.pharmgkb.R4>")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:Gene>",
                           "<http://www.w3.org/2000/01/rdf-schema#label>",
                           "\"PharmGKB Gene [pharmgkb_vocabulary:Gene]\"@en")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:Gene>",
                           "<http://purl.org/dc/terms/title>",
                           "\"PharmGKB Gene\"@en")
        self._write_triple("<http://bio2rdf.org/bio2rdf_vocabulary:namespace>",
                           "<http://www.w3.org/2000/01/rdf-schema#label>",
                           "\"Bio2RDF namespace\"")
        self._write_triple("<http://bio2rdf.org/bio2rdf_vocabulary:namespace>",
                           "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                           "<http://www.w3.org/2002/07/owl#DatatypeProperty>")
        self._write_triple("<http://bio2rdf.org/bio2rdf_vocabulary:identifier>",
                           "<http://www.w3.org/2000/01/rdf-schema#label>",
                           "\"Bio2RDF identifier\"")
        self._write_triple("<http://bio2rdf.org/bio2rdf_vocabulary:identifier>",
                           "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                           "<http://www.w3.org/2002/07/owl#DatatypeProperty>")
        self._write_triple("<http://bio2rdf.org/bio2rdf_vocabulary:uri>",
                           "<http://www.w3.org/2000/01/rdf-schema#label>",
                           "\"Bio2RDF uri\"")
        self._write_triple("<http://bio2rdf.org/bio2rdf_vocabulary:uri>",
                           "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                           "<http://www.w3.org/2002/07/owl#DatatypeProperty>")
        self._write_triple("<http://bio2rdf.org/bio2rdf_vocabulary:x-identifiers.org>",
                           "<http://www.w3.org/2000/01/rdf-schema#label>",
                           "\"identifiers.org URI\"")
        self._write_triple("<http://bio2rdf.org/bio2rdf_vocabulary:x-identifiers.org>",
                           "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                           "<http://www.w3.org/2002/07/owl#ObjectProperty>")
        self._write_triple("<http://bio2rdf.org/bio2rdf_vocabulary:x-provider-uri>",
                           "<http://www.w3.org/2000/01/rdf-schema#label>",
                           "\"Provider URI\"")
        self._write_triple("<http://bio2rdf.org/bio2rdf_vocabulary:x-provider-uri>",
                           "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                           "<http://www.w3.org/2002/07/owl#ObjectProperty>")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:Resource>",
                           "<http://www.w3.org/2000/01/rdf-schema#label>",
                           "\"pharmgkb resource [pharmgkb_vocabulary:Resource]\"")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:Resource>",
                           "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                           "<http://www.w3.org/2000/01/rdf-schema#Resource>")

    def _write_predicates_declarations(self):
        for predicate_name in GenesTTLFactory._predicates:
            self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:" + predicate_name + ">",
                               "<http://bio2rdf.org/bio2rdf_vocabulary:namespace>",
                               "\"pharmgkb_vocabulary\"^^<http://www.w3.org/2001/XMLSchema#string>")
            self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:" + predicate_name + ">",
                               "<http://bio2rdf.org/bio2rdf_vocabulary:identifier>",
                               "\"" + predicate_name + "\"^^<http://www.w3.org/2001/XMLSchema#string>")
            self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:" + predicate_name + ">",
                               "<http://bio2rdf.org/bio2rdf_vocabulary:uri>",
                               "\"http://bio2rdf.org/pharmgkb_vocabulary:" + predicate_name +
                               "\"^^<http://www.w3.org/2001/XMLSchema#string>")
            self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:" + predicate_name + ">",
                               "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                               "<http://bio2rdf.org/pharmgkb_vocabulary:Resource>")
            self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:" + predicate_name + ">",
                               "<http://rdfs.org/ns/void#inDataset>",
                               "<http://bio2rdf.org/pharmgkb_resource:bio2rdf.dataset.pharmgkb.R4>")
            self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:" + predicate_name + ">",
                               "<http://www.w3.org/2000/01/rdf-schema#label>",
                               "\"" + predicate_name + " [pharmgkb_vocabulary:" + predicate_name + "]\"@en")
            self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:" + predicate_name + ">",
                               "<http://purl.org/dc/terms/title>",
                               "\"" + predicate_name + "\"@en")
            self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:" + predicate_name + ">",
                               "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                               "<http://www.w3.org/2002/07/owl#DatatypeProperty>")

    def _write_genes(self, logger):
        rows_genes = self._query_db('SELECT DISTINCT pharmgkb_id, has_variant_annotation, ' +
                                    'has_cpic_dosing_guidelines, chromosome, chromosomal_start_grch37, ' +
                                    'chromosomal_stop_grch37, chromosomal_start_grch38, chromosomal_stop_grch38, ' +
                                    'name, symbol FROM genes')

        unknown_cross_ref_sources = {}
        for r in tqdm.tqdm(rows_genes):
            gene_pharmgkb_id = str(r[0])
            subject = "<http://bio2rdf.org/pharmgkb:" + gene_pharmgkb_id + ">"

            # Writing id, variant annotation, cpic dosing guidelines, chromosome, chromosome start and stop
            self._write_triple(subject,
                               "<http://purl.org/dc/terms/identifier>",
                               "\"pharmgkb:" + gene_pharmgkb_id + "\"^^<http://www.w3.org/2001/XMLSchema#string>")
            self._write_triple(subject,
                               "<http://bio2rdf.org/bio2rdf_vocabulary:namespace>",
                               "\"pharmgkb\"^^<http://www.w3.org/2001/XMLSchema#string>")
            self._write_triple(subject,
                               "<http://bio2rdf.org/bio2rdf_vocabulary:identifier>",
                               "\"" + gene_pharmgkb_id + "\"^^<http://www.w3.org/2001/XMLSchema#string>")
            self._write_triple(subject,
                               "<http://bio2rdf.org/bio2rdf_vocabulary:uri>",
                               "\"http://bio2rdf.org/pharmgkb:" + gene_pharmgkb_id +
                               "\"^^<http://www.w3.org/2001/XMLSchema#string>")
            self._write_triple(subject,
                               "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                               "<http://bio2rdf.org/pharmgkb_vocabulary:Resource>")
            self._write_triple(subject,
                               "<http://rdfs.org/ns/void#inDataset>",
                               "<http://bio2rdf.org/pharmgkb_resource:bio2rdf.dataset.pharmgkb.R4>")
            self._write_triple(subject,
                               "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                               "<http://bio2rdf.org/pharmgkb_vocabulary:Gene>")
            self._write_triple(subject,
                               "<http://www.w3.org/2000/01/rdf-schema#seeAlso>",
                               "<http://pharmgkb.org/gene/" + gene_pharmgkb_id + ">")
            self._write_triple(subject,
                               "<http://www.w3.org/2000/01/rdf-schema#seeAlso>",
                               "<http://www4.wiwiss.fu-berlin.de/diseasome/resource/genes/" + gene_pharmgkb_id + ">")
            self._write_triple(subject,
                               "<http://www.w3.org/2000/01/rdf-schema#seeAlso>",
                               "<http://dbpedia.org/resource/" + gene_pharmgkb_id + ">")
            self._write_triple(subject,
                               "<http://bio2rdf.org/pharmgkb_vocabulary:has-variant-annotation>",
                               "\"" + self._sql_boolean_to_yes_no(r[1]) +
                               "\"^^<http://www.w3.org/2001/XMLSchema#string>")
            self._write_triple(subject,
                               "<http://bio2rdf.org/pharmgkb_vocabulary:cpic-dosing-guideline>",
                               "\"" + self._sql_boolean_to_yes_no(r[2]) +
                               "\"^^<http://www.w3.org/2001/XMLSchema#string>")
            if r[4] != "":
                self._write_triple(subject,
                                   "<http://bio2rdf.org/pharmgkb_vocabulary:chromosome-start-grch37>",
                                   "\"" + str(r[4]) + "\"^^<http://www.w3.org/2001/XMLSchema#integer>")
            if r[5] != "":
                self._write_triple(subject,
                                   "<http://bio2rdf.org/pharmgkb_vocabulary:chromosome-end-grch37>",
                                   "\"" + str(r[5]) + "\"^^<http://www.w3.org/2001/XMLSchema#integer>")
            if r[6] != "":
                self._write_triple(subject,
                                   "<http://bio2rdf.org/pharmgkb_vocabulary:chromosome-start-grch38>",
                                   "\"" + str(r[6]) + "\"^^<http://www.w3.org/2001/XMLSchema#integer>")
            if r[7] != "":
                self._write_triple(subject,
                                   "<http://bio2rdf.org/pharmgkb_vocabulary:chromosome-end-grch38>",
                                   "\"" + str(r[7]) + "\"^^<http://www.w3.org/2001/XMLSchema#integer>")
            if r[3] != "":
                self._write_triple(subject,
                                   "<http://bio2rdf.org/pharmgkb_vocabulary:chromosome>",
                                   "\"" + str(r[3]) + "\"^^<http://www.w3.org/2001/XMLSchema#string>")

            # Writing names
            self._write_triple(subject,
                               "<http://www.w3.org/2000/01/rdf-schema#label>",
                               "\"" + self._escape(r[8]) + " [pharmgkb:" + gene_pharmgkb_id + "]\"@en")
            self._write_triple(subject,
                               "<http://purl.org/dc/terms/title>",
                               "\"" + self._escape(r[8]) + "\"@en")
            self._write_triple(subject,
                               "<http://bio2rdf.org/pharmgkb_vocabulary:name>",
                               "\"" + self._escape(r[8]) + "\"^^<http://www.w3.org/2001/XMLSchema#string>")

            rows_alternate_names = self._query_db('SELECT DISTINCT alternate_name FROM genes_alternate_names ' +
                                                  'WHERE pharmgkb_id = "' + gene_pharmgkb_id + '"')
            for t in rows_alternate_names:
                self._write_triple(subject,
                                   "<http://bio2rdf.org/pharmgkb_vocabulary:alternate-name>",
                                   "\"" + self._escape(t[0]) + "\"^^<http://www.w3.org/2001/XMLSchema#string>")

            # Writing symbols
            self._write_triple(subject,
                               "<http://bio2rdf.org/pharmgkb_vocabulary:symbol>",
                               "\"" + self._escape(r[9]) + "\"^^<http://www.w3.org/2001/XMLSchema#string>")

            rows_alternate_symbols = self._query_db('SELECT DISTINCT alternate_symbol FROM genes_alternate_symbols ' +
                                                    'WHERE pharmgkb_id = "' + gene_pharmgkb_id + '"')
            for t in rows_alternate_symbols:
                self._write_triple(subject,
                                   "<http://bio2rdf.org/pharmgkb_vocabulary:alternate-symbol>",
                                   "\"" + self._escape(t[0]) + "\"^^<http://www.w3.org/2001/XMLSchema#string>")

            # Writing cross references
            rows_cross_references = self._query_db('SELECT DISTINCT cross_reference_source, cross_reference_id ' +
                                                   'FROM genes_cross_references WHERE pharmgkb_id = "' +
                                                   gene_pharmgkb_id + '"')
            for t in rows_cross_references:
                if t[0] not in GenesTTLFactory._cross_references_sources:
                    if t[0] not in unknown_cross_ref_sources:
                        logger.warning(t[0] + " was used as cross reference but unknown. Involved statements " +
                                       "were not imported.")
                        unknown_cross_ref_sources[t[0]] = True
                else:
                    voc_x_predicate = GenesTTLFactory._cross_references_sources[t[0]]['voc_x_predicate']
                    voc_id = GenesTTLFactory._cross_references_sources[t[0]]['voc_id']
                    mapping_predicate = GenesTTLFactory._cross_references_sources[t[0]]['mapping_predicate']
                    id_in_voc = str(t[1])

                    if voc_id != "go":
                        short_id_in_voc = id_in_voc
                    else:
                        short_id_in_voc = id_in_voc.replace("GO:", "")

                    uri_in_voc_subject = "<http://bio2rdf.org/" + voc_id + ":" + short_id_in_voc + ">"

                    if voc_x_predicate == 'x-webresource':
                        self._write_triple(subject,
                                           "<http://bio2rdf.org/pharmgkb_vocabulary:x-webresource>",
                                           "<" + id_in_voc + ">")
                    else:
                        self._write_triple(subject,
                                           "<http://bio2rdf.org/pharmgkb_vocabulary:" + voc_x_predicate + ">",
                                           uri_in_voc_subject)
                        self._write_triple(uri_in_voc_subject,
                                           "<http://bio2rdf.org/" + voc_id + "_vocabulary:x-pharmgkb>",
                                           subject)
                        self._write_triple(uri_in_voc_subject,
                                           "<http://purl.org/dc/terms/identifier>",
                                           "\"" + voc_id + ":" + short_id_in_voc +
                                           "\"^^<http://www.w3.org/2001/XMLSchema#string>")
                        self._write_triple(uri_in_voc_subject,
                                           "<http://bio2rdf.org/bio2rdf_vocabulary:namespace>",
                                           "\"" + voc_id + "\"^^<http://www.w3.org/2001/XMLSchema#string>")
                        self._write_triple(uri_in_voc_subject,
                                           "<http://bio2rdf.org/bio2rdf_vocabulary:identifier>",
                                           "\"" + short_id_in_voc + "\"^^<http://www.w3.org/2001/XMLSchema#string>")
                        self._write_triple(uri_in_voc_subject,
                                           "<http://bio2rdf.org/bio2rdf_vocabulary:uri>",
                                           "\"" + uri_in_voc_subject + "\"^^<http://www.w3.org/2001/XMLSchema#string>")
                        self._write_triple(uri_in_voc_subject,
                                           "<http://bio2rdf.org/bio2rdf_vocabulary:x-identifiers.org>",
                                           "<http://identifiers.org/" + voc_id + "/" + id_in_voc + ">")
                        self._write_triple(uri_in_voc_subject,
                                           "<http://www.w3.org/2002/07/owl#sameAs>",
                                           "<http://identifiers.org/" + voc_id + "/" + id_in_voc + ">")
                        self._write_triple("<http://identifiers.org/" + voc_id + "/" + id_in_voc + ">",
                                           "<http://www.w3.org/2002/07/owl#sameAs>",
                                           uri_in_voc_subject)
                        self._write_triple(uri_in_voc_subject,
                                           "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                                           "<http://bio2rdf.org/" + voc_id + "_vocabulary:Resource>")
                        self._write_triple(uri_in_voc_subject,
                                           "<http://rdfs.org/ns/void#inDataset>",
                                           "<http://bio2rdf.org/pharmgkb_resource:bio2rdf.dataset.pharmgkb.R4>")

                        if mapping_predicate == "owl:sameAs":
                            mapping_allowed = True
                            mapping_condition = GenesTTLFactory._cross_references_sources[t[0]]['mapping_condition']

                            if mapping_condition == 'uniqueness':
                                mapping_allowed = self._check_cross_ref_uniqueness(t[0], t[1])
                                if not mapping_allowed:
                                    logger.warning("Cross-reference toward " + str(t[0]) + " / " + str(t[1]) + " is "
                                                   "not unique. owl:sameAs link was not added for PharmGKB Gene " +
                                                   str(gene_pharmgkb_id))

                            if mapping_allowed:
                                self._write_triple(subject,
                                                   "<http://www.w3.org/2002/07/owl#sameAs>",
                                                   uri_in_voc_subject)
                                self._write_triple(uri_in_voc_subject,
                                                   "<http://www.w3.org/2002/07/owl#sameAs>",
                                                   subject)
                                self._write_triple(subject,
                                                   "<http://www.w3.org/2002/07/owl#sameAs>",
                                                   "<http://identifiers.org/" + voc_id + "/" + id_in_voc + ">")
                                self._write_triple("<http://identifiers.org/" + voc_id + "/" + id_in_voc + ">",
                                                   "<http://www.w3.org/2002/07/owl#sameAs>",
                                                   subject)

                        elif mapping_predicate == "rdf:type":
                            self._write_triple(subject,
                                               "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                                               uri_in_voc_subject)

    def _check_cross_ref_uniqueness(self, cross_reference_source, cross_reference_id):
        rows = self._query_db('SELECT COUNT(DISTINCT pharmgkb_id) '
                              'FROM genes_cross_references '
                              'WHERE cross_reference_source = "' + cross_reference_source + '" '
                              'AND cross_reference_id = "' + cross_reference_id + '"')
        return rows[0][0] == 1

    def _write_cross_references_predicates_definitions(self):
        for cross_ref_source in GenesTTLFactory._cross_references_sources:
            if GenesTTLFactory._cross_references_sources[cross_ref_source]['write_definition']:
                self._write_external_vocabulary_ref_predicate_definition(
                    GenesTTLFactory._cross_references_sources[cross_ref_source]['voc_x_predicate'])

    def _write_external_vocabulary_ref_predicate_definition(self, voc_x_predicate):
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:" + voc_x_predicate + ">",
                           "<http://purl.org/dc/terms/identifier>",
                           "\"pharmgkb_vocabulary:" + voc_x_predicate +
                           "\"^^<http://www.w3.org/2001/XMLSchema#string>")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:" + voc_x_predicate + ">",
                           "<http://bio2rdf.org/bio2rdf_vocabulary:namespace>",
                           "\"pharmgkb_vocabulary\"^^<http://www.w3.org/2001/XMLSchema#string>")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:" + voc_x_predicate + ">",
                           "<http://bio2rdf.org/bio2rdf_vocabulary:identifier>",
                           "\"" + voc_x_predicate + "\"^^<http://www.w3.org/2001/XMLSchema#string>")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:" + voc_x_predicate + ">",
                           "<http://bio2rdf.org/bio2rdf_vocabulary:uri>",
                           "\"http://bio2rdf.org/pharmgkb_vocabulary:" + voc_x_predicate
                           + "\"^^<http://www.w3.org/2001/XMLSchema#string>")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:" + voc_x_predicate + ">",
                           "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                           "<http://bio2rdf.org/pharmgkb_vocabulary:Resource>")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:" + voc_x_predicate + ">",
                           "<http://rdfs.org/ns/void#inDataset>",
                           "<http://bio2rdf.org/pharmgkb_resource:bio2rdf.dataset.pharmgkb.R4>")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:" + voc_x_predicate + ">",
                           "<http://www.w3.org/2000/01/rdf-schema#label>",
                           "\"" + voc_x_predicate.replace('-', ' ') + " [pharmgkb_vocabulary:" +
                           voc_x_predicate + "]\"@en")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:" + voc_x_predicate + ">",
                           "<http://purl.org/dc/terms/title>",
                           "\"" + voc_x_predicate.replace('-', ' ') + "\"@en")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:" + voc_x_predicate + ">",
                           "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                           "<http://www.w3.org/2002/07/owl#ObjectProperty>")

    @staticmethod
    def _sql_boolean_to_yes_no(sql_bool):
        if sql_bool:
            return "Yes"
        else:
            return "No"
