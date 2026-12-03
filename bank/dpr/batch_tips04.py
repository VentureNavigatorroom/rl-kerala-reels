# dpr tips 04 (3 Dec, tips helper), theme="tip", 3D scenes. Facts only from topics.FACTS_DPR (project cost, means of finance, projected
# sales / costs / profit, ability to repay, DSCR; numbers must be realistic and match across the report). New angles: one changed
# quotation ripples through the report; costs must grow with sales. Never a loan, sanction, subsidy or timeline promise; no prices.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_PROJECTREPORT, CTA_DPR = topics.CTA_PROJECTREPORT, topics.CTA_DPR

# tip: a revised machine quotation changes project cost, means of finance, repayment and DSCR together
duo('dpt008', 'term_loan', 'A', 'home', "ക്വട്ടേഷൻ മാറി.\nറിപ്പോർട്ടിൽ ഒരു വരി മാത്രം?", [
 ("A","wide","ജിഷ്ണൂ, മെഷീന്റെ പുതിയ ക്വട്ടേഷൻ കൂടി. പ്രോജക്ട് റിപ്പോർട്ടിൽ ആ വരി മാത്രം മാറ്റി."),
 ("V","V","ഷെറിനേ, അപ്പോ ആകെ ചെലവും ലോണും തിരിച്ചടവും മാറും. എല്ലാം ഒത്തുപോകണം."),
 ("A","A","അയ്യോ, ബാക്കിയെല്ലാം പഴയ കണക്കിലാ!"),
 ("V","wide","ഒരു അക്കം മാറ്റിയാൽ, റിപ്പോർട്ട് മുഴുവൻ വായിക്കണം.")],
 "ഒരു അക്കം മാറ്റിയാൽ,\nറിപ്പോർട്ട് മുഴുവൻ\nവായിക്കണം", CTA_DPR, theme='tip', names=('ഷെറിൻ', 'ജിഷ്ണു'),
 cap_ml='മെഷീന്റെ ക്വട്ടേഷൻ മാറിയോ? പ്രോജക്ട് റിപ്പോർട്ടിൽ (ബാങ്കിന് കൊടുക്കുന്ന കണക്കുള്ള ബിസിനസ് പ്ലാൻ) ആ വരി മാത്രം മാറ്റിയാൽ പോരാ: ആകെ ചെലവ്, സ്വന്തം വിഹിതവും ലോണും, തിരിച്ചടവ്, ഡിഎസ്സിആർ (ലാഭം കൊണ്ട് ലോൺ അടയ്ക്കാൻ പറ്റുമോ എന്ന കണക്ക്) എല്ലാം ഒത്തുപോകണം. നിങ്ങളുടെ റിപ്പോർട്ടിലെ അക്കങ്ങൾ ഒന്നോടൊന്ന് ചേരുന്നുണ്ടോ?',
 cap_en='Machine quotation changed? In a project report (the business plan with numbers you give the bank) changing that one line is not enough: total cost, your own contribution and the loan, repayment and DSCR (whether profit can cover the loan) must all match again. Do your numbers agree?',
 cap_mg='Machine-inte quotation maariyo? Project report-il (bankinu kodukkunna kanakkulla business plan) aa vari maathram maattiyaal poraa: aake chelavu, swantham vihithavum loan-um, thiricchadavu, DSCR (laabham kondu loan adaykkaan pattumo enna kanakku) ellaam othupokanam. Ningalude report-ile akkangal onnodonnu cherunnundo?')

# tip: when projected sales grow, raw material, fuel, packing and staff costs must grow with them
duo('dpt009', 'mudra_dpr', 'B', 'metro', "വിൽപ്പന മൂന്നിരട്ടി.\nമാവിന്റെ ചെലവ് അതേ", [
 ("V","wide","നിളേ, ചപ്പാത്തി യൂണിറ്റിന് മൂന്നാം വർഷം വിൽപ്പന മൂന്നിരട്ടി. ലാഭം കണ്ട് ബാങ്ക് ഞെട്ടും!"),
 ("A","A","മുഹ്സിനേ, ഞെട്ടും, സംശയം കൊണ്ട്. മാവും ഗ്യാസും ജോലിക്കാരും ഒന്നാം വർഷത്തെ അക്കത്തിൽ."),
 ("V","V","ശരിയാ, വിൽപ്പന കൂടുമ്പോൾ ചെലവും ആ ക്രമത്തിൽ കൂട്ടണം."),
 ("A","wide","വിൽപ്പന ഓടുമ്പോൾ ചെലവ് നിന്നാൽ, ബാങ്ക് നിൽക്കും.")],
 "വിൽപ്പന ഓടുമ്പോൾ\nചെലവ് നിന്നാൽ,\nബാങ്ക് നിൽക്കും", CTA_PROJECTREPORT, theme='tip', names=('നിള', 'മുഹ്സിൻ'),
 cap_ml='പ്രോജക്ട് റിപ്പോർട്ടിൽ വിൽപ്പന ഓരോ വർഷവും കൂടുമ്പോൾ അസംസ്കൃത വസ്തു, ഇന്ധനം, പാക്കിംഗ്, ജോലിക്കാർ തുടങ്ങിയ ചെലവുകളും ആ ക്രമത്തിൽ കൂടണം. ചെലവ് ഒന്നാം വർഷത്തിൽ നിർത്തിയാൽ ലാഭം കടലാസിൽ മാത്രം വലുതാകും, ബാങ്ക് ചോദ്യം ചോദിക്കും. നിങ്ങളുടെ മൂന്നാം വർഷത്തെ ചെലവ് വിൽപ്പനയ്ക്കൊപ്പം കൂടിയോ?',
 cap_en='When sales grow year by year in your project report, costs like raw material, fuel, packing and staff must grow with them. Freeze costs at year one and profit grows only on paper, and the bank will ask questions. Did your year-three costs grow with sales?',
 cap_mg='Project report-il vilppana oro varshavum koodumpol asamskritha vasthu, indhanam, packing, jolikkaar thudangiya chelavukalum aa kramathil koodanam. Chelavu onnaam varshathil nirthiyaal laabham kadalaasil maathram valuthaakum, bank chodyam chodikkum. Ningalude moonnaam varshathe chelavu vilppanaykkoppam koodiyo?')
