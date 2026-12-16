# sui: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ud212', 'grant_seeker', 'B', 'home', 'സർക്കാർ ടെൻഡർ കിട്ടാൻ DPIIT വേണോ?', [('A', 'wide', 'അരുണേ, വലിയ ടെൻഡറുകളിൽ പങ്കെടുക്കാൻ ആഗ്രഹമുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, ഈ സർട്ടിഫിക്കറ്റ് നിർബന്ധമാണോ?'), ('A', 'A', 'പല സ്കീമുകളിലും ഇത് ആവശ്യമാണ്.'), ('V', 'wide', 'നടപടിക്രമങ്ങൾ എളുപ്പമാക്കാൻ ഇത് സഹായിക്കും.')],
 'അംഗീകാരം നേടൂ\nമുൻപോട്ട് പോകൂ', topics.CTAS['sui'][0], theme='crm',
 cap_ml='സർക്കാർ ടെൻഡറുകളിൽ DPIIT അംഗീകാരത്തിന്റെ പ്രയോജനം എന്താണ്? DPIIT എന്ന് കമന്റ് ചെയ്യൂ. ഈ റീൽ ഷെയർ ചെയ്യൂ.',
 cap_en='How DPIIT recognition helps in government tenders. Comment DPIIT. Share this reel.',
 cap_mg='Govt tenders-il DPIIT evide sahayikkum? DPIIT enn comment cheyyu. Share this reel.')

