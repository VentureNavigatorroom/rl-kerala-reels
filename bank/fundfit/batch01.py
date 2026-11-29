# fundfit batch 01 (28 Nov night): seed 3D reels. Facts only from topics.FACTS_FUNDFIT. No prices, no promised results.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_FUNDFIT, CTA_WORKINGCAP = topics.CTA_FUNDFIT, topics.CTA_WORKINGCAP

duo('ffd001', 'profitable_shop', 'A', 'office', 'ലാഭമുള്ള കട.\nപങ്കാളിക്ക് പാതി\nകൊടുക്കണോ?', [('A', 'wide', 'രാഹുലേ, കട നന്നായി ലാഭത്തിൽ പോകുന്നു. വലുതാക്കാൻ പണത്തിന് ഒരു ഇൻവെസ്റ്റർക്ക് ഷെയർ കൊടുക്കാൻ ആലോചിക്കുന്നു.'), ('V', 'V', 'നേഹ, ലോണിന്റെ പലിശ കൂടുതലാണെന്ന് തോന്നിയോ?'), ('A', 'A', 'അതെ. പലിശ പേടിയാണ്.'), ('V', 'V', 'ലോൺ തിരിച്ചടച്ചാൽ തീർന്നു. ഷെയർ കൊടുത്താൽ എല്ലാ വർഷവും ലാഭത്തിന്റെ പങ്ക് പോകും.'), ('A', 'wide', 'രണ്ടും വർഷം തോറുമുള്ള ചെലവായി കണക്കാക്കി താരതമ്യം ചെയ്യുക.'), ('V', 'wide', 'പലിശ പേടി, പങ്ക് അതിലും വലുത്.')],
 'പലിശ പേടി,\nപങ്ക് അതിലും വലുത്', CTA_FUNDFIT, theme='crm',
 cap_ml='ലാഭത്തിൽ നടക്കുന്ന ബിസിനസിന് ഇക്വിറ്റി കൊടുത്താൽ എല്ലാ വർഷവും ലാഭത്തിന്റെ പങ്ക് പോകും; ലോൺ തിരിച്ചടച്ചാൽ തീർന്നു. രണ്ടിന്റെയും വർഷച്ചെലവ് കണക്കാക്കി താരതമ്യം ചെയ്യൂ. നിങ്ങൾ ലോണോ ഇൻവെസ്റ്ററോ നോക്കുന്നത്?',
 cap_en="His shop is profitable and he's thinking of giving a share to an investor because loan interest feels high. A loan ends when it's repaid; equity takes a share of the profit every year. Compare the yearly cost of both. Which are you considering?",
 cap_mg='Laabhathil nadakkunna business-inu equity koduthaal ella varshavum laabhathinte panku pokum; loan thiricchadachaal theernnu. Randintem varshachelavu kanakkaakki thaarathamyam cheyyu. Ningal loan-o investor-o nokkunnathu?')

duo('ffd002', 'stock_credit', 'B', 'library', 'കടമായി സ്റ്റോക്ക്.\nഓരോ മാസവും\nനഷ്ടം', [('A', 'wide', 'അനൂപേ, എല്ലാ മാസവും സ്റ്റോക്ക് കടമായി വാങ്ങുന്നു. കടത്തിന് സപ്ലയർ കൂടുതൽ നിരക്ക് വാങ്ങുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് ഒരു വർഷത്തേക്ക് ശതമാനത്തിൽ എത്രയാകും എന്ന് കണക്കാക്കിയോ?'), ('A', 'A', 'ഇല്ല.'), ('V', 'V', 'പലപ്പോഴും അത് വർക്കിംഗ് ക്യാപിറ്റൽ ലോണിന്റെ പലിശയേക്കാൾ കൂടുതലായിരിക്കും.'), ('A', 'wide', 'ഉദ്യം ഉണ്ടെങ്കിൽ CGTMSE വഴി ഈടില്ലാത്ത ലോണിന് ബാങ്കിനോട് ചോദിക്കാം. തീരുമാനം ബാങ്കിന്റേത്.'), ('V', 'wide', 'കടം സൗജന്യമല്ല.')],
 'കടം\nസൗജന്യമല്ല', CTA_WORKINGCAP, theme='faq',
 cap_ml='കടമായി സ്റ്റോക്ക് വാങ്ങുന്നതിന്റെ അധിക ചെലവ് വർഷത്തേക്ക് ശതമാനത്തിൽ കണക്കാക്കി വർക്കിംഗ് ക്യാപിറ്റൽ ലോണുമായി താരതമ്യം ചെയ്യൂ. CGTMSE വഴി യോഗ്യരായ മൈക്രോ, സ്മോൾ ബിസിനസുകൾക്ക് ഈടില്ലാത്ത ലോൺ. നിങ്ങൾ എത്ര സ്റ്റോക്ക് കടമായി വാങ്ങുന്നു?',
 cap_en="She buys stock on credit every month and the supplier charges more for it. Work that extra cost out as a yearly %; it's often more than a working-capital loan. Through CGTMSE, eligible micro and small businesses can get collateral-free loans, though the bank decides. How much do you buy on credit?",
 cap_mg='Kadamaayi stock vaangunnathinte adhika chelavu varshathekku shathamaanathil kanakkaakki working capital loan-umaayi thaarathamyam cheyyu. CGTMSE vazhi yogyaraaya micro, small business-kalkku eedillaatha loan. Ningal ethra stock kadamaayi vaangunnu?')

duo('ffd003', 'partnership_raise', 'A', 'home', 'പാർട്ണർഷിപ്പ്\nഫേമിന് ഷെയർ\nഇല്ല', [('A', 'wide', 'അരുണേ, ഞാനും സുഹൃത്തും ചേർന്ന് പാർട്ണർഷിപ്പ്. ഒരു ഇൻവെസ്റ്റർക്ക് ഷെയർ കൊടുക്കാമോ?'), ('V', 'V', 'സ്നേഹേ, പാർട്ണർഷിപ്പ് ഫേമിന് ഷെയർ ഇല്ല. ഇൻവെസ്റ്റർ വന്നാൽ പാർട്ണർ ആയി ചേരണം.'), ('A', 'A', 'അപ്പോ ബാധ്യതയും പങ്കിടുമോ?'), ('V', 'V', 'അതെ. അല്ലെങ്കിൽ ആദ്യം LLP അല്ലെങ്കിൽ പ്രൈവറ്റ് ലിമിറ്റഡ് ആക്കണം.'), ('A', 'wide', 'രണ്ട് പാർട്ണർമാരുടെയും സമ്മതവും വേണം.'), ('V', 'wide', 'ആദ്യം ഘടന, പിന്നെ ഇൻവെസ്റ്റർ.')],
 'ആദ്യം ഘടന,\nപിന്നെ ഇൻവെസ്റ്റർ', CTA_FUNDFIT, theme='new',
 cap_ml='പാർട്ണർഷിപ്പ് ഫേമിന് ഷെയർ ഇല്ല: ഇൻവെസ്റ്റർ പാർട്ണറായി ചേരണം, അല്ലെങ്കിൽ ആദ്യം LLP അല്ലെങ്കിൽ പ്രൈവറ്റ് ലിമിറ്റഡ് ആക്കണം. എല്ലാ പാർട്ണർമാരുടെയും സമ്മതം വേണം. നിങ്ങളുടെ ബിസിനസ് ഏത് ഘടനയിലാണ്?',
 cap_en="Two friends run a partnership and want to give an investor shares. A partnership firm has no shares: the investor would join as a partner, sharing liability, or the business first becomes an LLP or private limited company, with every partner's consent. What structure is yours?",
 cap_mg='Partnership firm-inu share illa: investor partner aayi cheranam, allenkil aadyam LLP allenkil private limited aakkanam. Ella partners-inteyum sammatham venam. Ningalude business ethu ghadanayilaanu?')

