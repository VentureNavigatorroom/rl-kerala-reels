# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd121', 'selling_business', 'B', 'office', 'ബിസിനസ് വിൽക്കുമ്പോൾ\nആദ്യം ചോദിക്കുന്നത്\nഈ രേഖയാണ്!', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് കൈമാറാൻ നോക്കുമ്പോൾ ആൾക്കാർ ഡാറ്റ റൂം ചോദിക്കും.'), ('V', 'V', 'നേഹ, ഡാറ്റ റൂം എന്ന് വെച്ചാൽ എന്താ?'), ('A', 'A', 'എല്ലാ പ്രധാന രേഖകളും സുരക്ഷിതമായി വെച്ച ഒരു ഓൺലൈൻ ഫോൾഡർ.'), ('V', 'wide', 'കമ്പനിയുടെ ചരിത്രം മുഴുവൻ ഒറ്റ ഫോൾഡറിൽ കിട്ടും.')],
 'കൈമാറ്റം എളുപ്പമാക്കാൻ\nഡാറ്റ റൂം വേണം', topics.CTAS['dr'][0], theme='crm',
 cap_ml='ബിസിനസ് വിൽക്കുമ്പോഴും വാങ്ങുമ്പോഴും ഡാറ്റ റൂം വളരെ അത്യാവശ്യമാണ്. നിങ്ങളുടെ കമ്പനി രേഖകൾ എല്ലാം ഒരു ഫോൾഡറിൽ എങ്ങനെ സൂക്ഷിക്കാം? കൂടുതൽ അറിയാൻ താഴെയുള്ള കീവേഡ് കമന്റ് ചെയ്യൂ.',
 cap_en='When selling or buying a business, a data room is essential. How to organize all your company documents in one secure folder? Comment below to know more.',
 cap_mg='Business vilkumbol data room athyavasyamanu. Ningalude company rekakal ellam oru folderil engane sookshikkam? Kooduthal ariyan keeword comment cheyyoo.')

duo('drd122', 'investor_asked', 'B', 'rooftop', 'ഇൻവെസ്റ്റർ ചോദിച്ചു\nഡാറ്റ റൂം ലിങ്ക്.\nഎവിടെ വെക്കും?', [('A', 'wide', 'ശ്യാമേ, ഇൻവെസ്റ്റർമാർ ഫണ്ടിംഗിന് മുമ്പ് ഡാറ്റ റൂം ലിങ്ക് ചോദിക്കും.'), ('V', 'V', 'ആര്യേ, അത് എങ്ങനെയുള്ള ഫോൾഡർ ആണ്?'), ('A', 'A', 'ഇൻകോർപ്പറേഷൻ രേഖകളും, ബാലൻസ് ഷീറ്റും ഉള്ള ഒരു സുരക്ഷിത ഫോൾഡർ.'), ('V', 'wide', 'കൃത്യമായ രേഖകൾ കാണിച്ചാൽ വിശ്വാസ്യത കൂടും.')],
 'രേഖകൾ കൃത്യമായാൽ\nഇൻവെസ്റ്റർ ഹാപ്പി', topics.CTAS['dr'][0], theme='faq',
 cap_ml='ഫണ്ടിംഗിനായി ഇൻവെസ്റ്റർമാരെ കാണുമ്പോൾ ഡാറ്റ റൂം ചോദിക്കാറുണ്ട്. അതിൽ എന്തൊക്കെ രേഖകൾ വെക്കണം എന്ന് നോക്കാം. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en="Investors ask for a data room before funding. Let's see what documents to put in it. Comment below for more information.",
 cap_mg='Fundingayi investorukale kanumbol data room chodikkarundu. Athil enthokke rekakal vekkanam ennu nokkam. Kooduthal vivarangalkku comment cheyyoo.')

duo('drd124', 'unregistered_dr', 'A', 'classroom', 'കമ്പനി രജിസ്റ്റർ\nചെയ്യാതെ ഡാറ്റ റൂം\nഉണ്ടാക്കാമോ?', [('A', 'wide', 'ആദർശേ, ബിസിനസ് തുടങ്ങുന്നതേയുള്ളൂ, ഡാറ്റ റൂം വേണമെങ്കിൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'നിമ്മീ, രജിസ്ട്രേഷൻ ഇല്ലെങ്കിൽ പിന്നെ എന്ത് വെക്കും?'), ('A', 'A', 'ആദ്യം കമ്പനി രജിസ്ട്രേഷനും പാൻ കാർഡും ശരിയാക്കണം.'), ('V', 'wide', 'അതിന് ശേഷമാണ് ഡാറ്റ റൂമിലേക്ക് രേഖകൾ മാറ്റേണ്ടത്.')],
 'രജിസ്ട്രേഷനാണ് ആദ്യം,\nപിന്നെയാണ് ഡാറ്റ റൂം', topics.CTAS['dr'][0], theme='crm',
 cap_ml='ബിസിനസ് രജിസ്റ്റർ ചെയ്ത ശേഷം മാത്രമേ ഡാറ്റ റൂം പൂർണ്ണമാകുകയുള്ളൂ. ആദ്യ ഘട്ടത്തിൽ വേണ്ട രേഖകൾ എന്തൊക്കെയാണ്? അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Data rooms are complete only after business registration. What are the documents needed in the first stage? Comment to know.',
 cap_mg='Business register cheyda sesham mathram data room purnamakullu. Adiva kattathil venda rekakal enthokayanu? Ariyan comment cheyyoo.')

duo('drt127', 'raising_first', 'A', 'gym', '3 കാര്യം:\nഡാറ്റ റൂം തയ്യാറാക്കാൻ\nഇവ ശ്രദ്ധിക്കൂ', [('A', 'wide', 'ജസ്റ്റിനേ, ഡാറ്റ റൂം ഉണ്ടാക്കുമ്പോൾ പലരും വരുത്തുന്ന തെറ്റുകൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'റിയാ, ഫോൾഡറുകളുടെ പേര് മാറ്റിവെക്കുന്നതാണോ പ്രശ്നം?'), ('A', 'A', 'ഒന്ന്, രേഖകൾ കൃത്യമായി അപ്ഡേറ്റ് ചെയ്യുക. രണ്ട്, ആക്\u200cസസ് കൺട്രോൾ കൊടുക്കുക.'), ('V', 'wide', 'മൂന്ന്, പഴയ വേർഷനുകൾ മാറ്റി പുതിയത് വെക്കുക.')],
 'ഈ മൂന്ന് കാര്യം\nശ്രദ്ധിച്ചാൽ വിജയം', topics.CTAS['dr'][1], theme='tip',
 cap_ml='ബിസിനസ് ഡാറ്റ റൂം തയ്യാറാക്കുമ്പോൾ ഓർക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്കായി ഈ വീഡിയോ ഷെയർ ചെയ്യൂ. കൂടുതൽ അറിയാൻ DILIGENCE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Important things to remember when preparing a business data room. Share this video with your friends. Comment DILIGENCE to know more.',
 cap_mg='Business data room thayarakkumbol orkenda pradhana karyangal. Ningalude suhruthukalkkayi ee video share cheyyoo. Kooduthal ariyan DILIGENCE ennu comment cheyyoo.')

