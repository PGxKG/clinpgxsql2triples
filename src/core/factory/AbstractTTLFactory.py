from core.io.DBAccessObject import DBAccessObject
from core.io.TTLWriter import TTLWriter

__author__ = "Pierre Monnin"


class AbstractTTLFactory:
    # URI of the dataset, used as object of void:inDataset
    _DATASET_URI = "<http://bio2rdf.org/pharmgkb_resource:bio2rdf.dataset.pharmgkb.R4>"

    # Names of the predicates with a literal as object, to be defined in each factory
    _predicates = []

    def __init__(self, db_path, ttl_path):
        self._dbao = DBAccessObject(db_path)
        self._ttl_writer = TTLWriter(ttl_path)

    def _query_db(self, query):
        return self._dbao.query(query)

    def _write_triple(self, subject, predicate, obj):
        self._ttl_writer.write_triple(subject, predicate, obj)

    def _write_literal(self, subject, predicate_name, value, datatype):
        # Write a triple with a literal as object, only if there is a value
        if value is not None and value != "":
            self._write_triple(subject,
                               "<http://bio2rdf.org/pharmgkb_vocabulary:" + predicate_name + ">",
                               "\"" + self._escape(value) + "\"^^<http://www.w3.org/2001/XMLSchema#" + datatype + ">")

    def _write_label_and_title(self, subject, identifier, name):
        self._write_triple(subject,
                           "<http://www.w3.org/2000/01/rdf-schema#label>",
                           "\"" + self._escape(name) + " [" + identifier + "]\"@en")
        self._write_triple(subject,
                           "<http://purl.org/dc/terms/title>",
                           "\"" + self._escape(name) + "\"@en")

    def _write_type(self, subject, rdf_type):
        self._write_triple(subject, "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>", rdf_type)

    def _write_resource(self, namespace, identifier, name, rdf_type):
        # Write the triples common to all resources from PharmGKB (e.g., drugs, genes, classes, predicates)
        subject = "<http://bio2rdf.org/" + namespace + ":" + identifier + ">"
        self._write_triple(subject,
                           "<http://purl.org/dc/terms/identifier>",
                           "\"" + namespace + ":" + identifier + "\"^^<http://www.w3.org/2001/XMLSchema#string>")
        self._write_triple(subject,
                           "<http://bio2rdf.org/bio2rdf_vocabulary:namespace>",
                           "\"" + namespace + "\"^^<http://www.w3.org/2001/XMLSchema#string>")
        self._write_triple(subject,
                           "<http://bio2rdf.org/bio2rdf_vocabulary:identifier>",
                           "\"" + identifier + "\"^^<http://www.w3.org/2001/XMLSchema#string>")
        self._write_triple(subject,
                           "<http://bio2rdf.org/bio2rdf_vocabulary:uri>",
                           "\"http://bio2rdf.org/" + namespace + ":" + identifier +
                           "\"^^<http://www.w3.org/2001/XMLSchema#string>")
        self._write_type(subject, "<http://bio2rdf.org/pharmgkb_vocabulary:Resource>")
        self._write_triple(subject,
                           "<http://rdfs.org/ns/void#inDataset>",
                           self._DATASET_URI)
        self._write_label_and_title(subject, namespace + ":" + identifier, name)
        self._write_type(subject, rdf_type)

    @staticmethod
    def _escape(text):
        # Escape the characters that are not allowed as is in a TTL string
        return str(text).replace("\\", "\\\\").replace("\"", "\\\"")

    @staticmethod
    def _sql_boolean_to_xsd_boolean(sql_bool):
        if sql_bool is None:
            return None
        elif sql_bool:
            return "true"
        else:
            return "false"

    def _write_preamble(self, class_name):
        # Declare the class of the resources in the file (e.g., Drug, Gene), and the Bio2RDF predicates
        self._write_resource("pharmgkb_vocabulary", class_name, "PharmGKB " + class_name,
                             "<http://www.w3.org/2002/07/owl#Class>")

        for subject, label, rdf_type in [
            ("<http://bio2rdf.org/bio2rdf_vocabulary:namespace>",
             "Bio2RDF namespace",
             "<http://www.w3.org/2002/07/owl#DatatypeProperty>"),
            ("<http://bio2rdf.org/bio2rdf_vocabulary:identifier>",
             "Bio2RDF identifier",
             "<http://www.w3.org/2002/07/owl#DatatypeProperty>"),
            ("<http://bio2rdf.org/bio2rdf_vocabulary:uri>",
             "Bio2RDF uri",
             "<http://www.w3.org/2002/07/owl#DatatypeProperty>"),
            ("<http://bio2rdf.org/bio2rdf_vocabulary:x-identifiers.org>",
             "identifiers.org URI",
             "<http://www.w3.org/2002/07/owl#ObjectProperty>"),
            ("<http://bio2rdf.org/pharmgkb_vocabulary:Resource>",
             "pharmgkb resource [pharmgkb_vocabulary:Resource]",
             "<http://www.w3.org/2000/01/rdf-schema#Resource>")
        ]:
            self._write_triple(subject, "<http://www.w3.org/2000/01/rdf-schema#label>", "\"" + label + "\"")
            self._write_type(subject, rdf_type)

    def _write_predicates_declarations(self):
        for predicate_name in self._predicates:
            self._write_resource("pharmgkb_vocabulary", predicate_name, predicate_name,
                                 "<http://www.w3.org/2002/07/owl#DatatypeProperty>")

    def _declare_x_predicate(self, voc_x_predicate):
        self._write_resource("pharmgkb_vocabulary", voc_x_predicate, voc_x_predicate.replace('-', ' '),
                             "<http://www.w3.org/2002/07/owl#ObjectProperty>")

    def _declare_x_pharmgkb_predicate(self, voc_id):
        self._write_triple("<http://bio2rdf.org/" + voc_id + "_vocabulary:x-pharmgkb>",
                           "<http://www.w3.org/2000/01/rdf-schema#label>",
                           "\"x pharmgkb [" + voc_id + "_vocabulary:x-pharmgkb]\"@en")
        self._write_type("<http://bio2rdf.org/" + voc_id + "_vocabulary:x-pharmgkb>",
                         "<http://www.w3.org/2002/07/owl#ObjectProperty>")

    def _close(self):
        self._dbao.close()
        self._ttl_writer.close()
