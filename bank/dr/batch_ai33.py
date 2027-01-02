# dr: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('drd185', 'unregistered_dr', 'B', 'home', 'കമ്പനി രജിസ്ട്രേഷൻ ഇല്ല. ഡാറ്റ റൂം?', [('A', 'wide', 'അരുണേ, ലോൺ വേണം. ബാങ്ക് ഡാറ്റ റൂം ചോദിച്ചു. കമ്പനി രജിസ്ട്രേഷൻ തീരുന്നില്ല.'), ('V', 'V', 'സ്നേഹേ, അപ്പോൾ എന്ത് ചെയ്യും? ലോൺ മാറ്റിയാലോ?'), ('A', 'A', 'മികാന രജിസ്ട്രേഷൻ ഇല്ലാതെ കമ്പനി കണക്കാക്കില്ല. അത് വേണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'രജിസ്ട്രേഷൻ ആദ്യം\nപിന്നെ ലോൺ', topics.CTAS['dr'][1], theme='faq',
 cap_ml='കമ്പനി രജിസ്ട്രേഷൻ ഇല്ലാത്തതിനാൽ ഡാറ്റ റൂം നൽകാൻ പറ്റില്ല. ബാങ്കുകൾ മികാന രജിസ്ട്രേഷൻ ആവശ്യപ്പെടും. നിങ്ങളുടെ രജിസ്ട്രേഷൻ സിറ്റ്യൂവേഷൻ എന്താണ്?',
 cap_en='Cannot provide a data room without company registration. Banks require MCA registration. What is your registration status?',
 cap_mg='Company registration illathayil data room nalakan pattilla. Banks require MCA registration. What is your registration status?')

duo('drd186', 'messy_docs', 'B', 'rooftop', 'മൂന്ന് രീതിയിലുള്ള പ്രൊജക്ഷൻ ഫയൽ', [('A', 'wide', 'ശ്യാമേ, ഇൻവെസ്റ്റർ വായിച്ചത് പഴയ പ്രൊജക്ഷൻ ഫയൽ. പുതിയത് ഫോൺ\u200cവിലുണ്ട്.'), ('V', 'V', 'ആര്യേ, എപ്പോഴാണ് അപ്ഡേറ്റ് ചെയ്തത്? ഇത് ശരിയല്ല.'), ('A', 'A', 'വേർഷൻ കൺട്രോൾ ഇല്ലെങ്കിൽ ഇൻവെസ്റ്റർ നിങ്ങളെ വിശ്വസിക്കില്ല.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'വേർഷൻ കൺട്രോൾ\nവിശ്വാസം കൊണ്ടുപോകും', topics.CTAS['dr'][0], theme='crm',
 cap_ml='പ്രൊജക്ഷൻ ഫയലുകളുടെ വേർഷൻ കൺട്രോൾ ഇല്ലാത്തത് ഇൻവെസ്റ്ററിനെ വിശ്വാസം പ്രതിസന്ധിയിലാക്കും. നിങ്ങളുടെ ഫയലുകൾ റെഡിയോ?',
 cap_en='Lack of version control in projection files puts investor trust at risk. Are your files ready?',
 cap_mg='Lack of version control in projection files puts investor trust at risk. Are your files ready?')

duo('drd189', 'investor_asked', 'A', 'classroom', 'ഇൻവെസ്റ്റർ കാണുന്ന 3 റെഡ് ഫ്ലാഗുകൾ', [('A', 'wide', 'ആദർശേ, ഇൻവെസ്റ്റർ ഡാറ്റ റൂം കണ്ടു. ROC ഫയലിംഗ് പെൻഡിംഗ്. കോഫൗണ്ടർ അഗ്രീമെന്റ് ഇല്ല.'), ('V', 'V', 'നിമ്മീ, എന്താണ് ബുദ്ധിമുട്ട്? ഇത് ശരിയല്ല.'), ('A', 'A', 'ഇത്തരം തെറ്റുകൾ ഇൻവെസ്റ്ററിനെ പിന്നോക്കമാക്കും. വിശ്വാസം നഷ്ടപ്പെടും.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'റെഡ് ഫ്ലാഗുകൾ ഒഴിവാക്കൂ\nവിശ്വാസം നേടൂ', topics.CTAS['dr'][0], theme='new',
 cap_ml='ഇൻവെസ്റ്റർ ഡാറ്റ റൂം കണ്ടു. ROC ഫയലിംഗ് പെൻഡിംഗ്. കോഫൗണ്ടർ അഗ്രീമെന്റ് ഇല്ല. ഇത് വിശ്വാസം നഷ്ടപ്പെടുത്തും. നിങ്ങളുടെ ഡോക്യുമെന്റുകൾ റെഡിയോ?',
 cap_en='Investor reviewed the data room. ROC filing pending. No co-founder agreement. This loses trust. Are your documents ready?',
 cap_mg='Investor reviewed the data room. ROC filing pending. No co-founder agreement. This loses trust. Are your documents ready?')
