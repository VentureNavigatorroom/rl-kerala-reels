# fundfit toon 01 (29 Nov): 2D story series "ഷാനവാസിന്റെ കടയും കാശും", eps 1-4 (CURRICULUM fundfit angles 3, 2, 6, 9). Facts only from topics.FACTS_FUNDFIT. Never promise a loan, sanction, subsidy, rate or investor.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_FUNDFIT, CTA_WORKINGCAP = topics.CTA_FUNDFIT, topics.CTA_WORKINGCAP
SER = "ഷാനവാസിന്റെ കടയും കാശും"
CAST = {"A": ("ഷാനവാസ്", "gulf_returnee"), "B": ("ഉമ്മൂമ്മ", "ammachi"), "C": ("ജാഫർ", "shopkeeper")}

toon("ffx01", "returnee_expand", "A", CAST, "ഇൻവെസ്റ്റർ ചോദിച്ചു:\n\"നിങ്ങളുടെ\nഎക്സിറ്റ് എന്താ?\"", [
 ("A", "ഉമ്മൂമ്മാ, ഹാർഡ്‌വെയർ കടയിൽ പണം ഇടാൻ വന്ന ഇൻവെസ്റ്റർ ചോദിച്ചു, എക്സിറ്റ് എന്താണെന്ന്. ഞാൻ എവിടെ പോകാൻ?"),
 ("B", "മോനേ, നീ പോകുന്നതല്ല. അവർ ഇട്ട പണം പിന്നീട് എങ്ങനെ തിരിച്ചെടുക്കും എന്നാണ് ചോദ്യം."),
 ("A", "അതെങ്ങനെ?"),
 ("B", "അടുത്ത റൗണ്ടിൽ ഷെയർ വിൽക്കും, അല്ലെങ്കിൽ കമ്പനി വിൽപന. അതിന് ബിസിനസ് പല മടങ്ങ് വളരണം."),
 ("C", "ഒരു കട നന്നായി നടത്തുന്നത് ആ കഥ അല്ലല്ലോ ഷാനവാസേ."),
 ("B", "അതാണ്. നല്ല ലാഭമുള്ള ഒരു കടയ്ക്ക് പലപ്പോഴും ലോൺ ആണ് ചേരുക.")],
 dict(title="ഇൻവെസ്റ്റർ നോക്കുന്നത്", rows=[("വളർച്ച", "പല മടങ്ങ്"), ("എക്സിറ്റ്", "പണം തിരിച്ചെടുക്കുന്ന വഴി"), ("ഒരു നല്ല കട", "ലോൺ ചേരാം")], total=("ആദ്യ ചോദ്യം", "എന്റെ ബിസിനസ് ഏത് തരം?")),
 ["ഇൻവെസ്റ്റർ ലാഭം മാത്രമല്ല, എക്സിറ്റും നോക്കും.", "എല്ലാ നല്ല ബിസിനസും ഇൻവെസ്റ്റർ ബിസിനസ് അല്ല."],
 "എല്ലാ നല്ല കടയും\nഇൻവെസ്റ്റർ കട അല്ല", CTA_FUNDFIT, mentor="B", series=SER, ep=1, next="ഉത്സവ സീസണിന് സ്റ്റോക്ക് പണം", scene="shop", theme="crm",
 cap_ml="ഇൻവെസ്റ്ററിന്റെ \"എക്സിറ്റ്\" എന്നാൽ അവർ ഇട്ട പണം പിന്നീട് തിരിച്ചെടുക്കുന്ന വഴി: അടുത്ത റൗണ്ടിൽ ഷെയർ വിൽക്കൽ, കമ്പനി വിൽപന പോലെ. അതിന് പല മടങ്ങ് വളർച്ച വേണം. സ്ഥിരം ലാഭമുള്ള ഒരു കടയ്ക്ക് പലപ്പോഴും ലോണാണ് ചേരുക. നിങ്ങളുടെ ബിസിനസ് ഏത് തരമാണ്?",
 cap_en="The investor asked Shanavas about his 'exit' and he had no idea. An exit is how an investor gets the money back later: selling shares in a later round or a sale of the company, which needs a business that can grow many times. A steady, profitable shop often suits a loan better. Which kind is yours?",
 cap_mg="Investor-inte 'exit' ennaal avar itta panam pinneedu thiricchedukkunna vazhi: adutha round-il share vilkkal, company vilpana pole. Athinu pala madangu valarccha venam. Sthiram laabhamulla oru kadaykku palappozhum loan aanu cheruka. Ningalude business ethu tharamaanu?")

toon("ffx02", "stock_credit", "B", CAST, "ഉത്സവ സീസൺ\nവരുന്നു.\nസ്റ്റോക്കിന് പണമില്ല", [
 ("A", "ഉമ്മൂമ്മാ, ഉത്സവ സീസണിന് മുമ്പ് സ്റ്റോക്ക് നിറയ്ക്കണം. കയ്യിൽ പണമില്ല. ഇൻവെസ്റ്ററെ വിളിക്കട്ടെ?"),
 ("B", "മോനേ, ഇത് ദിവസ നടത്തിപ്പിനുള്ള പണമാണ്. അതിന് വർക്കിംഗ് ക്യാപിറ്റൽ എന്ന് പറയും."),
 ("A", "അതിന് പ്രത്യേക ലോൺ ഉണ്ടോ?"),
 ("B", "ബാങ്കിൽ ക്യാഷ് ക്രെഡിറ്റ്, ഓവർഡ്രാഫ്റ്റ് പോലുള്ള ലിമിറ്റുകൾ ഉണ്ട്. ആവശ്യത്തിന് എടുക്കാം, വിറ്റ് പണം വരുമ്പോൾ തിരിച്ചിടാം."),
 ("C", "സ്റ്റോക്ക് വിറ്റുപോകും. പക്ഷേ ഷെയർ കൊടുത്താൽ അത് തിരിച്ചുവരില്ല."),
 ("B", "അതുകൊണ്ട് കുറച്ച് മാസത്തെ ആവശ്യത്തിന് എന്നേക്കുമുള്ള പങ്ക് കൊടുക്കരുത്.")],
 dict(title="സ്റ്റോക്കിനുള്ള പണം", rows=[("ആവശ്യം", "കുറച്ച് മാസം"), ("ചേരുന്നത്", "വർക്കിംഗ് ക്യാപിറ്റൽ ലിമിറ്റ്"), ("ഷെയർ കൊടുത്താൽ", "എന്നേക്കും")], total=("താൽക്കാലിക ആവശ്യം", "താൽക്കാലിക പണം")),
 ["ദിവസ നടത്തിപ്പിന്റെ പണത്തിന് ഷെയർ കൊടുക്കരുത്.", "ലിമിറ്റിന്റെ നിബന്ധനകൾ ബാങ്കിനോട് വ്യക്തമായി ചോദിക്കുക."],
 "താൽക്കാലിക ആവശ്യത്തിന്\nതാൽക്കാലിക പണം", CTA_WORKINGCAP, mentor="B", series=SER, ep=2, next="ഈട് വെക്കാൻ വസ്തുവില്ല", scene="shop", theme="crm",
 cap_ml="സ്റ്റോക്ക് പോലുള്ള ദിവസ നടത്തിപ്പിനുള്ള പണമാണ് വർക്കിംഗ് ക്യാപിറ്റൽ. ബാങ്കിലെ ക്യാഷ് ക്രെഡിറ്റ്, ഓവർഡ്രാഫ്റ്റ് പോലുള്ള ലിമിറ്റുകളിൽ നിന്ന് ആവശ്യത്തിന് എടുത്ത് വിറ്റ് പണം വരുമ്പോൾ തിരിച്ചിടാം. കുറച്ച് മാസത്തെ ആവശ്യത്തിന് എന്നേക്കുമുള്ള ഷെയർ കൊടുക്കണോ? സീസണിന് സ്റ്റോക്ക് എടുക്കുന്ന സുഹൃത്തിന് അയച്ചുകൊടുക്കൂ.",
 cap_en="Festival season is coming and he wants an investor to fund the stock. That's working capital, money for running the business day to day: bank limits like cash credit or an overdraft let you draw what you need and pay it back as sales come in. Don't give a permanent share for a few months' need. Send this to a friend stocking up for the season.",
 cap_mg="Stock pole ulla divasa nadatthippinulla panamaanu working capital. Bank-ile cash credit, overdraft pole ulla limit-ukalil ninnu aavashyathinu edutthu vittu panam varumpol thiricchidaam. Kurachu maasathe aavashyathinu ennekkumulla share kodukkano? Season-inu stock edukkunna suhruthinu ayacchukodukku.")

toon("ffx03", "returnee_expand", "A", CAST, "\"ഈട് വെക്കാൻ\nവീടില്ല,\nലോൺ കിട്ടില്ല\"", [
 ("C", "ഷാനവാസേ, ഈട് വെക്കാൻ വസ്തുവില്ലാതെ ബാങ്ക് ലോൺ തരില്ല. ഇൻവെസ്റ്റർ മാത്രമാണ് വഴി."),
 ("A", "ഉമ്മൂമ്മാ, അത് ശരിയാണോ?"),
 ("B", "എല്ലായ്പ്പോഴും അല്ല മോനേ. സി.ജി.ടി.എം.എസ്.ഇ എന്ന സർക്കാർ ഗ്യാരന്റി പദ്ധതി ഉണ്ട്."),
 ("A", "അതെന്താ?"),
 ("B", "യോഗ്യതയുള്ള ചെറുകിട സംരംഭങ്ങൾക്ക് ഈടില്ലാതെ ലോൺ കൊടുക്കാൻ ബാങ്കിന് സർക്കാരിന്റെ ഗ്യാരന്റി. 2025 ഏപ്രിൽ മുതൽ പത്ത് കോടി വരെ."),
 ("B", "പക്ഷേ ലോൺ കൊടുക്കണോ എന്ന് തീരുമാനിക്കുന്നത് ബാങ്കാണ്. നല്ല കണക്കുമായി ചെല്ല്.")],
 dict(title="ഈടില്ലാത്ത ലോൺ", rows=[("പദ്ധതി", "സി.ജി.ടി.എം.എസ്.ഇ"), ("ആർക്ക്", "യോഗ്യതയുള്ള ചെറുകിട സംരംഭം"), ("പരിധി", "പത്ത് കോടി വരെ"), ("തീരുമാനം", "ബാങ്കിന്റേത്")], total=("ഈട് ഇല്ല", "വഴി അടഞ്ഞില്ല")),
 ["ഈട് ഇല്ലെന്നത് കൊണ്ട് മാത്രം ഷെയർ കൊടുക്കരുത്.", "ബാങ്കിന് മുന്നിൽ വൃത്തിയുള്ള കണക്കാണ് ശക്തി."],
 "ഈട് ഇല്ല,\nവഴി അടഞ്ഞില്ല", CTA_FUNDFIT, mentor="B", series=SER, ep=3, next="ചൈനയിൽ നിന്ന് നേരിട്ട് സ്റ്റോക്ക്", scene="teashop", theme="faq",
 cap_ml="സി.ജി.ടി.എം.എസ്.ഇ (ക്രെഡിറ്റ് ഗ്യാരന്റി ഫണ്ട് ട്രസ്റ്റ് ഫോർ മൈക്രോ ആൻഡ് സ്മോൾ എന്റർപ്രൈസസ്) വഴി യോഗ്യതയുള്ള സൂക്ഷ്മ, ചെറുകിട സംരംഭങ്ങൾക്ക് അംഗ ബാങ്കുകൾ ഈടും മൂന്നാം കക്ഷി ജാമ്യവും ഇല്ലാതെ ലോൺ നൽകാം. 2025 ഏപ്രിൽ 1 മുതൽ പരിധി പത്ത് കോടി; അനുമതി ബാങ്കിന്റെ തീരുമാനം. ഈട് ഇല്ലാതെ കുടുങ്ങിയിട്ടുണ്ടോ?",
 cap_en="'No property to pledge, so no bank loan' isn't always true. Under CGTMSE (the government's credit guarantee for micro and small enterprises, run by the MSME ministry and SIDBI), member lenders can give eligible units loans without collateral or a third-party guarantee; the ceiling is 10 crore from 1 April 2025. Approval is still the bank's decision. Ever been stuck for collateral?",
 cap_mg="CGTMSE vazhi yogyathayulla sookshma, cherukida samrambhangalkku anga bank-ukal eedum moonnaam kakshi jaamyavum illaathe loan nalkaam. 2025 April 1 muthal paridhi pathu kodi; anumathi bank-inte theerumaanam. Eedu illaathe kudungiyittundo?")

toon("ffx04", "direct_import", "B", CAST, "ചൈനയിൽ നിന്ന്\nനേരിട്ട് വാങ്ങിയാൽ\nലാഭം ഇരട്ടി?", [
 ("A", "ഉമ്മൂമ്മാ, ഇടനിലക്കാരെ ഒഴിവാക്കി ചൈനയിൽ നിന്ന് നേരിട്ട് സ്റ്റോക്ക് ഇറക്കിയാലോ? ലാഭം കൂടും."),
 ("B", "ആകാം മോനേ. പക്ഷേ ആദ്യം ഐ.ഇ.സി വേണം."),
 ("A", "ഐ.ഇ.സി എന്താ?"),
 ("B", "ഇംപോർട്ട് എക്സ്പോർട്ട് കോഡ്. ഇറക്കുമതിയും കയറ്റുമതിയും ചെയ്യാൻ വേണ്ട നമ്പർ."),
 ("C", "പിന്നെ കസ്റ്റംസ് ഡ്യൂട്ടിയും ഉണ്ട്, ചില സാധനങ്ങൾക്ക് പ്രത്യേക നിയമങ്ങളും."),
 ("B", "എല്ലാം കൂട്ടിയിട്ട് ലാഭം കണക്കാക്ക്. അപ്പോഴേ ശരിക്കുള്ള ലാഭം അറിയൂ.")],
 dict(title="നേരിട്ടുള്ള ഇറക്കുമതി", rows=[("ആദ്യം", "ഐ.ഇ.സി"), ("ചെലവ്", "കസ്റ്റംസ് ഡ്യൂട്ടി"), ("സാധനം", "പ്രത്യേക നിയമങ്ങൾ")], total=("ലാഭം", "എല്ലാം കൂട്ടിയിട്ട്")),
 ["ഡ്യൂട്ടി കൂട്ടാതെ ലാഭം കണക്കാക്കരുത്.", "ഓർഡർ ചെയ്യും മുമ്പ് സാധനത്തിന്റെ നിയമം നോക്കുക."],
 "ഡ്യൂട്ടി കൂട്ടിയിട്ട്\nലാഭം പറയൂ", CTA_FUNDFIT, mentor="B", series=SER, ep=4, next="ഒരു റിപ്പോർട്ട്, മൂന്ന് വാതിൽ", scene="shop", theme="crm",
 cap_ml="സ്റ്റോക്ക് നേരിട്ട് ഇറക്കുമതി ചെയ്യാൻ ആദ്യം ഐ.ഇ.സി (ഇംപോർട്ട് എക്സ്പോർട്ട് കോഡ്) വേണം. കസ്റ്റംസ് ഡ്യൂട്ടിയും സാധനങ്ങൾക്കുള്ള നിയമങ്ങളും കൂട്ടിയിട്ട് മാത്രം ലാഭം കണക്കാക്കൂ. നിങ്ങൾ നേരിട്ട് ഇറക്കുമതി ആലോചിക്കുന്നുണ്ടോ?",
 cap_en="Skip the middleman and import straight from China for double the margin? First you need an IEC (Import Export Code, the number needed to import or export), then customs duty and product rules come in. Work out the margin only after adding all of them. Thinking of importing directly?",
 cap_mg="Stock nerittu irakkumathi cheyyaan aadyam IEC (Import Export Code) venam. Customs duty-um saadhanangalkkulla niyamangalum koottiyittu maathram laabham kanakkaakku. Ningal nerittu irakkumathi aalochikkunnundo?")
