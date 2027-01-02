from core.io.DBAccessObject import DBAccessObject
from core.io.TTLWriter import TTLWriter

__author__ = "Pierre Monnin"


class AbstractTTLFactory:
    # URI of the dataset, used as object of void:inDataset
    _DATASET_URI = "<http://bio2rdf.org/pharmgkb_resource:bio2rdf.dataset.pharmgkb.R4>"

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

    def _declare_x_predicate(self, voc_x_predicate):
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
                           self._DATASET_URI)
        self._write_label_and_title("<http://bio2rdf.org/pharmgkb_vocabulary:" + voc_x_predicate + ">",
                                    "pharmgkb_vocabulary:" + voc_x_predicate,
                                    voc_x_predicate.replace('-', ' '))
        self._write_triple("<http://bio2rdf.org/pharmgkb_vocabulary:" + voc_x_predicate + ">",
                           "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                           "<http://www.w3.org/2002/07/owl#ObjectProperty>")

    def _declare_x_pharmgkb_predicate(self, voc_id):
        self._write_triple("<http://bio2rdf.org/" + voc_id + "_vocabulary:x-pharmgkb>",
                           "<http://www.w3.org/2000/01/rdf-schema#label>",
                           "\"x pharmgkb [" + voc_id + "_vocabulary:x-pharmgkb]\"@en")
        self._write_triple("<http://bio2rdf.org/" + voc_id + "_vocabulary:x-pharmgkb>",
                           "<http://www.w3.org/1999/02/22-rdf-syntax-ns#type>",
                           "<http://www.w3.org/2002/07/owl#ObjectProperty>")

    def _close(self):
        self._dbao.close()
        self._ttl_writer.close()
