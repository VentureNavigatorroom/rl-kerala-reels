# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied316', 'importer', 'A', 'home', 'അനീഷ് ചൈനയിൽ നിന്ന്\nഇറക്കുമതി ചെയ്ത തുണി\nതുറമുഖത്ത് തടഞ്ഞു', [('A', 'wide', 'അരുണേ, ഐഇസി ഉണ്ടല്ലോ പിന്നെ എന്തിനാണ് കസ്റ്റംസ് തടഞ്ഞത്?'), ('V', 'V', 'സ്നേഹേ, ഐഇസി ഉണ്ടെങ്കിലും ഇറക്കുമതിക്ക് മറ്റ് പല കാര്യങ്ങളും വേണം.'), ('A', 'A', 'ബില്ല് ഓഫ് എൻട്രി ഫയൽ ചെയ്യാനും നികുതി അടയ്ക്കാനുമുണ്ട്.'), ('V', 'wide', 'ചെലവുകളും ഡ്യൂട്ടിയും മുൻകൂട്ടി കണക്കാക്കണം.')],
 'ചെലവുകൾ അറിഞ്ഞു\nമാത്രം ഇറക്കുമതി ചെയ്യുക', topics.CTAS['iec'][0], theme='faq',
 cap_ml='ഇറക്കുമതിക്ക് ഐഇസി എടുത്തതുകൊണ്ട് മാത്രം കാര്യമില്ല.\nകൂടുതൽ അറിയാൻ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Just getting an IEC is not enough for imports.\nComment below to learn more.',
 cap_mg='Import-nu IEC edutha kondu mathram karyam illa.\nKooduthal ariyan thazhe comment cheyyoo.')

duo('ied317', 'service_export', 'B', 'hospital', 'സോഫ്റ്റ്\u200cവെയർ സേവനങ്ങൾ\nവിദേശത്തേക്ക് നൽകുന്നവർ\nഐഇസി എടുക്കണോ?', [('A', 'wide', 'ജോസഫേ, സേവന കയറ്റുമതിക്ക് എപ്പോഴാണ് ഐഇസി ആവശ്യം വരുന്നത്?'), ('V', 'V', 'ലക്ഷ്മീ, ആനുകൂല്യങ്ങൾ നേടാനാണെങ്കിൽ മുൻകൂട്ടി തന്നെ എടുക്കണം.'), ('A', 'A', 'വിദേശ ക്ലയന്റുകൾക്ക് ബില്ല് നൽകും മുൻപ് ഇത് വേണം.'), ('V', 'wide', 'സേവനം നൽകിയ തീയതിയിൽ തന്നെ കൈവശം ഉണ്ടായിരിക്കണം.')],
 'ബില്ലിങ്ങിന് മുൻപ്\nഐഇസി എടുക്കുക', topics.CTAS['iec'][0], theme='faq',
 cap_ml='സേവന കയറ്റുമതിക്ക് എപ്പോഴാണ് ഐഇസി വേണ്ടത് എന്ന് അറിയാമോ?\nവിശദമായി അറിയാൻ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Do you know when an IEC is needed for service exports?\nComment below to know in detail.',
 cap_mg='Service export-nu eppozhanu IEC vendathu ennu ariyamo?\nDetails ariyan thazhe comment cheyyoo.')
