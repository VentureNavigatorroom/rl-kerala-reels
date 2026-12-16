# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd055', 'client_deal', 'B', 'library', 'വാട്സാപ്പ് ചാറ്റിൽ ഡീൽ ഉറപ്പിച്ചു', [('A', 'wide', 'അനൂപേ, ചാറ്റിൽ എല്ലാം സംസാരിച്ചു ഉറപ്പിച്ചതല്ലേ, പിന്നെ എന്തിനാണ് വേറെ കരാർ?'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് പോരെ? മെസ്സേജുകൾ തെളിവായി എടുക്കില്ലേ?'), ('A', 'A', 'മെസ്സേജുകൾക്ക് മൂല്യമുണ്ട്, എങ്കിലും കൃത്യമായ കരാർ തന്നെ വേണം.'), ('V', 'wide', 'കരാറിൽ ഒപ്പിട്ടാൽ മാത്രമേ ബാധ്യതകളും തീയതികളും വ്യക്തമാകൂ.')],
 'ചാറ്റ് മാത്രം പോരാ\nകരാർ ഒപ്പിടൂ', topics.CTAS['contract'][0], theme='crm',
 cap_ml='വാട്സാപ്പ് ചാറ്റിലെ ഉറപ്പുകൾ മാത്രം പോരിയോ? ബിസിനസ് ഡീലുകളിൽ കൃത്യമായ കരാറിന്റെ പ്രാധാന്യമെന്താണ്? ഈ വീഡിയോ കണ്ട ശേഷം നിങ്ങളുടെ അഭിപ്രായം പറയൂ.',
 cap_en='Are WhatsApp chat promises alone not enough? What is the importance of a proper contract in business deals? Watch and share your views.',
 cap_mg='WhatsApp chatile urappukal mathram poriyo? Business dealukalil krityamaya kararin pradhanyamenthanu?')

duo('kcd057', 'unpaid_dues', 'B', 'home', 'കരാർ ഇല്ലാതെ പണം ചോദിക്കാൻ പറ്റുമോ', [('A', 'wide', 'അരുണേ, കരാർ ഇല്ലെങ്കിലും നമ്മൾ ജോലി ചെയ്തതല്ലേ, പണം ചോദിക്കാൻ അവകാശമില്ലേ?'), ('V', 'V', 'സ്നേഹേ, തർക്കം വന്നാൽ കോടതിയിൽ തെളിയിക്കാൻ ബുദ്ധിമുട്ടാകും.'), ('A', 'A', 'എഴുതി തയ്യാറാക്കിയ രേഖകൾ ഇല്ലാത്തത് വലിയ തിരിച്ചടിയാണ്.'), ('V', 'wide', 'എല്ലാ ഇടപാടുകൾക്കും കൃത്യമായ രേഖകൾ സൂക്ഷിക്കുക.')],
 'രേഖകൾ സൂക്ഷിക്കൂ\nതർക്കങ്ങൾ അകറ്റൂ', topics.CTAS['contract'][0], theme='crm',
 cap_ml='രേഖകൾ ഇല്ലാത്ത ഇടപാടുകളിൽ പണം തിരിച്ചുപിടിക്കാൻ എത്രമാത്രം ബുദ്ധിമുട്ടാണ്? നിങ്ങളുടെ അനുഭവങ്ങൾ പങ്കുവെക്കൂ.',
 cap_en='How difficult is it to recover money in transactions without records? Share your experiences.',
 cap_mg='Rekhakal illatha idapadukalil panam thirichupidikkan ethramathram ബുദ്ധിമുട്ടാണ്? Ningalude anubhavangal പങ്കുവെക്കൂ.')

duo('kcd058', 'staff_contract', 'A', 'metro', 'സ്റ്റാഫ് പെട്ടെന്ന് ജോലി വിട്ടുപോയാലോ', [('A', 'wide', 'കിരണേ, ഒരു മുന്നറിയിപ്പും ഇല്ലാതെ സ്റ്റാഫ് നാളെ മുതൽ വരാൻ പറ്റില്ല എന്ന് പറഞ്ഞു.'), ('V', 'V', 'അഞ്ജലീ, അതിന് നമുക്ക് നോട്ടിസ് പിരീഡ് വ്യവസ്ഥകൾ ഉണ്ടായിരുന്നില്ലേ?'), ('A', 'A', 'അതൊന്നും കരാറിൽ എഴുതി വെച്ചിരുന്നില്ല.'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ നിയമങ്ങളും നോട്ടിസ് കാലാവടിയും വ്യക്തമാക്കണം.')],
 'നോട്ടിസ് പിരീഡ് വേണം\nപ്രശ്നങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['contract'][0], theme='new',
 cap_ml='ജീവനക്കാർ പെട്ടെന്ന് ജോലി ഉപേക്ഷിച്ചു പോയാൽ ബിസിനസ് പ്രതിസന്ധിയിലാകാതിരിക്കാൻ എന്ത് ചെയ്യണം? നിങ്ങളുടെ അഭിപ്രായങ്ങൾ അറിയിക്കൂ.',
 cap_en='What to do to avoid business crisis when employees leave suddenly? Let us know your views.',
 cap_mg='Jeevanakkarkar pettannu joli upekshichu poyal business പ്രതിസന്ധിയിലakathirikkan entu cheyyanam?')
