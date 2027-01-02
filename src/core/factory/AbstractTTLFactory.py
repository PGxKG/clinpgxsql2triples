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

    @staticmethod
    def _escape(text):
        # Escape the characters that are not allowed as is in a TTL string
        return str(text).replace("\\", "\\\\").replace("\"", "\\\"")

    def _close(self):
        self._dbao.close()
        self._ttl_writer.close()
