Description: Port to the bibtexparser 2 API (parse_string/write_string),
  keeping the 1.x dict shape and output layout.
Issue ID: https://github.com/scholarly-python-package/scholarly/pull/590
Changeset: none
TODO: Drop once a release includes it.

--- scholarly/publication_parser.py.orig	2023-01-16 22:00:47 UTC
+++ scholarly/publication_parser.py
@@ -1,7 +1,8 @@ import arrow
 import re
 import bibtexparser
 import arrow
-from bibtexparser.bibdatabase import BibDatabase
+from bibtexparser.middlewares import AddEnclosingMiddleware
+from bibtexparser.model import Entry, Field
 from .data_types import BibEntry, Mandate, Publication, PublicationSource
 
 
@@ -367,8 +368,11 @@ class PublicationParser(object):
         elif publication['source'] == PublicationSource.PUBLICATION_SEARCH_SNIPPET:
             bibtex_url = self._get_bibtex(publication['url_scholarbib'])
             bibtex = self.nav._get_page(bibtex_url)
-            parser = bibtexparser.bparser.BibTexParser(common_strings=True)
-            parsed_bib = remap_bib(bibtexparser.loads(bibtex,parser).entries[-1], _BIB_MAPPING, _BIB_DATATYPES)
+            entry = bibtexparser.parse_string(bibtex).entries[-1]
+            entry_dict = {field.key: field.value for field in entry.fields}
+            entry_dict['ENTRYTYPE'] = entry.entry_type
+            entry_dict['ID'] = entry.key
+            parsed_bib = remap_bib(entry_dict, _BIB_MAPPING, _BIB_DATATYPES)
             publication['bib'].update(parsed_bib)
             publication['filled'] = True
         return publication
@@ -399,13 +403,18 @@ class PublicationParser(object):
         """
         if not publication['filled']:
             publication = self.fill(publication)
-        a = BibDatabase()
         converted_dict = publication['bib']
         converted_dict = remap_bib(converted_dict, _BIB_REVERSE_MAPPING)
         str_dict = {key: str(value) for key, value in converted_dict.items()}
         # convert every key of the dictionary to string to be Bibtex compatible
-        a.entries = [str_dict]
-        return bibtexparser.dumps(a)
+        entry_type = str_dict.pop('ENTRYTYPE', 'misc')
+        key = str_dict.pop('ID', '')
+        library = bibtexparser.Library([Entry(entry_type, key, [Field(k, v) for k, v in sorted(str_dict.items())])])
+        bibtex_format = bibtexparser.BibtexFormat()
+        bibtex_format.indent = ' '
+        return bibtexparser.write_string(
+            library, unparse_stack=[AddEnclosingMiddleware(False, True, '{')],
+            bibtex_format=bibtex_format)
 
     def _get_bibtex(self, bib_url) -> str:
         """Retrieves the bibtex url"""
