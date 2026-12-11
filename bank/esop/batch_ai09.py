# esop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('esd136', 'investor_pool', 'B', 'hospital', 'വാട്സ്ആപ്പിൽ ഓഫർ കൊടുത്താൽ മതിയോ?', [('A', 'wide', 'ജോസഫേ, വാട്സ്ആപ്പിൽ തരാം എന്ന് പറഞ്ഞല്ലോ.'), ('V', 'V', 'ലക്ഷ്മീ, അത് അംഗീകരിക്കുമോ?'), ('A', 'A', 'പദ്ധതിയും രേഖാമൂലമുള്ള ഗ്രാന്റും വേണം.'), ('V', 'wide', 'വെറുതെ പറഞ്ഞാൽ പോരാ.')],
 'വാട്സ്ആപ്പ് വാഗ്ദാനമല്ല,\nരേഖാമൂലമുള്ള ഗ്രാന്റ് വേണം.', topics.CTAS['esop'][0], theme='crm',
 cap_ml='വാട്സ്ആപ്പിൽ ഓഫർ കൊടുത്താൽ നിയമപരമാകുമോ? ഇത് അറിയേണ്ട സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Is a WhatsApp offer enough? Send this to a friend who needs to know.',
 cap_mg='Whatsappil offer koduthal niyamaparamakumoo? Ithariyenda suhruthinu ayachu kodukku.')
