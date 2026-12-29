import tqdm

from core.factory.AbstractTTLFactory import AbstractTTLFactory

__author__ = "Pierre Monnin"


class DrugsTTLFactory(AbstractTTLFactory):
    _external_vocabularies = {
        'ATC': {
            'voc_x_predicate': 'x-atc',
            'voc_id': 'atc',
            'confidence': True,
            'mapping_predicate': 'rdf:type'
        },
        'UMLS': {
            'voc_x_predicate': 'x-umls',
            'voc_id': 'umls',
            'confidence': False,  # Not in the .nq file. Not sure for the identifier term, namespace, etc.
            'mapping_predicate': 'rdf:type'
        },
        'MedDRA': {
            'voc_x_predicate': 'x-meddra',
            'voc_id': 'meddra',
            'confidence': False,  # Not in the .nq file. Not sure for the identifier term, namespace, etc.
            'mapping_predicate': ''
        },
        'MeSH': {
            'voc_x_predicate': 'x-mesh',
            'voc_id': 'mesh',
            'confidence': False,  # Not in the .nq file. Not sure for the identifier term, namespace, etc.
            'mapping_predicate': 'rdf:type'
        },
        'NDF-RT': {
            'voc_x_predicate': 'x-ndfrt',
            'voc_id': 'ndfrt',
            'confidence': False,  # Not in the .nq file. Not sure for the identifier term, namespace, etc.
            'mapping_predicate': 'rdf:type'
        },
        'SnoMed CT': {
            'voc_x_predicate': 'x-snomedct',
            'voc_id': 'snomedct',
            'confidence': False,  # Not in the .nq file. Not sure for the identifier term, namespace, etc.
            'mapping_predicate': 'rdf:type'
        },
        'RxNorm': {
            'voc_x_predicate': 'x-rxnorm',
            'voc_id': 'rxnorm',
            'confidence': False,  # Not in the .nq file. Not sure for the identifier term, namespace, etc.
            'mapping_predicate': 'rdf:type'
        }
    }

    _cross_references_sources = {
        'PubChem Compound': {
            'voc_x_predicate': 'x-pubchemcompound',
            'voc_id': 'pubchem.compound',
            'write_definition': True,
            'mapping_predicate': ''
        },
        'DrugBank': {
            'voc_x_predicate': 'x-drugbank',
            'voc_id': 'drugbank',
            'write_definition': True,
            'mapping_predicate': 'owl:sameAs'
        },
        'PDB': {
            'voc_x_predicate': 'x-pdb',
            'voc_id': 'pdb',
            'write_definition': True,
            'mapping_predicate': ''
        },
        'BindingDB': {
            'voc_x_predicate': 'x-bindingdb',
            'voc_id': 'bindingdb',
            'write_definition': True,
            'mapping_predicate': ''
        },
        'ChemSpider': {
            'voc_x_predicate': 'x-chemspider',
            'voc_id': 'chemspider',
            'write_definition': True,
            'mapping_predicate': ''
        },
        'KEGG Compound': {
            'voc_x_predicate': 'x-kegg',
            'voc_id': 'kegg',
            'write_definition': True,
            'mapping_predicate': ''
        },
        'KEGG Drug': {
            'voc_x_predicate': 'x-kegg',
            'voc_id': 'kegg',
            'write_definition': False,  # Because it is the same as KEGG Compound
            'mapping_predicate': 'owl:sameAs'
        },
        'PubChem Substance': {
            'voc_x_predicate': 'x-pubchemsubstance',
            'voc_id': 'pubchem.substance',
            'write_definition': True,
            'mapping_predicate': ''
        },
        'Therapeutic Targets Database': {
            'voc_x_predicate': 'x-ttd',
            'voc_id': 'ttd',
            'write_definition': True,
            'mapping_predicate': ''
        },
        'URL': {
            'voc_x_predicate': 'x-webresource',
            'voc_id': '',
            'write_definition': True,
            'mapping_predicate': ''
        },
        'ClinicalTrials.gov': {
            'voc_x_predicate': 'x-clinicaltrials',
            'voc_id': 'clinicaltrials',
            'write_definition': True,
            'mapping_predicate': ''
        },
        'Drugs Product Database (DPD)': {
            'voc_x_predicate': 'x-dpd',
            'voc_id': 'dpd',
            'write_definition': True,
            'mapping_predicate': ''
        },
        'FDA Drug Label at DailyMed': {
            'voc_x_predicate': 'x-dailymed',
            'voc_id': 'dailymed',
            'write_definition': True,
            'mapping_predicate': ''
        },
        'GenBank': {
            'voc_x_predicate': 'x-genbank',
            'voc_id': 'genbank',
            'write_definition': True,
            'mapping_predicate': ''
        },
        'NDC': {
            'voc_x_predicate': 'x-ndc',
            'voc_id': 'ndc',
            'write_definition': True,
            'mapping_predicate': ''
        },
        'UniProt': {
            'voc_x_predicate': 'x-uniprot',
            'voc_id': 'uniprot',
            'write_definition': True,
            'mapping_predicate': ''
        },
        'ChEBI': {
            'voc_x_predicate': 'x-chebi',
            'voc_id': 'chebi',
            'write_definition': True,
            'mapping_predicate': 'rdf:type'
        },
        'IUPHAR Ligand': {
            'voc_x_predicate': 'x-iupharligand',
            'voc_id': 'iuphar.ligand',
            'write_definition': True,
            'mapping_predicate': ''
        },
        'PDB Ligand': {
            'voc_x_predicate': 'x-het',
            'voc_id': 'ccd',
            'write_definition': True,
            'mapping_predicate': ''
        },
        'Chemical Abstracts Service': {
            'voc_x_predicate': 'x-cas',
            'voc_id': 'cas',
            'write_definition': True,
            'mapping_predicate': ''
        },
        'ChEMBL': {
            'voc_x_predicate': 'x-chembl',
            'voc_id': 'chembl.compound',
            'write_definition': True,
            'mapping_predicate': ''
        },
        'HMDB': {
            'voc_x_predicate': 'x-hmdb',
            'voc_id': 'hmdb',
            'write_definition': True,
            'mapping_predicate': ''
        }
    }

    _predicates = [
        "generic_name",
        "drug_class",
        "trade_name",
        "brand_mixture",
        "smiles",
        "inchi"
    ]

    def __init__(self, db_path, ttl_path):
        AbstractTTLFactory.__init__(self, db_path, ttl_path)

    def generate_ttl(self, logger):
        self._write_preamble()
        self._write_predicates_declarations()
        self._write_external_vocabulary_ref_predicates_definitions(logger)
        self._write_cross_references_predicates_definitions()

        self._write_drugs(logger)

        self._close()

    def _write_preamble(self):
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:Drug>",
                           "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                           "<http://www.w3.org/2002/07/owl#Class>")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:Drug>",
                           "<http://purl.org/dc/terms/identifier>",
                           "\"pharmgkb_vocabulary:Drug\"^^<http://www.w3.org/2001/XMLSchema#string>")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:Drug>",
                           "<http://bio2rdf.org/bio2rdf_vocabulary:namespace>",
                           "\"pharmgkb_vocabulary\"^^<http://www.w3.org/2001/XMLSchema#string>")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:Drug>",
                           "<http://bio2rdf.org/bio2rdf_vocabulary:identifier>",
                           "\"Drug\"^^<http://www.w3.org/2001/XMLSchema#string>")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:Drug>",
                           "<http://bio2rdf.org/bio2rdf_vocabulary:uri>",
                           "\"http://bio2rdf.org/pharmgkb_vocabulary:Drug\"^^<http://www.w3.org/2001/XMLSchema#string>")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:Drug>",
                           "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                           "<http://bio2rdf.org/pharmgkb_vocabulary:Resource>")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:Drug>",
                           "<http://rdfs.org/ns/void#inDataset>",
                           "<http://bio2rdf.org/pharmgkb_resource:bio2rdf.dataset.pharmgkb.R4>")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:Drug>",
                           "<http://www.w3.org/2000/01/rdf-schema#label>",
                           "\"PharmGKB Drug [pharmgkb_vocabulary:Drug]\"@en")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:Drug>",
                           "<http://purl.org/dc/terms/title>",
                           "\"PharmGKB Drug\"@en")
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
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:Resource>",
                           "<http://www.w3.org/2000/01/rdf-schema#label>",
                           "\"pharmgkb resource [pharmgkb_vocabulary:Resource]\"")
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:Resource>",
                           "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                           "<http://www.w3.org/2000/01/rdf-schema#Resource>")

    def _write_predicates_declarations(self):
        for predicate_name in DrugsTTLFactory._predicates:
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

    def _write_drugs(self, logger):
        rows_drugs = self._query_db('SELECT DISTINCT * FROM chemicals')

        unknown_ext_vocabularies = {}
        unknown_cross_ref_sources = {}
        for r in tqdm.tqdm(rows_drugs):
            drug_pharmgkb_id = str(r[0])
            name = self._escape(r[1])
            subject = "<http://bio2rdf.org/pharmgkb:" + drug_pharmgkb_id + ">"

            # Writing ids and names
            self._write_triple(subject,
                               "<http://purl.org/dc/terms/identifier>",
                               "\"pharmgkb:" + drug_pharmgkb_id + "\"^^<http://www.w3.org/2001/XMLSchema#string>")
            self._write_triple(subject,
                               "<http://bio2rdf.org/bio2rdf_vocabulary:namespace>",
                               "\"pharmgkb\"^^<http://www.w3.org/2001/XMLSchema#string>")
            self._write_triple(subject,
                               "<http://bio2rdf.org/bio2rdf_vocabulary:identifier>",
                               "\"" + drug_pharmgkb_id + "\"^^<http://www.w3.org/2001/XMLSchema#string>")
            self._write_triple(subject,
                               "<http://bio2rdf.org/bio2rdf_vocabulary:uri>",
                               "\"http://bio2rdf.org/pharmgkb:" + drug_pharmgkb_id +
                               "\"^^<http://www.w3.org/2001/XMLSchema#string>")
            self._write_triple(subject,
                               "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                               "<http://bio2rdf.org/pharmgkb_vocabulary:Resource>")
            self._write_triple(subject,
                               "<http://rdfs.org/ns/void#inDataset>",
                               "<http://bio2rdf.org/pharmgkb_resource:bio2rdf.dataset.pharmgkb.R4>")
            self._write_triple(subject,
                               "<http://www.w3.org/2000/01/rdf-schema#label>",
                               "\"" + name + " [pharmgkb:" + drug_pharmgkb_id + "]\"@en")
            self._write_triple(subject,
                               "<http://purl.org/dc/terms/title>",
                               "\"" + name + "\"@en")
            self._write_triple(subject,
                               "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                               "<http://bio2rdf.org/pharmgkb_vocabulary:Drug>")

            # Writing SMILES and InChI
            if r[2]:
                self._write_triple(subject,
                                   "<http://bio2rdf.org/pharmgkb_vocabulary:smiles>",
                                   "\"" + self._escape(r[2]) + "\"^^<http://www.w3.org/2001/XMLSchema#string>")
            if r[3]:
                self._write_triple(subject,
                                   "<http://bio2rdf.org/pharmgkb_vocabulary:inchi>",
                                   "\"" + self._escape(r[3]) + "\"^^<http://www.w3.org/2001/XMLSchema#string>")

            # Writing generic names
            rows_generic_names = self._query_db('SELECT DISTINCT generic_name FROM chemicals_generic_names ' +
                                                'WHERE pharmgkb_id = \"' + drug_pharmgkb_id + '\"')
            predicate = "<http://bio2rdf.org/pharmgkb_vocabulary:generic_name>"
            for t in rows_generic_names:
                self._write_triple(subject,
                                   predicate,
                                   "\"" + self._escape(t[0]) + "\"^^<http://www.w3.org/2001/XMLSchema#string>")

            # Writing trade names
            rows_trade_names = self._query_db('SELECT DISTINCT trade_name FROM chemicals_trade_names ' +
                                              'WHERE pharmgkb_id = \"' + drug_pharmgkb_id + '\"')
            predicate = "<http://bio2rdf.org/pharmgkb_vocabulary:trade_name>"
            for t in rows_trade_names:
                self._write_triple(subject,
                                   predicate,
                                   "\"" + self._escape(t[0]) + "\"^^<http://www.w3.org/2001/XMLSchema#string>")

            # Writing brand mixtures
            rows_brand_mixtures = self._query_db('SELECT DISTINCT brand_mixture FROM chemicals_brand_mixtures ' +
                                                 'WHERE pharmgkb_id = \"' + drug_pharmgkb_id + '\"')
            predicate = "<http://bio2rdf.org/pharmgkb_vocabulary:brand_mixture>"
            for t in rows_brand_mixtures:
                self._write_triple(subject,
                                   predicate,
                                   "\"" + self._escape(t[0]) + "\"^^<http://www.w3.org/2001/XMLSchema#string>")

            # Writing types
            rows_types = self._query_db('SELECT DISTINCT type FROM chemicals_types ' +
                                        'WHERE pharmgkb_id = \"' + drug_pharmgkb_id + '\"')
            predicate = "<http://bio2rdf.org/pharmgkb_vocabulary:drug_class>"
            for t in rows_types:
                self._write_triple(subject,
                                   predicate,
                                   "\"" + str(t[0]) + "\"^^<http://www.w3.org/2001/XMLSchema#string>")

            # Writing external vocabularies
            rows_external_vocabularies = self._query_db('SELECT DISTINCT vocabulary_source, vocabulary_id ' +
                                                        'FROM chemicals_external_vocabularies ' +
                                                        'WHERE pharmgkb_id = \"' + drug_pharmgkb_id + '\"')

            for t in rows_external_vocabularies:
                if t[0] not in DrugsTTLFactory._external_vocabularies:
                    if t[0] not in unknown_ext_vocabularies:
                        logger.warning(t[0] + " was used as external vocabularies but unknown. Involved statements " +
                                       "were not imported.")
                        unknown_ext_vocabularies[t[0]] = True
                else:
                    voc_x_predicate = DrugsTTLFactory._external_vocabularies[t[0]]['voc_x_predicate']
                    voc_id = DrugsTTLFactory._external_vocabularies[t[0]]['voc_id']
                    mapping_predicate = DrugsTTLFactory._external_vocabularies[t[0]]['mapping_predicate']
                    id_in_voc = str(t[1])
                    uri_in_voc_subject = "<http://bio2rdf.org/" + voc_id + ":" + id_in_voc + ">"

                    self._write_triple(subject,
                                       "<http://bio2rdf.org/pharmgkb_vocabulary:" + voc_x_predicate + ">",
                                       uri_in_voc_subject)
                    self._write_triple(uri_in_voc_subject,
                                       "<http://bio2rdf.org/" + voc_id + "_vocabulary:x-pharmgkb>",
                                       subject)
                    self._write_triple(uri_in_voc_subject,
                                       "<http://purl.org/dc/terms/identifier>",
                                       "\"" + voc_id + ":" + id_in_voc +
                                       "\"^^<http://www.w3.org/2001/XMLSchema#string>")
                    self._write_triple(uri_in_voc_subject,
                                       "<http://bio2rdf.org/bio2rdf_vocabulary:namespace>",
                                       "\"" + voc_id + "\"^^<http://www.w3.org/2001/XMLSchema#string>")
                    self._write_triple(uri_in_voc_subject,
                                       "<http://bio2rdf.org/bio2rdf_vocabulary:identifier>",
                                       "\"" + id_in_voc + "\"^^<http://www.w3.org/2001/XMLSchema#string>")
                    self._write_triple(uri_in_voc_subject,
                                       "<http://bio2rdf.org/bio2rdf_vocabulary:uri>",
                                       "\"http://bio2rdf.org/" + voc_id + ":" + id_in_voc +
                                       "\"^^<http://www.w3.org/2001/XMLSchema#string>")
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

                    if mapping_predicate == "rdf:type":
                        self._write_triple(subject,
                                           "a",
                                           uri_in_voc_subject)

            # Writing cross references
            rows_cross_references = self._query_db('SELECT DISTINCT cross_reference_source, cross_reference_id ' +
                                                   'FROM chemicals_cross_references ' +
                                                   'WHERE pharmgkb_id = \"' + drug_pharmgkb_id + '\"')

            for t in rows_cross_references:
                if t[0] not in DrugsTTLFactory._cross_references_sources:
                    if t[0] not in unknown_cross_ref_sources:
                        logger.warning(t[0] + " was used as cross reference but unknown. Involved statements " +
                                       "were not imported.")
                        unknown_cross_ref_sources[t[0]] = True
                else:
                    voc_x_predicate = DrugsTTLFactory._cross_references_sources[t[0]]['voc_x_predicate']
                    voc_id = DrugsTTLFactory._cross_references_sources[t[0]]['voc_id']
                    mapping_predicate = DrugsTTLFactory._cross_references_sources[t[0]]['mapping_predicate']
                    id_in_voc = str(t[1])

                    if voc_id != "chebi":
                        short_id_in_voc = id_in_voc
                    else:
                        short_id_in_voc = id_in_voc.replace("CHEBI:", "")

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
                                           "\"http://bio2rdf.org/" + voc_id + ":" + short_id_in_voc +
                                           "\"^^<http://www.w3.org/2001/XMLSchema#string>")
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

    def _write_external_vocabulary_ref_predicates_definitions(self, logger):
        for name, vocabulary in DrugsTTLFactory._external_vocabularies.items():
            self._write_external_vocabulary_ref_predicate_definition(vocabulary['voc_x_predicate'])
            self._write_x_pharmgkb_predicate_definition(vocabulary['voc_id'])

            if not vocabulary['confidence']:
                logger.warning(name + " identifier and namespace may be wrong")

    def _write_cross_references_predicates_definitions(self):
        for source in DrugsTTLFactory._cross_references_sources.values():
            if source['write_definition']:
                self._write_external_vocabulary_ref_predicate_definition(source['voc_x_predicate'])

                if source['voc_id'] != '':
                    self._write_x_pharmgkb_predicate_definition(source['voc_id'])

    def _write_x_pharmgkb_predicate_definition(self, voc_id):
        self._write_triple("<http://bio2rdf.org/" + voc_id + "_vocabulary:x-pharmgkb>",
                           "<http://www.w3.org/2000/01/rdf-schema#label>",
                           "\"x pharmgkb [" + voc_id + "_vocabulary:x-pharmgkb]\"@en")
        self._write_triple("<http://bio2rdf.org/" + voc_id + "_vocabulary:x-pharmgkb>",
                           "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                           "<http://www.w3.org/2002/07/owl#ObjectProperty>")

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
