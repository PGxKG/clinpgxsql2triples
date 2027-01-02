import argparse
import logging
import os

from core.factory.DrugsTTLFactory import DrugsTTLFactory
from core.factory.GenesTTLFactory import GenesTTLFactory
from core.io.TqdmLoggingHandler import TqdmLoggingHandler

__author__ = "Pierre Monnin"


def main():
    parser = argparse.ArgumentParser(prog="clinpgxsql2triples", description="Transform the SQL ClinPGx database into ttl files")
    parser.add_argument("--db", help="SQLite database containing ClinPGx data", required=True)
    parser.add_argument("--output", help="Directory where TTL output files will be stored", required=True)
    args = parser.parse_args()

    # Logging parameters
    logger = logging.getLogger()
    tqdm_logging_handler = TqdmLoggingHandler()
    tqdm_logging_handler.setFormatter(logging.Formatter(fmt="[%(asctime)s][%(levelname)s] %(message)s"))
    logger.addHandler(tqdm_logging_handler)
    logger.setLevel(logging.INFO)

    # Drugs TTL generation
    logging.info("Generating drugs TTL")
    drugs_ttl_factory = DrugsTTLFactory(args.db, os.path.join(args.output, "pharmgkb_drugs.ttl"))
    drugs_ttl_factory.generate_ttl(logger)

    # Genes TTL generation
    logging.info("Generating genes TTL")
    genes_ttl_factory = GenesTTLFactory(args.db, os.path.join(args.output, "pharmgkb_genes.ttl"))
    genes_ttl_factory.generate_ttl(logger)


if __name__ == '__main__':
    main()
