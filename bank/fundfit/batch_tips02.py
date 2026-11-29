# fundfit tips 02 (30 Nov, 04:17 slot), theme="tip".
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_FUNDFIT, CTA_WORKINGCAP = topics.CTA_FUNDFIT, topics.CTA_WORKINGCAP

duo('fft002', 'profitable_shop', 'A', 'office', 'CGTMSE\nഎന്നാൽ\nഎന്ത്?', [('A', 'wide', 'രാഹുലേ, ഈട് ഇല്ലാതെ ലോൺ കിട്ടാൻ CGTMSE എന്ന് കേട്ടു. അതെന്താ?'), ('V', 'V', 'നേഹേ, ചെറുകിട സംരംഭങ്ങൾക്കുള്ള കേന്ദ്ര ക്രെഡിറ്റ് ഗ്യാരന്റി സ്കീം. ബാങ്കിന് ഗ്യാരന്റി, നിങ്ങൾക്ക് ഈടില്ലാത്ത ലോൺ.'), ('A', 'A', 'അപ്പോൾ ലോൺ ഉറപ്പാണോ?'), ('V', 'V', 'ഇല്ല. യോഗ്യതയും ലോൺ കൊടുക്കണോ എന്നതും ബാങ്ക് തന്നെ തീരുമാനിക്കും.'), ('A', 'wide', 'അപ്പോൾ നല്ല റിപ്പോർട്ട് ഇപ്പോഴും വേണം.'), ('V', 'wide', 'ഗ്യാരന്റി ബാങ്കിന്, തീരുമാനവും ബാങ്കിന്.')],
 'ഗ്യാരന്റി ബാങ്കിന്,\nതീരുമാനവും ബാങ്കിന്', CTA_FUNDFIT, theme='tip',
 cap_ml='CGTMSE (ക്രെഡിറ്റ് ഗ്യാരന്റി ഫണ്ട് ട്രസ്റ്റ് ഫോർ മൈക്രോ ആൻഡ് സ്മോൾ എന്റർപ്രൈസസ്) വഴി യോഗ്യതയുള്ള ചെറുകിട സംരംഭങ്ങൾക്ക് ഈട് ഇല്ലാതെ ലോൺ നൽകാൻ ബാങ്കുകൾക്ക് കഴിയും. ലോൺ കൊടുക്കണോ എന്നത് ബാങ്കിന്റെ തീരുമാനം. നിങ്ങൾ ഇത് ചോദിച്ചിട്ടുണ്ടോ?',
 cap_en='Through CGTMSE (Credit Guarantee Fund Trust for Micro and Small Enterprises), member banks can give eligible micro and small units loans without collateral. Whether to lend is still the bank’s decision. Have you asked about it?',
 cap_mg='CGTMSE vazhi yogyathayulla cherukida samrambhangalkku eedu illaathe loan nalkaan bankukalkku kazhiyum. Loan kodukkano ennathu bankinte theerumaanam. Ningal ithu chodicchittundo?')

duo('fft003', 'stock_credit', 'B', 'classroom', 'വർക്കിംഗ്\nക്യാപിറ്റൽ\nഎന്നാൽ എന്ത്?', [('A', 'wide', 'ആദർശേ, ലാഭമുണ്ട്, പക്ഷേ മാസാവസാനം കയ്യിൽ കാശില്ല. എന്താ കാരണം?'), ('V', 'V', 'നിമ്മീ, പണം സ്റ്റോക്കിലും കിട്ടാനുള്ള ബില്ലുകളിലും കുടുങ്ങി. ദൈനംദിന നടത്തിപ്പിനുള്ള ഈ പണമാണ് വർക്കിംഗ് ക്യാപിറ്റൽ.'), ('A', 'A', 'അതിന് ലോണുണ്ടോ?'), ('V', 'V', 'ക്യാഷ് ക്രെഡിറ്റ്, ഓവർഡ്രാഫ്റ്റ് പോലുള്ള ലിമിറ്റുകൾ. ആവശ്യത്തിന് എടുക്കാം, എടുത്തതിന് പലിശ.'), ('A', 'wide', 'ലാഭം കടലാസിൽ, കാശ് സ്റ്റോക്കിൽ.'), ('V', 'wide', 'ലാഭവും കാശും രണ്ടാണ്.')],
 'ലാഭവും\nകാശും രണ്ടാണ്', CTA_WORKINGCAP, theme='tip',
 cap_ml='വർക്കിംഗ് ക്യാപിറ്റൽ എന്നാൽ സ്റ്റോക്കിനും കിട്ടാനുള്ള ബില്ലുകൾക്കും ദൈനംദിന ചെലവിനുമായി കുടുങ്ങുന്ന പണം. ക്യാഷ് ക്രെഡിറ്റ്, ഓവർഡ്രാഫ്റ്റ് പോലുള്ള ലിമിറ്റുകൾ ഇതിനാണ്. നിങ്ങളുടെ പണം എവിടെ കുടുങ്ങുന്നു?',
 cap_en='Working capital is the money tied up in stock, unpaid customer bills and daily running costs. Limits like cash credit and overdraft are meant for it. Where does your cash get stuck?',
 cap_mg='Working capital ennaal stockinum kittaanulla billukalkkum dainamdina chelavinumaayi kudungunna panam. Cash credit, overdraft polulla limitukal ithinaanu. Ningalude panam evide kudungunnu?')

duo('fft004', 'stock_credit', 'A', 'hospital', 'കടമായി സ്റ്റോക്ക്:\nചെലവ് നോക്കാൻ\n3 ചുവട്', [('A', 'wide', 'ജോസഫേ, സപ്ലയർ തൊണ്ണൂറ് ദിവസം കടം തരും. അത് ഫ്രീ അല്ലേ?'), ('V', 'V', 'ലക്ഷ്മീ, നോക്കാം. ഒന്ന്, പണം ഉടൻ കൊടുത്താൽ എത്ര കുറച്ച് തരുമെന്ന് ചോദിക്കുക.'), ('A', 'A', 'രണ്ട്?'), ('V', 'V', 'ആ വ്യത്യാസം ഒരു വർഷത്തേക്ക് കണക്കാക്കുക. മൂന്ന്, ബാങ്ക് ലിമിറ്റിന്റെ പലിശയുമായി തട്ടിച്ചു നോക്കുക.'), ('A', 'wide', 'കടം ഫ്രീയാണെന്ന് തോന്നും, പക്ഷേ ആ കുറവ് നഷ്ടമാകുന്നു.'), ('V', 'wide', 'ഫ്രീ കടത്തിനും ചെലവുണ്ട്.')],
 'ഫ്രീ കടത്തിനും\nചെലവുണ്ട്', CTA_WORKINGCAP, theme='tip',
 cap_ml='കടമായി സ്റ്റോക്ക് എടുക്കും മുമ്പ് 3 ചുവട്: ഉടൻ പണം കൊടുത്താൽ എത്ര കുറച്ചു തരുമെന്ന് ചോദിക്കുക, ആ വ്യത്യാസം വർഷത്തേക്ക് കണക്കാക്കുക, ബാങ്ക് ലിമിറ്റിന്റെ പലിശയുമായി താരതമ്യം ചെയ്യുക. നിങ്ങൾ ഇത് കണക്കാക്കിയിട്ടുണ്ടോ?',
 cap_en='Three steps before taking stock on credit: ask how much less you would pay in cash now, work out that difference over a year, and compare it with the interest on a bank working-capital limit. Have you done the maths?',
 cap_mg='Kadamaayi stock edukkum mumbu 3 chuvadu: udan panam koduthaal ethra kuracchu tharumennu chodikkuka, aa vyathyaasam varshatthekku kanakkaakkuka, bank limitinte palishayumaayi thaarathamyam cheyyuka. Ningal ithu kanakkaakkiyittundo?')

duo('fft005', 'partnership_raise', 'B', 'rooftop', 'പാർട്ണർഷിപ്പിൽ\nഇൻവെസ്റ്റർ:\n2 വഴി', [('A', 'wide', 'ശ്യാമേ, ഞങ്ങളുടെ പാർട്ണർഷിപ്പ് ഫേമിൽ ഒരാൾ പണം ഇടാമെന്ന്. ഷെയർ കൊടുക്കാമോ?'), ('V', 'V', 'ആര്യേ, പാർട്ണർഷിപ്പിൽ ഷെയറില്ല. ഒന്ന്, അയാളെ പാർട്ണറാക്കാം, പക്ഷേ ബാധ്യതയും പങ്കിടും.'), ('A', 'A', 'രണ്ടാമത്തേത്?'), ('V', 'V', 'ആദ്യം LLP ആയോ, അതായത് ലിമിറ്റഡ് ലയബിലിറ്റി പാർട്ണർഷിപ്പ്, പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിയായോ മാറ്റുക.'), ('A', 'wide', 'ഏത് വഴിയായാലും എല്ലാ പാർട്ണർമാരുടെയും സമ്മതം വേണം.'), ('V', 'wide', 'ഷെയർ വേണമെങ്കിൽ ആദ്യം കമ്പനി.')],
 'ഷെയർ വേണമെങ്കിൽ\nആദ്യം കമ്പനി', CTA_FUNDFIT, theme='tip',
 cap_ml='പാർട്ണർഷിപ്പ് ഫേമിന് ഷെയറില്ല: ഇൻവെസ്റ്ററെ പാർട്ണറാക്കാം (ബാധ്യത പങ്കിടും), അല്ലെങ്കിൽ ആദ്യം LLP-യോ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിയോ ആക്കുക. എല്ലാ പാർട്ണർമാരുടെയും സമ്മതം വേണം. നിങ്ങളുടേത് ഏത് തരമാണ്?',
 cap_en='A partnership firm has no shares: an investor can join as a partner (sharing liability), or the firm first becomes an LLP or private limited company. Every partner’s consent matters. What form is your business?',
 cap_mg='Partnership firminu shareilla: investore partner aakkaam (baadhyatha pankidum), allenkil aadyam LLP-yo private limited companyo aakkuka. Ella partnermaarudeyum sammatham venam. Ningaludethu ethu tharamaanu?')
