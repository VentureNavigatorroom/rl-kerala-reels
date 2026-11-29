# dpr tips 02 (30 Nov, 04:17 slot), theme="tip".
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_PROJECTREPORT, CTA_DPR = topics.CTA_PROJECTREPORT, topics.CTA_DPR

duo('dpt002', 'term_loan', 'A', 'office', 'DPR\nഎന്നാൽ\nഎന്ത്?', [('A', 'wide', 'രാഹുലേ, എല്ലാവരും DPR, DPR എന്ന് പറയുന്നു. അതെന്താ?'), ('V', 'V', 'നേഹേ, ഡീറ്റെയിൽഡ് പ്രോജക്ട് റിപ്പോർട്ട്. അക്കങ്ങളോടു കൂടിയ ബിസിനസ് പ്ലാൻ.'), ('A', 'A', 'ആരാ ചോദിക്കുക?'), ('V', 'V', 'ലോണിന് ബാങ്ക്, സ്കീമിന് അതിന്റെ ഓഫീസ്. ചിലപ്പോൾ ഇൻവെസ്റ്ററും.'), ('A', 'wide', 'അപ്പോൾ ആദ്യം എനിക്ക് തന്നെ ഉപകാരം.'), ('V', 'wide', 'അക്കമുള്ള പ്ലാനാണ് DPR.')],
 'അക്കമുള്ള\nപ്ലാനാണ് DPR', CTA_DPR, theme='tip',
 cap_ml='DPR എന്നാൽ ഡീറ്റെയിൽഡ് പ്രോജക്ട് റിപ്പോർട്ട്: ചെലവ്, ഫണ്ടിംഗ്, വിൽപ്പന, ലാഭം, തിരിച്ചടവ് എന്നിവയുള്ള ബിസിനസ് പ്ലാൻ. ബാങ്കും സ്കീമുകളും ഇത് ചോദിക്കും. നിങ്ങൾക്ക് DPR ഉണ്ടോ?',
 cap_en='DPR means detailed project report: your business plan with cost, funding, sales, profit and repayment figures. Banks and schemes ask for it. Do you have one?',
 cap_mg='DPR ennaal detailed project report: chelavu, funding, vilppana, laabham, thiricchadavu ennivayulla business plan. Bankum schemukalum ithu chodikkum. Ningalkku DPR undo?')

duo('dpt003', 'term_loan', 'B', 'gym', 'DSCR:\n3 ചുവടിൽ', [('A', 'wide', 'ജസ്റ്റിനേ, DSCR എങ്ങനെ കണക്കാക്കും? ലളിതമായി പറ.'), ('V', 'V', 'റിയേ, ഒന്ന്, ഓരോ വർഷവും തിരിച്ചടവിന് കിട്ടുന്ന വരുമാനം എടുക്കുക.'), ('A', 'A', 'രണ്ട്?'), ('V', 'V', 'ആ വർഷം അടയ്ക്കേണ്ട തവണകളും പലിശയും കൂട്ടുക. മൂന്ന്, ആദ്യത്തേതിനെ രണ്ടാമത്തേത് കൊണ്ട് ഹരിക്കുക.'), ('A', 'wide', 'ഓരോ വർഷത്തിനും വേറെ വേറെ.'), ('V', 'wide', 'വരുമാനം ÷ തവണ.')],
 'വരുമാനം ÷ തവണ', CTA_PROJECTREPORT, theme='tip',
 cap_ml='DSCR (ഡെറ്റ് സർവീസ് കവറേജ് റേഷ്യോ) 3 ചുവടിൽ: തിരിച്ചടവിന് കിട്ടുന്ന വരുമാനം, ആ വർഷത്തെ തവണയും പലിശയും, ആദ്യത്തേത് രണ്ടാമത്തേത് കൊണ്ട് ഹരിക്കുക. ഓരോ വർഷത്തിനും വേറെ കണക്കാക്കുക. നിങ്ങളുടേത് എത്ര?',
 cap_en='DSCR (debt service coverage ratio) in three steps: take the income available for repayment, add up that year’s instalments and interest, divide the first by the second. Work it out for each year. What is yours?',
 cap_mg='DSCR 3 chuvadil: thiricchadavinu kittunna varumaanam, aa varshatthe thavanayum palishayum, aadyatthethu randaamatthethu kondu harikkuka. Oro varshatthinum vere kanakkaakkuka. Ningaludethu ethra?')

duo('dpt004', 'pmegp_dpr', 'A', 'classroom', 'റിപ്പോർട്ട്\nകൊടുക്കും മുമ്പ്:\n4 ചെക്ക്', [('A', 'wide', 'ആദർശേ, നാളെ റിപ്പോർട്ട് കൊടുക്കും. അവസാനം എന്ത് നോക്കണം?'), ('V', 'V', 'നിമ്മീ, ഒന്ന്, ഫോമിലെയും റിപ്പോർട്ടിലെയും അക്കങ്ങൾ ഒന്നാണോ.'), ('A', 'A', 'രണ്ട്?'), ('V', 'V', 'ക്വട്ടേഷനുകൾ ചെലവുമായി ഒക്കുന്നോ. മൂന്ന്, സ്വന്തം വിഹിതം എഴുതിയോ. നാല്, ചെക്ക്‌ലിസ്റ്റിലെ രേഖകൾ എല്ലാമുണ്ടോ.'), ('A', 'wide', 'ഒരു തവണ കൂടി വായിക്കാം.'), ('V', 'wide', 'നാല് ചെക്ക്, ഒരു മടക്കം കുറവ്.')],
 'നാല് ചെക്ക്,\nഒരു മടക്കം കുറവ്', CTA_DPR, theme='tip',
 cap_ml='പ്രോജക്ട് റിപ്പോർട്ട് കൊടുക്കും മുമ്പ് 4 ചെക്ക്: ഫോമിലെയും റിപ്പോർട്ടിലെയും അക്കങ്ങൾ, ക്വട്ടേഷനുകളും ചെലവും, സ്വന്തം വിഹിതം, ചെക്ക്‌ലിസ്റ്റിലെ രേഖകൾ. ഇത് തിരിച്ചയക്കൽ കുറയ്ക്കും. ഏതാണ് നിങ്ങൾ മറക്കാറ്?',
 cap_en='Four checks before you submit a project report: the form and report figures match, quotations match the cost, your own contribution is shown, and every checklist document is attached. Which one do you usually miss?',
 cap_mg='Project report kodukkum mumbu 4 check: formileyum reportileyum akkangal, quotationukalum chelavum, swantham vihitham, checklistile rekhakal. Ithu thiricchayakkal kuraykkum. Ethaanu ningal marakkaaru?')

duo('dpt005', 'expansion', 'B', 'rooftop', 'പുതിയ ബിസിനസ്\nvs\nവിപുലീകരണം', [('A', 'wide', 'ശ്യാമേ, കട വലുതാക്കാനുള്ള റിപ്പോർട്ടും പുതിയതിന്റേതും ഒരുപോലെയാണോ?'), ('V', 'V', 'ആര്യേ, അല്ല. വിപുലീകരണത്തിന് കഴിഞ്ഞ വർഷങ്ങളുടെ കണക്കും റിട്ടേണുകളും ബാങ്ക് നോക്കും.'), ('A', 'A', 'പുതിയതിനോ?'), ('V', 'V', 'കണക്കില്ലാത്തതുകൊണ്ട് മാർക്കറ്റ്, നിങ്ങളുടെ പരിചയം, ക്വട്ടേഷനുകൾ എന്നിവയിൽ കൂടുതൽ വിശദീകരണം വേണം.'), ('A', 'wide', 'പഴയ കണക്കാണ് വിപുലീകരണത്തിന്റെ തെളിവ്.'), ('V', 'wide', 'പഴയ കണക്ക്, പുതിയ പ്ലാൻ.')],
 'പഴയ കണക്ക്,\nപുതിയ പ്ലാൻ', CTA_PROJECTREPORT, theme='tip',
 cap_ml='വിപുലീകരണ റിപ്പോർട്ടിൽ കഴിഞ്ഞ വർഷങ്ങളുടെ കണക്കും റിട്ടേണുകളും പ്രധാനമാണ്. പുതിയ ബിസിനസിന് മാർക്കറ്റ്, നിങ്ങളുടെ പരിചയം, ക്വട്ടേഷനുകൾ എന്നിവയിൽ കൂടുതൽ വിശദീകരണം വേണം. നിങ്ങളുടേത് ഏതാണ്?',
 cap_en='An expansion report leans on past accounts and returns. A new business has no history, so it needs more on the market, your experience and quotations. Which one is yours?',
 cap_mg='Vipuleekarana reportil kazhinja varshangalude kanakkum returnukalum pradhaanamaanu. Puthiya businessinu market, ningalude parichayam, quotationukal ennivayil kooduthal vishadeekaranam venam. Ningaludethu ethaanu?')
